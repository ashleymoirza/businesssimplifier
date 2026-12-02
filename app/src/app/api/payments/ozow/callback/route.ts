import { NextRequest } from "next/server"
import { prisma } from "@/lib/prisma"

export const dynamic = "force-dynamic"

export async function GET(req: NextRequest) {
  const orderId = req.nextUrl.searchParams.get("orderId")
  const status = req.nextUrl.searchParams.get("status") || "complete"

  if (!orderId) {
    return Response.json({ error: "Missing orderId" }, { status: 400 })
  }

  if (status === "complete" || status === "success") {
    await prisma.order.update({
      where: { id: orderId },
      data: {
        status: "PAID",
        paidAt: new Date(),
      },
    })
  } else {
    await prisma.order.update({
      where: { id: orderId },
      data: { status: "FAILED" },
    })
  }

  await prisma.order.findUnique({ where: { id: orderId } })

  // Redirect to thank-you or failure page
  const redirect = status === "complete"
    ? `/thank-you?orderId=${orderId}`
    : `/payment-failed?orderId=${orderId}`

  return Response.redirect(new URL(redirect, req.url))
}