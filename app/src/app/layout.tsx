import type { Metadata } from "next"
import "./globals.css"

export const metadata: Metadata = {
  title: "Business Simplifier — AI Automation Packages",
  description:
    "Pre-configured AI automation packages for South African businesses. One-time purchase. Lifetime access. Deploy your own AI infrastructure.",
  openGraph: {
    title: "Business Simplifier — AI Automation Packages",
    description:
      "Simplify your business with AI. One payment. Lifetime access.",
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="antialiased bg-gray-50 text-gray-900">
        {children}
      </body>
    </html>
  )
}