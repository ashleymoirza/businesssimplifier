# Frequently Asked Questions — Business Simplifier

## 1. About Business Simplifier

### What is Business Simplifier?
Business Simplifier (businesssimplifier.co.za) sells pre-configured AI automation packages as digital products. Each package is a **one-time purchase** that delivers a comprehensive PDF guide with installation, setup, and configuration documentation. We help South African businesses adopt AI without locking into expensive monthly subscriptions or hiring full-time AI engineers.

### What problem do you solve?
Most small to medium businesses in South Africa cannot afford enterprise AI consultants (R50,000+ per engagement) or ongoing SaaS subscriptions in foreign currency. We document a complete, self-hosted AI stack that runs on your own VPS — you pay once, and the system is yours. No vendor lock-in, no monthly fees, and your data stays on your own server.

### How is Business Simplifier different from hiring an AI consultant?
A consultant charges by the hour or project and typically delivers a custom-built solution you cannot maintain yourself. Our digital products teach you to build and own the infrastructure. You pay once (R2,500–R25,000) and own the documentation forever. If you later hit a complexity ceiling, we offer custom implementation services to take over or extend what you already built.

### Where are you based?
We are a South African company serving the local market. All pricing is in South African Rand (ZAR). Our domain is businesssimplifier.co.za and you can reach us at hello@businesssimplifier.co.za.

---

## 2. Products and Packages

### What digital products do you sell?
We sell three packages, each delivered as a downloadable PDF:

| Package | Price (once-off) | Focus |
|---------|------------------|-------|
| **Starter** | R2,500 | Complete tech stack installation and setup guide |
| **Pro** | R7,500 | Advanced prompt engineering, context management, and prompt libraries |
| **Enterprise** | R25,000 | Full production-ready system with testing frameworks, CI/CD, and monitoring |

### What is included in the Starter package (R2,500)?
The Starter package is a DIY setup guide covering the entire AI automation stack:

- PDF guide documenting the complete tech stack (VPS, Hermes Agent, ISPConfig, Ollama)
- Step-by-step installation and setup instructions for each component
- Configuration templates and example files for Nginx, Docker Compose, and systemd
- Terminal workflow documentation — how Hermes Agent connects to and manages your VPS
- Basic prompt structure for Ollama chatbot interactions (system prompts, user prompts, assistant responses)
- Troubleshooting checklist covering common installation errors, port conflicts, and permission issues
- VPS security hardening: UFW firewall, SSH key authentication, fail2ban
- SSL certificate setup via Let's Encrypt and Certbot
- Docker and Docker Compose setup with container networking
- ISPConfig web hosting control panel installation and domain configuration
- Ollama LLM runtime deployment with model pulling and serving

### What is included in the Pro package (R7,500)?
Everything in the Starter package, **plus** advanced AI prompt engineering:

- Business-specific prompt templates for common use cases (customer support, lead qualification, content generation)
- Structured output format templates (JSON, tables, checklists, forms)
- Role-based system prompts for consistent AI behaviour across different business functions
- Context window optimisation strategies — managing Ollama's context efficiently, token budgeting, and pruning techniques
- Multi-turn conversation design patterns with state management across turns
- Fallback and recovery strategies for conversation drift
- Domain-specific prompt libraries: customer support, lead qualification and scoring, internal knowledge base Q&A, content generation (blogs, social media, emails), data analysis and reporting
- System prompt templates: professional assistant, sales and marketing, technical support, business analyst
- Few-shot examples and prompt chaining techniques for complex multi-step workflows
- Output validation and error correction patterns
- Performance benchmarking guide with scoring rubrics for accuracy, relevance, and tone
- A/B testing methodology for comparing prompt variants

### What is included in the Enterprise package (R25,000)?
Everything in Starter and Pro, **plus** production-grade testing and deployment infrastructure:

- Complete production environment setup guide with high-availability options
- Backup and disaster recovery procedures
- Automated AI output testing frameworks (50+ query test suite for accuracy, consistency, and safety)
- Safety testing against adversarial and edge-case inputs
- CI/CD pipeline setup via GitHub Actions for automated testing and deployment
- Automated model update testing and validation
- Rollback procedures for failed deployments
- Version control for prompts and configurations
- Regression testing protocols: pre-deployment test suites, prompt change impact analysis, model update comparison
- Load testing guidelines: concurrent user capacity, response time benchmarking, resource monitoring
- Integration testing procedures for the full Hermes → ISPConfig → Ollama → Nginx stack
- Performance monitoring and alerting: real-time quality monitoring, system dashboards, alert thresholds
- Automated incident response playbooks
- Quality assurance checklists: production readiness, security audit, performance validation, user acceptance

### Who is each package for?
- **Starter:** Tech-savvy business owners who want to DIY their AI setup; users who want to understand the architecture before committing to implementation; businesses with in-house technical staff.
- **Pro:** Users who have the basic setup running but want better AI output quality; teams needing consistent, reliable AI responses across different use cases; businesses automating customer-facing AI interactions.
- **Enterprise:** Businesses needing a production-ready, tested AI infrastructure; teams deploying AI with confidence and quality guarantees; enterprises with compliance and audit requirements.

---

## 3. The Tech Stack

### What technology stack do you document?
Our recommended and fully documented stack:

| Component | Purpose |
|-----------|---------|
| **Ubuntu VPS** (22.04 or 24.04 LTS) | Operating system — provider-agnostic, works on any VPS |
| **Docker & Docker Compose** | Containerization and service orchestration |
| **Hermes Agent** | Terminal AI access management — connects securely to your VPS and manages AI workflows |
| **ISPConfig** | Web hosting control panel for managing domains, email, and websites |
| **Ollama** | Local LLM runtime for running AI models on your own hardware |
| **Nginx** | Reverse proxy and SSL termination for secure web traffic |
| **Let's Encrypt / Certbot** | Free SSL certificate provisioning |

### Why self-hosted AI instead of using ChatGPT or cloud APIs?
Self-hosted AI means:
- **Your data never leaves your server** — critical for businesses handling customer information, financial data, or proprietary knowledge
- **No per-query or per-token costs** — once the VPS is running, there are no usage-based fees
- **No vendor lock-in** — you control the models, the prompts, and the infrastructure
- **Works offline** — your AI chatbot continues running even if the internet is down
- **Rand-based costs** — fixed monthly VPS fee in ZAR, no USD subscription exposure

### What AI models do you support?
We document and recommend Ollama with the **qwen2.5 model family** (specifically `qwen2.5:0.5b-q4_K_M` for lightweight deployments). However, the principles and configurations apply to any Ollama-compatible model. The Pro package includes guidance on model selection, benchmarking, and comparing model performance for specific business use cases.

### Can I use a different VPS provider?
Yes. Our documentation is provider-agnostic. As long as you have a fresh Ubuntu 22.04 or 24.04 VPS with root (sudo) access, the guides work on any provider — DigitalOcean, Linode, Vultr, Hetzner, AWS Lightsail, or local South African providers like Domains.co.za, 1-Grid, or Absolute Hosting.

### What are the minimum VPS requirements?
- **Starter:** 4GB RAM, 2 CPU cores, 20GB SSD (suitable for running a lightweight Ollama model)
- **Pro:** Same as Starter — the Pro package is documentation-focused, not hardware-intensive
- **Enterprise:** 8GB+ RAM recommended for running the full automated test suite alongside the AI model
- **Custom implementation:** Specs depend on scope but typically 8GB–16GB RAM for production workloads

### Do I need a domain name?
Yes. A domain name pointed to your VPS IP is required for SSL certificate provisioning and ISPConfig setup. You can use any domain registrar — the documentation covers DNS configuration.

### What technical skills do I need?
- **Starter:** Basic Linux command-line knowledge (navigating directories, running commands, editing files with nano or vim). The guide explains each command, but familiarity with the terminal is expected.
- **Pro:** Assumes you have the basic setup running from Starter. No additional technical skills needed — it is prompt engineering and documentation.
- **Enterprise:** Basic understanding of CI/CD concepts and GitHub. The guide walks you through GitHub Actions setup step by step.
- **None?** If you have zero technical knowledge, our custom implementation services are the best fit — we build everything for you.

---

## 4. Payment and Purchasing

### How much do the packages cost?
All prices are once-off, in South African Rand (ZAR):

| Package | Price |
|---------|-------|
| Starter | R2,500 |
| Pro | R7,500 |
| Enterprise | R25,000 |

There are **no monthly subscriptions, no renewal fees, and no hidden costs**. The only ongoing cost is your own VPS hosting (typically R100–R500/month depending on specs and provider).

### What payment methods do you accept?
We accept:
- **Ozow** — instant EFT from any South African bank (Capitec, FNB, Standard Bank, Nedbank, Absa, TymeBank, Discovery Bank)
- **Credit and debit cards** — Visa and Mastercard
- **Direct EFT** — manual bank transfer for those who prefer it

All online payments are processed through Ozow's secure payment gateway. We do not store your card or banking details on our servers.

### Is the payment gateway secure?
Yes. Ozow is a PCI-DSS Level 1 compliant payment processor and one of South Africa's most trusted payment gateways. All transactions are encrypted and processed directly between your bank and Ozow — we never see your banking credentials.

### What happens after I pay?
1. Payment is verified (instant with Ozow; EFT may take 1–2 business days)
2. You receive an automated confirmation email with your order details
3. A secure download link for your package PDF is delivered to your email
4. You can download the PDF immediately and get started

### Can I get a tax invoice?
Yes. A VAT invoice is generated automatically and included with your purchase confirmation email. If you need a copy resent, email hello@businesssimplifier.co.za with your order number.

### Do you offer refunds?
**No.** Because our products are digital goods delivered instantly, we do not offer refunds after the PDF has been downloaded or the download link has been sent. This is standard practice for digital products and is in line with South Africa's Consumer Protection Act (CPA) for digital content delivered immediately.

That said, if you experience any issues accessing or using your purchase — corrupted file, broken download link, missing content — contact us at hello@businesssimplifier.co.za and we will make it right.

---

## 5. Getting Started

### How do I get started?
The recommended path:
1. **Book a free 1-hour consultation** — we discuss your business needs, current technical setup, and goals
2. **We recommend the right package or service** — no pressure, honest assessment based on your skills and budget
3. **Purchase your chosen package** — instant digital delivery
4. **Follow the PDF guide** — set up your AI infrastructure at your own pace
5. **Need help?** Upgrade to custom implementation services at any point

### How do I book the free consultation?
Visit businesssimplifier.co.za and use the contact form, or email hello@businesssimplifier.co.za directly. We typically respond within 24 hours on business days.

### How long does setup take?
- **Starter DIY:** A tech-savvy user can complete the full setup in 4–8 hours, depending on familiarity with the tools
- **Pro:** The prompt engineering work is ongoing — you can start implementing the templates within 1–2 hours of reading
- **Enterprise:** The testing frameworks and CI/CD setup typically take 1–2 days to configure fully
- **Custom implementation:** Turnaround varies by project scope (see Custom Services section below)

---

## 6. Custom Implementation Services

### Do you build AI solutions for businesses that don't want to DIY?
Yes. Our custom implementation services cover everything from chatbot development to full AI integration. These are done-for-you services where our team builds, configures, and deploys the system for your business.

### What custom services do you offer and what do they cost?

| Service | Price Range | Includes |
|---------|-------------|----------|
| **AI Chatbot Development** | R7,500–R25,000 | Custom-trained chatbot on your business data, branded chat interface, multi-platform deployment (website, WhatsApp, Facebook Messenger), basic analytics |
| **Business Process Automation** | R15,000–R50,000 | End-to-end workflow automation with AI decision points, integration with existing tools (CRM, email, spreadsheets), automated reporting, custom API development |
| **AI Analytics & Insights** | R10,000–R35,000 | AI-powered data analysis and reporting, predictive analytics for business forecasting, customer behaviour analysis and segmentation, automated insight generation |
| **Full AI Integration** | R50,000–R150,000 | Complete AI transformation strategy and implementation, multi-agent AI systems, enterprise-grade security and compliance, ongoing maintenance, staff training, 90-day post-deployment support |

### What is the process for custom implementation?
1. **Discovery call** (free 1-hour consultation) — we learn about your business
2. **Requirements analysis and proposal** — we document your needs, scope, timeline, and quote
3. **System design and architecture** — we design the technical solution
4. **Development and testing** — we build and rigorously test the system
5. **Deployment and training** — we deploy to your infrastructure and train your team
6. **Ongoing support and optimization** — post-launch monitoring and improvements

### How long does custom implementation take?
- **AI Chatbot Development:** 1–3 weeks
- **Business Process Automation:** 2–6 weeks
- **AI Analytics & Insights:** 2–4 weeks
- **Full AI Integration:** 4–12 weeks

Timelines depend on project scope, complexity, and integration requirements. We provide a specific timeline in the proposal after the discovery call.

### Do you offer maintenance after custom implementation?
Yes. Full AI Integration includes 90 days of post-deployment support. For other services, ongoing maintenance and support can be arranged as a separate agreement. Contact us for maintenance pricing.

---

## 7. Support and Upgrades

### What support is included with a package purchase?
Package purchases include the PDF documentation. There is no ongoing hands-on technical support included with digital product purchases — the documentation is designed to be comprehensive and self-sufficient.

For hands-on assistance, we offer custom implementation services starting at R7,500, or you can book ad-hoc consulting time.

### What if I find an error in the documentation?
Email hello@businesssimplifier.co.za with details. We review all feedback and issue updated PDFs when corrections are made. If you purchased within the last 30 days, we send you the updated version automatically.

### Can I upgrade from Starter to Pro or Enterprise?
Yes. If you purchased Starter and later want Pro or Enterprise, contact us. We credit your previous purchase toward the higher-tier package — you only pay the difference. For example, upgrading from Starter (R2,500) to Pro (R7,500) costs R5,000.

### Can I upgrade from Pro to Enterprise?
Yes. The same upgrade credit applies. Upgrading from Pro (R7,500) to Enterprise (R25,000) costs R17,500.

### Do the packages ever go on sale or discount?
We occasionally run promotions. Sign up for our newsletter on businesssimplifier.co.za to hear about any discounts. However, our pricing is already designed to be accessible compared to hiring consultants or paying monthly SaaS fees.

---

## 8. Data Security and Privacy

### Is my data secure with a self-hosted AI setup?
Yes — and this is one of the biggest advantages of our approach. The entire stack runs on **your own VPS**. Your business data, customer conversations, and AI prompts never leave your server. There is no third-party cloud AI provider processing your information.

### What security measures does the documentation cover?
- UFW firewall configuration with minimal open ports
- SSH key-based authentication (password login disabled)
- fail2ban for brute-force protection
- SSL/TLS encryption for all web traffic via Let's Encrypt
- Docker container isolation and least-privilege principles
- Regular system update procedures
- Secure environment variable management for API keys and secrets

### Do you have access to my server or data?
**No.** We provide the documentation — you set up and own the infrastructure. We do not have access to your VPS, your AI models, or your data. For custom implementation clients, we work on your infrastructure with your credentials and remove access after project completion (unless an ongoing maintenance agreement is in place).

### Is this POPIA compliant?
The self-hosted architecture is inherently aligned with POPIA (Protection of Personal Information Act) principles because data stays on your infrastructure under your control. However, compliance also depends on how you use the system — what data you feed into it and how you handle outputs. Our documentation includes guidance on data handling best practices. For formal POPIA compliance consulting, contact us about our Full AI Integration service which includes compliance review.

---

## 9. Business and Commercial Questions

### Can I resell the AI setup to my own clients?
The PDF documentation is for your own business use. If you are an agency or IT service provider wanting to resell AI setups to your clients, contact us about partnership and white-label arrangements at hello@businesssimplifier.co.za.

### Do you offer discounts for NGOs, startups, or educational institutions?
We consider discounts on a case-by-case basis. Email hello@businesssimplifier.co.za with details about your organization and we'll discuss options.

### Can I pay via purchase order or invoice (for corporate procurement)?
Yes, for Enterprise packages and custom implementation services, we can issue a pro-forma invoice for corporate procurement processes. Email hello@businesssimplifier.co.za with your company details and requirements.

### What currency are prices in?
All prices are in **South African Rand (ZAR)**. We do not currently accept international payments, but contact us if you are outside South Africa and interested in our products.

---

## 10. Troubleshooting and Common Questions

### I bought a package but didn't receive the download link. What do I do?
First, check your spam or promotions folder. The email comes from hello@businesssimplifier.co.za. If you still cannot find it, email us with your name, the package you purchased, and the approximate time of purchase. We will resend the download link within 24 hours.

### The PDF won't open or appears corrupted.
Try downloading the file again — occasionally, browser interruptions can cause incomplete downloads. If the problem persists, email us and we will send an alternative download link or a different file format.

### I'm stuck on a setup step. Can you help?
Package purchases include documentation only. However, if you are genuinely stuck, email us with details about which step and what error you are seeing. While we cannot provide unlimited free support, we want you to succeed and will point you in the right direction. If you need hands-on help, we can quote ad-hoc consulting time or an upgrade to a custom implementation service.

### Does the Ollama chatbot understand South African context (languages, slang, local knowledge)?
The base models we recommend (qwen2.5) have general multilingual capabilities. The Pro package includes prompt engineering techniques to improve localisation — you can prime the model with South African context, terminology, and examples. For a fully localised chatbot trained on South African-specific data, explore our AI Chatbot Development custom service.

### What if Ollama releases a new model — do I get updated documentation?
We periodically update our documentation for significant model releases. Follow us on social media or join our newsletter for update announcements. Existing customers with active purchases receive notification of major documentation updates.

---

## 11. Contact

### How do I get in touch?
- **Email:** hello@businesssimplifier.co.za
- **Website:** https://businesssimplifier.co.za
- **Consultation booking:** Use the contact form on our website
- **Response time:** Within 24 hours on business days (Monday–Friday, 8am–5pm SAST)

### Do you have a physical office?
We operate primarily remotely, serving clients across South Africa. For in-person meetings in major centres (Johannesburg, Cape Town, Durban), arrangements can be made during the consultation process.

---

*Last updated: December 2024. Prices and service descriptions subject to change. Visit businesssimplifier.co.za for the latest information.*
