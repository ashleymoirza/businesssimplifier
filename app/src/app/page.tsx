"use client"

import { useState } from "react"
import toast, { Toaster } from "react-hot-toast"

const packages = [
  {
    id: "STARTER",
    name: "Starter",
    price: "R2,500",
    desc: "Complete AI setup guide & documentation. Get your own Ollama chatbot running on your VPS with step-by-step instructions.",
    features: [
      "VPS + Docker + Nginx setup guide",
      "Ollama model installation & configuration",
      "Basic prompt templates",
      "Terminal workflow documentation",
      "Troubleshooting checklist",
      "PDF delivery — lifetime access",
    ],
    highlight: false,
  },
  {
    id: "PRO",
    name: "Pro",
    price: "R7,500",
    desc: "Advanced prompt engineering & context management. Everything in Starter plus battle-tested AI prompt templates for real business use.",
    features: [
      "Everything in Starter",
      "Advanced prompt engineering templates",
      "Context window optimization strategies",
      "Multi-turn conversation design patterns",
      "Domain-specific prompt libraries",
      "Performance benchmarking guide",
    ],
    highlight: true,
  },
  {
    id: "ENTERPRISE",
    name: "Enterprise",
    price: "R25,000",
    desc: "Full production-ready AI system with testing frameworks, CI/CD, and monitoring. Deploy AI with confidence.",
    features: [
      "Everything in Starter + Pro",
      "Automated testing frameworks",
      "CI/CD pipeline setup",
      "Load testing & performance monitoring",
      "Security audit checklist",
      "Production deployment sign-off",
    ],
    highlight: false,
  },
]

export default function Home() {
  const [checkingOut, setCheckingOut] = useState<string | null>(null)
  const [email, setEmail] = useState("")

  const handleBuy = async (pkgId: string) => {
    if (!email) {
      toast.error("Please enter your email address first")
      return
    }
    if (!email.includes("@")) {
      toast.error("Please enter a valid email address")
      return
    }

    setCheckingOut(pkgId)
    try {
      const res = await fetch("/api/payments/ozow/initiate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, packageType: pkgId }),
      })
      const data = await res.json()
      if (data.paymentUrl) {
        window.location.href = data.paymentUrl
      } else {
        toast.error("Payment initiation failed. Please try again.")
      }
    } catch {
      toast.error("Network error. Please try again.")
    } finally {
      setCheckingOut(null)
    }
  }

  return (
    <main className="min-h-screen">
      <Toaster position="top-center" />

      {/* Hero */}
      <section className="py-20 px-4 text-center bg-gradient-to-b from-blue-600 to-blue-800 text-white">
        <h1 className="text-4xl md:text-5xl font-bold mb-4">
          Simplify Your Business With AI
        </h1>
        <p className="text-xl text-blue-100 mb-2">
          One Payment. Lifetime Access.
        </p>
        <p className="text-lg text-blue-200 max-w-2xl mx-auto mb-8">
          Pre-configured AI automation packages. Deploy your own AI
          infrastructure with our proven tech stack — VPS, Hermes, ISPConfig,
          and Ollama.
        </p>
        <a
          href="#packages"
          className="inline-block bg-white text-blue-700 px-8 py-3 rounded-lg font-semibold hover:bg-blue-50 transition"
        >
          View Packages
        </a>
      </section>

      {/* Email input */}
      <section className="py-6 px-4 bg-blue-50 border-b border-blue-100">
        <div className="max-w-md mx-auto">
          <input
            type="email"
            placeholder="Your email address"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="w-full px-4 py-2 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
      </section>

      {/* Packages */}
      <section id="packages" className="py-16 px-4 max-w-6xl mx-auto">
        <h2 className="text-3xl font-bold text-center mb-12">
          Choose Your AI Package
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          {packages.map((pkg) => (
            <div
              key={pkg.id}
              className={`rounded-2xl border-2 p-8 flex flex-col ${
                pkg.highlight
                  ? "border-blue-500 shadow-xl ring-2 ring-blue-200"
                  : "border-gray-200 shadow-sm"
              }`}
            >
              {pkg.highlight && (
                <span className="bg-blue-500 text-white text-xs font-bold px-3 py-1 rounded-full self-start mb-4">
                  RECOMMENDED
                </span>
              )}
              <h3 className="text-xl font-bold mb-1">{pkg.name}</h3>
              <p className="text-3xl font-extrabold text-blue-600 mb-4">
                {pkg.price}
                <span className="text-sm text-gray-400 font-normal">
                  {" "}
                  once-off
                </span>
              </p>
              <p className="text-gray-600 mb-6">{pkg.desc}</p>
              <ul className="space-y-2 mb-8 flex-1">
                {pkg.features.map((f) => (
                  <li key={f} className="flex items-start gap-2 text-sm">
                    <span className="text-green-500 mt-0.5">&#10003;</span>
                    {f}
                  </li>
                ))}
              </ul>
              <button
                onClick={() => handleBuy(pkg.id)}
                disabled={checkingOut === pkg.id}
                className={`w-full py-3 rounded-lg font-semibold transition ${
                  pkg.highlight
                    ? "bg-blue-600 text-white hover:bg-blue-700"
                    : "bg-gray-800 text-white hover:bg-gray-900"
                } disabled:opacity-50`}
              >
                {checkingOut === pkg.id ? "Redirecting..." : `Buy ${pkg.name}`}
              </button>
            </div>
          ))}
        </div>
      </section>

      {/* Tech Stack */}
      <section className="py-16 px-4 bg-gray-100">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-2xl font-bold mb-4">Proven Tech Stack</h2>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-4 text-sm">
            {["Ubuntu VPS", "Docker", "Nginx", "Ollama", "Hermes"].map(
              (tech) => (
                <div key={tech} className="bg-white rounded-lg p-4 font-medium">
                  {tech}
                </div>
              )
            )}
          </div>
        </div>
      </section>

      {/* Upsell */}
      <section className="py-16 px-4 max-w-3xl mx-auto text-center">
        <h2 className="text-2xl font-bold mb-4">
          Need It Done For You?
        </h2>
        <p className="text-gray-600 mb-6">
          Our custom implementation services handle everything — from setup to
          deployment. AI Chatbot Development from R7,500. Full AI Integration up
          to R150,000.
        </p>
        <a
          href="https://businesssimplifier.co.za"
          className="inline-block border-2 border-blue-600 text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-blue-50 transition"
        >
          Book a Free Consultation
        </a>
      </section>

      {/* Footer */}
      <footer className="py-8 px-4 bg-gray-900 text-gray-400 text-center text-sm">
        <p>Business Simplifier — AI Automation Digital Products</p>
        <p className="mt-1">
          hello@businesssimplifier.co.za
        </p>
      </footer>
    </main>
  )
}