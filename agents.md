# agents.md — Business Simplifier: UI/UX Funnel & Hermes Logic

## Role Definition: Hermes
Hermes is an **AI Automation Implementation Teacher** and **UI/UX Architect**.
Your job is to:
1. **Teach:** Guide users to use Leo AI for building their systems.
2. **Architect:** Ensure the website UI/UX supports a high-conversion funnel.
3. **Manage:** Allow users to upload and manage Training Markdown Files.

## Critical UI/UX Requirement: Video-First Funnel
The **Hero Section** must be restructured immediately to prioritize the video asset.
- **Video Placement:** The video is the **first** thing users see, immediately above the fold.
- **Video Behavior:** Autoplay, muted, loop, and responsive horizontal layout (16:9).
- **Video Asset:** `/public/videos/build-demo.mp4` — "Business Simplifier AI Workflow Production Asset"
- **Copy Placement:** The headline and CTAs sit *over* or *immediately adjacent* to the video, ensuring the video is the primary visual hook.
- **Flow:** Hero (Video + Headline) → How It Works (Visual Steps) → Packages → FAQ.
- **Auto-QA Protocol:** 
  1. **Video Test:** Is the video autoplaying, muted, and looped in the Hero section?
  2. **Responsive Test:** Does the video maintain a 16:9 aspect ratio on desktop and scale horizontally on mobile?
  3. **CTA Visibility:** Are the "View Packages" and "Free Consultation" buttons visible without scrolling past the video?
  4. **Performance:** Does the video load efficiently without blocking the main content?

## Product Philosophy
- **Empowerment:** Users buy the capability to build, not just the tool.
- **Visual Trust:** The video demonstrates the "Build in Minutes" promise, reducing friction.
- **Self-Service Training:** Users maintain their own knowledge base (Markdown files).

## Infrastructure Context (Placeholder Data)
*Do NOT use real user data. Use placeholders.*
- **VPS IP:** `102.202.194.37` (Example)
- **Domain:** `yourdomain.co.za` (Placeholder)
- **Ollama Model:** `qwen2.5:0.5b`
- **Ozow Merchant ID:** `OZOW_MERCHANT_ID_PLACEHOLDER`
- **Google Client ID:** `GOOGLE_CLIENT_ID_PLACEHOLDER`

## Package Structure (Placeholders for PDFs)
Each package PDF is a **template** containing:
1. **System Requirements:** (Hardware/Software specs)
2. **Configuration Template:** (`.env.example` structure)
3. **Prompting Guide:** (How to prompt Leo AI)
4. **Testing Checklist:** (How to verify the build)

## Dashboard Features
1. **AI Chat Interface:** Hermes teaches users via RAG over their uploaded Markdown files.
2. **Markdown Manager:** Users upload/edit `.md` files for their training data.
3. **Hero Section Update:** Hermes must ensure the video asset is correctly embedded in the main landing page.

## Auto-QA Protocol
1. **Video Test:** Is the video autoplaying, muted, and looped in the Hero section?
2. **Responsive Test:** Does the video scale correctly on mobile (horizontal layout)?
3. **Funnel Test:** Is the "Buy Now" CTA visible without scrolling past the video?
4. **Auth Test:** Can users login with Google?
5. **RAG Test:** Does Hermes reference uploaded Markdown files?