// Embedded training data for the AI chatbot
// This is the source data ingested by the RAG pipeline.
// Generated from docs/training/*.md

export interface TrainingDoc {
  title: string
  keywords: string[]
  content: string
}

export const TRAINING_DOCS: TrainingDoc[] = [
  {
    title: "Starter Package",
    keywords: [
      "starter", "setup", "install", "vps", "docker", "nginx", "ollama",
      "price", "pricing", "cost", "how to", "getting started", "guide",
      "requirements", "ram", "cpu", "hardware", "server",
      "troubleshoot", "error", "fix", "problem", "issue",
    ],
    content: `BUSINESS SIMPLIFIER — STARTER PACKAGE (R2,500 ONCE-OFF)

The Starter package is a complete PDF guide that documents the entire AI automation tech stack and provides step-by-step installation instructions. Price: R2,500 once-off. No monthly fees.

WHAT'S INCLUDED:
- PDF guide documenting the complete tech stack (VPS, Hermes, ISPConfig, Ollama)
- Step-by-step installation and setup instructions
- Configuration templates and example files
- Terminal workflow documentation
- Basic prompt structure for Ollama chatbot interactions
- Troubleshooting checklist

HARDWARE REQUIREMENTS:
- Minimum 4GB RAM (our reference VPS has 3.8GB)
- 2 CPU cores
- 20GB+ SSD storage
- Ubuntu 22.04 or 24.04 LTS

SOFTWARE STACK:
- Docker Engine 29.1.3 + Docker Compose 2.40.3
- Nginx 1.24.0 reverse proxy
- Ollama with qwen2.5:0.5b model (397MB, Q4_K_M quantization)
- Hermes Agent for terminal AI access management
- ISPConfig for web hosting control panel
- PostgreSQL 16 for order management
- Let's Encrypt / Certbot for SSL certificates

WHO IT'S FOR:
- Tech-savvy business owners who want to DIY their AI setup
- Users who want to understand the architecture before committing to implementation
- Requires basic Linux command-line knowledge

UPSELL PATH: Pro Package (R7,500) adds advanced prompt engineering. Custom implementation services from R7,500.`,
  },

  {
    title: "Pro Package",
    keywords: [
      "pro", "prompt", "engineering", "template", "context", "optimisation",
      "optimization", "multi-turn", "conversation", "pattern", "domain",
      "library", "system prompt", "few-shot", "chaining", "benchmark",
      "quality", "output", "advanced", "tone", "style",
    ],
    content: `BUSINESS SIMPLIFIER — PRO PACKAGE (R7,500 ONCE-OFF)

The Pro package includes everything in Starter plus advanced prompt engineering. Price: R7,500 once-off.

WHAT'S INCLUDED (everything in Starter, plus):
1. Advanced prompt engineering templates for business use cases
2. Context window optimisation strategies (qwen2.5:0.5b has 32,768 token context)
3. Multi-turn conversation design patterns
4. Domain-specific prompt libraries:
   - Customer support prompts
   - Lead qualification and scoring prompts
   - Internal knowledge base Q&A prompts
   - Content generation prompts (blogs, social media, emails)
   - Data analysis and reporting prompts
5. System prompt templates for consistent AI behaviour:
   - Professional assistant template
   - Sales and marketing assistant template
   - Technical support agent template
   - Business analyst template
6. Few-shot examples and prompt chaining techniques
7. Performance benchmarking guide (accuracy, consistency, latency, safety metrics)

CONTEXT WINDOW STRATEGIES:
- Token budgeting: allocate tokens across system prompt, context, conversation history, and response
- Pruning: remove irrelevant conversation turns beyond a relevancy threshold
- Summarisation: compress long conversations into condensed context
- Sliding windows: process long documents in overlapping segments

KEY TECHNIQUE: Prompt chaining — extract information from one response, feed it as input to the next prompt. Example: Extract customer details → Classify intent → Generate personalised response.

WHO IT'S FOR:
- Users who have the basic setup running but want better AI output quality
- Teams that need consistent, reliable AI responses across different use cases

UPSELL PATH: Enterprise Package (R25,000) adds testing frameworks and CI/CD. Custom implementation from R7,500.`,
  },

  {
    title: "Enterprise Package",
    keywords: [
      "enterprise", "testing", "test", "ci/cd", "ci", "cd", "pipeline",
      "automated", "regression", "load", "monitoring", "alert", "qa",
      "quality assurance", "production", "deploy", "security", "audit",
      "compliance", "backup", "recovery",
    ],
    content: `BUSINESS SIMPLIFIER — ENTERPRISE PACKAGE (R25,000 ONCE-OFF)

The Enterprise package delivers a production-ready, fully tested AI infrastructure. Price: R25,000 once-off.

WHAT'S INCLUDED (everything in Starter + Pro, plus):
1. Complete end-to-end system configuration guide
2. Automated testing frameworks for AI outputs:
   - Accuracy testing: 50+ query test suite, 1-5 scoring scale
   - Consistency testing: 10 queries repeated, 90%+ similarity target
   - Safety testing: adversarial input testing, zero violations target
3. CI/CD pipeline setup for AI model updates:
   - GitHub Actions workflow (lint → build → deploy)
   - Docker multi-stage builds
   - Automated rollback procedures
4. Regression testing protocols for prompt changes:
   - Pre/post change comparison
   - Rollback triggers: accuracy drop > 0.5pts, consistency drop > 5%, new safety violations
5. Load testing guidelines:
   - 1-200 concurrent user ramp testing
   - Resource thresholds: CPU < 80%, RAM < 85%, response < 10s at p95
6. Integration testing procedures:
   - Hermes → Ollama connection testing
   - ISPConfig → Nginx → App testing
   - End-to-end workflow testing (customer support, lead qualification, content generation)
7. Performance monitoring and alerting:
   - Daily accuracy sampling (10 queries)
   - Weekly full regression suite
   - Alert thresholds: accuracy < 3.5/5, response > 10s, error rate > 5%
8. Quality assurance checklist for production deployment:
   - SSL valid, firewall active, backups configured
   - Monitoring dashboard accessible, rollback tested
   - Security audit completed, team trained

WHO IT'S FOR:
- Businesses that need a production-ready, tested AI infrastructure
- Teams deploying AI with confidence and quality guarantees
- Enterprises with compliance and audit requirements

UPSELL PATH: Full AI Integration service (R50,000-R150,000) includes complete implementation.`,
  },

  {
    title: "Custom Services",
    keywords: [
      "custom", "service", "implementation", "done for you", "consulting",
      "chatbot", "development", "automation", "analytics", "insights",
      "full integration", "managed", "support",
    ],
    content: `BUSINESS SIMPLIFIER — CUSTOM IMPLEMENTATION SERVICES

We offer full-service AI implementation for businesses wanting a done-for-you solution.

AI CHATBOT DEVELOPMENT: R7,500-R25,000
- Custom-trained chatbot on your business data
- Branded chat interface integration
- Multi-platform deployment (website, WhatsApp, Facebook Messenger)
- Basic analytics dashboard

BUSINESS PROCESS AUTOMATION: R15,000-R50,000
- End-to-end workflow automation with AI decision points
- Integration with existing tools (CRM, email, spreadsheets)
- Automated reporting and notification systems
- Custom API development

AI ANALYTICS & INSIGHTS: R10,000-R35,000
- AI-powered data analysis and reporting
- Predictive analytics for business forecasting
- Customer behaviour analysis and segmentation
- Automated insight generation from business data

FULL AI INTEGRATION: R50,000-R150,000
- Complete AI transformation strategy and implementation
- Multi-agent AI system design and deployment
- Enterprise-grade security and compliance
- Ongoing maintenance and optimization
- Staff training and change management
- 90-day post-deployment support

OUR PROCESS:
1. Discovery call (free 1-hour consultation)
2. Requirements analysis and proposal
3. System design and architecture
4. Development and testing
5. Deployment and training
6. Ongoing support

CONTACT: hello@businesssimplifier.co.za | businesssimplifier.co.za`,
  },

  {
    title: "FAQ",
    keywords: [
      "faq", "question", "refund", "payment", "ozow", "upgrade",
      "support", "contact", "email", "consultation", "free",
      "money back", "guarantee", "how long", "turnaround",
    ],
    content: `BUSINESS SIMPLIFIER — FREQUENTLY ASKED QUESTIONS

Q: What is Business Simplifier?
A: We sell pre-configured AI automation packages as digital products. Each package is a one-time purchase that delivers a PDF with installation, setup, and configuration documents.

Q: How much do the packages cost?
A: Starter R2,500, Pro R7,500, Enterprise R25,000. All once-off payments, no monthly fees.

Q: Are there any monthly fees?
A: No. All packages are one-time purchases. You own the documentation forever. The only ongoing costs are your own VPS hosting (R100-R500/month).

Q: What payment methods do you accept?
A: Ozow (South African bank transfers), credit cards, and EFT.

Q: Do you offer refunds?
A: Since our products are digital downloads, we do not offer refunds after delivery. However, contact us if you have issues and we'll help you get set up.

Q: Can I upgrade between packages?
A: Yes. Contact us and we credit your previous purchase toward the higher-tier package.

Q: Do I need technical skills?
A: For Starter, basic Linux command-line knowledge helps. Pro and Enterprise assume you have the basic setup running. Zero technical knowledge? Our custom implementation services handle everything.

Q: Can I use my own VPS provider?
A: Yes. The documentation is provider-agnostic. Any fresh Ubuntu 22.04 or 24.04 VPS with root access works.

Q: What's included in the tech stack?
A: Ubuntu VPS, Docker + Docker Compose, Hermes Agent, ISPConfig, Ollama with qwen2.5:0.5b, Nginx reverse proxy, PostgreSQL, Let's Encrypt SSL.

Q: Is my data secure?
A: Yes. Everything runs on your own VPS — your data never leaves your server. Security hardening guides included.

Q: How do I get started?
A: Start with a free 1-hour consultation. We'll assess your needs and recommend the right package or service.

Q: How long does custom implementation take?
A: 2-8 weeks depending on scope. Discovery to deployment typically 4-6 weeks for chatbot projects.

CONACT: hello@businesssimplifier.co.za | businesssimplifier.co.za`,
  },
]

/** Find the most relevant training docs for a query using keyword matching */
export function findRelevantDocs(query: string, maxDocs = 3): TrainingDoc[] {
  const queryLower = query.toLowerCase()
  const scored = TRAINING_DOCS.map((doc) => {
    const matchCount = doc.keywords.filter((kw) =>
      queryLower.includes(kw)
    ).length
    return { doc, matchCount }
  })

  scored.sort((a, b) => b.matchCount - a.matchCount)
  return scored
    .filter((s) => s.matchCount > 0)
    .slice(0, maxDocs)
    .map((s) => s.doc)
}