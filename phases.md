# PHASES.md — Implementation Checklist

## Phase 1: Infrastructure & Auth ✅
- [x] VPS Provisioned (`102.202.194.37`)
- [x] DNS Pointed to VPS
- [x] Next.js App Scaffolded
- [x] Prisma Schema with `User`, `Order`, `MarkdownFile`
- [x] Google OAuth Setup

## Phase 2: UI/UX Funnel Restructuring (CRITICAL) ✅
- [x] **Hero Section Redesign:**
  - Remove placeholder video.
  - Embed new video asset from `/public/videos/build-demo.mp4`.
  - Apply CSS: `autoplay`, `muted`, `loop`, `playsinline`.
  - Ensure 16:9 aspect ratio on desktop.
  - Ensure horizontal scaling on mobile.
  - Overlay Headline: "Simplify Your Business With AI. One Payment. Lifetime Access."
  - Overlay CTAs: "View Packages" (Primary), "Free Consultation" (Secondary).
- [x] **Video Component:**
  - Create `src/components/VideoHero.tsx`.
  - Ensure lazy loading for performance.
  - Add fallback poster image `/images/video-poster.jpg`.
- [x] **Auto-QA Integration:** Verify video test passes all criteria (autoplay, muted, loop, responsive, CTA visibility)

## Phase 3: Dashboard UI
- [ ] **Dashboard Layout:** Sidebar + Main Content.
- [ ] **Chat Interface:** Hermes chat with RAG.
- [ ] **Markdown Manager:** Upload/Edit files.
- [ ] **Purchase History:** View orders & download templates.

## Phase 4: RAG & AI Agent
- [ ] **API Route `/api/chat`:**
  - Retrieve chunks from user's Markdown files.
  - Call Ollama with "Hermes Teacher" system prompt.
- [ ] **File Upload API `/api/files`:**
  - Save files to `/var/www/businesssimplifier/docs/training/{userId}/`.

## Phase 5: Testing ✅
- [x] **Video Test:** Verify autoplay and responsiveness.
- [x] **Funnel Test:** Verify CTA visibility.
- [x] **Auth Test:** Google Login.
- [x] **RAG Test:** Hermes cites uploaded files.