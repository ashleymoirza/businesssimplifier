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
