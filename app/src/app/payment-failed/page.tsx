"use client"

import { useSearchParams } from "next/navigation"
import { Suspense } from "react"

function FailedContent() {
  const params = useSearchParams()
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="max-w-md text-center">
        <div className="text-5xl mb-4">&#10007;</div>
        <h1 className="text-3xl font-bold mb-4">Payment Failed</h1>
        <p className="text-gray-600 mb-6">
          Your payment could not be processed. Please try again or contact
          support.
        </p>
        <p className="text-sm text-gray-400">
          Reference: {params.get("orderId") || "N/A"}
        </p>
        <a href="/" className="inline-block mt-6 text-blue-600 hover:underline">
          Try Again
        </a>
      </div>
    </div>
  )
}

export default function PaymentFailed() {
  return (
    <Suspense>
      <FailedContent />
    </Suspense>
  )
}