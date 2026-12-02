# PHASES.md — Digital Product Content Template

This file serves as the master template for creating the PDF content for each package.

## Phase 1: Preparation & Requirements ✅ COMPLETE

### 1.1 Hardware Requirements
- [x] RAM: 3.8 GB (minimum 4GB recommended)
- [x] CPU Cores: 2 (Intel Xeon)
- [x] Storage: 48 GB SSD (20GB minimum)
- [x] OS: Ubuntu 24.04.5 LTS (Noble Numbat)
- [x] Swap: 2 GB configured

### 1.2 Software Prerequisites
- [x] Docker Engine: 29.1.3 installed & running
- [x] Docker Compose: v2.40.3 installed
- [x] Git: 2.43.0 installed
- [x] Node.js: v18.19.1 installed
- [x] Python: 3.12.3 installed
- [x] SSH Key: id_ed25519 generated on VPS
- [x] Nginx: 1.24.0 installed & running
- [x] Certbot: 2.9.0 installed (for Let's Encrypt SSL)
- [x] Ollama: installed, qwen2.5:0.5b model pulled & verified

### 1.3 Domain & DNS
- [ ] Domain pointed to VPS IP (`102.202.194.37`) — currently points to GitHub Pages (185.199.x.x)
- [ ] SSL Certificate configured (Let's Encrypt) — awaiting DNS fix
- [ ] SPF/DMARC records set up for email delivery
- [x] UFW firewall configured (ports 22, 80, 443, 11434)

### 1.4 Project Structure
- [x] Repository cloned: `ashleymoirza/businesssimplifier`
- [x] docs/training/ directory created with 5 RAG training files
- [x] Next.js app scaffolded in `app/`
- [x] Docker Compose configured for production
- [x] Nginx reverse proxy configured (port 80 → Docker app :3000)

---

## Phase 2: Installation & Setup ✅ COMPLETE

### 2.1 Server Provisioning
- [x] UFW firewall: ports 22, 80, 443, 11434 allowed
- [x] ISPConfig installed (per user confirmation)
- [x] Nginx virtual host configured for businesssimplifier.co.za
- [x] Ollama API verified (qwen2.5:0.5b on 0.0.0.0:11434)

### 2.2 Repository Setup
- [x] Project files pushed to GitHub (5 commits)
- [x] Dependencies installed: Next.js 14, Prisma 6, Tailwind, jose
- [x] Environment variables configured (.env from .env.example)

### 2.3 Configuration
- [x] Ollama binds to 0.0.0.0 (OLLAMA_HOST=0.0.0.0 via systemd override)
- [x] Nginx proxies all traffic to Docker app (127.0.0.1:3000)
- [x] Docker Compose: postgres (healthy) + app (Next.js standalone)
- [x] Prisma schema pushed to PostgreSQL
- [ ] Hermes SSH settings (placeholder)
- [ ] ISPConfig settings (placeholder)

---

## Phase 3: Package-Specific Implementation 🟡 STARTED

### 3.1 Starter Package Details
- [x] Landing page with all 3 packages, pricing, features
- [x] Ozow sandbox payment integration (initiate/callback routes)
- [x] Thank-you and payment-failed pages
- [x] RAG training docs: package_starter.md
- [x] AI proxy API route (Ollama integration)
- [ ] Terminal workflow guide (PDF content — pending)
- [ ] Basic prompt templates (pending)
- [ ] Troubleshooting checklist (pending)

### 3.2 Pro Package Details
- [x] Domain-specific prompt libraries (defined in training docs)
- [x] RAG training docs: package_pro.md
- [ ] Advanced prompt engineering templates (PDF — pending)
- [ ] Context window optimization strategies (pending)
- [ ] Multi-turn conversation design patterns (pending)
- [ ] Performance benchmarking guide (pending)

### 3.3 Enterprise Package Details
- [x] RAG training docs: package_enterprise.md
- [x] Order management database (Prisma schema)
- [ ] End-to-end system configuration guide (pending)
- [ ] Automated testing frameworks (pending)
- [ ] CI/CD pipeline setup (pending)
- [ ] Load testing guidelines (pending)
- [ ] Integration testing procedures (pending)

---

## Phase 4: Testing & Validation

### 4.1 Unit Tests
- [x] Ollama API connection verified (curl test)
- [x] Nginx proxy verified (200 on landing, health endpoint)
- [ ] Hermes SSH handler test
- [ ] ISPConfig domain resolver test

### 4.2 Integration Tests
- [x] Full stack connectivity: Nginx → App → Postgres verified
- [ ] Payment gateway (Ozow) test (Sandbox) — endpoint exists, not tested
- [ ] Email delivery test

### 4.3 AI Output Testing
- [ ] Accuracy test (50 queries)
- [ ] Consistency test (10 queries)
- [ ] Safety test (Adversarial inputs)

---

## Phase 5: Deployment & Handover

### 5.1 Final Checks
- [x] Application deployed and serving on port 80
- [ ] SSL certificate valid (awaiting DNS)
- [ ] DNS propagation complete
- [ ] Backup strategy in place

### 5.2 Handover Documentation
- [ ] Admin credentials guide
- [ ] Maintenance schedule
- [ ] Support contact information
- [ ] Upgrade path options

---

## Phase 6: Support & Upsell Path

### 6.1 Free Consultation
- [ ] Link to free 1-hour consultation booking
- [ ] Agenda for consultation

### 6.2 Custom Implementation Services
- [x] Service descriptions in docs/training/
- [x] Pricing documented in training data

### 6.3 Ongoing Support
- [ ] Retainer options
- [ ] Update frequency
- [ ] Monitoring services