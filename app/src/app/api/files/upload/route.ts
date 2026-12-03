import { NextResponse } from "next/server"
import { prisma } from "@/lib/prisma"
import formidable from "formidable"
import fs from "fs"
import path from "path"

export const config = {
  api: { bodyParser: false },
}

export async function POST(request: Request) {
  const form = new formidable.IncomingForm()
  form.uploadDir = path.join(process.cwd(), "public", "uploads", "training")
  form.keepExtensions = true

  const fields = await new Promise((resolve, reject) => {
    form.parse(request, (err, fields, files) => {
      if (err) reject(err)
      else resolve({ fields, files })
    })
  })

  try {
    const file = fields.files[0]
    if (!file) {
      return NextResponse.json({ error: "No file uploaded" }, { status: 400 })
    }

    const originalName = fields.originalName?.[0] || "unknown"
    const userId = fields.userId?.[0] || "anonymous"
    
    const trainingDir = path.join(form.uploadDir, userId)
    if (!fs.existsSync(trainingDir)) {
      fs.mkdirSync(trainingDir, { recursive: true })
    }

    const fileName = `${Date.now()}-${originalName}`
    const destPath = path.join(trainingDir, fileName)
    
    // Copy uploaded file to training directory
    const readStream = fs.createReadStream(file.filepath)
    const writeStream = fs.createWriteStream(destPath)
    readStream.pipe(writeStream)

    await new Promise((resolve, reject) => {
      writeStream.on("finish", resolve)
      writeStream.on("error", reject)
    })

    // Save file record to database
    const markdownFile = await prisma.markdownFile.create({
      data: {
        filename: originalName,
        content: "", // Content would be loaded separately or via editor
        userId: userId,
      },
    })

    return NextResponse.json({
      success: true,
      filePath: `/uploads/training/${userId}/${fileName}`,
      markdownFileId: markdownFile.id,
    })
  } catch (error) {
    console.error("Upload error:", error)
    return NextResponse.json({ error: "Upload failed" }, { status: 500 })
  }
}
