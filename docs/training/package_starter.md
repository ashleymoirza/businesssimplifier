# Package 1 — "Starter": Complete AI Automation Setup Guide

**Price:** R2,500 (once-off)  
**Target audience:** Tech-savvy business owners, in-house technical staff, DIY enthusiasts  
**Delivery format:** PDF with installation, setup and configuration documents

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [Prerequisites & Hardware Requirements](#2-prerequisites--hardware-requirements)
3. [VPS Provisioning & Security](#3-vps-provisioning--security)
4. [Docker & Docker Compose Installation](#4-docker--docker-compose-installation)
5. [Ollama LLM Runtime Deployment](#5-ollama-llm-runtime-deployment)
6. [Nginx Reverse Proxy Configuration](#6-nginx-reverse-proxy-configuration)
7. [SSL Certificate Setup (Let's Encrypt)](#7-ssl-certificate-setup-lets-encrypt)
8. [Application Deployment](#8-application-deployment)
9. [ISPConfig Web Hosting Control Panel](#9-ispconfig-web-hosting-control-panel)
10. [Hermes Terminal Workflow](#10-hermes-terminal-workflow)
11. [Basic Prompt Structure for Ollama](#11-basic-prompt-structure-for-ollama)
12. [Configuration Templates (Complete)](#12-configuration-templates-complete)
13. [Troubleshooting Checklist](#13-troubleshooting-checklist)
14. [Maintenance & Next Steps](#14-maintenance--next-steps)

---

## 1. Architecture Overview

### The Stack

```
┌──────────────────────────────────────────────────┐
│                  INTERNET                        │
│                    │                             │
│         Port 80/443 (HTTPS)                      │
│                    │                             │
│  ┌─────────────────▼──────────────────────┐     │
│  │           NGINX (1.24.0)               │     │
│  │    Reverse Proxy + SSL Termination     │     │
│  │    /etc/nginx/sites-available/          │     │
│  │    businesssimplifier.co.za             │     │
│  └──────┬───────────────────┬─────────────┘     │
│         │                   │                    │
│    Port 3000           Port 11434               │
│         │                   │                    │
│  ┌──────▼──────┐    ┌──────▼──────────┐        │
│  │  Docker     │    │    Ollama       │        │
│  │  Compose    │    │  qwen2.5:0.5b   │        │
│  │             │    │  API Server      │        │
│  │  bs-app     │    │  0.0.0.0:11434   │        │
│  │   :3000     │    └─────────────────┘        │
│  │             │                                │
│  │ bs-postgres │                                │
│  │   :5432     │                                │
│  └─────────────┘                                │
│                                                  │
│  ┌──────────────────────────────┐               │
│  │      ISPConfig Panel         │               │
│  │   Web Hosting Control Panel  │               │
│  │      Port 8080 (admin)       │               │
│  └──────────────────────────────┘               │
│                                                  │
│  VPS: 102.202.194.37 (Ubuntu 24.04)             │
│  4 GB RAM | 2 CPU cores | 48 GB SSD             │
└──────────────────────────────────────────────────┘
```

### Component Descriptions

| Component | Role | Version |
|-----------|------|---------|
| **Ubuntu 24.04 LTS** | Operating system | 24.04.5 (Noble) |
| **Docker Engine** | Container runtime | 29.1.3 |
| **Docker Compose** | Multi-container orchestration | 2.40.3 |
| **Nginx** | Reverse proxy, SSL termination, static serving | 1.24.0 |
| **Ollama** | Local LLM runtime serving the AI chatbot | latest |
| **Ollama Model** | The language model powering chat | qwen2.5:0.5b |
| **PostgreSQL** | Relational database for orders & users | 16-alpine |
| **Next.js App** | Web frontend with API routes | 14 (standalone) |
| **Certbot** | Automated SSL certificate issuance | 2.9.0 |
| **ISPConfig** | Web hosting control panel | latest |

### Port Map

| Port | Service | Public? | Purpose |
|------|---------|---------|---------|
| 22 | SSH | Yes (rate-limited) | Administrator remote access |
| 80 | Nginx → App | Yes | HTTP, redirects to HTTPS |
| 443 | Nginx → App | Yes | HTTPS (TLS 1.2/1.3) |
| 3000 | Next.js App | No (127.0.0.1) | Application server |
| 5432 | PostgreSQL | No (127.0.0.1) | Database connections |
| 11434 | Ollama API | No (127.0.0.1) | Model inference |

---

## 2. Prerequisites & Hardware Requirements

### Hardware Minimums

- **RAM:** 4 GB (the reference VPS at `102.202.194.37` has 3.8 GB with 2 GB swap — the model is small, so this works)
- **CPU:** 2 cores (Intel Xeon or equivalent)
- **Storage:** 20 GB SSD minimum (48 GB recommended for model files, Docker images, and application data)
- **Network:** Static public IPv4 address with unrestricted outbound internet

### Software & Accounts You Need

- SSH client on your local machine (`ssh` on macOS/Linux, PuTTY on Windows)
- A domain name pointed to your VPS IP (A record for `@` and `www`)
- Basic familiarity with the Linux command line (`cd`, `ls`, `nano`, `systemctl`)
- A GitHub account (for cloning the reference repository)

### DNS Configuration

Before starting, configure your domain's DNS:

```
Type: A
Name: @
Value: 102.202.194.37
TTL: 3600

Type: A
Name: www
Value: 102.202.194.37
TTL: 3600
```

Verify propagation:

```bash
dig +short businesssimplifier.co.za
# Should return: 102.202.194.37
```

---

## 3. VPS Provisioning & Security

### 3.1 Connect to Your VPS

```bash
ssh root@102.202.194.37
```

On first connection, accept the host key fingerprint.

### 3.2 Update the System

```bash
apt update && apt upgrade -y
apt install -y curl wget git ufw nano htop net-tools
```

### 3.3 Create a Swap File (if RAM < 4 GB)

```bash
fallocate -l 2G /swapfile
chmod 600 /swapfile
mkswap /swapfile
swapon /swapfile
echo '/swapfile none swap sw 0 0' | tee -a /etc/fstab
```

Verify:

```bash
free -h
# Should show Swap: 2.0Gi
```

### 3.4 Configure UFW Firewall

```bash
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable
ufw status verbose
```

**Important:** Do NOT open port 11434 or 5432 to the public. These are internal-only services reached through the Docker network or localhost.

### 3.5 Harden SSH (Optional but Recommended)

Edit `/etc/ssh/sshd_config`:

```bash
nano /etc/ssh/sshd_config
```

Set the following values:

```
PermitRootLogin prohibit-password
PasswordAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
ClientAliveInterval 300
ClientAliveCountMax 2
```

Restart SSH:

```bash
systemctl restart sshd
```

**WARNING:** Set up your SSH key BEFORE disabling password auth, or you will be locked out.

### 3.6 Set Timezone

```bash
timedatectl set-timezone Africa/Johannesburg
timedatectl status
```

---

## 4. Docker & Docker Compose Installation

### 4.1 Install Docker Engine

```bash
# Remove any old versions
for pkg in docker.io docker-doc docker-compose docker-compose-v2 podman-docker containerd runc; do
    apt-get remove -y $pkg 2>/dev/null || true
done

# Add Docker's official GPG key
apt-get update
apt-get install -y ca-certificates curl
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

### 4.2 Verify Installation

```bash
docker --version
# Docker version 29.1.3, build ...

docker compose version
# Docker Compose version v2.40.3

docker run hello-world
# Hello from Docker! (confirms daemon is working)
```

### 4.3 Enable Docker to Start on Boot

```bash
systemctl enable docker
systemctl enable containerd
```

### 4.4 (Optional) Run Docker Without sudo

```bash
usermod -aG docker $USER
newgrp docker
```

---

## 5. Ollama LLM Runtime Deployment

### 5.1 Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 5.2 Pull the Model

```bash
ollama pull qwen2.5:0.5b
```

This downloads ~400 MB. Wait for completion:

```
pulling manifest
pulling 8eeb52dfb3f6... 100% ▕████████████████████▏ 397 MB
verifying sha256 digest
writing manifest
success
```

### 5.3 Test the Model Locally

```bash
ollama run qwen2.5:0.5b "What is Business Simplifier?"
```

You should see a streaming response. Type `/bye` to exit.

### 5.4 Bind Ollama to All Interfaces

By default Ollama only listens on `127.0.0.1`, but the Docker app needs to reach it. Create a systemd override:

```bash
mkdir -p /etc/systemd/system/ollama.service.d
cat > /etc/systemd/system/ollama.service.d/override.conf << 'EOF'
[Service]
Environment="OLLAMA_HOST=0.0.0.0:11434"
EOF

systemctl daemon-reload
systemctl restart ollama
```

### 5.5 Verify the API is Reachable

```bash
curl http://0.0.0.0:11434/api/generate -d '{
  "model": "qwen2.5:0.5b",
  "prompt": "Say hello in one sentence.",
  "stream": false
}'
```

Expected response (JSON object with a `response` field containing the model's output).

### 5.6 Firewall Check — Protect Ollama from External Access

```bash
# Confirm port 11434 is NOT in the UFW allow list
ufw status verbose | grep 11434
# Should return nothing — only internal traffic reaches Ollama
```

---

## 6. Nginx Reverse Proxy Configuration

### 6.1 Install Nginx

```bash
apt install -y nginx
systemctl enable nginx
systemctl start nginx
```

### 6.2 Create the Site Configuration

```bash
nano /etc/nginx/sites-available/businesssimplifier.co.za
```

Paste the following:

```nginx
# /etc/nginx/sites-available/businesssimplifier.co.za
# Reverse proxy for Business Simplifier Next.js app

server {
    listen 80;
    server_name businesssimplifier.co.za www.businesssimplifier.co.za;

    # Increase body size for file uploads / model queries
    client_max_body_size 10M;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Logging
    access_log /var/log/nginx/businesssimplifier_access.log;
    error_log /var/log/nginx/businesssimplifier_error.log;

    # Proxy to the Dockerized Next.js app
    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300s;
        proxy_send_timeout 300s;
    }

    # Health check endpoint (unauthenticated)
    location /api/health {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        access_log off;
    }

    # Let's Encrypt challenge path (for Certbot)
    location /.well-known/acme-challenge/ {
        root /var/www/certbot;
    }
}
```

### 6.3 Enable the Site

```bash
ln -s /etc/nginx/sites-available/businesssimplifier.co.za /etc/nginx/sites-enabled/
nginx -t
# Should print: syntax is ok / test is successful
systemctl reload nginx
```

### 6.4 Test the Proxy

```bash
curl -I http://localhost:80
# HTTP/1.1 200 OK (if the app is running) or 502 Bad Gateway (if not yet)
```

---

## 7. SSL Certificate Setup (Let's Encrypt)

### 7.1 Install Certbot

```bash
apt install -y certbot python3-certbot-nginx
```

### 7.2 Create the ACME Challenge Directory

```bash
mkdir -p /var/www/certbot
```

### 7.3 Obtain the Certificate

```bash
certbot --nginx -d businesssimplifier.co.za -d www.businesssimplifier.co.za
```

Follow the interactive prompts:
- Enter your email address for renewal notices
- Agree to the Terms of Service
- Choose whether to redirect HTTP to HTTPS (recommended: yes)

### 7.4 Verify Auto-Renewal

Certbot installs a systemd timer automatically:

```bash
systemctl status certbot.timer
# Should show: Active: active (waiting)
```

Test the renewal dry-run:

```bash
certbot renew --dry-run
```

### 7.5 Final Nginx Config (After Certbot)

Certbot modifies your site config to add SSL. The resulting `/etc/nginx/sites-available/businesssimplifier.co.za` will look like:

```nginx
server {
    listen 80;
    server_name businesssimplifier.co.za www.businesssimplifier.co.za;

    # Redirect all HTTP to HTTPS
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name businesssimplifier.co.za www.businesssimplifier.co.za;

    ssl_certificate     /etc/letsencrypt/live/businesssimplifier.co.za/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/businesssimplifier.co.za/privkey.pem;
    include             /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam         /etc/letsencrypt/ssl-dhparams.pem;

    client_max_body_size 10M;

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;

    access_log /var/log/nginx/businesssimplifier_access.log;
    error_log /var/log/nginx/businesssimplifier_error.log;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300s;
        proxy_send_timeout 300s;
    }

    location /api/health {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        access_log off;
    }
}
```

---

## 8. Application Deployment

### 8.1 Clone the Repository (from your local machine or VPS)

```bash
cd /var/www
git clone https://github.com/ashleymoirza/businesssimplifier.git
cd businesssimplifier
```

### 8.2 Create the .env File

```bash
cp app/.env.example app/.env
nano app/.env
```

Minimum required variables:

```env
# Database
DATABASE_URL=postgresql://bsimplifier:YOUR_SECURE_PASSWORD@postgres:5432/businesssimplifier
DB_PASSWORD=YOUR_SECURE_PASSWORD

# Ollama
OLLAMA_URL=http://172.17.0.1:11434

# Ozow Payment Gateway (Sandbox)
OZOW_MERCHANT_ID=sandbox-merchant
OZOW_HASH_KEY=sandbox-hash-key
OZOW_SANDBOX=true

# Authentication
JWT_SECRET=generate_a_random_64_char_string_here

# Email (SMTP)
SMTP_HOST=smtp.hostinger.com
SMTP_USER=hello@businesssimplifier.co.za
SMTP_PASS=your_email_password
```

Generate a secure JWT secret:

```bash
openssl rand -base64 48
```

### 8.3 Docker Compose Configuration

The `docker-compose.yml` at the project root:

```yaml
version: "3.8"

services:
  postgres:
    image: postgres:16-alpine
    container_name: bs-postgres
    environment:
      POSTGRES_USER: bsimplifier
      POSTGRES_PASSWORD: ${DB_PASSWORD:-changeme}
      POSTGRES_DB: businesssimplifier
    volumes:
      - pg_data:/var/lib/postgresql/data
    ports:
      - "127.0.0.1:5432:5432"
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U bsimplifier -d businesssimplifier"]
      interval: 10s
      timeout: 5s
      retries: 5

  app:
    build:
      context: ./app
      dockerfile: Dockerfile
    container_name: bs-app
    ports:
      - "127.0.0.1:3000:3000"
    environment:
      DATABASE_URL: postgresql://bsimplifier:${DB_PASSWORD}@postgres:5432/businesssimplifier
      OLLAMA_URL: http://172.17.0.1:11434
      OZOW_MERCHANT_ID: ${OZOW_MERCHANT_ID:-sandbox-merchant}
      OZOW_HASH_KEY: ${OZOW_HASH_KEY:-sandbox-hash-key}
      OZOW_SANDBOX: "true"
      JWT_SECRET: ${JWT_SECRET:-changeme}
      SMTP_HOST: ${SMTP_HOST:-smtp.hostinger.com}
      SMTP_USER: ${SMTP_USER:-hello@businesssimplifier.co.za}
      SMTP_PASS: ${SMTP_PASS:-}
    depends_on:
      postgres:
        condition: service_healthy
    restart: unless-stopped

volumes:
  pg_data:
```

### 8.4 Build and Launch

```bash
docker compose up -d --build
```

### 8.5 Verify Everything is Running

```bash
# Check container status
docker compose ps
# Should show bs-app and bs-postgres both "Up" and "healthy"

# Test the app directly
curl http://127.0.0.1:3000/api/health
# {"status":"ok","timestamp":"..."}

# Test through Nginx
curl http://localhost/api/health
# {"status":"ok","timestamp":"..."}

# Test Ollama connectivity through the app
curl -X POST http://127.0.0.1:3000/api/ai \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello, what services do you offer?"}'
```

---

## 9. ISPConfig Web Hosting Control Panel

ISPConfig is the web hosting control panel for managing domains, email accounts, databases, and FTP users through a GUI.

### 9.1 Installation

ISPConfig provides an auto-installer. Run as root:

```bash
cd /tmp
wget -O ispconfig_setup.sh https://get.ispconfig.org
chmod +x ispconfig_setup.sh
bash ispconfig_setup.sh
```

The installer is interactive and will:
- Install Apache2 (alongside Nginx — ISPConfig can manage both)
- Install PHP and required modules
- Set up MySQL/MariaDB
- Configure Postfix for email
- Install Pure-FTPd for FTP access
- Set up the ISPConfig admin panel on port 8080

### 9.2 Post-Installation

After installation completes:

```
ISPConfig Admin URL: https://businesssimplifier.co.za:8080
Username: admin
Password: (displayed in the installer output — save this)
```

### 9.3 Access the Panel

Open `https://businesssimplifier.co.za:8080` in your browser. Log in with the admin credentials.

### 9.4 Email Setup via ISPConfig (Self-Hosted)

ISPConfig configures Postfix (SMTP) and Dovecot (IMAP/POP3) for email hosting.

**Open mail ports on the firewall:**

```bash
ufw allow 25/tcp    # SMTP
ufw allow 465/tcp   # SMTPS
ufw allow 587/tcp   # Submission
ufw allow 993/tcp   # IMAPS
ufw allow 995/tcp   # POP3S
```

**DNS records for email delivery:**

Configure these at your domain registrar:

```
Type    Name    Value                             Priority  TTL
A       @       102.202.194.37                    -         300
A       mail    102.202.194.37                    -         300
MX      @       mail.businesssimplifier.co.za     10        300
TXT     @       v=spf1 mx -all                    -         300
TXT     @       v=DMARC1; p=none; rua=mailto:hello@businesssimplifier.co.za  -  300
```

After ISPConfig generates the DKIM key (Email → Domain → DKIM), add the provided TXT record to DNS:
```
TXT  default._domainkey  v=DKIM1; k=rsa; p=<public-key-from-ispconfig>
```

**Create an email account in ISPConfig:**

1. Log in to ISPConfig panel (https://your-domain:8080)
2. Navigate: Email → Email Mailbox → Add new Mailbox
3. Fill in: Name, Email (e.g., hello@businesssimplifier.co.za), Password
4. Enable: SMTP, IMAP, Spam Filter, Virus Filter
5. Click Save

**Configure your email client:**

```
IMAP Server: mail.businesssimplifier.co.za  Port: 993  SSL: Yes
SMTP Server: mail.businesssimplifier.co.za  Port: 587  STARTTLS: Yes
Username:   hello@businesssimplifier.co.za
Password:   (set in ISPConfig)
```

**Important:** New self-hosted email servers often land in spam folders for the first 2-4 weeks. This is normal warm-up behavior. Ensure:
- Reverse DNS (PTR) is set with your VPS provider to `businesssimplifier.co.za`
- SPF, DKIM, and DMARC all pass validation (test with mail-tester.com)
- Send real, non-spammy emails during warm-up period

### 9.5 Key ISPConfig Features

- **Sites:** Add and manage websites/domains
- **Email:** Create email accounts, forwarders, auto-responders (as configured above)
- **DNS:** Manage DNS zones (if using ISPConfig's DNS server)
- **Database:** Create and manage MySQL/MariaDB databases
- **FTP:** Create FTP users tied to specific website directories
- **Monitor:** View server resource usage, logs, and service status

### 9.5 ISPConfig + Nginx Note

If ISPConfig installed Apache, ensure Nginx remains the primary listener on ports 80/443. The ISPConfig control panel itself runs on port 8080 and does not conflict.

---

## 10. Hermes Terminal Workflow

### 10.1 What is Hermes?

Hermes is an AI-powered terminal agent that connects to your VPS over SSH. You interact with Hermes through natural language, and it executes commands, manages files, deploys applications, and troubleshoots issues on your behalf.

### 10.2 How Hermes Connects to Your VPS

Hermes uses SSH for all remote operations:

```
┌──────────────┐        SSH (port 22)        ┌──────────────────┐
│   Your       │ ◄──────────────────────────► │   Your VPS       │
│   Local      │   Hermes executes commands   │   102.202.194.37 │
│   Machine    │   reads files, manages       │   Ubuntu 24.04   │
│   (Hermes)   │   services, deploys code     │                  │
└──────────────┘                              └──────────────────┘
```

There is no agent or daemon running on the VPS — Hermes uses standard SSH, just like you would from your local terminal.

### 10.3 Setting Up Hermes for Your VPS

**Step 1: Generate an SSH key (if you don't have one)**

```bash
ssh-keygen -t ed25519 -C "hermes@businesssimplifier" -f ~/.ssh/hermes_vps
```

**Step 2: Copy the public key to the VPS**

```bash
ssh-copy-id -i ~/.ssh/hermes_vps.pub root@102.202.194.37
```

**Step 3: Configure Hermes**

In your Hermes configuration, add the VPS host entry:

```yaml
hosts:
  vps:
    hostname: 102.202.194.37
    user: root
    identity_file: ~/.ssh/hermes_vps
    port: 22
```

**Step 4: Test the connection**

```bash
ssh -i ~/.ssh/hermes_vps root@102.202.194.37 "echo 'Hermes connected successfully'"
```

### 10.4 Daily Hermes Workflow Examples

**Check server health:**

> "Hermes, ssh into the VPS and run `docker compose ps` in /var/www/businesssimplifier. Show me the status of all containers."

**Deploy a code update:**

> "Hermes, connect to the VPS, cd to /var/www/businesssimplifier, git pull, then rebuild and restart the Docker containers."

**View application logs:**

> "Hermes, ssh into the VPS and tail the last 100 lines of the app logs with `docker compose logs --tail=100 app`."

**Restart a service:**

> "Hermes, connect to the VPS and restart the Ollama service with `systemctl restart ollama`."

**Check disk space:**

> "Hermes, ssh into the VPS and run `df -h` and `free -h`. Let me know if anything is above 80%."

### 10.5 Interacting with Ollama Through the Terminal

You can query the Ollama chatbot directly from the VPS terminal, without going through the web app:

```bash
# One-shot query
ollama run qwen2.5:0.5b "What packages does Business Simplifier offer?"

# Interactive chat session
ollama run qwen2.5:0.5b
>>> What is the price of the Starter package?
>>> What's included in the Pro package?
>>> /bye

# API call (from any machine that can reach port 11434 internally)
curl http://172.17.0.1:11434/api/generate -d '{
  "model": "qwen2.5:0.5b",
  "prompt": "Describe the Business Simplifier Enterprise package.",
  "stream": false
}'
```

---

## 11. Basic Prompt Structure for Ollama

### 11.1 How Ollama Prompts Work

Ollama sends text to the model and receives text back. The model `qwen2.5:0.5b` is an instruction-tuned model, meaning it works best when you tell it what role to play and what you want.

### 11.2 System Prompts

A **system prompt** sets the AI's behaviour, tone, and constraints. It is prepended to every conversation.

**Example — Business Simplifier Customer Support Agent:**

```
You are a helpful customer support agent for Business Simplifier, a South African company that sells pre-configured AI automation packages as digital products.

Your name is "Bizzy." Be friendly, professional, and concise.

Key facts about our products:
- Starter Package: R2,500 once-off. Includes a complete setup guide for VPS, Docker, Nginx, Ollama.
- Pro Package: R7,500 once-off. Includes everything in Starter plus advanced prompt engineering, domain-specific prompt libraries, and performance benchmarking.
- Enterprise Package: R25,000 once-off. Includes everything in Pro plus automated testing frameworks, CI/CD pipeline setup, load testing, and QA procedures.
- Custom implementation services are available from R50,000.

Rules:
- Always recommend the package that best fits the customer's needs.
- If you don't know the answer, say so honestly and offer to connect them with a human.
- Never make up prices or features.
- Be positive and encouraging — AI doesn't have to be complicated.
```

### 11.3 Simple User Prompts

The user sends short messages. The model combines the system prompt + conversation history + the user's message and generates a response.

**Examples of good user prompts:**

| Prompt | What Works | Why |
|--------|------------|-----|
| "What packages do you offer?" | Clear, direct question | One topic, no ambiguity |
| "Tell me more about the Starter package." | Asks for detail on one item | Narrow scope |
| "I run a small accounting firm. Which package should I get?" | Provides context about the user | Helps the AI recommend |
| "How do I install Docker on Ubuntu?" | Specific technical question | Actionable answer expected |

**Examples of bad user prompts:**

| Prompt | Problem | Fix |
|--------|---------|-----|
| "Tell me everything." | Too broad | Ask about a specific topic |
| "I need AI for my business and also a website and maybe some automation and also I want to know about pricing and setup and..." | Too many topics | Break into separate questions |
| "What's the best package?" | No context about needs | Describe your situation first |

### 11.4 Prompt Template for Support Queries

When building prompts for customer-facing chatbots, use this structure:

```
SYSTEM: [Role definition + company facts + behaviour rules]

USER: [Single clear question with relevant context]

ASSISTANT: [Model generates this — keep it to 2-4 sentences for Starter-tier models]
```

### 11.5 Testing Your Prompts

After each prompt change, test with 3-5 different phrasings of the same question:

```bash
# Test 1 — Direct
ollama run qwen2.5:0.5b "What is the price of the Starter package?"

# Test 2 — Conversational
ollama run qwen2.5:0.5b "How much do I need to pay to get started with the basic option?"

# Test 3 — Comparison
ollama run qwen2.5:0.5b "What's the difference between the Starter and Pro packages?"

# Test 4 — Edge case
ollama run qwen2.5:0.5b "Do you have any free plans?"
```

If the model gives inconsistent answers, the system prompt or training data needs refinement — that's covered in the Pro package.

---

## 12. Configuration Templates (Complete)

### 12.1 Nginx Server Block (HTTP-only, pre-SSL)

See Section 6.2 for the full `businesssimplifier.co.za` server block.

### 12.2 Nginx Server Block (with SSL, post-Certbot)

See Section 7.5 for the full HTTPS server block.

### 12.3 Docker Compose

See Section 8.3 for the complete `docker-compose.yml`.

### 12.4 Environment Variables (.env)

See Section 8.2 for the required `.env` variables and their descriptions.

### 12.5 Ollama systemd Override

File: `/etc/systemd/system/ollama.service.d/override.conf`

```ini
[Service]
Environment="OLLAMA_HOST=0.0.0.0:11434"
```

Apply with:

```bash
systemctl daemon-reload
systemctl restart ollama
```

### 12.6 UFW Firewall Rules Reference

```bash
# View current rules
ufw status numbered

# Expected output:
#      To                         Action      From
#      --                         ------      ----
# [ 1] 22/tcp                     ALLOW IN    Anywhere
# [ 2] 80/tcp                     ALLOW IN    Anywhere
# [ 3] 443/tcp                    ALLOW IN    Anywhere
# [ 4] 22/tcp (v6)                ALLOW IN    Anywhere (v6)
# [ 5] 80/tcp (v6)                ALLOW IN    Anywhere (v6)
# [ 6] 443/tcp (v6)               ALLOW IN    Anywhere (v6)
```

---

## 13. Troubleshooting Checklist

### 13.1 Application Returns 502 Bad Gateway

**Symptom:** Visiting `https://businesssimplifier.co.za` shows "502 Bad Gateway."

**Cause:** Nginx cannot reach the Docker app on `127.0.0.1:3000`.

**Fix:**

```bash
# 1. Check if Docker containers are running
docker compose -f /var/www/businesssimplifier/docker-compose.yml ps

# 2. If not running, start them
docker compose -f /var/www/businesssimplifier/docker-compose.yml up -d

# 3. Check app logs for errors
docker compose -f /var/www/businesssimplifier/docker-compose.yml logs --tail=50 app

# 4. Test the app directly
curl http://127.0.0.1:3000/api/health

# 5. If the app is running but Nginx can't reach it, check the proxy_pass
nginx -t && systemctl reload nginx
```

### 13.2 Ollama Model Not Responding

**Symptom:** The AI chatbot says "I'm sorry, I'm having trouble connecting to the AI model."

**Cause:** Ollama service is down or the model is not loaded.

**Fix:**

```bash
# 1. Check if Ollama is running
systemctl status ollama

# 2. If stopped, start it
systemctl start ollama

# 3. Check if the model exists
ollama list
# Should show: qwen2.5:0.5b

# 4. If the model is missing, pull it
ollama pull qwen2.5:0.5b

# 5. Test the API directly
curl http://127.0.0.1:11434/api/generate -d '{
  "model": "qwen2.5:0.5b",
  "prompt": "Hello",
  "stream": false
}'

# 6. Check that OLLAMA_HOST is set correctly
systemctl show ollama | grep Environment
# Should contain: OLLAMA_HOST=0.0.0.0:11434
```

### 13.3 Docker Container Won't Start

**Symptom:** `docker compose up -d` fails or the container exits immediately.

**Fix:**

```bash
# 1. View the container logs
docker compose -f /var/www/businesssimplifier/docker-compose.yml logs app

# 2. Check if the port is already in use
ss -tlnp | grep 3000

# 3. Check disk space
df -h /
# If / is above 90%, clean up old Docker images:
docker system prune -a

# 4. Rebuild from scratch
docker compose -f /var/www/businesssimplifier/docker-compose.yml down
docker compose -f /var/www/businesssimplifier/docker-compose.yml up -d --build
```

### 13.4 Database Connection Errors

**Symptom:** App logs show "Can't reach database server" or Prisma errors.

**Fix:**

```bash
# 1. Check PostgreSQL container health
docker compose -f /var/www/businesssimplifier/docker-compose.yml ps postgres
# Should show: "healthy"

# 2. Check PostgreSQL logs
docker compose -f /var/www/businesssimplifier/docker-compose.yml logs postgres

# 3. Verify the DATABASE_URL in .env
cat /var/www/businesssimplifier/app/.env | grep DATABASE_URL
# Must match: postgresql://bsimplifier:PASSWORD@postgres:5432/businesssimplifier
# Note: host is "postgres" (Docker service name), NOT "localhost"

# 4. Test connection from inside the app container
docker exec bs-app npx prisma db push
```

### 13.5 SSL Certificate Expired

**Symptom:** Browser shows certificate warning or "Your connection is not private."

**Fix:**

```bash
# 1. Check certificate status
certbot certificates

# 2. Force renewal
certbot renew --force-renewal

# 3. Reload Nginx
systemctl reload nginx

# 4. If renewal fails, check DNS
dig +short businesssimplifier.co.za
# Must return your VPS IP, not GitHub Pages or another IP
```

### 13.6 High Memory Usage

**Symptom:** Server is slow, `free -h` shows low available RAM.

**Fix:**

```bash
# 1. Check what's using memory
htop

# 2. Check Docker container memory
docker stats --no-stream

# 3. If Ollama is using too much, restart it
systemctl restart ollama

# 4. Clear system cache (safe)
sync && echo 3 > /proc/sys/vm/drop_caches

# 5. Increase swap (temporary)
fallocate -l 4G /swapfile2
chmod 600 /swapfile2
mkswap /swapfile2
swapon /swapfile2
```

### 13.7 Nginx Configuration Test Fails

**Symptom:** `nginx -t` reports syntax errors.

**Fix:**

```bash
# 1. See the exact error line
nginx -t
# Example: nginx: [emerg] unexpected "}" in /etc/nginx/sites-enabled/businesssimplifier.co.za:45

# 2. Open the file at the reported line
nano +45 /etc/nginx/sites-available/businesssimplifier.co.za

# 3. Common mistakes:
#    - Missing semicolon at end of line
#    - Unmatched curly brace { }
#    - Duplicate server_name directive

# 4. After fixing, test again
nginx -t && systemctl reload nginx
```

### 13.8 Can't Connect via SSH

**Symptom:** `ssh root@102.202.194.37` times out or is refused.

**Fix:**

```bash
# 1. Try with verbose output
ssh -vvv root@102.202.194.37

# 2. Check if the VPS is reachable
ping 102.202.194.37

# 3. If using a hosting provider's console (e.g., Vultr, DigitalOcean), log in
#    through their web console and check:
systemctl status sshd
ufw status | grep 22

# 4. If SSH is down, restart it via the hosting console
systemctl restart sshd
```

---

## 14. Maintenance & Next Steps

### 14.1 Daily Health Checks

Run these commands daily (or set up a cron job):

```bash
# Container status
docker compose -f /var/www/businesssimplifier/docker-compose.yml ps

# Disk usage
df -h /

# Memory
free -h

# Service status
systemctl is-active nginx docker ollama
```

### 14.2 Weekly Maintenance

```bash
# Update packages
apt update && apt upgrade -y

# Prune old Docker images
docker system prune -f

# Check SSL certificate expiry
certbot certificates
```

### 14.3 When to Upgrade to Pro

Consider Package 2 (Pro — R7,500) when:

- Your basic chatbot responses are inconsistent or off-brand
- You need the AI to handle multi-turn conversations (context tracking)
- You want domain-specific prompt templates (customer support, sales, lead qualification)
- You're scaling beyond one use case and need structured output formats

### 14.4 When to Upgrade to Enterprise

Consider Package 3 (Enterprise — R25,000) when:

- You need automated testing to validate AI output quality
- You want CI/CD pipelines for model and prompt updates
- You're deploying to production with uptime guarantees
- You need load testing and performance monitoring

### 14.5 Getting Help

- **Free 1-hour consultation:** Book at businesssimplifier.co.za
- **Custom implementation:** R50,000–R150,000 for full-service setup
- **Support email:** hello@businesssimplifier.co.za

---

*Document version: 1.0 | Last updated: December 2026 | For: Package 1 — Starter (R2,500)*
