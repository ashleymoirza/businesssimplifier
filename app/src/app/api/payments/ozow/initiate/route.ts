import { NextRequest } from "next/server"
import { prisma } from "@/lib/prisma"
import { PACKAGES, PackageKey } from "@/lib/packages"
import crypto from "crypto"

export const dynamic = "force-dynamic"

export async function POST(req: NextRequest) {
  const { email, packageType } = (await req.json()) as {
    email: string
    packageType: PackageKey
  }

  if (!email || !PACKAGES[packageType]) {
    return Response.json({ error: "Invalid request" }, { status: 400 })
  }

  const pkg = PACKAGES[packageType]
  const isSandbox = process.env.OZOW_SANDBOX === "true"
  const siteRef = `BS-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`

  // Create order
  const order = await prisma.order.create({
    data: {
      email,
      packageType,
      amount: pkg.price,
      status: "PENDING",
    },
  })

  // Build Ozow payment URL
  const merchantId = process.env.OZOW_MERCHANT_ID || "sandbox-merchant"
  const hashKey = process.env.OZOW_HASH_KEY || "sandbox-hash-key"
  const baseUrl = isSandbox
    ? "https://pay.sandbox.ozow.com"
    : "https://pay.ozow.com"

  const input = `${siteRef}${merchantId}${pkg.price}${hashKey}`
  const hash = crypto.createHash("sha512").update(input).digest("hex")

  const returnUrl = `${req.nextUrl.origin}/api/payments/ozow/callback?orderId=${order.id}`
  const notifyUrl = returnUrl

  const paymentUrl = `${baseUrl}?SiteCode=${siteRef}&CountryCode=ZA&CurrencyCode=ZAR&Amount=${pkg.price}&TransactionReference=${order.id}&BankReference=${order.id}&HashCheck=${hash}&isTest=${isSandbox}&ReturnUrl=${encodeURIComponent(returnUrl)}&NotifyUrl=${encodeURIComponent(notifyUrl)}&Customer=${encodeURIComponent(email)}`

  return Response.json({ orderId: order.id, paymentUrl })
}