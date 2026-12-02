export const dynamic = "force-dynamic"

export async function POST(req: Request) {
  try {
    const { prompt, context } = (await req.json()) as {
      prompt: string
      context?: string
    }

    const ollamaUrl = process.env.OLLAMA_URL || "http://localhost:11434"

    const systemPrompt = `You are a helpful assistant for Business Simplifier, a South African company that sells AI automation digital products.

Context about our products:
${context || ""}

Answer the user's question helpfully and concisely. If asked about pricing:
- Starter Package: R2,500 (one-time) — AI setup guide & documentation
- Pro Package: R7,500 (one-time) — Advanced prompt engineering & context management
- Enterprise Package: R25,000 (one-time) — Full system with testing frameworks

We also offer custom implementation services from R7,500 to R150,000.`

    const response = await fetch(`${ollamaUrl}/api/generate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "qwen2.5:0.5b",
        prompt: `${systemPrompt}\n\nUser: ${prompt}\nAssistant:`,
        stream: false,
        options: { num_predict: 512 },
      }),
    })

    const data = await response.json()
    return Response.json({ response: data.response })
  } catch (err) {
    return Response.json(
      { error: "AI service unavailable", detail: String(err) },
      { status: 503 }
    )
  }
}