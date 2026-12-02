# agents.md — Business Simplifier AI Automation Digital Products

## Product Overview

businesssimplifier.co.za sells pre-configured AI automation packages as digital products. Each package is a **one-time purchase** that delivers a PDF with installation, setup, and configuration documents. The goal is to lower the barrier to entry for businesses wanting to adopt AI, while positioning the company for upsells into full-service AI automation implementation.

## Core Technology Stack

- **VPS:** `102.202.194.37` (Root access)
- **Hermes:** SSH terminal access management tool
- **ISPConfig:** Web hosting control panel (for VPS configuration)
- **Ollama:** Local LLM runtime (chatbot model server)
- **Ozow:** Payment gateway integration (Sandbox mode active)
- **GitHub CLI:** Repository management (`ashleymoirza/businesssimplifier`)

## Product Philosophy

Users pay a **once-off fee** to simplify their business processes. The digital product gives them:
1. A ready-to-deploy AI automation setup
2. Clear installation and configuration documentation
3. A path to upgrade into full-service implementation

The product is a **funnel, not the final destination**. It lowers the barrier to entry, builds trust, and creates natural upsell opportunities when users hit complexity ceilings.

---

## Package Structure & Pricing (Routed to Ozow Sandbox)

### Package 1 — "Starter" (Information & Setup Guide)

**Price: R2,500 (once-off)**

**What's included:**
- PDF guide documenting the complete tech stack (VPS, Hermes, ISPConfig, Ollama)
- Step-by-step installation and setup instructions
- Configuration templates and example files
- Terminal workflow documentation (how Hermes connects to the VPS)
- Basic prompt structure for Ollama chatbot interactions
- Troubleshooting checklist

**Who it's for:**
- Tech-savvy business owners who want to DIY their AI setup
- Users who want to understand the architecture before committing to implementation

**Upsell path:**
- Users who want this set up for them → Package 2 or custom service

---

### Package 2 — "Pro" (Advanced Prompting & Context Management)

**Price: R7,500 (once-off)**

**What's included:**
- Everything in Package 1, plus:
- Advanced prompt engineering templates tailored to business use cases
- Context window optimisation strategies for Ollama
- Multi-turn conversation design patterns
- Domain-specific prompt libraries (customer support, lead qualification, internal knowledge base)
- System prompt templates for consistent AI behaviour
- Few-shot examples and prompt chaining techniques
- Performance benchmarking guide (how to measure output quality)

**Who it's for:**
- Users who have the basic setup running but want better AI output quality
- Teams that need consistent, reliable AI responses across different use cases

**Upsell path:**
- Users who want prompts custom-built for their business → AI Chatbot Development service

---

### Package 3 — "Enterprise" (Full System + Software Testing)

**Price: R25,000 (once-off)**

**What's included:**
- Everything in Package 1 and Package 2, plus:
- Complete end-to-end system configuration guide
- Automated testing frameworks for AI outputs (accuracy, consistency, safety)
- CI/CD pipeline setup for AI model updates
- Regression testing protocols for prompt changes
- Load testing guidelines for the Ollama server
- Integration testing procedures for Hermes + ISPConfig + Ollama stack
- Performance monitoring and alerting setup
- Quality assurance checklist for production deployment

**Who it's for:**
- Businesses that need a production-ready, tested AI infrastructure
- Teams that want to deploy AI with confidence and quality guarantees

**Upsell path:**
- Users who want this implemented for them → Full AI Integration service (R50,000–R150,000)

---

## Payment Integration (Ozow Sandbox)

**Configuration:**
- The checkout buttons for all three packages point to the **Ozow Sandbox** endpoint.
- **Merchant ID:** [Placeholder - Retrieve from GitHub Secrets]
- **Hash Key:** [Placeholder - Retrieve from GitHub Secrets]
- **Test Card:** Use Ozow sandbox test card details for successful payment simulation.

**Flow:**
1. User clicks "Buy [Package]"
2. Redirected to Ozow Sandbox Payment Page
3. On success:
   - Update order status to "Paid" in Prisma/Database
   - Generate PDF Invoice
   - Send automated email with secure download link for the specific package PDF
4. On failure:
   - Redirect back to package page with error message

---

## AI Chatbot Training Data (RAG)

The Ollama chatbot (`qwen2.5:0.5b`) must be trained on the specific offerings of Business Simplifier.

**Data Source Location:**
- Store all package details, service descriptions, and FAQ documents in the `/docs/training/` directory within the GitHub repository.
- Key files to include:
  - `package_starter.md`
  - `package_pro.md`
  - `package_enterprise.md`
  - `services_custom_implementation.md`
  - `faq_general.md`

**Training Process:**
- These Markdown files will be ingested by the RAG (Retrieval-Augmented Generation) pipeline.
- When a user asks about pricing, features, or implementation, the chatbot will query these documents to provide accurate, up-to-date answers.
- **Note:** You must populate these files with the final PDF content when you create the digital products. Until then, use the template structure provided in `PHASES.md` as placeholders.

---

## Marketing Messaging

**Headline options:**
- "Simplify Your Business With AI. One Payment. Lifetime Access."
- "Your Complete AI Automation Setup — Delivered as a Digital Product"
- "Stop Paying Monthly. Build Once. Automate Forever."

**Key selling points:**
- One-time fee, no monthly subscriptions
- Proven tech stack (Hermes + ISPConfig + Ollama)
- Everything you need to get started — documented, tested, ready to deploy
- Clear path to upgrade when you're ready for full-service implementation
- South African market pricing with international options

**Call to action:**
- "Start with a Free 1-Hour Consultation" (link to main site)
- "Download Your AI Setup Package" (direct product page)