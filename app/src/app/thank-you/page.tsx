"use client"

import { useSearchParams } from "next/navigation"
import { Suspense } from "react"

function ThankYouContent() {
  const params = useSearchParams()
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="max-w-md text-center">
        <div className="text-5xl mb-4">&#10003;</div>
        <h1 className="text-3xl font-bold mb-4">Payment Successful!</h1>
        <p className="text-gray-600 mb-6">
          Thank you for your purchase. Your digital product PDF will be emailed
          to you shortly.
        </p>
        <p className="text-sm text-gray-400">
          Order reference: {params.get("orderId") || "N/A"}
        </p>
        <a
          href="/"
          className="inline-block mt-6 text-blue-600 hover:underline"
        >
          Back to Home
        </a>
      </div>
    </div>
  )
}

export default function ThankYou() {
  return (
    <Suspense>
      <ThankYouContent />
    </Suspense>
  )
}