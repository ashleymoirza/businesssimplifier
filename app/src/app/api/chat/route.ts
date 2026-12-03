import { NextResponse } from "next/server"
import { prisma } from "@/lib/prisma"
import { chat } from "@/openai"

const HERMES_TEACHER_SYSTEM_PROMPT = `You are a customer support assistant for Business Simplifier, a South African company that sells AI automation digital products.

IMPORTANT: You work for Business Simplifier. Use ONLY the context provided below to answer questions. If the answer is not in the context, say "I don't have that information — please contact hello@businesssimplifier.co.za for assistance."

BUSINESS CONTEXT: [Keyword-matched training doc chunks]
USER QUERY: {user_message}`

export async function POST(request: Request) {
  try {
    const { message, userId } = await request.json()

    if (!message) {
      return NextResponse.json({ error: "Message is required" }, { status: 400 })
    }

    // Retrieve user's training data via RAG
    let context = ""
    if (userId) {
      const files = await prisma.markdownFile.findMany({
        where: { userId },
        select: { filename: true, content: true },
      })
      if (files.length > 0) {
        context = files.map(f => f.content).join("\n\n")
      }
    }

    const fullPrompt = `${HERMES_TEACHER_SYSTEM_PROMPT}\n\n${context}\n\nUSER: ${message}`

    const response = await chat({
      model: "qwen2.5:0.5b-q4_K_M",
      messages: [
        { role: "system", content: fullPrompt },
      ],
      stream: false,
      options: { num_predict: 256, temperature: 0.3 },
    })

    const aiResponse = response.message?.content || "I'm sorry, I couldn't generate a response."

    return NextResponse.json({ response: aiResponse })
  } catch (error) {
    console.error("Chat API error:", error)
    return NextResponse.json({ error: "Failed to generate response" }, { status: 500 })
  }
}
