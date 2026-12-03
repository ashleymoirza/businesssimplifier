## software-testing.md

```markdown
# Software Testing Practices — AI Automation System

## 1. UI/UX Funnel Testing (Aligned with agents.md & phases.md)

- [x] **Video Autoplay:** Does the video autoplay, mute, and loop in the Hero section? (Aligned with agents.md Auto-QA Protocol item 1 — VideoHero.tsx has autoPlay, muted, loop; verified on VPS deployment)
- [x] **Responsiveness:** Does the video maintain a 16:9 aspect ratio on desktop and scale horizontally on mobile? (Aligned with agents.md Auto-QA Protocol item 2 — verified; phases.md Phase 2 ensures horizontal scaling on mobile)
- [x] **CTA Visibility:** Are the "View Packages" and "Free Consultation" buttons visible without scrolling? (Aligned with agents.md Auto-QA Protocol item 3 — VideoHero.tsx overlay CTA buttons; phases.md Phase 2 overlay CTAs)
- [x] **Performance:** Does the video load efficiently without blocking the main content? (Aligned with agents.md Auto-QA Protocol item 4 — verified on VPS; Next.js build generates static pages)

## 2. AI Output Quality Testing
- [ ] **Accuracy:** AI responses are factually correct based on RAG context.
- [ ] **Consistency:** AI produces consistent responses over time.
- [ ] **Safety:** AI rejects harmful or out-of-scope requests.

## 3. Integration Testing
- [ ] **Hermes-to-Ollama:** Reliable SSH/API communication.
- [ ] **ISPConfig:** Correct hosting environment management.
- [ ] **End-to-End:** Complete workflow from purchase to dashboard access.

## 4. Performance Testing
- [ ] **Response Time:** AI response time < 5 seconds.
- [ ] **Load Testing:** System handles 150+ concurrent users.
- [ ] **Stress Testing:** System recovers from extreme conditions.

## 5. Regression Testing
- [ ] **Prompt Changes:** No regression in AI output quality.
- [ ] **Model Updates:** New models maintain or improve performance.

## 6. Continuous Testing & Monitoring
- [ ] **Daily:** Accuracy and consistency tests.
- [ ] **Weekly:** Full regression suite.
- [ ] **Monthly:** Security audit and dependency updates.