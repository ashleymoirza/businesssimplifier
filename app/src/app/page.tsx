"use client"

import { useState } from "react"
import toast, { Toaster } from "react-hot-toast"

const packages = [
  {
    id: "STARTER",
    name: "Starter",
    price: "R2,500",
    tagline: "DIY AI Setup — Everything You Need to Get Started",
    desc: "Complete PDF guide documenting the full tech stack. Step-by-step instructions to deploy your own AI infrastructure on a VPS.",
    features: [
      "VPS + Docker + Nginx + Ollama setup guide",
      "ISPConfig hosting control panel installation",
      "Configuration templates (Nginx, Docker Compose, .env)",
      "Terminal workflow documentation",
      "Basic AI prompt structure & templates",
      "Troubleshooting checklist (8 common issues)",
      "PDF delivery — lifetime access, no subscription",
    ],
    who: "Tech-savvy business owners who want to DIY their AI setup.",
    upsell: "Ready for advanced AI? Upgrade to Pro for prompt engineering.",
    highlight: false,
  },
  {
    id: "PRO",
    name: "Pro",
    price: "R7,500",
    tagline: "Advanced AI — Production-Ready Prompts",
    desc: "Everything in Starter plus battle-tested prompt engineering templates, context optimisation strategies, and domain-specific libraries.",
    features: [
      "Everything in Starter",
      "Advanced prompt engineering templates",
      "Context window optimisation (32K token strategies)",
      "Multi-turn conversation design patterns",
      "Domain-specific prompt libraries (6 industries)",
      "System prompt templates (4 AI personas)",
      "Few-shot examples & prompt chaining",
      "Performance benchmarking guide",
    ],
    who: "Businesses that want reliable, consistent AI output quality.",
    upsell: "Need testing & monitoring? Enterprise has you covered.",
    highlight: true,
  },
  {
    id: "ENTERPRISE",
    name: "Enterprise",
    price: "R25,000",
    tagline: "Production AI — Tested, Monitored, Deployable",
    desc: "Full production-grade system with automated testing frameworks, CI/CD pipelines, load testing, and QA sign-off.",
    features: [
      "Everything in Starter + Pro",
      "Automated AI output testing frameworks",
      "CI/CD pipeline (GitHub Actions)",
      "Regression testing protocols",
      "Load testing & performance monitoring",
      "Integration testing (Hermes + ISPConfig + Ollama)",
      "Security audit & hardening checklist",
      "Production QA sign-off document",
    ],
    who: "Teams deploying AI with confidence — compliance, audit, scale.",
    upsell: "Want us to build it? Full AI Integration from R50,000.",
    highlight: false,
  },
]

const faqs = [
  { q: "What do I get after purchase?", a: "A PDF guide delivered to your email with step-by-step setup instructions, configuration templates, and troubleshooting. Access to the AI dashboard where you can prompt our system to help you build." },
  { q: "Do I need technical skills?", a: "For Starter, basic Linux command-line knowledge helps. Pro and Enterprise assume you have the setup running. Zero technical skills? Our custom implementation services handle everything." },
  { q: "Are there monthly fees?", a: "No. All packages are one-time purchases. The only ongoing cost is your own VPS hosting (R100–R500/month)." },
  { q: "Can I upgrade later?", a: "Yes. Contact us and we credit your previous purchase toward the higher-tier package." },
  { q: "How do I use the AI dashboard?", a: "After purchase, log in at /dashboard. Type what you want to build — the AI references your package's training docs to give you accurate, context-aware guidance." },
]

export default function Home() {
  const [checkingOut, setCheckingOut] = useState<string | null>(null)
  const [email, setEmail] = useState("")
  const [openFaq, setOpenFaq] = useState<number | null>(null)

  const handleBuy = async (pkgId: string) => {
    if (!email) { toast.error("Please enter your email address first"); return }
    if (!email.includes("@")) { toast.error("Please enter a valid email address"); return }
    setCheckingOut(pkgId)
    try {
      const res = await fetch("/api/payments/ozow/initiate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, packageType: pkgId }),
      })
      const data = await res.json()
      if (data.paymentUrl) { window.location.href = data.paymentUrl }
      else { toast.error("Payment initiation failed. Please try again.") }
    } catch { toast.error("Network error. Please try again.") }
    finally { setCheckingOut(null) }
  }

  return (
    <main className="min-h-screen bg-white">
      <Toaster position="top-center" />

      {/* Nav */}
      <nav className="sticky top-0 bg-white/95 backdrop-blur border-b z-50">
        <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
          <span className="font-bold text-lg text-gray-900">Business<span className="text-blue-600">Simplifier</span></span>
          <div className="flex gap-6 text-sm font-medium">
            <a href="#packages" className="text-gray-600 hover:text-blue-600">Packages</a>
            <a href="#how-it-works" className="text-gray-600 hover:text-blue-600">How It Works</a>
            <a href="#faq" className="text-gray-600 hover:text-blue-600">FAQ</a>
            <a href="/dashboard" className="text-blue-600 hover:text-blue-700">Dashboard</a>
          </div>
        </div>
      </nav>

      {/* Hero with Video */}
      <section className="relative overflow-hidden bg-gradient-to-br from-gray-900 via-blue-950 to-gray-900 text-white">
        <div className="absolute inset-0 opacity-20">
          <video autoPlay muted loop playsInline className="w-full h-full object-cover"
            poster="/video-poster.jpg">
            <source src="/videos/hero.mp4" type="video/mp4" />
          </video>
        </div>
        <div className="relative max-w-4xl mx-auto px-4 py-24 text-center">
          <span className="inline-block px-4 py-1.5 rounded-full bg-blue-500/20 text-blue-200 text-sm font-medium mb-6 backdrop-blur">
            South African AI Automation — One Payment. Lifetime Access.
          </span>
          <h1 className="text-4xl md:text-6xl font-extrabold mb-4 leading-tight">
            Simplify Your Business<br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400">
              With AI.
            </span>
          </h1>
          <p className="text-lg text-blue-100 max-w-2xl mx-auto mb-8">
            Pre-configured AI automation packages. Deploy your own infrastructure with our proven tech stack — VPS, Docker, Hermes, ISPConfig, and Ollama. Built for South African businesses.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a href="#packages" className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl font-semibold text-lg transition">
              View Packages
            </a>
            <a href="#how-it-works" className="border-2 border-white/30 hover:border-white/60 text-white px-8 py-4 rounded-xl font-semibold text-lg transition">
              How It Works
            </a>
          </div>
        </div>
      </section>

      {/* Email + Quick CTA */}
      <section className="py-5 px-4 bg-blue-600 text-white">
        <div className="max-w-2xl mx-auto flex flex-col sm:flex-row items-center gap-3">
          <span className="text-sm font-medium whitespace-nowrap">Enter your email to get started:</span>
          <input type="email" placeholder="you@company.co.za" value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="flex-1 px-4 py-2.5 rounded-lg text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-white text-sm" />
          <a href="#packages" className="bg-white text-blue-600 px-6 py-2.5 rounded-lg font-semibold text-sm hover:bg-blue-50 transition whitespace-nowrap">
            See Packages ↓
          </a>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="py-20 px-4 max-w-5xl mx-auto">
        <h2 className="text-3xl font-bold text-center mb-12">How It Works</h2>
        <div className="grid md:grid-cols-4 gap-6">
          {[
            { step: "1", title: "Choose Package", desc: "Pick Starter, Pro, or Enterprise based on your needs." },
            { step: "2", title: "Pay Once", desc: "One-time payment via Ozow. No subscriptions, ever." },
            { step: "3", title: "Get PDF + Dashboard", desc: "Download your setup guide. Access the AI dashboard." },
            { step: "4", title: "Deploy & Automate", desc: "Follow the guide or prompt the AI to build it for you." },
          ].map((s) => (
            <div key={s.step} className="text-center">
              <div className="inline-flex items-center justify-center w-12 h-12 rounded-full bg-blue-100 text-blue-600 font-bold text-xl mb-4">{s.step}</div>
              <h3 className="font-bold mb-2">{s.title}</h3>
              <p className="text-sm text-gray-600">{s.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Packages */}
      <section id="packages" className="py-16 px-4 max-w-6xl mx-auto bg-gray-50">
        <h2 className="text-3xl font-bold text-center mb-4">Choose Your AI Package</h2>
        <p className="text-center text-gray-500 mb-12 max-w-xl mx-auto">One-time purchase. No monthly fees. Everything you need to deploy, prompt, and scale AI.</p>
        <div className="grid md:grid-cols-3 gap-8">
          {packages.map((pkg) => (
            <div key={pkg.id} className={`rounded-2xl border-2 p-8 flex flex-col bg-white ${pkg.highlight ? "border-blue-500 shadow-xl ring-2 ring-blue-200" : "border-gray-200 shadow-sm"}`}>
              {pkg.highlight && <span className="bg-blue-500 text-white text-xs font-bold px-3 py-1 rounded-full self-start mb-4">BEST VALUE</span>}
              <h3 className="text-xl font-bold mb-1">{pkg.name}</h3>
              <p className="text-3xl font-extrabold text-blue-600 mb-1">{pkg.price}<span className="text-sm text-gray-400 font-normal"> once-off</span></p>
              <p className="text-xs text-gray-400 mb-4">{pkg.tagline}</p>
              <p className="text-sm text-gray-600 mb-6">{pkg.desc}</p>
              <ul className="space-y-2 mb-4 flex-1">
                {pkg.features.map((f) => (
                  <li key={f} className="flex items-start gap-2 text-sm"><span className="text-green-500 mt-0.5">&#10003;</span>{f}</li>
                ))}
              </ul>
              <p className="text-xs text-gray-400 italic mb-4">{pkg.upsell}</p>
              <button onClick={() => handleBuy(pkg.id)} disabled={checkingOut === pkg.id}
                className={`w-full py-3 rounded-lg font-semibold transition ${pkg.highlight ? "bg-blue-600 text-white hover:bg-blue-700" : "bg-gray-800 text-white hover:bg-gray-900"} disabled:opacity-50`}>
                {checkingOut === pkg.id ? "Redirecting to Ozow..." : `Buy ${pkg.name} — ${pkg.price}`}
              </button>
            </div>
          ))}
        </div>
      </section>

      {/* Tech Stack */}
      <section className="py-16 px-4 max-w-4xl mx-auto text-center">
        <h2 className="text-2xl font-bold mb-2">Proven Tech Stack</h2>
        <p className="text-gray-500 mb-8 text-sm">The same infrastructure we use to power our own AI operations.</p>
        <div className="grid grid-cols-2 md:grid-cols-6 gap-3 text-sm">
          {["Ubuntu VPS", "Docker", "Nginx", "Ollama", "Hermes", "ISPConfig"].map((tech) => (
            <div key={tech} className="bg-gray-100 rounded-xl p-4 font-medium text-gray-700 hover:bg-blue-50 hover:text-blue-700 transition cursor-default">{tech}</div>
          ))}
        </div>
      </section>

      {/* Promo Video */}
      <section className="py-16 px-4 bg-gray-900 text-white">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl font-bold mb-4">See How It Works</h2>
          <p className="text-gray-400 mb-8">Watch our demo — from purchase to deployed AI infrastructure in minutes.</p>
          <div className="rounded-2xl overflow-hidden shadow-2xl">
            <video controls poster="/video-poster.jpg" className="w-full aspect-video"
              preload="metadata">
              <source src="/videos/hero.mp4" type="video/mp4" />
              Your browser does not support video.
            </video>
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section id="faq" className="py-20 px-4 max-w-2xl mx-auto">
        <h2 className="text-3xl font-bold text-center mb-12">Frequently Asked Questions</h2>
        <div className="space-y-3">
          {faqs.map((faq, i) => (
            <div key={i} className="border border-gray-200 rounded-xl overflow-hidden">
              <button onClick={() => setOpenFaq(openFaq === i ? null : i)}
                className="w-full text-left px-6 py-4 font-medium flex justify-between items-center hover:bg-gray-50 transition">
                {faq.q}
                <span className={`transform transition ${openFaq === i ? "rotate-180" : ""}`}>&#9660;</span>
              </button>
              {openFaq === i && <div className="px-6 pb-4 text-gray-600 text-sm">{faq.a}</div>}
            </div>
          ))}
        </div>
      </section>

      {/* Upsell CTA */}
      <section className="py-20 px-4 bg-gradient-to-r from-blue-600 to-blue-800 text-white text-center">
        <h2 className="text-3xl font-bold mb-4">Need It Done For You?</h2>
        <p className="text-blue-100 max-w-xl mx-auto mb-8 text-lg">
          Our custom implementation services handle everything — from setup to deployment. AI Chatbot Development from R7,500. Full AI Integration up to R150,000.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <a href="/dashboard" className="bg-white text-blue-700 px-8 py-4 rounded-xl font-semibold text-lg hover:bg-blue-50 transition">
            Try the AI Dashboard
          </a>
          <a href="mailto:hello@businesssimplifier.co.za" className="border-2 border-white/40 text-white px-8 py-4 rounded-xl font-semibold text-lg hover:border-white/80 transition">
            Book a Free Consultation
          </a>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 px-4 bg-gray-900 text-gray-400">
        <div className="max-w-5xl mx-auto grid md:grid-cols-3 gap-8 text-sm">
          <div>
            <h4 className="text-white font-bold mb-3">Business Simplifier</h4>
            <p>AI Automation Digital Products. Built in South Africa.</p>
            <p className="mt-2">hello@businesssimplifier.co.za</p>
          </div>
          <div>
            <h4 className="text-white font-bold mb-3">Packages</h4>
            <a href="#packages" className="block hover:text-white transition">Starter — R2,500</a>
            <a href="#packages" className="block hover:text-white transition">Pro — R7,500</a>
            <a href="#packages" className="block hover:text-white transition">Enterprise — R25,000</a>
          </div>
          <div>
            <h4 className="text-white font-bold mb-3">Links</h4>
            <a href="/dashboard" className="block hover:text-white transition">AI Dashboard</a>
            <a href="#faq" className="block hover:text-white transition">FAQ</a>
            <a href="#how-it-works" className="block hover:text-white transition">How It Works</a>
          </div>
        </div>
        <div className="text-center mt-8 pt-8 border-t border-gray-800 text-xs">
          &copy; {new Date().getFullYear()} Business Simplifier. All rights reserved.
        </div>
      </footer>
    </main>
  )
}