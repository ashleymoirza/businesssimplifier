# PHASES.md — Digital Product Content Template

This file serves as the master template for creating the PDF content for each package. Use this structure to ensure no phase is missed.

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
- [ ] UFW firewall configured

### 1.4 Project Structure
- [x] Repository cloned: `ashleymoirza/businesssimplifier`
- [x] docs/training/ directory created with RAG training files:
  - `package_starter.md`
  - `package_pro.md`
  - `package_enterprise.md`
  - `services_custom_implementation.md`
  - `faq_general.md`

---

## Phase 2: Installation & Setup

### 2.1 Server Provisioning
- [ ] Configure UFW firewall: allow SSH(22), HTTP(80), HTTPS(443), Ollama(11434)
- [ ] Install ISPConfig hosting control panel
- [ ] Configure Nginx virtual hosts for businesssimplifier.co.za
- [ ] Test Ollama API endpoint

### 2.2 Repository Setup
- [ ] Push project files to GitHub
- [ ] Install site dependencies: `npm install` (if Next.js site)
- [ ] Set up environment variables (.env)

### 2.3 Configuration
- [ ] Configure Ollama to bind to 0.0.0.0 (serve API externally)
- [ ] Configure Hermes SSH settings
- [ ] Configure ISPConfig web server settings
- [ ] Set up Docker Compose for application stack

---

## Phase 3: Package-Specific Implementation

### 3.1 Starter Package Details
- [ ] Terminal workflow guide (Hermes to Ollama)
- [ ] Basic prompt templates
- [ ] Troubleshooting checklist

### 3.2 Pro Package Details
- [ ] Advanced prompt engineering templates
- [ ] Context window optimization strategies
- [ ] Multi-turn conversation design patterns
- [ ] Domain-specific prompt libraries

### 3.3 Enterprise Package Details
- [ ] End-to-end system configuration
- [ ] Automated testing frameworks
- [ ] CI/CD pipeline setup
- [ ] Regression testing protocols
- [ ] Load testing guidelines
- [ ] Integration testing procedures
- [ ] Performance monitoring setup
- [ ] QA checklist for production

---

## Phase 4: Testing & Validation

### 4.1 Unit Tests
- [ ] Ollama API connection test
- [ ] Hermes SSH handler test
- [ ] ISPConfig domain resolver test

### 4.2 Integration Tests
- [ ] Full stack connectivity test
- [ ] Payment gateway (Ozow) test (Sandbox)
- [ ] Email delivery test

### 4.3 AI Output Testing
- [ ] Accuracy test (50 queries)
- [ ] Consistency test (10 queries)
- [ ] Safety test (Adversarial inputs)

---

## Phase 5: Deployment & Handover

### 5.1 Final Checks
- [ ] SSL certificate valid
- [ ] DNS propagation complete
- [ ] Firewall rules configured (UFW)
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
- [ ] AI Chatbot Development (R7,500–R25,000)
- [ ] Business Process Automation (R15,000–R50,000)
- [ ] AI Analytics & Insights (R10,000–R35,000)
- [ ] Full AI Integration (R50,000–R150,000)

### 6.3 Ongoing Support
- [ ] Retainer options
- [ ] Update frequency
- [ ] Monitoring services
