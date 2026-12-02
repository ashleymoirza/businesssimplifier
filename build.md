# build.md — Local Build & VPS Deployment Guide

## Prerequisites

Before you begin, ensure you have the following:

- **Limit API calls to open router at all costs**
- **Local machine** with Git installed
- **SSH access** to your VPS (`root@102.202.194.37`)
- **Node.js** installed locally (for npm dependencies)
- **ISPConfig** configured on your VPS with domain pointed to the VPS IP
- **Hermes** and **Ollama** installed and configured on the VPS

---

## Phase 1 — Verified State (2026-12-02)

### VPS: root@102.202.194.37
- OS: Ubuntu 24.04.5 LTS
- RAM: 3.8 GB | CPU: 2 cores | Disk: 48 GB SSD
- Swap: 2 GB

### Installed Software
| Package | Version |
|---------|---------|
| Docker | 29.1.3 |
| Docker Compose | 2.40.3 |
| Git | 2.43.0 |
| Node.js | 18.19.1 |
| Python | 3.12.3 |
| Nginx | 1.24.0 |
| Certbot | 2.9.0 |
| Ollama | latest (qwen2.5:0.5b) |

---

## Step 1: Clone the Repository

```bash
gh repo clone ashleymoirza/businesssimplifier
cd businesssimplifier
```

## Step 2: Connect to VPS

```bash
ssh root@102.202.194.37
```

## Step 3: Pull the Ollama Model

```bash
ollama pull qwen2.5:0.5b
ollama run qwen2.5:0.5b "Hello"
```

## Step 4: Firewall Setup (to be completed)

```bash
ufw allow 22    # SSH
ufw allow 80    # HTTP
ufw allow 443   # HTTPS
ufw allow 11434 # Ollama API (internal only)
ufw enable
```

## DNS Note
Domain `businesssimplifier.co.za` currently points to GitHub Pages IPs (185.199.x.x), not the VPS (102.202.194.37). DNS update required before SSL can be configured.
