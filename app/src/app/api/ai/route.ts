import { findRelevantDocs } from "@/lib/training-data"

export const dynamic = "force-dynamic"

export async function POST(req: Request) {
  try {
    const { prompt } = (await req.json()) as { prompt: string }

    const ollamaUrl = process.env.OLLAMA_URL || "http://localhost:11434"

    // RAG: find relevant training docs based on the query
    const relevantDocs = findRelevantDocs(prompt)
    const ragContext = relevantDocs
      .map((d) => `[${d.title}]\n${d.content}`)
      .join("\n\n---\n\n")

    const systemPrompt = `You are a customer support assistant for Business Simplifier, a South African company that sells AI automation digital products.

IMPORTANT: You work for Business Simplifier. Use ONLY the context provided below to answer questions. If the answer is not in the context, say "I don't have that information — please contact hello@businesssimplifier.co.za for assistance."

BUSINESS CONTEXT:
${ragContext}`

    // Use /api/chat (conversation endpoint) with system message
    const response = await fetch(`${ollamaUrl}/api/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "qwen2.5:0.5b",
        messages: [
          { role: "system", content: systemPrompt },
          { role: "user", content: prompt },
        ],
        stream: false,
        options: { num_predict: 256, temperature: 0.3 },
      }),
    })

    const data = await response.json()
    return Response.json({ response: data.message?.content || "" })
  } catch (err) {
    return Response.json(
      { error: "AI service unavailable", detail: String(err) },
      { status: 503 }
    )
  }
}