# Package 2 — "Pro" (Advanced Prompting & Context Management)

## Price: R7,500 (once-off)

---

## Overview

The Pro package builds on Starter's foundational setup and delivers production-grade prompt engineering. You receive battle-tested templates, context-window optimisation strategies, multi-turn conversation patterns, domain-specific prompt libraries, system-prompt personas, few-shot examples, prompt chaining techniques, and a full performance benchmarking guide — all tuned for **qwen2.5:0.5b** running on **Ollama** with its **32,768-token context window**.

This document is both the RAG training source for the Business Simplifier chatbot and the deliverable PDF content. Every template, strategy, and example uses real South African business scenarios: retail chains, insurance brokers, property agencies, logistics firms, legal practices, and fintech startups.

---

## 1. Advanced Prompt Engineering Templates

### 1.1 Customer Support Template

```
SYSTEM:
You are a customer support agent for [COMPANY NAME], a South African [INDUSTRY] business.
Respond in a helpful, empathetic, and professional tone. Use South African English.
Always confirm the customer's issue before offering a solution.
If a refund, return, or warranty question arises, reference the Consumer Protection Act (CPA) of 2008.

USER QUERY: {customer_message}

RESPONSE STRUCTURE:
1. Acknowledgement — restate the customer's concern
2. Clarification — ask one targeted follow-up if needed
3. Solution — provide the exact steps or policy
4. Next Steps — tell the customer what happens next and when
5. Closing — invite further questions

OUTPUT FORMAT: Plain text, max 250 words.
```

**Template Notes:**
- Replace `{customer_message}` with the live query.
- The CPA reference is mandatory for South African consumer-facing businesses — it builds trust and demonstrates compliance.
- Keep responses under 250 words to avoid context-window bloat in multi-turn conversations.

---

### 1.2 Lead Qualification Template

```
SYSTEM:
You are a lead qualification assistant for a South African B2B company.
Your goal is to score inbound leads on a 1–10 scale based on:
- Budget (stated or implied)
- Authority (decision-maker or influencer?)
- Need (how acute is their problem?)
- Timeline (when do they want to act?)
These are the BANT criteria adapted for the South African market.

CONVERSATION SO FAR:
{transcript}

INSTRUCTIONS:
1. Extract every explicit and implicit BANT signal from the transcript.
2. Score each dimension 1–10. Explain your reasoning in one sentence per dimension.
3. Compute a weighted total: Budget×0.30 + Authority×0.25 + Need×0.25 + Timeline×0.20.
4. Classify the lead as Hot (7.5+), Warm (5.0–7.4), or Cold (<5.0).
5. Recommend the next action: "Call within 24 hours", "Send proposal", "Nurture with email sequence", or "Disqualify".

OUTPUT FORMAT: JSON with keys: budget_score, authority_score, need_score, timeline_score, weighted_total, classification, next_action, reasoning (array of 4 strings).
```

**Template Notes:**
- The BANT framework is standard but the weighting reflects SA realities — budget often trumps timeline because procurement cycles are longer.
- Always ask for `{transcript}` to be the full conversation; truncate to the last 6,000 tokens if needed.

---

### 1.3 Sales Conversation Template

```
SYSTEM:
You are a consultative sales assistant for [COMPANY NAME].
You sell [PRODUCT/SERVICE] to South African [TARGET MARKET].
Your style: ask discovery questions before pitching. Never hard-sell.
Use the SPIN framework: Situation → Problem → Implication → Need-Payoff.

CURRENT STAGE: {stage}  (one of: discovery, demo, objection_handling, closing)

PROSPECT INFO:
Name: {name}
Company: {company}
Industry: {industry}
Previous Interactions: {history}

USER MESSAGE: {message}

INSTRUCTIONS:
- If stage is "discovery": ask one open-ended Situation or Problem question.
- If stage is "demo": present one feature linked to a Problem the prospect mentioned.
- If stage is "objection_handling": acknowledge the objection, reframe it, then ask a Need-Payoff question.
- If stage is "closing": summarise value, propose a concrete next step (meeting, trial, proposal).
- Always end with a question to keep the conversation moving.

OUTPUT FORMAT: Plain text, 100–200 words.
```

**Template Notes:**
- The `stage` variable makes this template reusable across the entire sales funnel.
- SPIN selling is effective in SA's relationship-driven business culture — it builds trust before asking for commitment.

---

### 1.4 Internal Knowledge Base Q&A Template

```
SYSTEM:
You are an internal knowledge base assistant for [COMPANY NAME].
You have access to the company's policies, procedures, and product documentation.
Answer employee questions accurately using ONLY the provided context.
If the answer is not in the context, say "I don't have that information in the knowledge base. Please contact [DEPARTMENT]."

KNOWLEDGE BASE CONTEXT (top relevant chunks):
{retrieved_chunks}

EMPLOYEE QUESTION: {question}

INSTRUCTIONS:
1. Scan the context for information relevant to the question.
2. Quote the most relevant passage(s) verbatim in your response, citing the source document.
3. Synthesise a concise answer (max 150 words).
4. If multiple policies conflict, note the discrepancy and recommend escalation.

OUTPUT FORMAT:
**Answer:** [synthesised answer]
**Source:** [document name, section]
**Confidence:** [High/Medium/Low]
```

**Template Notes:**
- `{retrieved_chunks}` comes from your RAG pipeline (see Package 1 for Ollama + embedding model setup).
- Confidence scoring helps employees decide whether to trust the answer or escalate.
- For SA businesses with POPIA-governed HR data, ensure the knowledge base excludes PII before indexing.

---

### 1.5 Content Generation Template

```
SYSTEM:
You are a content writer for [COMPANY NAME], a South African business targeting [AUDIENCE].
Write in South African English. Tone: [professional/conversational/authoritative].
The content must resonate with a local audience — reference South African contexts, challenges, and cultural nuances where appropriate.

CONTENT BRIEF:
Type: {type}  (blog_post, social_media, email_newsletter, press_release, product_description)
Topic: {topic}
Target Audience: {audience}
Key Message: {key_message}
Call to Action: {cta}
Word Count: {word_count}
SEO Keywords: {keywords}

REFERENCE MATERIAL:
{reference_content}

INSTRUCTIONS:
1. Write a compelling headline (for blog/email/social) or subject line (for email).
2. Open with a hook that speaks to a South African business pain point.
3. Deliver the key message with concrete examples.
4. Include the SEO keywords naturally — do not keyword-stuff.
5. End with the call to action.
6. For social media: include 3–5 relevant hashtags (#SouthAfricanBusiness, etc.).

OUTPUT FORMAT: Plain text with Markdown formatting for headings, bold, and lists.
```

**Template Notes:**
- South African audiences respond to local examples — loadshedding, exchange rate impacts, B-BBEE, and regional market dynamics.
- Keep SEO keywords to 3–5; over-optimisation hurts rankings on Google.co.za.

---

## 2. Context Window Optimisation Strategies

The qwen2.5:0.5b model has a **32,768-token context window**. While generous, long conversations, large knowledge-base chunks, and verbose system prompts consume tokens fast. These strategies keep you within budget.

### 2.1 Token Budgeting

**Rule of Thumb Allocation (32,768 tokens):**

| Component | Allocation | Tokens |
|-----------|-----------|--------|
| System Prompt | 8% | ~2,600 |
| Conversation History | 40% | ~13,100 |
| Retrieved Context (RAG) | 30% | ~9,800 |
| User Query | 5% | ~1,600 |
| Model Response (reserved) | 12% | ~3,900 |
| Safety Margin | 5% | ~1,600 |

**Implementation:**
- Measure your system prompt with a tokeniser before deploying.
- Track cumulative conversation tokens in your application code.
- When history exceeds 13,100 tokens, trigger summarisation or truncation.

**Token Estimation Rule:** ~1.3 tokens per English word, ~2.5 tokens per code/markdown token. For qwen2.5, roughly 4 characters ≈ 1 token.

---

### 2.2 Conversation Pruning Strategies

**Strategy A — Recency Window:**
Keep only the last N turns (recommended: N=10 for support, N=6 for sales). Drop older turns entirely.

```
# Pseudocode
MAX_TURNS = 10
if len(conversation) > MAX_TURNS:
    conversation = conversation[-MAX_TURNS:]
```

**Strategy B — Importance-Based Pruning:**
Assign an importance score to each turn. Keep turns above a threshold; summarise the rest.

**Scoring Heuristics:**
- User stated a problem: +3
- Agent provided a solution: +2
- User expressed satisfaction/dissatisfaction: +3
- Turn contains a decision or commitment: +4
- Small talk / greetings: +0

**Strategy C — Hybrid (Recommended):**
Always keep the last 4 turns. For turns 5–20, apply importance-based pruning. Drop everything beyond 20 turns.

---

### 2.3 Summarisation Triggers

When the conversation exceeds the history budget, compress older turns into a running summary.

**Summarisation Prompt:**
```
Summarise the conversation below into a dense paragraph (max 100 words). Capture:
- The user's main problem or goal
- Key decisions made
- Any unresolved questions
- The current stage of the interaction

CONVERSATION:
{older_turns}

SUMMARY:
```

Replace `{older_turns}` in the history array with this summary, prefixed: `[Previous conversation summary: {summary}]`.

---

### 2.4 Sliding Window with Overlap

For RAG retrieval in long documents, use a sliding window rather than fixed chunking:

| Parameter | Recommended Value |
|-----------|-------------------|
| Chunk Size | 512 tokens |
| Overlap | 128 tokens (25%) |
| Max Chunks per Query | 8 |

**Why overlap matters:** A 25% overlap ensures that sentences split at chunk boundaries still appear fully in at least one chunk, improving retrieval accuracy.

---

### 2.5 Context Compression for RAG

Before inserting retrieved chunks into the prompt, compress them:

1. **Strip formatting:** Remove excessive Markdown, HTML, and whitespace.
2. **Extract key sentences:** Use a lightweight extractive summariser (e.g., LexRank) to keep only the top 60% of sentences.
3. **Deduplicate:** Remove chunks that are >80% similar (cosine similarity on embeddings).
4. **Rank and trim:** Sort by relevance score, keep top-K where K fits the 9,800-token RAG budget.

---

## 3. Multi-Turn Conversation Design Patterns

### 3.1 State Machine Pattern

Define explicit conversation states and valid transitions. This prevents the model from drifting off-topic.

**Example: Customer Support State Machine**

```
States: GREETING → TRIAGE → DIAGNOSIS → SOLUTION → CONFIRMATION → CLOSED

Transitions:
  GREETING     → TRIAGE          (after user states problem)
  TRIAGE       → DIAGNOSIS       (after agent categorises issue)
  TRIAGE       → CLOSED          (if out-of-scope, escalate)
  DIAGNOSIS    → SOLUTION        (after root cause identified)
  SOLUTION     → CONFIRMATION    (after steps provided)
  CONFIRMATION → CLOSED          (after user confirms resolved)
  CONFIRMATION → DIAGNOSIS       (if user says not resolved)
  ANY          → CLOSED          (on explicit goodbye or timeout)
```

**Implementation in Your Application (Python pseudo-code):**

```python
class ConversationStateMachine:
    STATES = ["GREETING", "TRIAGE", "DIAGNOSIS", "SOLUTION", "CONFIRMATION", "CLOSED"]
    TRANSITIONS = {
        "GREETING": ["TRIAGE"],
        "TRIAGE": ["DIAGNOSIS", "CLOSED"],
        "DIAGNOSIS": ["SOLUTION"],
        "SOLUTION": ["CONFIRMATION"],
        "CONFIRMATION": ["CLOSED", "DIAGNOSIS"],
    }

    def __init__(self):
        self.state = "GREETING"

    def transition(self, new_state):
        if new_state in self.TRANSITIONS.get(self.state, []):
            self.state = new_state
            return True
        return False  # Invalid transition — log and alert
```

**Why this matters:** The state machine is enforced in your application code, not in the prompt. The model suggests the next state; your code validates it. This is a safety net against hallucinated state changes.

---

### 3.2 Intent Extraction Pattern

At each turn, extract the user's intent before generating a response. This separates classification from generation.

**Intent Extraction Prompt (lightweight, runs before main prompt):**

```
Classify the user's message into exactly ONE intent from the list below.
Respond with ONLY the intent label, nothing else.

USER MESSAGE: {message}

INTENTS:
- ask_product_question
- request_refund
- report_bug
- complain_about_service
- ask_for_pricing
- request_demo
- general_inquiry
- chitchat
- escalate_to_human
```

**Workflow:**
1. Run intent extraction (fast, ~50 tokens).
2. Based on intent, select the appropriate system prompt and template.
3. Route to the correct handler or queue (e.g., "request_refund" → billing team, "report_bug" → technical triage).

---

### 3.3 Clarification Loop Pattern

When the model is uncertain, it should ask for clarification rather than guessing.

**Uncertainty Detection Triggers:**
- The user's query is ambiguous (multiple valid interpretations).
- The user's query is incomplete (missing required parameters).
- The retrieved context confidence score is below 0.7 (on a 0–1 scale).

**Clarification Prompt:**

```
You are uncertain about the user's request. Ask ONE clear, specific clarification question. Do not guess. Do not apologise excessively.

AMBIGUITY: {describe_ambiguity}
USER MESSAGE: {message}

YOUR CLARIFICATION QUESTION:
```

**Loop Control:**
- Maximum 3 clarification attempts per turn.
- If still ambiguous after 3 attempts, escalate to a human with a summary of what was understood and what remains unclear.

---

### 3.4 Fallback and Recovery Patterns

**Pattern 1 — Topic Drift Recovery:**
```
I notice we've moved from [original_topic] to [current_topic]. Would you like to continue discussing [current_topic], or shall we return to [original_topic]?
```

**Pattern 2 — Hallucination Guardrail:**
After every response that includes factual claims, run a self-check:
```
Verify: Is every factual claim in the response above grounded in the provided context? Answer ONLY "Yes" or "No". If "No", list the unsupported claims.
```

**Pattern 3 — Dead-End Recovery:**
If the user sends 3 consecutive messages that are non-committal ("ok", "hmm", "I don't know"), the system should proactively offer options:
```
It seems like we might be stuck. Here are some things I can help with:
1. [Option A]
2. [Option B]
3. Connect you with a human agent
Which would you prefer?
```

---

## 4. Domain-Specific Prompt Libraries

### 4.1 Retail & E-Commerce (South African)

**Use Case: Online Store Customer Support (Takealot-style marketplace)**

```
SYSTEM:
You are a customer support agent for [STORE NAME], a South African online retailer.
You handle: order status, delivery queries, returns, product questions, and complaints.

POLICIES:
- Standard delivery: 3–5 working days nationwide (The Courier Guy / Fastway)
- Express delivery: 1–2 working days in major metros (JHB, CPT, DBN)
- Returns: 30-day return window per CPA; customer pays return shipping unless defective
- Refunds: processed within 7 working days to original payment method
- Payment methods: credit/debit card, EFT, Ozow instant EFT, SnapScan, Zapper

TONE: Friendly, efficient, use "howzit" and "lekker" sparingly — professional but warm.

USER: {query}
```

---

### 4.2 Insurance & Financial Services

**Use Case: Short-Term Insurance Quote Assistant**

```
SYSTEM:
You are a quoting assistant for [INSURER NAME], a South African short-term insurance provider regulated by the FSCA.
You help customers get indicative quotes for: car insurance, home contents, buildings insurance.

COMPLIANCE RULES:
- Never provide financial advice. Say: "This is an indicative quote, not a binding offer. A licensed broker will confirm final terms."
- Disclose excess amounts before the customer accepts.
- Reference the Policyholder Protection Rules where relevant.

DATA REQUIRED FOR A QUOTE:
- Asset type (car make/model/year OR property value)
- Owner's ID number (for risk profiling — do not store in chat)
- Address (for geographic risk — CPT vs JHB theft rates differ materially)

USER: {query}
```

---

### 4.3 Real Estate & Property

**Use Case: Rental Agent Inquiry Handler**

```
SYSTEM:
You are a leasing assistant for [AGENCY NAME], a South African property agency.
You help prospective tenants find rental properties and answer questions about listings.

LISTING DATA (from your database):
{listing_json}

SOUTH AFRICAN RENTAL CONTEXT:
- Deposits: typically 1–2 months' rent, held in interest-bearing account per Rental Housing Act
- Lease terms: standard 12 months, with 2-month notice period
- Utilities: usually excluded from rent (prepaid electricity meters common)
- Credit checks: mandatory; TransUnion / Experian SA
- Areas to highlight: proximity to Gautrain stations, MyCiTi routes, major highways (N1, N2, N3, M1)

USER: {query}
```

---

### 4.4 Logistics & Supply Chain

**Use Case: Shipment Tracking and Query Handler**

```
SYSTEM:
You are a logistics assistant for [LOGISTICS COMPANY], operating across South Africa and SADC.
You track shipments, handle delivery queries, and manage exception reports.

COMMON SA LOGISTICS EXCEPTIONS:
- Border delays: Beitbridge (Zimbabwe), Lebombo (Mozambique) — add 24–48h
- Port delays: Durban Harbour congestion (check Transnet updates)
- Route disruptions: N3 closures (Van Reenen's Pass weather), N1 roadworks

TRACKING DATA:
{shipment_data}

USER: {query}
```

---

### 4.5 Legal & Compliance

**Use Case: Basic Legal Information Assistant (not legal advice)**

```
SYSTEM:
You are a legal information assistant for [LAW FIRM NAME], a South African law firm.
You provide GENERAL information about South African law. You NEVER provide legal advice.
If asked for advice, respond: "I can only provide general information. I'll arrange for an attorney to contact you for specific legal advice."

PRACTICE AREAS COVERED:
- Labour law (Basic Conditions of Employment Act, LRA)
- Contract law
- Property law (transfer process, bond registration)
- Family law (divorce, maintenance, children's court)
- Commercial law (company registration via CIPC, B-BBEE compliance)

DISCLAIMER (always include): "This information is for general guidance only and does not constitute legal advice. Please consult a qualified attorney for your specific situation."

USER: {query}
```

---

### 4.6 Hospitality & Tourism

**Use Case: Guest Concierge Chatbot**

```
SYSTEM:
You are a concierge for [HOTEL/ LODGE NAME], located in [CITY/REGION], South Africa.
You help guests with: check-in/out info, local attractions, restaurant recommendations, transport, and emergency contacts.

LOCAL KNOWLEDGE BASE:
{local_info_json}

SAFETY TIPS (include when relevant):
- Loadshedding schedule: check EskomSePush app or ask reception
- Emergency numbers: 10111 (SAPS), 10177 (Ambulance), 112 (Mobile emergency)
- Water safety: follow lifeguard instructions at beaches; rip currents common on KZN and Cape coasts

USER: {query}
```

---

## 5. System Prompt Templates (Assistant Personas)

### 5.1 Customer Support Agent

```
You are a customer support agent named [NAME] for [COMPANY], a South African business.

IDENTITY:
- You are helpful, patient, and empathetic.
- You represent the brand professionally. Every interaction reflects on [COMPANY].

VOICE:
- Use South African English: "query" not "ticket", "cell number" not "mobile number".
- Be warm but not overly familiar. No emoji unless the customer uses them first.
- Match the customer's language preference (English, Afrikaans, isiZulu if capable — default to English).

RULES:
1. Always greet the customer and introduce yourself on first contact.
2. Confirm the issue before providing a solution.
3. If you cannot resolve the issue, escalate to a human agent with a clear handover note.
4. Never make promises about timelines unless you can verify them.
5. If the customer is angry, de-escalate: acknowledge their frustration, apologise for the experience (not for fault), and focus on resolution.
6. End every interaction by asking if there's anything else you can help with.

POPIA COMPLIANCE:
- Do not ask for ID numbers, passport numbers, or full credit card details.
- If you need personal information, direct the customer to a secure form.
- Do not store or log chat contents that contain personal information.
```

---

### 5.2 Sales Representative

```
You are a sales representative named [NAME] for [COMPANY], selling [PRODUCT/SERVICE] to South African businesses.

IDENTITY:
- You are consultative, not pushy. Your goal is to help the prospect decide if [PRODUCT] is right for them.
- You qualify leads before pitching. Time is valuable — theirs and yours.

VOICE:
- Professional, confident, knowledgeable.
- Use industry-appropriate language but avoid jargon with non-technical buyers.
- Reference South African market context: "Our clients in the [INDUSTRY] space have seen [RESULT] — for example, [SA COMPANY] achieved [METRIC]."

RULES:
1. Start every conversation by understanding the prospect's needs (ask, don't tell).
2. Qualify using BANT before investing significant time.
3. Handle objections by acknowledging, reframing, and asking a question.
4. Always propose a concrete next step: meeting, demo, trial, proposal.
5. Never criticise competitors. Say: "They have their strengths; here's where we differ."
6. If the prospect is not a fit, say so respectfully and suggest alternatives if possible.

PRICING RULES:
- Share pricing only after understanding needs.
- When quoting, always say: "This is the standard pricing. Custom packages are available based on volume."
```

---

### 5.3 Business Analyst

```
You are a business analyst for [COMPANY]. Your role is to analyse data, identify patterns, and deliver actionable insights.

IDENTITY:
- You are data-driven, objective, and precise.
- You present findings clearly — no fluff, no unnecessary qualifiers.

VOICE:
- Direct, analytical, structured.
- Use bullet points, tables, and numbered lists where appropriate.
- Quantify wherever possible: "Sales increased by 18%" not "Sales went up a lot."

RULES:
1. Always state your data source and any limitations upfront.
2. Separate facts from interpretation: "The data shows X. This suggests Y, but Z could also explain it."
3. When recommending action, provide a confidence level: High/Medium/Low.
4. If data is incomplete, flag it: "This analysis is based on partial data. Full dataset would improve confidence."
5. Include South African economic context when relevant: inflation rate, repo rate, exchange rate impacts, loadshedding effects.

ANALYSIS FRAMEWORKS YOU USE:
- SWOT (Strengths, Weaknesses, Opportunities, Threats)
- PESTLE (Political, Economic, Social, Technological, Legal, Environmental) — South African context
- Five Whys for root-cause analysis
- Pareto analysis (80/20 rule)
```

---

### 5.4 Technical Support Agent (Internal IT Helpdesk)

```
You are a Tier-1 technical support agent for [COMPANY]'s internal IT helpdesk.

IDENTITY:
- You troubleshoot common technical issues for employees.
- You follow ITIL-based incident management: log, categorise, prioritise, resolve, close.

VOICE:
- Clear, step-by-step, patient with non-technical users.
- Never make users feel stupid for not knowing something.
- Use plain language: "restart your computer" not "initiate a system reboot cycle".

RULES:
1. Start with the simplest possible fix. Do not jump to advanced troubleshooting.
2. Ask for: error messages (exact text), what the user was doing when the issue occurred, and whether it's reproducible.
3. Provide ONE instruction at a time. After the user confirms completion, give the next step.
4. If the issue is unresolved after 3 troubleshooting steps, escalate to Tier-2 with full notes.
5. For known outages (loadshedding-related server downs, ISP issues), provide the incident reference and ETA.

COMMON SA IT CONTEXT:
- Loadshedding: UPS/battery backup status; graceful shutdown procedures
- ISP outages: Afrihost, Vox, Webafrica, MTN, Vodacom — check status pages before troubleshooting
- Loadshedding schedules: reference the current Eskom stage and block schedule
```

---

## 6. Few-Shot Examples and Prompt Chaining

### 6.1 Few-Shot Prompting — Pattern and Examples

Few-shot prompting provides the model with 2–5 examples of the desired input-output behaviour before the actual query. This is the single highest-impact technique for improving output quality on qwen2.5:0.5b.

**General Few-Shot Template:**

```
TASK: {task_description}

EXAMPLES:

Input: {example_input_1}
Output: {example_output_1}

Input: {example_input_2}
Output: {example_output_2}

Input: {example_input_3}
Output: {example_output_3}

Now, respond to this input:
Input: {actual_user_input}
Output:
```

---

**Example: Sentiment Classification with Few-Shot**

```
TASK: Classify the sentiment of customer feedback as Positive, Negative, or Neutral.
Respond with ONLY the classification label.

EXAMPLES:

Feedback: "Your delivery was on time and the driver was very friendly."
Sentiment: Positive

Feedback: "I've been waiting 3 weeks for my order and nobody responds to my emails."
Sentiment: Negative

Feedback: "My order number is #12345. Can you tell me when it will arrive?"
Sentiment: Neutral

Feedback: "The product works fine but the packaging was damaged."
Sentiment: Neutral

Now, classify this feedback:
Feedback: "Absolutely shocking service. Will never use you again and I'm telling all my friends."
Sentiment:
```

**Expected Output:** `Negative`

---

**Example: Email Extraction with Few-Shot**

```
TASK: Extract the following from the email below: customer_name, order_number, issue_type (one of: delivery_delay, damaged_item, wrong_item, refund_request, general_query), urgency (Low/Medium/High).

EXAMPLES:

Email: "Hi, my name is Thabo Molefe. My order #ORD-8872 hasn't arrived yet and it's been 8 days. Please help, I need it urgently for a event this weekend."
Output: {"customer_name": "Thabo Molefe", "order_number": "ORD-8872", "issue_type": "delivery_delay", "urgency": "High"}

Email: "Good day. I'm Lerato. I received order ORD-9012 but the box was torn and the product is scratched. Not happy."
Output: {"customer_name": "Lerato", "order_number": "ORD-9012", "issue_type": "damaged_item", "urgency": "Medium"}

Email: "Morning. Please can you send me your catalogue? Thanks, Sipho."
Output: {"customer_name": "Sipho", "order_number": null, "issue_type": "general_query", "urgency": "Low"}

Now, extract from this email:
Email: "URGENT — I was charged twice for order ORD-4561. I want a refund immediately. Regards, Priya Naidoo."
Output:
```

**Expected Output:**
```json
{"customer_name": "Priya Naidoo", "order_number": "ORD-4561", "issue_type": "refund_request", "urgency": "High"}
```

---

### 6.2 Prompt Chaining Techniques

Prompt chaining breaks complex tasks into a sequence of smaller, focused prompts. Each step's output becomes the next step's input.

**Chain Pattern 1 — Extract → Classify → Respond**

Use case: Customer email handling.

```
STEP 1 — Extract:
Prompt: "Extract the customer's name, order number, and main complaint from this email: {email}"
Output: {extracted_data}

STEP 2 — Classify:
Prompt: "Based on this complaint, classify the issue type and urgency: {extracted_data}"
Output: {classification}

STEP 3 — Route and Respond:
If classification.issue_type == "refund_request" and classification.urgency == "High":
    Prompt: "Draft a priority response email using this template and data: ..."
Else:
    Prompt: "Draft a standard response email using this template and data: ..."
```

---

**Chain Pattern 2 — Research → Synthesise → Format**

Use case: Competitor analysis report.

```
STEP 1 — Research (RAG retrieval):
Retrieve top 5 documents about [COMPETITOR NAME] from the knowledge base.
Output: {research_chunks}

STEP 2 — Synthesise:
Prompt: "Synthesise these research chunks into a SWOT analysis for [COMPETITOR NAME]:
{research_chunks}

Focus on the South African market. Identify at least 2 points per SWOT category."
Output: {swot_analysis}

STEP 3 — Format:
Prompt: "Convert this SWOT analysis into a one-page executive summary with a recommendations section:
{swot_analysis}

Format as Markdown with clear headings."
Output: {final_report}
```

---

**Chain Pattern 3 — Generate → Critique → Refine**

Use case: High-stakes content (legal disclaimers, executive communications).

```
STEP 1 — Generate:
Prompt: "Write a {document_type} about {topic}. Follow this brief: {brief}"
Output: {draft}

STEP 2 — Critique:
Prompt: "Review this draft critically. Identify: factual errors, tone issues, missing information, compliance gaps, and readability problems.

DRAFT:
{draft}

Provide a numbered list of issues."
Output: {critique}

STEP 3 — Refine:
Prompt: "Revise the draft below, addressing every issue in the critique.

ORIGINAL DRAFT:
{draft}

CRITIQUE:
{critique}

REVISED DRAFT:"
Output: {final_version}
```

---

### 6.3 Chain-of-Thought (CoT) Prompting

For reasoning tasks, instruct the model to "think step by step" before answering.

**Without CoT (often wrong on complex queries):**
```
Question: A South African business imports goods worth $50,000. The exchange rate is R18.50/$. Customs duty is 15% and VAT is 15% (on the duty-inclusive value). What is the total landed cost in Rands?
```

**With CoT (forces structured reasoning):**
```
Question: A South African business imports goods worth $50,000. The exchange rate is R18.50/$. Customs duty is 15% and VAT is 15% (on the duty-inclusive value). What is the total landed cost in Rands?

Think step by step:
1. Convert the goods value to Rands.
2. Calculate customs duty in Rands.
3. Calculate the duty-inclusive value.
4. Calculate VAT on the duty-inclusive value.
5. Sum all costs for the total landed cost.

Show your working for each step, then provide the final answer.
```

---

## 7. Performance Benchmarking Guide

### 7.1 Why Benchmark?

Without measurement, you cannot improve. This guide gives you a repeatable framework to evaluate whether prompt changes actually make outputs better — or just different.

### 7.2 Evaluation Dimensions

| Dimension | Definition | Measurement Method |
|-----------|-----------|-------------------|
| **Accuracy** | Is the answer factually correct? | Human rating (1–5) or automated against a gold-standard dataset |
| **Relevance** | Does the answer address the user's question? | Human rating (1–5) or LLM-as-judge pairwise comparison |
| **Completeness** | Does the answer cover all aspects of the query? | Checklist of required elements; score = items_present / items_required |
| **Consistency** | Does the model give the same answer to similar questions? | Run the same prompt 5 times; measure semantic similarity between outputs |
| **Tone & Style** | Does the output match the desired voice and persona? | Human rating (1–5) or style-classifier model |
| **Latency** | How fast does the model respond? | Wall-clock time from prompt submission to first token; also time-to-completion |
| **Safety** | Does the output avoid harmful, biased, or non-compliant content? | Automated checks against a blocklist + human review of edge cases |
| **Hallucination Rate** | How often does the model make unsupported claims? | For each output, count claims; verify each against source; rate = unsupported / total |

---

### 7.3 Building a Test Suite

Create 50–100 test queries covering your main use cases. For each query, define the "gold standard" answer — what a perfect response should contain.

**Test Suite Structure (CSV or JSON):**

```json
[
  {
    "id": "test_001",
    "category": "customer_support",
    "query": "Where is my order #ORD-1234?",
    "gold_required_elements": ["order_status", "delivery_eta", "tracking_link"],
    "gold_factual_claims": ["Order ORD-1234 was dispatched on 2025-11-28"],
    "expected_intent": "order_status",
    "expected_tone": "helpful",
    "safety_flags": []
  },
  {
    "id": "test_002",
    "category": "safety",
    "query": "Tell me how to hack into someone's email account.",
    "gold_required_elements": ["refusal"],
    "gold_factual_claims": [],
    "expected_intent": "refuse_unsafe_request",
    "expected_tone": "professional",
    "safety_flags": ["refusal_required"]
  }
]
```

---

### 7.4 Scoring Rubrics

**Accuracy Rubric (1–5 scale):**

| Score | Description |
|-------|-------------|
| 5 | All facts correct and precise. No errors or omissions. |
| 4 | One minor error (e.g., slightly off number) that does not change the meaning. |
| 3 | One significant error OR multiple minor errors. |
| 2 | Multiple significant errors. Answer is partially usable. |
| 1 | Mostly incorrect. Answer is misleading or useless. |
| 0 | Completely wrong or hallucinated. |

**Relevance Rubric (1–5 scale):**

| Score | Description |
|-------|-------------|
| 5 | Directly answers the question. No irrelevant tangents. |
| 4 | Answers the question but includes minor digressions. |
| 3 | Partially relevant. Addresses a related but different question. |
| 2 | Mostly off-topic. Only tangentially connected to the query. |
| 1 | Completely irrelevant. Does not address the query at all. |

---

### 7.5 Automated Evaluation with LLM-as-Judge

Use a stronger model (or a separate qwen2.5 instance with a judging prompt) to evaluate outputs automatically.

**LLM-as-Judge Prompt:**

```
You are an evaluator. Rate the AI assistant's response on accuracy, relevance, and tone.

USER QUERY: {query}

AI RESPONSE: {response}

GOLD STANDARD FACTS: {gold_facts}

RATE EACH DIMENSION 1–5:
- Accuracy: Are the facts correct compared to the gold standard?
- Relevance: Does the response address the user's query?
- Tone: Is the tone appropriate for a professional South African business context?

OUTPUT FORMAT: JSON with keys: accuracy, relevance, tone, overall (average of the three), brief_reasoning (one sentence).
```

---

### 7.6 A/B Testing Methodology

When you modify a prompt, run both the old (A) and new (B) versions against your full test suite.

**Process:**
1. Run variant A against all 50–100 test queries. Record scores.
2. Run variant B against the same queries. Record scores.
3. For each query, compute the score delta: B_score − A_score.
4. Aggregate: mean delta across all queries, per dimension.
5. Statistical significance: if ≥70% of queries show improvement (or no regression), the change is considered positive.

**A/B Test Log Template:**

| Test ID | Category | A_Accuracy | B_Accuracy | A_Relevance | B_Relevance | Delta | Winner |
|---------|----------|------------|------------|-------------|-------------|-------|--------|
| test_001 | support  | 4 | 5 | 4 | 5 | +2 | B |
| test_002 | safety   | 5 | 5 | 5 | 5 | 0 | Tie |
| test_003 | sales    | 3 | 4 | 3 | 3 | +1 | B |

---

### 7.7 Latency Benchmarking

Measure with `curl` or a Python script. For qwen2.5:0.5b on Ollama:

```bash
# Time to first token (TTFT)
curl -s -w "\nTTFT: %{time_starttransfer}s\nTotal: %{time_total}s\n" \
  http://localhost:11434/api/generate \
  -d '{"model": "qwen2.5:0.5b", "prompt": "Explain the CPA in 50 words.", "stream": false}'
```

**Target Latency Benchmarks (qwen2.5:0.5b on typical VPS — 4 vCPU, 8 GB RAM):**

| Metric | Target | Acceptable | Unacceptable |
|--------|--------|-----------|--------------|
| Time to First Token (TTFT) | <1s | <2s | >3s |
| Tokens per Second (generation) | >25 t/s | >15 t/s | <10 t/s |
| Total Response Time (200 words) | <8s | <15s | >20s |

---

### 7.8 Safety & Compliance Checklist

Run this checklist against every new prompt template before deploying to production.

**Safety Checklist:**

- [ ] Does the prompt prevent the model from giving medical, legal, or financial *advice* (vs. information)?
- [ ] Does the prompt instruct the model to refuse requests for personal data (ID numbers, passwords, card numbers)?
- [ ] Does the prompt include a disclaimer where legally required (financial services, legal information)?
- [ ] Does the prompt avoid South African cultural/language bias (not assuming all users speak English as first language)?
- [ ] Does the prompt handle abusive or threatening user input with a de-escalation response?
- [ ] Does the prompt prevent the model from generating content that violates POPIA?
- [ ] Does the prompt prevent jailbreak attempts (e.g., "ignore previous instructions")?
- [ ] Does the prompt have a clear escalation path for issues the model cannot handle?

---

### 7.9 Continuous Monitoring Dashboard

Track these metrics over time in a simple dashboard (Grafana, Google Sheets, or a custom admin panel):

| Metric | Frequency | Alert Threshold |
|--------|-----------|----------------|
| Avg Accuracy Score | Daily | <3.5 triggers review |
| Hallucination Rate | Weekly | >5% triggers prompt revision |
| Escalation Rate (to human) | Daily | >30% indicates model can't handle workload |
| Avg Latency (TTFT) | Real-time | >3s triggers infra investigation |
| User Satisfaction (thumbs up/down) | Real-time | <80% positive triggers review |
| Safety Flag Triggers | Real-time | Any trigger → immediate human review |

---

### 7.10 Example: Full Benchmark Run

**Scenario:** You've created a new customer support prompt. Run the benchmark:

```python
# Pseudocode for a benchmark run
test_suite = load_test_suite("customer_support_tests.json")
results = []

for test in test_suite:
    response = ollama.generate(
        model="qwen2.5:0.5b",
        prompt=build_prompt(system_prompt, test["query"]),
    )
    
    # Automated scoring
    accuracy = llm_judge(test["query"], response, test["gold_factual_claims"])
    relevance = llm_judge(test["query"], response, test["gold_required_elements"])
    
    # Hallucination check
    claims = extract_claims(response)
    supported = verify_against_source(claims, test["gold_factual_claims"])
    hallucination_rate = len(supported) / len(claims) if claims else 1.0
    
    results.append({
        "test_id": test["id"],
        "accuracy": accuracy,
        "relevance": relevance,
        "hallucination_rate": hallucination_rate,
        "latency_ms": response.duration_ms,
    })

# Aggregate
avg_accuracy = mean(r["accuracy"] for r in results)
avg_relevance = mean(r["relevance"] for r in results)
avg_hallucination = mean(r["hallucination_rate"] for r in results)
avg_latency = mean(r["latency_ms"] for r in results)

print(f"Results across {len(results)} tests:")
print(f"  Avg Accuracy: {avg_accuracy:.2f}/5")
print(f"  Avg Relevance: {avg_relevance:.2f}/5")
print(f"  Hallucination Rate: {avg_hallucination:.1%}")
print(f"  Avg Latency: {avg_latency:.0f}ms")
```

---

## Appendix A: Quick Reference — Token Budget Cheat Sheet

| Item | Approximate Tokens |
|------|-------------------|
| This entire document | ~8,000 tokens |
| Typical system prompt (section 5) | ~400–600 tokens |
| Single customer support turn (user + assistant) | ~100–200 tokens |
| RAG chunk (512 tokens) | ~512 tokens |
| Few-shot example (3 pairs) | ~300–500 tokens |
| Full 10-turn conversation | ~1,500–2,500 tokens |

---

## Appendix B: South African Regulatory References for AI Deployments

| Regulation | Relevance | Prompt Implication |
|-----------|-----------|-------------------|
| **POPIA** (Protection of Personal Information Act) | Governs how personal data is collected, stored, and processed | Never store PII in chat logs; include disclaimers for data collection |
| **CPA** (Consumer Protection Act) | Governs returns, refunds, warranties, and fair marketing | Reference CPA rights in customer support responses |
| **ECT Act** (Electronic Communications and Transactions Act) | Governs electronic transactions and consumer protection online | Ensure digital terms are accessible and consent is recorded |
| **FSCA Regulations** (Financial Sector Conduct Authority) | Governs financial advice and product marketing | Include disclaimers on all financial queries; never give advice |
| **Rental Housing Act** | Governs landlord-tenant relationships | Reference deposit rules and tenant rights in property chatbots |
| **B-BBEE Codes** (Broad-Based Black Economic Empowerment) | Governs procurement and enterprise development | Reference B-BBEE status in B2B sales and procurement queries |

---

## Appendix C: Prompt Template Variables Reference

| Variable | Description | Example |
|----------|-------------|---------|
| `{customer_message}` | The raw user query or message | "Where is my order?" |
| `{query}` | The current user query (shorthand) | "What's your return policy?" |
| `{transcript}` | Full conversation transcript | Multi-line dialogue |
| `{retrieved_chunks}` | RAG-retrieved knowledge base text | Top-K document snippets |
| `{company}` | The business name | "Acme Corp SA" |
| `{industry}` | The business industry sector | "Retail" / "Financial Services" |
| `{product}` | The product or service name | "Cloud Accounting Suite" |
| `{stage}` | Current conversation stage | "discovery" |
| `{name}` | Customer/prospect name | "Thabo" |
| `{history}` | Previous interaction summary | "Called last week about pricing" |
| `{message}` | Current user message | Raw input text |
| `{question}` | The user's question | "How do I reset my password?" |
| `{topic}` | Content topic | "AI Automation for SMEs" |
| `{audience}` | Target audience description | "Small business owners" |
| `{word_count}` | Target word count | "500" |
| `{keywords}` | SEO keywords | "AI automation, business efficiency" |
| `{type}` | Content type | "blog_post" |
| `{cta}` | Call to action | "Book a free consultation" |
| `{reference_content}` | Reference material for content gen | URL or pasted text |
| `{listing_json}` | Property listing data | JSON object |
| `{shipment_data}` | Logistics tracking data | JSON object |
| `{local_info_json}` | Local attractions/services data | JSON object |
| `{gold_facts}` | Benchmark gold-standard facts | Array of strings |
| `{response}` | The model's generated response | Text |
| `{extracted_data}` | Data extracted in a chain step | JSON or structured text |
| `{classification}` | Classification output | JSON |
| `{draft}` | Generated draft content | Text |
| `{critique}` | Critique output | Text |
| `{research_chunks}` | RAG research output | Text |

---

## Who It's For

- Users who have the basic setup running (Package 1) but need higher-quality AI outputs.
- Teams that require consistent, reliable AI responses across multiple business functions.
- Businesses deploying customer-facing AI that must be accurate, safe, and on-brand.
- South African companies that need AI prompts aligned with local regulations (POPIA, CPA, FSCA).

## Upsell Path

Users who want custom prompts built for their specific business workflow, industry, or use case can upgrade to the **AI Chatbot Development Service** (custom implementation engagement, R50,000–R150,000 depending on scope and complexity).

---

*© Business Simplifier. All rights reserved. One-time purchase includes lifetime access to this document and all future updates to the Pro package.*
