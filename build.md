# build.md — Code Implementation Guide

## Step 1: Create Video Hero Component
Create `src/components/VideoHero.tsx`:

```tsx
export default function VideoHero() {
  return (
    <section className="relative w-full h-[600px] bg-black overflow-hidden">
      {/* Video Background */}
      <video
        autoPlay
        muted
        loop
        playsInline
        className="absolute top-0 left-0 w-full h-full object-cover opacity-60"
        poster="/images/video-poster.jpg" // Optional fallback image
      >
        <source src="/videos/build-demo.mp4" type="video/mp4" />
        Your browser does not support the video tag.
      </video>

      {/* Overlay Content */}
      <div className="absolute top-0 left-0 w-full h-full flex flex-col items-center justify-center text-white p-4">
        <h1 className="text-4xl md:text-6xl font-bold mb-4 text-center">
          Simplify Your Business With AI.
          <br />
          One Payment. Lifetime Access.
        </h1>
        <p className="text-xl md:text-2xl mb-8 text-center max-w-2xl">
          Stop paying monthly subscriptions. Get a complete, tested, production-ready AI automation setup delivered as a digital product.
        </p>
        <div className="flex gap-4">
          <a href="/#packages" className="px-8 py-3 bg-teal-600 hover:bg-teal-700 text-white rounded-full font-semibold transition">
            View Packages
          </a>
          <a href="/consultation" className="px-8 py-3 border-2 border-white hover:bg-white hover:text-black text-white rounded-full font-semibold transition">
            Free Consultation
          </a>
        </div>
      </div>
    </section>
  )
}

Step 2: Update Landing Page
Update src/app/page.tsx to use the new Hero:

import VideoHero from "@/components/VideoHero"
import PackagesSection from "@/components/PackagesSection"
import HowItWorks from "@/components/HowItWorks"

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-50">
      {/* Video First Hero Section */}
      <VideoHero />
      
      {/* Funnel Continuation */}
      <HowItWorks />
      <PackagesSection />
      {/* FAQ Section */}
    </main>
  )
}

Step 3: Add Video Asset

Ensure the video file is placed in public/videos/build-demo.mp4.

Step 4: Update Prisma Schema (if not done)

Ensure MarkdownFile model exists in prisma/schema.prisma:

model User {
  id            String    @id @default(cuid())
  email         String    @unique
  name          String?
  image         String?
  role          String    @default("USER")
  orders        Order[]
  markdownFiles MarkdownFile[]
  createdAt     DateTime  @default(now())
}

model MarkdownFile {
  id        String   @id @default(cuid())
  userId    String
  user      User     @relation(fields: [userId], references: [id])
  filename  String
  content   String
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}

model Order {
  id            String   @id @default(cuid())
  userId        String
  user          User     @relation(fields: [userId], references: [id])
  packageType   String   // "STARTER", "PRO", "ENTERPRISE"
  status        String   // "PENDING", "PAID", "FAILED"
  ozowTransactionId String?
  createdAt     DateTime @default(now())
}

Run: npx prisma migrate dev --name init-auth-files

Step 5: Configure NextAuth (Google OAuth)

Ensure src/lib/auth.ts is configured with Google Provider.

Step 6: Create Markdown Upload API

Create src/app/api/files/upload/route.ts to handle user uploads to /var/www/businesssimplifier/docs/training/{userId}/.

Step 7: Update Chat API with RAG

Update src/app/api/chat/route.ts to retrieve context from user's Markdown files and use the "Hermes Teacher" system prompt.

Step 8: Deploy

Push changes to GitHub.

SSH into VPS: ssh root@102.202.194.37

cd /var/www/businesssimplifier && git pull

npm install && npm run build

docker compose up -d
