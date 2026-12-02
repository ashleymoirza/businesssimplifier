# Business Simplifier — Administration & Handover Guide

**Last updated:** 2026-12-02
**Purpose:** Operational reference for the administrator of businesssimplifier.co.za. Covers credentials, access, maintenance, backups, and escalation paths.

---

## 1. Admin Credentials Guide

| Service | Location | Notes |
|---|---|---|
| **VPS (root)** | SSH key `~/.ssh/id_ed25519` on admin machine | IP: `102.202.194.37`, port 22 |
| **PostgreSQL** | `/var/www/businesssimplifier/.env` → `DATABASE_URL` | User `bsimplifier`, DB `businesssimplifier`. Internal Docker network only; connect via `psql` on the VPS (see §4) |
| **Docker Compose env vars** | `/var/www/businesssimplifier/.env` (on VPS) | Contains `DB_PASSWORD`, `JWT_SECRET`, `OZOW_MERCHANT_ID`, `OZOW_HASH_KEY`, `SMTP_*` |
| **Ozow (payment gateway)** | `/var/www/businesssimplifier/.env` | `OZOW_MERCHANT_ID` and `OZOW_HASH_KEY`; sandbox mode active (`OZOW_SANDBOX=true`) |
| **SMTP (email)** | `/var/www/businesssimplifier/.env` → `SMTP_*` vars | Host: `smtp.hostinger.com`, user: `hello@businesssimplifier.co.za` |
| **GitHub** | `gh` CLI, repo `ashleymoirza/businesssimplifier` | VPS has a deploy key or PAT for `git pull` |
| **Ollama** | No auth (internal network) | Bound to `0.0.0.0:11434` on VPS; UFW limits access to the VPS itself |
| **ISPConfig** | Web panel (if installed) | Credentials set during ISPConfig installation; typically `https://<vps-ip>:8080` |

**Credential rotation:** Rotate `JWT_SECRET`, `DB_PASSWORD`, and any API keys every 90 days. Update `.env` and recreate containers (`docker compose up -d --force-recreate`).

---

## 2. VPS Access

```bash
ssh root@102.202.194.37
```

If your SSH key is not in `~/.ssh/authorized_keys` on the VPS, use the fallback method documented offline.

**VPS specs:**
- **OS:** Ubuntu 24.04.5 LTS (Noble Numbat)
- **RAM:** 3.8 GB
- **CPU:** 2 cores (Intel Xeon)
- **Disk:** 48 GB SSD
- **Swap:** 2 GB

---

## 3. Docker Commands

All commands are run from the project directory on the VPS:

```bash
cd /var/www/businesssimplifier
```

### Service Management

```bash
# Start all services (postgres + app)
docker compose up -d

# Stop all services
docker compose down

# Restart a specific service
docker compose restart app
docker compose restart postgres

# Rebuild and restart after pulling code changes
git pull
docker compose up -d --build

# Remove everything including volumes (destructive — wipes DB)
docker compose down -v
```

### Monitoring & Logs

```bash
# List all running containers
docker compose ps

# Follow all logs
docker compose logs -f

# Follow logs for a specific service
docker compose logs -f app
docker compose logs -f postgres

# Show last 100 lines
docker compose logs --tail=100 app

# Show logs since a timestamp
docker compose logs --since=2026-12-01T00:00:00 app
```

### Container & Volume Details

```bash
# View volume location
docker volume inspect businesssimplifier_pg_data

# Shell into a running container
docker compose exec app sh
docker compose exec postgres sh

# Check container resource usage
docker stats bs-app bs-postgres
```

---

## 4. Database Access

PostgreSQL runs inside the `bs-postgres` Docker container and is not exposed externally (binds to `127.0.0.1:5432` on the VPS).

```bash
# Connect via docker exec
docker compose exec postgres psql -U bsimplifier -d businesssimplifier

# Useful psql commands once connected:
#   \dt          — list tables
#   \d orders    — describe the orders table
#   \x           — toggle expanded display
#   \q           — quit
```

**Quick queries:**

```sql
-- Count total orders
SELECT count(*) FROM "Order";

-- Revenue by package type
SELECT "packageType", count(*), sum("amount")/100.0 AS total_zar
FROM "Order" WHERE status = 'PAID'
GROUP BY "packageType";

-- Recent orders
SELECT id, email, "packageType", status, "createdAt"
FROM "Order" ORDER BY "createdAt" DESC LIMIT 20;
```

---

## 5. Nginx Configuration

| Item | Path / Command |
|---|---|
| Config file | `/etc/nginx/sites-available/businesssimplifier.co.za` (symlinked to `/etc/nginx/sites-enabled/`) |
| Test config syntax | `nginx -t` |
| Reload after changes | `systemctl reload nginx` |
| Full restart | `systemctl restart nginx` |
| Check status | `systemctl status nginx` |
| Access log | `tail -f /var/log/nginx/access.log` |
| Error log | `tail -f /var/log/nginx/error.log` |

**SSL certs** (Let's Encrypt via Certbot, once DNS points to the VPS):
```bash
# Renewal directory
/etc/letsencrypt/live/businesssimplifier.co.za/
```

---

## 6. Maintenance Schedule

### Weekly (every Monday)
- [ ] Check Docker container health: `docker compose ps` — both services should be `Up` and `healthy`
- [ ] Review logs for errors: `docker compose logs --tail=200 --since=168h | grep -i error`
- [ ] Check disk usage: `df -h /`
- [ ] Verify the site loads: `curl -sI http://localhost | head -1` should return `HTTP/1.1 200 OK`
- [ ] Check Ollama: `curl -s http://localhost:11434/api/tags` — confirm model is loaded

### Monthly (first of the month)
- [ ] Run system updates: `apt update && apt upgrade -y`
- [ ] Check for Docker image updates: `docker compose pull` then `docker compose up -d`
- [ ] Prune old Docker images: `docker system prune -a --volumes --force` (CAUTION: only if no important stopped containers)
- [ ] Review UFW rules: `ufw status verbose` — ports 22, 80, 443, 11434 should be allowed
- [ ] Check PostgreSQL disk: `docker compose exec postgres du -sh /var/lib/postgresql/data`
- [ ] Rotate credentials if due (see §1)

### Quarterly (every 3 months)
- [ ] SSL certificate renewal check: `certbot renew --dry-run` (Certbot auto-renews via systemd timer, but verify)
- [ ] Full backup integrity test: restore the latest backup to a separate DB and verify tables
- [ ] Review and update this handover document
- [ ] Audit `.env` values — ensure sandbox is intentional, secrets are current
- [ ] Test Ozow sandbox integration end-to-end

---

## 7. Backup Strategy

### Database Backups (PostgreSQL via pg_dump)

Add to root crontab (`crontab -e`):

```cron
# Daily database backup at 2:00 AM SAST (00:00 UTC)
0 0 * * * docker exec bs-postgres pg_dump -U bsimplifier businesssimplifier | gzip > /var/backups/businesssimplifier/db_$(date +\%Y\%m\%d).sql.gz

# Weekly retention: delete backups older than 30 days
0 1 * * * find /var/backups/businesssimplifier -name "db_*.sql.gz" -mtime +30 -delete
```

Create the backup directory first:
```bash
mkdir -p /var/backups/businesssimplifier
```

### Full System Backup Checklist

- [ ] **Database:** pg_dump as above (automated daily)
- [ ] **Config files:** `/var/www/businesssimplifier/.env`, `/etc/nginx/sites-available/businesssimplifier.co.za`, `/etc/letsencrypt/`
- [ ] **Application code:** already in GitHub; ensure `git push` is done on every change
- [ ] **Docker volumes:** `docker volume inspect businesssimplifier_pg_data` for location; back up as part of DB dump

### Restore Procedure

```bash
# Restore from a backup file
gunzip -c /var/backups/businesssimplifier/db_YYYYMMDD.sql.gz | \
  docker compose exec -T postgres psql -U bsimplifier -d businesssimplifier
```

---

## 8. Support Contacts

| Role | Contact |
|---|---|
| **General inquiries** | hello@businesssimplifier.co.za |
| **VPS/hosting provider** | Check the VPS provider dashboard for support tickets |
| **Domain registrar** | Log into the registrar that holds `businesssimplifier.co.za` |
| **GitHub** | Repository: `github.com/ashleymoirza/businesssimplifier` |

**Escalation flow:**
1. Check the relevant section of this document first
2. Review Docker and Nginx logs for error messages
3. Contact hello@businesssimplifier.co.za for product/customer issues
4. For infrastructure outages, contact the VPS provider directly

---

## 9. Upgrade Paths to Custom Services

Business Simplifier is built as a **product funnel**. Each digital package has a natural upsell into a full-service implementation engagement.

| Package | Price (once-off) | Upgrades To |
|---|---|---|
| **Starter** | R2,500 | → Pro Package (R7,500) or Custom AI Setup Service |
| **Pro** | R7,500 | → Enterprise Package (R25,000) or Custom Prompt Engineering |
| **Enterprise** | R25,000 | → Full AI Integration Service |

### Custom Service Offerings (from `docs/training/services_custom_implementation.md`)

1. **AI Chatbot Development** (R15,000–R35,000)
   - Custom prompt engineering for specific business domains
   - Integration with existing CRM/helpdesk systems
   - Multi-turn conversation design and testing

2. **Full AI Integration** (R50,000–R150,000)
   - End-to-end deployment and configuration
   - Custom workflow automation
   - CI/CD pipelines for model updates
   - Production monitoring and alerting
   - Staff training and documentation

3. **Managed Hosting & Maintenance** (R3,500/month)
   - Ongoing VPS monitoring and patching
   - Database backups and integrity checks
   - SSL certificate management
   - Docker updates and security patches
   - Monthly performance reports

4. **Free 1-Hour Consultation**
   - Use as lead qualification for custom services
   - Link from the website: "Start with a Free Consultation"
   - Evaluate the client's needs and recommend the right package or service

**How to deliver an upgrade:**
1. Client has purchased a digital package and needs more
2. Book a consultation to assess their specific needs
3. Scope the custom work with a fixed-price proposal
4. Implement on their infrastructure or offer managed hosting
5. Provide training and handover documentation

---

## Quick Reference Card

```
VPS SSH:       ssh root@102.202.194.37
Project dir:   /var/www/businesssimplifier
Compose file:  /var/www/businesssimplifier/docker-compose.yml
Env file:      /var/www/businesssimplifier/.env
Nginx config:  /etc/nginx/sites-available/businesssimplifier.co.za
DB connect:    docker compose exec postgres psql -U bsimplifier -d businesssimplifier
Backup dir:    /var/backups/businesssimplifier/
App URL:       http://businesssimplifier.co.za (→ VPS :80 → Docker :3000)
Ollama:        http://VPS:11434 (qwen2.5:0.5b)
```

---

*This document should be reviewed and updated quarterly. Store a printed copy offline for emergency access.*
