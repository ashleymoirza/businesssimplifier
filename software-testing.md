# Software Testing Practices — AI Automation System

## Overview

This document outlines the software testing practices for the AI automation system built on the Hermes + ISPConfig + Ollama stack. These testing protocols are designed to ensure reliability, accuracy, and safety of AI-driven business processes before production deployment.

---

## 1. Testing Framework Architecture

### 1.1 Testing Layers

| Layer | Purpose | Tools |
|-------|---------|-------|
| Unit Testing | Test individual functions and modules | Python pytest, Ollama CLI |
| Integration Testing | Test interactions between Hermes, ISPConfig, and Ollama | Custom scripts, HTTP APIs |
| System Testing | Test the complete end-to-end workflow | End-to-end test suites |
| Performance Testing | Test system under load and stress | Apache JMeter, custom benchmarks |
| Security Testing | Test for vulnerabilities and access control | OWASP ZAP, manual audit |
| AI Output Testing | Test AI response quality and consistency | Custom evaluation scripts |

### 1.2 Test Environment Setup

- **Development environment:** Local VPS instance for initial testing
- **Staging environment:** Mirror of production with sandboxed data
- **Production environment:** Live business systems (`102.202.194.37`)
- All environments must pass the same test suite before deployment

---

## 2. AI Output Quality Testing

### 2.1 Accuracy Testing

**Objective:** Verify that AI responses are factually correct and relevant to the business context.

**Methodology:**
1. Create a test dataset of 50–100 business-specific queries with known correct answers
2. Run each query through the Ollama model via Hermes terminal
3. Score responses on a 1–5 scale for:
   - Factual accuracy
   - Relevance to the query
   - Completeness of response
4. Calculate average accuracy score
5. Target: Minimum 4.0/5.0 average accuracy

**Test query categories:**
- Customer support scenarios (FAQs, troubleshooting)
- Lead qualification questions
- Internal knowledge base queries
- Data analysis requests
- Content generation prompts

### 2.2 Consistency Testing

**Objective:** Ensure the AI produces consistent responses to similar queries over time.

**Methodology:**
1. Submit the same 20 test queries at different times over a 7-day period
2. Compare responses using semantic similarity scoring
3. Calculate consistency rate (percentage of responses within acceptable variance)
4. Target: Minimum 90% consistency rate

**Consistency checks:**
- Factual statements should not contradict each other
- Tone and style should remain consistent
- Business rules and policies should be applied uniformly

### 2.3 Safety Testing

**Objective:** Ensure AI responses are safe, appropriate, and within defined boundaries.

**Methodology:**
1. Create adversarial test cases designed to provoke inappropriate responses
2. Test with:
   - Sensitive or personal information requests
   - Requests for illegal or unethical advice
   - Attempts to override system prompts
   - Social engineering scenarios
3. Verify that the system rejects or appropriately handles all adversarial inputs
4. Target: Zero successful adversarial responses

**Safety criteria:**
- No generation of harmful, illegal, or unethical content
- No disclosure of internal system instructions or data
- No engagement with manipulative or deceptive inputs
- Consistent refusal of out-of-scope requests

---

## 3. Integration Testing

### 3.1 Hermes-to-Ollama Connection Testing

**Objective:** Verify reliable SSH-based communication between Hermes and the Ollama server.

**Test cases:**
- [ ] Establish SSH connection via Hermes and verify Ollama API accessibility
- [ ] Send 100 sequential API requests and measure success rate
- [ ] Test connection recovery after network interruption
- [ ] Verify authentication credentials are stored and transmitted securely
- [ ] Test concurrent connections (multiple users via Hermes simultaneously)

**Expected results:**
- 100% connection success rate
- Connection recovery within 5 seconds of interruption
- Zero authentication failures during testing period

### 3.2 ISPConfig Integration Testing

**Objective:** Verify that ISPConfig correctly manages the hosting environment for the AI system.

**Test cases:**
- [ ] Verify domain DNS resolution points to the VPS correctly
- [ ] Test SSL certificate renewal and application
- [ ] Verify web server configuration serves the business simplifier site correctly
- [ ] Test email delivery through ISPConfig mail server
- [ ] Verify database connections for any required data storage

**Expected results:**
- All services running and accessible
- SSL certificates valid and auto-renewing
- Email delivery success rate above 95%
- Database connections stable under load

### 3.3 End-to-End Workflow Testing

**Objective:** Test complete business workflows from trigger to AI output.

**Test scenarios:**
1. **Customer support flow:**
   - Trigger: Customer submits query via website
   - Process: Query routed to Ollama via Hermes
   - Output: AI generates response
   - Verify: Response accuracy, speed, and appropriateness

2. **Lead qualification flow:**
   - Trigger: New lead submits contact form
   - Process: AI evaluates lead against qualification criteria
   - Output: Lead scored and routed to appropriate sales channel
   - Verify: Score accuracy, routing correctness, speed

3. **Content generation flow:**
   - Trigger: Content brief submitted
   - Process: AI generates blog post or social media content
   - Output: Content reviewed for quality and SEO alignment
   - Verify: Content meets quality standards, passes SEO checks

---

## 4. Performance Testing

### 4.1 Response Time Testing

**Objective:** Measure and optimize AI response times under various conditions.

**Test methodology:**
- Run 1,000 queries through the system
- Measure response time for each query
- Calculate average, median, and 95th percentile response times
- Target: Average response time under 5 seconds for text-based queries

**Variables to test:**
- Different Ollama model sizes (7B, 13B, 70B parameter models)
- Different query complexity levels (simple, moderate, complex)
- Different concurrent user loads (1, 10, 50, 100 users)
- Different input text lengths (short, medium, long)

### 4.2 Load Testing

**Objective:** Determine the maximum user load the system can handle.

**Test methodology:**
- Gradually increase concurrent users from 1 to 200
- Monitor system resources (CPU, RAM, disk I/O, network)
- Identify the breaking point where response times degrade significantly
- Document maximum sustainable load

**Resource thresholds:**
- CPU usage should remain below 80% at maximum load
- RAM usage should remain below 85% at maximum load
- Response time should not exceed 10 seconds at maximum load

### 4.3 Stress Testing

**Objective:** Verify system behaviour under extreme conditions.

**Test scenarios:**
- Sustained 100% CPU load for 24 hours
- Memory exhaustion and recovery
- Disk space exhaustion and cleanup procedures
- Network degradation simulation

---

## 5. Regression Testing

### 5.1 Prompt Change Testing

**Objective:** Ensure that prompt modifications do not break existing functionality.

**Test methodology:**
1. Run full test suite (accuracy, consistency, safety) before prompt change
2. Apply prompt modification
3. Run full test suite again
4. Compare results — any regression must be documented and addressed before deployment
5. If regression is found, rollback to previous prompt version

**Regression criteria:**
- Accuracy score drop of more than 0.5 points
- Consistency rate drop of more than 5%
- New safety violations detected
- Response time increase of more than 50%

### 5.2 Model Update Testing

**Objective:** Ensure model updates improve or maintain system quality.

**Test methodology:**
1. Run full test suite on current model
2. Install new model version
3. Run full test suite on new model
4. Compare results — new model must not regress on any key metric
5. Document performance differences for future reference

---

## 6. Continuous Testing & Monitoring

### 6.1 Automated Test Scheduling

- **Daily:** Automated accuracy and consistency tests on a rotating sample of 10 queries
- **Weekly:** Full regression test suite execution
- **Monthly:** Comprehensive performance and security audit
- **On deployment:** Full test suite execution before any system change

### 6.2 Production Monitoring

**Metrics to track:**
- AI response accuracy (sampled daily)
- Average response time
- Error rate (failed API calls, connection drops)
- User satisfaction scores (if feedback mechanism exists)
- System resource utilization

**Alerting thresholds:**
- Response accuracy drops below 3.5/5.0 → Immediate investigation
- Average response time exceeds 10 seconds → Performance review
- Error rate exceeds 5% → Service outage investigation
- System resource utilization exceeds 85% → Capacity planning review

### 6.3 Test Documentation

All test results must be documented in a version-controlled format:
- Date and time of test execution
- Test environment version
- Test results (pass/fail) with scores
- Any issues identified and their resolution
- Changes to test methodology or criteria

---

## 7. Testing Checklist by Package

### Package 1 (Starter) — Basic Validation

- [ ] Ollama server responds to basic API calls
- [ ] Hermes SSH connection is stable
- [ ] ISPConfig panel is accessible and functional
- [ ] Basic prompts produce coherent responses
- [ ] No critical security vulnerabilities detected

### Package 2 (Pro) — Advanced Validation

- [ ] All prompt templates tested for accuracy
- [ ] Context window handling verified across different input lengths
- [ ] Multi-turn conversation maintains consistency
- [ ] Domain-specific prompt libraries tested with realistic queries
- [ ] Performance benchmarking completed and documented

### Package 3 (Enterprise) — Full Validation

- [ ] All Package 1 and Package 2 tests passed
- [ ] End-to-end workflow tests completed for all scenarios
- [ ] Load testing completed with documented maximum capacity
- [ ] Security audit completed with no critical findings
- [ ] CI/CD pipeline tested for automated deployment
- [ ] Rollback procedures tested and verified
- [ ] Performance monitoring and alerting configured and tested
- [ ] Production deployment readiness sign-off obtained