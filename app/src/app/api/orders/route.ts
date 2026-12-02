import { prisma } from "@/lib/prisma"

export const dynamic = "force-dynamic"

export async function GET(req: Request) {
  const url = new URL(req.url)
  const orderId = url.searchParams.get("orderId")

  if (!orderId) {
    return Response.json({ error: "Missing orderId" }, { status: 400 })
  }

  const order = await prisma.order.findUnique({ where: { id: orderId } })
  if (!order) {
    return Response.json({ error: "Order not found" }, { status: 404 })
  }

  return Response.json(order)
}