#!/bin/bash
# build_pdfs.sh — Generate AI package PDFs from markdown training docs
# Run on VPS: ssh root@102.202.194.37 'bash /var/www/businesssimplifier/build_pdfs.sh'
# Requires: python3, pip, reportlab (auto-installed if needed)

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TRAINING_DIR="$SCRIPT_DIR/docs/training"
OUTPUT_DIR="$SCRIPT_DIR/pdfs"

mkdir -p "$OUTPUT_DIR"

echo "=== Business Simplifier PDF Builder ==="

# Install reportlab if not present
python3 -c "import reportlab" 2>/dev/null || {
    echo "Installing reportlab..."
    pip3 install reportlab --break-system-packages -q 2>/dev/null || \
    pip3 install reportlab -q 2>/dev/null || {
        echo "Creating venv for reportlab..."
        python3 -m venv /tmp/bs-pdf-venv
        source /tmp/bs-pdf-venv/bin/activate
        pip install reportlab -q
    }
}

echo "Building PDFs..."

python3 << 'PYEOF'
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, HRFlowable,
)
from reportlab.platypus.tableofcontents import TableOfContents

TRAINING_DIR = os.environ.get("TRAINING_DIR", "docs/training")
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "pdfs")

INK = colors.HexColor("#0A0F1E")
ACCENT = colors.HexColor("#12B76A")
GRAY = colors.HexColor("#5A6478")
LIGHT = colors.HexColor("#F6F8FB")

def make_styles():
    from reportlab.lib.styles import getSampleStyleSheet
    s = getSampleStyleSheet()
    s.add(ParagraphStyle("CoverTitle", fontName="Helvetica-Bold", fontSize=28,
                          textColor=INK, spaceAfter=12, alignment=TA_LEFT))
    s.add(ParagraphStyle("CoverSub", fontName="Helvetica", fontSize=14,
                          textColor=GRAY, spaceAfter=6))
    s.add(ParagraphStyle("CoverPrice", fontName="Helvetica-Bold", fontSize=22,
                          textColor=ACCENT, spaceAfter=24))
    s.add(ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=20,
                          textColor=INK, spaceBefore=24, spaceAfter=12))
    s.add(ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=14,
                          textColor=INK, spaceBefore=16, spaceAfter=8))
    s.add(ParagraphStyle("H3", fontName="Helvetica-Bold", fontSize=12,
                          textColor=INK, spaceBefore=12, spaceAfter=6))
    s.add(ParagraphStyle("Body", fontName="Helvetica", fontSize=10,
                          textColor=INK, spaceAfter=8, alignment=TA_JUSTIFY, leading=14))
    s.add(ParagraphStyle("CodeBlock", fontName="Courier", fontSize=8,
                          textColor=INK, spaceAfter=6, leftIndent=16,
                          backColor=LIGHT, leading=10))
    s.add(ParagraphStyle("BulletItem", fontName="Helvetica", fontSize=10,
                          textColor=INK, spaceAfter=4, leftIndent=20, leading=14))
    s.add(ParagraphStyle("Footer", fontName="Helvetica", fontSize=8,
                          textColor=GRAY, alignment=TA_CENTER))
    return s

def md_to_story(filepath, stiles):
    """Convert a simple markdown file to platypus story elements."""
    story = []
    in_code_block = False

    with open(filepath) as f:
        for line in f:
            line = line.rstrip()

            if line.startswith("```"):
                in_code_block = not in_code_block
                if not in_code_block:
                    story.append(Spacer(1, 4))
                continue

            if in_code_block:
                story.append(Paragraph(line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"),
                                       stiles["CodeBlock"]))
                continue

            if not line:
                story.append(Spacer(1, 4))
                continue

            if line.startswith("# "):
                story.append(Paragraph(line[2:], stiles["H1"]))
            elif line.startswith("## "):
                story.append(Paragraph(line[3:], stiles["H2"]))
            elif line.startswith("### "):
                story.append(Paragraph(line[4:], stiles["H3"]))
            elif line.startswith("- ") or line.startswith("* "):
                story.append(Paragraph("  \u2022  " + line[2:], stiles["BulletItem"]))
            elif line.startswith("**") and ":**" in line:
                # Bold header line
                story.append(Paragraph(line.replace("**", ""), stiles["H3"]))
            else:
                # Replace markdown bold/italic
                txt = line.replace("**", "<b>").replace("**", "</b>")  # naive but works
                story.append(Paragraph(txt, stiles["Body"]))

    return story

def build_pdf(filename, title, subtitle, price, md_file, stiles):
    path = os.path.join(OUTPUT_DIR, filename)
    doc = BaseDocTemplate(
        path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2.5*cm, bottomMargin=2*cm,
        title=title, author="Business Simplifier",
    )
    frame = Frame(2*cm, 2*cm, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])

    story = []

    # Cover
    story.append(Spacer(1, 3*cm))
    story.append(Paragraph(title, stiles["CoverTitle"]))
    story.append(Paragraph(subtitle, stiles["CoverSub"]))
    story.append(Paragraph(price, stiles["CoverPrice"]))
    story.append(HRFlowable(width="100%", color=ACCENT, thickness=2))
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph("businesssimplifier.co.za  |  hello@businesssimplifier.co.za",
                           stiles["Footer"]))
    story.append(PageBreak())

    # Content from markdown file
    if os.path.exists(md_file):
        story.extend(md_to_story(md_file, stiles))
    else:
        story.append(Paragraph(f"Source file not found: {md_file}", stiles["Body"]))

    doc.build(story)
    print(f"  Built: {filename}  ({os.path.getsize(path):,} bytes)")

stiles = make_styles()

build_pdf(
    "Package_1_Starter.pdf",
    "AI Automation Setup Guide",
    "Complete VPS + Docker + Ollama installation &amp; configuration",
    "R2,500 \u2014  One-time Purchase",
    os.path.join(TRAINING_DIR, "package_starter.md"),
    stiles
)

build_pdf(
    "Package_2_Pro.pdf",
    "Advanced Prompt Engineering & Context Management",
    "Battle-tested AI prompt templates for real business use",
    "R7,500 \u2014  One-time Purchase",
    os.path.join(TRAINING_DIR, "package_pro.md"),
    stiles
)

build_pdf(
    "Package_3_Enterprise.pdf",
    "Enterprise AI System \u2014  Testing & Production Deployment",
    "Complete testing frameworks, CI/CD, and monitoring for production AI",
    "R25,000 \u2014  One-time Purchase",
    os.path.join(TRAINING_DIR, "package_enterprise.md"),
    stiles
)

print("\nDone! PDFs in", OUTPUT_DIR)
PYEOF

echo "=== All PDFs built ==="
ls -lh "$OUTPUT_DIR"/Package_*.pdf 2>/dev/null || echo "No PDFs generated"