#!/usr/bin/env python3
"""
Build the BusinessSimplifier growth-pack PDFs.

Produces four branded, print-ready PDFs:
  01 - Outreach Plan.pdf
  02 - Pricing & Packages.pdf
  03 - Objection Handling Playbook.pdf
  04 - Lead Engine - How It Works.pdf

Run:  python3 build_pdfs.py
Output: writes into ./pdfs (created next to this script).
"""

import os
import textwrap
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, ListFlowable, ListItem, PageBreak, KeepTogether, HRFlowable,
)

# --------------------------------------------------------------------------- #
# Brand
# --------------------------------------------------------------------------- #
INK       = colors.HexColor("#0A0F1E")
INK2      = colors.HexColor("#131A2E")
INK3      = colors.HexColor("#1E2740")
MUTED     = colors.HexColor("#5A6478")
MUTED2    = colors.HexColor("#8A93A6")
ACCENT    = colors.HexColor("#12B76A")
ACCENT_D  = colors.HexColor("#0E9F5B")
ACCENT_S  = colors.HexColor("#E7F7EF")
LINE      = colors.HexColor("#E6EAF2")
PAPER2    = colors.HexColor("#F6F8FB")
WHITE     = colors.white

BRAND = "BusinessSimplifier"
TAGLINE = "Lead generation & automation for South African small businesses"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pdfs")

# --------------------------------------------------------------------------- #
# Styles
# --------------------------------------------------------------------------- #
def styles():
    s = {}
    s["cover_brand"] = ParagraphStyle("cb", fontName="Helvetica-Bold", fontSize=15,
                                      textColor=WHITE, leading=18)
    s["cover_tag"] = ParagraphStyle("ct", fontName="Helvetica", fontSize=10.5,
                                    textColor=colors.HexColor("#9FB0C9"), leading=15)
    s["cover_kicker"] = ParagraphStyle("ck", fontName="Helvetica-Bold", fontSize=11,
                                       textColor=ACCENT, leading=14, spaceAfter=10)
    s["cover_title"] = ParagraphStyle("ctt", fontName="Helvetica-Bold", fontSize=34,
                                      textColor=WHITE, leading=38)
    s["cover_sub"] = ParagraphStyle("cs", fontName="Helvetica", fontSize=13,
                                    textColor=colors.HexColor("#C6D0E0"), leading=19,
                                    spaceBefore=14)
    s["cover_meta"] = ParagraphStyle("cm", fontName="Helvetica", fontSize=10,
                                     textColor=MUTED, leading=15)
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=21,
                             textColor=INK, leading=25, spaceBefore=6, spaceAfter=6)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=14.5,
                             textColor=INK, leading=19, spaceBefore=16, spaceAfter=6)
    s["h3"] = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=11.5,
                             textColor=ACCENT_D, leading=15, spaceBefore=10, spaceAfter=3)
    s["p"] = ParagraphStyle("p", fontName="Helvetica", fontSize=10.4,
                            textColor=INK2, leading=15.4, spaceAfter=7)
    s["lead"] = ParagraphStyle("lead", fontName="Helvetica", fontSize=11.6,
                               textColor=MUTED, leading=17, spaceAfter=10)
    s["bullet"] = ParagraphStyle("b", fontName="Helvetica", fontSize=10.4,
                                 textColor=INK2, leading=15)
    s["callout"] = ParagraphStyle("co", fontName="Helvetica", fontSize=10.3,
                                  textColor=INK2, leading=15)
    s["callout_t"] = ParagraphStyle("cot", fontName="Helvetica-Bold", fontSize=10.6,
                                    textColor=ACCENT_D, leading=14, spaceAfter=3)
    s["quote"] = ParagraphStyle("q", fontName="Helvetica-Oblique", fontSize=11,
                                textColor=INK, leading=16)
    s["cite"] = ParagraphStyle("ci", fontName="Helvetica", fontSize=9.3,
                               textColor=MUTED, leading=13, spaceBefore=6)
    s["th"] = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=9.6,
                             textColor=WHITE, leading=13)
    s["td"] = ParagraphStyle("td", fontName="Helvetica", fontSize=9.6,
                             textColor=INK2, leading=13)
    s["td_b"] = ParagraphStyle("tdb", fontName="Helvetica-Bold", fontSize=9.6,
                               textColor=INK, leading=13)
    s["footer"] = ParagraphStyle("f", fontName="Helvetica", fontSize=8,
                                 textColor=MUTED2, leading=10)
    return s


# --------------------------------------------------------------------------- #
# Flowable helpers
# --------------------------------------------------------------------------- #
def P(text, st, key="p"):
    return Paragraph(text, st[key])


def bullets(items, st, numbered=False):
    lis = [ListItem(Paragraph(t, st["bullet"]), leftIndent=16) for t in items]
    kwargs = dict(
        bulletType="1" if numbered else "bullet",
        bulletFontName="Helvetica-Bold",
        bulletFontSize=9,
        bulletColor=ACCENT,
        leftIndent=14,
        spaceAfter=8,
    )
    if numbered:
        kwargs["start"] = 1
    return ListFlowable(lis, **kwargs)


def callout(title, body, st):
    inner = []
    if title:
        inner.append(Paragraph(title, st["callout_t"]))
    inner.append(Paragraph(body, st["callout"]))
    t = Table([[inner]], colWidths=[17.0 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT_S),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    return t


def data_table(headers, rows, st, widths=None):
    data = [[Paragraph(h, st["th"]) for h in headers]]
    for r in rows:
        data.append([Paragraph(str(c), st["td"]) for c in r])
    if widths is None:
        widths = [17.0 * cm / len(headers)] * len(headers)
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, PAPER2]),
    ]
    t.setStyle(TableStyle(style))
    return t


def quote_block(text, cite, st):
    inner = [Paragraph(text, st["quote"])]
    if cite:
        inner.append(Paragraph(cite, st["cite"]))
    t = Table([[inner]], colWidths=[17.0 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PAPER2),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    return t


def rule():
    return HRFlowable(width="100%", thickness=0.6, color=LINE,
                      spaceBefore=6, spaceAfter=10)


# --------------------------------------------------------------------------- #
# Page furniture
# --------------------------------------------------------------------------- #
def make_doc(path, title, cover=None):
    doc = BaseDocTemplate(
        path, pagesize=A4,
        leftMargin=2.0 * cm, rightMargin=2.0 * cm,
        topMargin=2.2 * cm, bottomMargin=1.8 * cm,
        title=title, author=BRAND, subject=TAGLINE,
    )

    frame_cover = Frame(0, 0, A4[0], A4[1], id="cover",
                        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    frame_body = Frame(doc.leftMargin, doc.bottomMargin,
                       doc.width, doc.height, id="body")

    W, H = A4
    MARGIN = 2.0 * cm

    def on_cover(canvas, doc_):
        c = cover or {}
        canvas.saveState()
        band_h = H * 0.50
        y0 = H - band_h
        # dark band
        canvas.setFillColor(INK)
        canvas.rect(0, y0, W, band_h, stroke=0, fill=1)
        # accent strip sitting just under the band
        canvas.setFillColor(ACCENT)
        canvas.rect(0, y0 - 8, W, 8, stroke=0, fill=1)
        # logo mark
        box = 36
        bx = MARGIN
        by = H - 2.2 * cm - box
        canvas.setFillColor(ACCENT)
        canvas.rect(bx, by, box, box, stroke=0, fill=1)
        canvas.setFillColor(WHITE)
        canvas.setFont("Helvetica-Bold", 15)
        canvas.drawCentredString(bx + box / 2, by + 12, "BS")
        # brand name
        canvas.setFont("Helvetica-Bold", 15)
        canvas.drawString(bx + box + 12, by + 11, BRAND)
        # kicker
        canvas.setFillColor(ACCENT)
        canvas.setFont("Helvetica-Bold", 11)
        canvas.drawString(MARGIN, y0 + 200, c.get("kicker", ""))
        # title
        canvas.setFillColor(WHITE)
        canvas.setFont("Helvetica-Bold", 32)
        canvas.drawString(MARGIN, y0 + 150, c.get("title", ""))
        # subtitle (wrapped)
        canvas.setFillColor(colors.HexColor("#C6D0E0"))
        canvas.setFont("Helvetica", 12)
        lines = textwrap.wrap(c.get("subtitle", ""), 70)
        yy = y0 + 104
        for ln in lines[:3]:
            canvas.drawString(MARGIN, yy, ln)
            yy -= 16
        # meta lines below the band
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 10)
        my = y0 - 8 - 44
        for m in c.get("meta", []):
            canvas.drawString(MARGIN, my, m)
            my -= 16
        # bottom brand strip
        canvas.setFillColor(MUTED2)
        canvas.setFont("Helvetica", 9)
        canvas.drawString(MARGIN, 1.6 * cm, BRAND)
        canvas.drawRightString(W - MARGIN, 1.6 * cm, TAGLINE)
        canvas.restoreState()

    def on_body(canvas, doc_):
        canvas.saveState()
        # header
        canvas.setFillColor(MUTED2)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.drawString(doc.leftMargin, A4[1] - 1.25 * cm, BRAND.upper())
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED2)
        canvas.drawRightString(A4[0] - doc.rightMargin, A4[1] - 1.25 * cm, title)
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.6)
        canvas.line(doc.leftMargin, A4[1] - 1.45 * cm, A4[0] - doc.rightMargin, A4[1] - 1.45 * cm)
        # footer
        canvas.line(doc.leftMargin, 1.35 * cm, A4[0] - doc.rightMargin, 1.35 * cm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED2)
        canvas.drawString(doc.leftMargin, 1.0 * cm, TAGLINE)
        canvas.drawRightString(A4[0] - doc.rightMargin, 1.0 * cm, f"Page {doc_.page - 1}")
        canvas.restoreState()

    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame_cover], onPage=on_cover),
        PageTemplate(id="body", frames=[frame_body], onPage=on_body),
    ])
    return doc


def cover_flow(st, kicker, title, subtitle, meta_lines):
    """Return the cover data (drawn by on_cover) — no flowables needed."""
    return {"kicker": kicker, "title": title,
            "subtitle": subtitle, "meta": meta_lines}


# --------------------------------------------------------------------------- #
# Shared content snippets
# --------------------------------------------------------------------------- #
def offer_summary(st):
    return [
        P("The offer in one line", st, "h2"),
        P("We find the right customers for a South African small business, reach "
          "out to them, book them in, and follow up automatically — so the "
          "owner's calendar fills itself while they get on with the work.", st, "lead"),
    ]


# =========================================================================== #
# DOC 1 — Outreach Plan
# =========================================================================== #
def doc_outreach(st):
    cover = cover_flow(
        st,
        "GROWTH PACK · 01",
        "Outreach Plan",
        "How to turn a list of local businesses into paying clients — "
        "step by step, week by week.",
        ["Prepared for: BusinessSimplifier",
         "Applies to: South African SMB outreach",
         "Data handling: POPIA-aligned"],
    )
    f = [PageBreak()]

    f += [
        P("1. What this plan does", st, "h1"),
        P("This is the operating manual for finding and winning clients. It tells "
          "you who to contact, in what order, with what words, how often, and "
          "how to stay on the right side of the law. Follow it and outreach "
          "becomes a routine, not a gamble.", st, "p"),
    ]
    f += offer_summary(st)
    f += [
        P("2. Who you are targeting (ideal client)", st, "h1"),
        P("Start narrow. A focused list beats a big, random one every time.", st, "p"),
        bullets([
            "<b>Owner-run local businesses</b> with 1–20 staff — they make the "
            "decision themselves, fast.",
            "<b>Businesses that live on enquiries and appointments</b> — salons, "
            "clinics, dentists, restaurants, estate agents, plumbers, guesthouses, "
            "gyms, accountants, vets.",
            "<b>They already have some online presence</b> (a website or a Google "
            "listing) — that means they care about customers, so automation lands.",
            "<b>Signals they need you:</b> slow or no reply to messages, no online "
            "booking, no review activity, dated website, active social pages but "
            "no way to book.",
        ], st),
        callout("The one-line rule",
                "If the owner answers their own phone and their diary is managed "
                "on paper or in their head, they are a perfect prospect.", st),
        P("3. The channels, in priority order", st, "h1"),
        data_table(
            ["Channel", "Use it for", "Cost", "Best time"],
            [
                ["Email", "First touch + the paper trail. Personal, specific, one clear ask.", "Free (you send it)", "Tue–Thu, 07:00–08:30"],
                ["WhatsApp", "The follow-up that actually gets read. Short, friendly, one question.", "Free", "Same day, 12:30 or 17:00"],
                ["Phone call", "The close. Reference your email, ask for 15 minutes.", "Your time", "Tue–Thu, 09:00–11:00"],
                ["Walk-in", "Local businesses near you. Drop a one-pager, say hello.", "Printing only", "Quiet mid-morning"],
                ["LinkedIn (light)", "Only if the owner is active there. Connect, then message.", "Free", "Weekdays"],
            ],
            st, widths=[2.6 * cm, 8.4 * cm, 2.8 * cm, 3.2 * cm],
        ),
        P("4. The 14-day cadence (per lead)", st, "h1"),
        P("Every lead gets the same sequence. Consistency is what converts.", st, "p"),
        data_table(
            ["Day", "Action", "Goal"],
            [
                ["Day 1", "Personal email (template below)", "Get noticed, earn a reply"],
                ["Day 2", "WhatsApp: friendly hello, reference the email", "Move to a real conversation"],
                ["Day 4", "Phone call; if no answer, leave a short voicemail", "Book a 15-min call"],
                ["Day 6", "Email: send the 1-page results summary", "Give proof, stay present"],
                ["Day 9", "WhatsApp: a specific, useful tip for their business", "Be helpful, not pushy"],
                ["Day 12", "Phone call attempt #2", "Close the booking"],
                ["Day 14", "Final email: polite 'closing the loop'", "Clean up the list, invite them back"],
            ],
            st, widths=[1.8 * cm, 9.6 * cm, 5.6 * cm],
        ),
        callout("Golden rule of follow-up",
                "Most sales happen between the 3rd and 5th contact. Most people "
                "quit after the 1st. Do not quit.", st),
        PageBreak(),
        P("5. Copy-paste templates", st, "h1"),
        P("Email 1 — the opener", st, "h3"),
        callout(None,
                "<b>Subject:</b> Quick idea for {{Business}}<br/><br/>"
                "Hi {{FirstName}},<br/><br/>"
                "I had a look at {{Business}} and noticed something that's "
                "probably costing you bookings: enquiries that come in after "
                "hours aren't getting an instant reply.<br/><br/>"
                "We set up a simple system that answers every enquiry in seconds, "
                "books the appointment, and reminds the customer so they show up. "
                "For most {{Type}} businesses it means noticeably fewer no-shows "
                "within a month.<br/><br/>"
                "Worth a 15-minute call this week? I'll show you exactly how it'd "
                "work for {{Business}} — no charge, no obligation.<br/><br/>"
                "{{YourName}}<br/>BusinessSimplifier<br/>{{Phone}} · "
                "{{Email}}<br/><font size=8 color='#8A93A6'>"
                "You received this because {{Business}} is listed publicly as a "
                "local business. Reply STOP and I won't contact you again.</font>",
                st),
        P("WhatsApp — the follow-up", st, "h3"),
        callout(None,
                "Hi {{FirstName}}, it's {{YourName}} from BusinessSimplifier — "
                "I sent a quick email about getting {{Business}} more bookings "
                "with an automatic reply + reminder system. Can I ask: how do you "
                "handle enquiries that come in after hours right now?", st),
        P("Voicemail — the call", st, "h3"),
        callout(None,
                "Hi {{FirstName}}, {{YourName}} here from BusinessSimplifier. "
                "I'll keep it short — I help {{Type}} businesses stop losing "
                "bookings to slow replies. I sent you a quick email too. I'll try "
                "you again on {{Day}} — or call me back on {{Phone}}.", st),
        P("Final email — closing the loop", st, "h3"),
        callout(None,
                "<b>Subject:</b> Should I close your file?<br/><br/>"
                "Hi {{FirstName}}, I don't want to clutter your inbox, so I'll "
                "stop here unless you'd like to chat. If filling your calendar is "
                "something you want this quarter, just reply 'yes' and I'll send "
                "over times. Either way — wishing {{Business}} a strong month."
                "<br/><br/>{{YourName}}", st),
        P("6. Personalisation that actually works", st, "h1"),
        bullets([
            "Name the business and the category — proves you're not a bot.",
            "Reference one real thing you saw (their website, a review, a "
            "booking gap).",
            "One clear ask. Never two.",
            "Keep it under 120 words for email, under 40 for WhatsApp.",
            "Always include an easy way to say stop (POPIA + good manners).",
        ], st),
        PageBreak(),
        P("7. POPIA — staying legal and safe", st, "h1"),
        P("South Africa's Protection of Personal Information Act (POPIA) governs "
          "how you may use people's contact details. Get this right and it becomes "
          "a selling point; get it wrong and it's a real risk.", st, "p"),
        bullets([
            "<b>Use a lawful basis.</b> Business contact details published for "
            "public contact may be used for <i>relevant</i> business communication. "
            "Keep your message directly relevant to their business.",
            "<b>Be transparent.</b> Say who you are, why you're contacting them, "
            "and how they can stop it — in every first message.",
            "<b>Always offer an opt-out.</b> One line: 'Reply STOP and I won't "
            "contact you again.' Honour it immediately and permanently.",
            "<b>Keep it secure.</b> Store your lead lists in one place with access "
            "controls. Never share or sell the list.",
            "<b>Don't buy scraped personal databases.</b> Stick to public business "
            "data and people who have opted in.",
            "<b>Keep records.</b> Note where each lead came from and when they "
            "opted out.",
        ], st),
        callout("Say this to a nervous prospect",
                "We only contact businesses using publicly available contact "
                "details, for a message that's directly relevant to their business, "
                "and every message includes an easy opt-out. That's how we stay "
                "POPIA-compliant.", st),
        P("8. Targets and the weekly rhythm", st, "h1"),
        data_table(
            ["Metric", "Weekly target", "Why"],
            [
                ["New leads added", "100–150", "Keeps the top of the funnel full"],
                ["First-touch emails sent", "75", "Volume + personalisation"],
                ["WhatsApp follow-ups", "50", "Highest reply rate"],
                ["Calls attempted", "30", "The fastest route to a booking"],
                ["Calls booked", "5–8", "Roughly 1 booking per 5–6 dials"],
                ["New clients closed", "1–2", "At R2 450/mo, that's R2 450–R4 900 in new monthly revenue per week"],
            ],
            st, widths=[5.2 * cm, 3.4 * cm, 8.4 * cm],
        ),
        P("The rhythm", st, "h3"),
        bullets([
            "<b>Monday:</b> generate the week's leads (run the Lead Engine).",
            "<b>Tuesday–Thursday mornings:</b> send new first-touch emails, make calls.",
            "<b>Every afternoon:</b> WhatsApp follow-ups and replies.",
            "<b>Friday:</b> review numbers, clean the list, plan next week.",
        ], st),
        callout("Track three numbers only",
                "Leads added, conversations started, calls booked. If the first "
                "two are healthy and the third isn't, fix your script — not your "
                "effort.", st),
    ]
    return cover, f


# =========================================================================== #
# DOC 2 — Pricing & Packages
# =========================================================================== #
def doc_pricing(st):
    cover = cover_flow(
        st,
        "GROWTH PACK · 02",
        "Pricing & Packages",
        "What to charge, what's included, and how to hold your price "
        "with confidence.",
        ["Currency: South African Rand (ZAR)",
         "Billing: once-off setup + monthly",
         "Term: month-to-month, no lock-in"],
    )
    f = [PageBreak()]

    f += [
        P("1. How to think about pricing", st, "h1"),
        P("You are not selling 'automation'. You are selling <b>more customers "
          "and fewer wasted hours</b>. Price against the value, not the software "
          "cost. A salon that fills five extra appointments a month has earned "
          "far more than your fee.", st, "p"),
        bullets([
            "Anchor on <b>one new customer</b>: 'If this brings you one extra "
            "client a month, it pays for itself.'",
            "Charge a <b>once-off setup</b> (covers your build time) plus a "
            "<b>monthly fee</b> (covers running it).",
            "Keep it <b>month-to-month</b>. No lock-in removes the biggest "
            "objection before it's raised.",
            "Never lead with the cheapest package. Lead with the middle one.",
        ], st),
        P("2. The three packages", st, "h1"),
    ]

    plans = [
        ["<b>Starter</b><br/>Get going",
         "R2 950 once-off<br/>then <b>R950 / month</b>",
         "Instant WhatsApp &amp; enquiry auto-reply<br/>"
         "Booking link + automatic reminders<br/>"
         "Review requests after every job<br/>"
         "Monthly performance snapshot"],
        ["<b>Growth</b> &mdash; Most popular<br/>Fill the calendar",
         "R6 500 once-off<br/>then <b>R2 450 / month</b>",
         "Everything in Starter<br/>"
         "<b>Fresh leads every month</b> (Lead Engine)<br/>"
         "Automated follow-up sequences<br/>"
         "Win-back campaigns for old customers<br/>"
         "CRM / contact list set up for you"],
        ["<b>Scale</b><br/>Busy &amp; multi-location",
         "R12 500 once-off<br/>then <b>R4 950 / month</b>",
         "Everything in Growth<br/>"
         "Multiple locations &amp; staff<br/>"
         "Custom automations for your workflow<br/>"
         "Priority support + dedicated manager<br/>"
         "Monthly strategy session"],
    ]
    tbl = Table(
        [[Paragraph(c, st["td"]) for c in plans[0][1:]]],
        colWidths=[5.6 * cm, 5.7 * cm, 5.7 * cm],
    )
    # Build a cleaner 3-column comparison instead
    head = [Paragraph(x, st["th"]) for x in ["Package", "Price", "What's included"]]
    rows = [[Paragraph(p[0], st["td_b"]), Paragraph(p[1], st["td"]),
             Paragraph(p[2], st["td"])] for p in plans]
    cmp_tbl = Table([head] + rows, colWidths=[4.2 * cm, 4.6 * cm, 8.2 * cm], repeatRows=1)
    cmp_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, PAPER2]),
        ("BACKGROUND", (0, 2), (-1, 2), ACCENT_S),
    ]))
    f.append(cmp_tbl)

    f += [
        Spacer(1, 6),
        callout("Which package to recommend",
                "Recommend <b>Growth</b> to almost everyone. It's the only one "
                "that includes ongoing lead generation, so it's the easiest to "
                "show a return on. Starter is the 'yes' for nervous buyers; "
                "Scale is for established, busy businesses.", st),
        P("3. Add-ons (sell these to lift the deal)", st, "h1"),
        data_table(
            ["Add-on", "Price", "When to offer"],
            [
                ["Extra location / branch", "R1 200 / mo each", "Multi-site businesses"],
                ["Additional lead pack (250 leads)", "R1 500 once-off", "When they want more volume"],
                ["Website / landing page build", "R4 500 – R12 000", "No decent site, or a dated one"],
                ["Google Business Profile setup + reviews", "R1 800 once-off", "Weak online presence"],
                ["Staff training session (1 hr)", "R950", "Teams that will use the system"],
                ["Paid ads management", "R2 500 / mo + ad spend", "They want faster growth"],
            ],
            st, widths=[6.4 * cm, 4.0 * cm, 6.6 * cm],
        ),
        PageBreak(),
        P("4. Payment terms", st, "h1"),
        bullets([
            "<b>Setup fee:</b> 50% deposit to start, 50% on go-live. This "
            "protects your build time.",
            "<b>Monthly fee:</b> billed on the 1st (or the client's preferred "
            "date), by debit order or card.",
            "<b>No lock-in:</b> month-to-month after the first month. Give 30 "
            "days' notice to cancel.",
            "<b>Invoices:</b> email a simple invoice; keep it professional and "
            "on time.",
        ], st),
        P("5. The guarantee (use it, it closes deals)", st, "h1"),
        callout("Our promise",
                "If your system isn't live within 14 days of us starting, the "
                "setup fee is on us. And if you don't want to continue after the "
                "first month, you simply don't — no lock-in, no exit fee.", st),
        P("6. When they ask for a discount", st, "h1"),
        P("Don't drop the price. Change what's included instead. This protects "
          "your value and keeps every client on a fair deal.", st, "p"),
        data_table(
            ["They say", "You do"],
            [
                ["\"Can you do it cheaper?\"", "Offer Starter instead of Growth — same value, smaller scope."],
                ["\"Times are tough.\"", "Offer to start next month, or split the setup over 2 payments."],
                ["\"The other guy is R500.\"", "Point to the leads, follow-up and reviews — not just a chatbot."],
                ["\"I'll pay if it works.\"", "Start with Starter (low risk), upgrade once they see results."],
            ],
            st, widths=[6.6 * cm, 10.4 * cm],
        ),
        P("7. Your numbers (why this works)", st, "h1"),
        P("With 20 Growth clients you're at roughly <b>R49 000 per month in "
          "recurring revenue</b>, plus setup fees. That's the target. Everything "
          "in the Outreach Plan exists to get you there, one honest conversation "
          "at a time.", st, "p"),
        quote_block(
            "\"One extra client a month and this pays for itself. Everything "
            "after that is profit.\"",
            "— The line that closes most deals", st),
    ]
    return cover, f


# =========================================================================== #
# DOC 3 — Objection Handling Playbook
# =========================================================================== #
def doc_objections(st):
    cover = cover_flow(
        st,
        "GROWTH PACK · 03",
        "Objection Handling",
        "Every 'no' you'll hear — and exactly what to say back.",
        ["Use: live on calls & in replies",
         "Tone: calm, honest, helpful",
         "Goal: move to a 15-minute call"],
    )
    f = [PageBreak()]

    f += [
        P("How to use this playbook", st, "h1"),
        P("An objection isn't a rejection — it's a request for more certainty. "
          "Acknowledge it, answer it with something true, then ask a small "
          "question that keeps the conversation moving. Never argue.", st, "p"),
        callout("The 3-step pattern for every objection",
                "<b>1. Agree</b> ('That's a fair question.') &rarr; "
                "<b>2. Reframe</b> (answer with a fact or a story) &rarr; "
                "<b>3. Ask</b> ('Does that make sense?' / 'Worth 15 minutes?').", st),
        Spacer(1, 4),
        P("The objections", st, "h1"),
    ]

    objs = [
        ("\"It's too expensive.\"",
         "I understand — nobody wants to add costs. But look at it this way: if "
         "this brings you one extra client a month, it's already paid for itself, "
         "and everything after that is profit. Can I show you what one extra "
         "booking a week would be worth to you?"),
        ("\"I don't have time for this.\"",
         "That's exactly the point — you don't have to do anything. We build it, "
         "run it and maintain it. The only thing we need from you is one "
         "20-minute chat to set it up, then you just watch the enquiries come in."),
        ("\"I already have someone doing my marketing.\"",
         "Great — we're not marketing, we're the engine behind it. We make sure "
         "the enquiries that person generates actually get answered and booked "
         "instead of going cold. Most agencies are glad when this sits behind "
         "their work."),
        ("\"Does this actually work?\"",
         "It's not magic — it's consistency. Every enquiry gets answered in "
         "seconds, every appointment gets a reminder, every customer gets asked "
         "for a review. Those three things alone cut no-shows and lift bookings "
         "for almost every business we've set it up for."),
        ("\"I'm not good with technology.\"",
         "Then you'll love this — there's nothing to learn. It runs in the "
         "background. If you can send a WhatsApp, you can use it. We handle "
         "every bit of the technical side for you."),
        ("\"Can I just do this myself for free?\"",
         "You could — the tools exist. But it takes weeks to set up, breaks "
         "often, and quietly stops working. You're paying for it to be done "
         "properly, run for you, and actually produce bookings while you focus "
         "on your business."),
        ("\"Send me some information and I'll look at it.\"",
         "Happy to — I'll send a one-page summary. So I send the right thing, "
         "what's the one thing that would make this a 'yes' for you: more "
         "bookings, less admin, or more reviews?"),
        ("\"I'm too busy right now — maybe later.\"",
         "Totally fair. When would be better — next month, or after your busy "
         "season? I'll put a note in the diary so I'm not a nuisance in the "
         "meantime."),
        ("\"Is this legal? I don't want spam complaints.\"",
         "Completely — and it matters to us too. We only use publicly available "
         "business contact details, for messages directly relevant to their "
         "business, and every message has an easy opt-out. That's how we stay "
         "POPIA-compliant."),
        ("\"I tried automation before and it didn't work.\"",
         "That's common — most people buy a tool and never set it up properly. "
         "We don't sell you a tool; we build and run the whole thing and make "
         "sure it keeps working. That's the difference."),
        ("\"Why should I trust you?\"",
         "Fair. Don't trust me — start small. Try the Starter package for one "
         "month. If it doesn't make a difference, you don't continue. No "
         "lock-in, no risk."),
        ("\"My business is different / this won't work for my industry.\"",
         "You're right that every business is different — that's why we set it "
         "up around yours, not from a template. Tell me how you get customers "
         "today and I'll show you exactly where it would slot in."),
        ("\"How long until I see results?\"",
         "The system is live within about a week. Most owners see more answered "
         "enquiries and fewer no-shows in the first month. Reviews build over "
         "the first six to eight weeks."),
        ("\"What if I want to stop?\"",
         "You can — any time. It's month-to-month. Give us 30 days' notice and "
         "we part as friends. We'd rather earn it every month than lock you in."),
        ("\"Can you guarantee more sales?\"",
         "Nobody honest can guarantee sales — but we can guarantee the system "
         "works and runs. What we do is remove the leaks: unanswered enquiries, "
         "no-shows, and missed follow-ups. Those are the things costing you "
         "sales today."),
    ]
    for q, a in objs:
        f.append(Paragraph(q, st["h3"]))
        f.append(Paragraph(a, st["p"]))

    f += [
        PageBreak(),
        P("When to walk away", st, "h1"),
        P("Your time is your most valuable asset. Politely step back when:", st, "p"),
        bullets([
            "They want everything for free and won't start small.",
            "They're rude or dismissive of your work — it never improves.",
            "They have no customers and no intention of getting any.",
            "They ask you to do something dishonest or non-compliant.",
        ], st),
        callout("Keep the door open",
                "Even a 'no' today can be a 'yes' in six months. Leave every "
                "conversation warm: 'No problem at all — if it changes, you know "
                "where I am.'", st),
        Spacer(1, 8),
        P("The mindset", st, "h1"),
        quote_block(
            "You're not begging for business. You're offering a way to lose fewer "
            "customers. Some people will say no — that's not failure, that's "
            "sorting. The ones who say yes are the ones you're built for.",
            "— Read this before every calling session", st),
    ]
    return cover, f


# =========================================================================== #
# DOC 4 — Lead Engine: How It Works
# =========================================================================== #
def doc_engine(st):
    cover = cover_flow(
        st,
        "GROWTH PACK · 04",
        "The Lead Engine",
        "How to find hundreds of local business leads — free, legal, "
        "in a few minutes.",
        ["Runs on your Mac",
         "No subscriptions, no API keys",
         "Data: OpenStreetMap (open, public)"],
    )
    f = [PageBreak()]

    f += [
        P("1. What it is", st, "h1"),
        P("The Lead Engine is a small tool that finds local South African "
          "businesses, pulls out the contact details that are already public, "
          "and gives you a clean spreadsheet of leads — scored so the best ones "
          "are at the top. It runs entirely on your Mac. There's nothing to "
          "subscribe to.", st, "p"),
        callout("Why this is safe and legal",
                "It reads public business listings from OpenStreetMap and public "
                "contact pages on businesses' own websites. It does not scrape "
                "Apollo, LinkedIn, or any paid or private database.", st),
        P("2. How to run it (copy and paste)", st, "h1"),
        P("Open Terminal (press Command + Space, type 'Terminal', press Enter). Then "
          "paste this and press Enter:", st, "p"),
        callout("The command",
                "cd ~/Projects/speed-2-lead/leadgen<br/>"
                "python3 leadgen.py --area \"Cape Town\" --category dentists "
                "--limit 50 --enrich", st),
        P("Change <b>\"Cape Town\"</b> to your town and <b>dentists</b> to any "
          "category. When it's done it tells you where the CSV file was saved — "
          "open it in Numbers, Excel or Google Sheets.", st, "p"),
        P("The one-command starter", st, "h3"),
        P("To get a whole starter pack at once (six categories in one go), run "
          "this from the project folder:", st, "p"),
        callout(None, "./run.sh \"Cape Town\"", st),
        P("See all the categories", st, "h3"),
        callout(None, "python3 leadgen.py --list-categories", st),
        P("3. Reading your results", st, "h1"),
        data_table(
            ["Column", "What it means"],
            [
                ["lead_score", "0–100. Higher = easier to contact = work these first."],
                ["name", "The business name."],
                ["phone", "Public phone number (if listed)."],
                ["email", "Public email — or a best guess."],
                ["email_source", "osm = listed · website = found on their site · guessed = not verified"],
                ["website", "Their website."],
                ["address", "Street address (if listed)."],
                ["osm_url", "Link to the listing, so you can verify it."],
            ],
            st, widths=[3.6 * cm, 13.4 * cm],
        ),
        callout("About 'guessed' emails",
                "When a business has a website but no public email, the tool "
                "suggests info@theirdomain.co.za. These are not verified — treat "
                "them as a starting guess and expect some to bounce.", st),
    ]
    f += [
        PageBreak(),
        P("4. Turning leads into customers", st, "h1"),
    ]
    f.append(bullets([
        "Run the engine for one area and one category. Save the CSV.",
        "Sort by <b>lead_score</b> and open the top 25.",
        "Spend 2 minutes on each: check the website, find the owner's name.",
        "Send the first-touch email from the Outreach Plan (doc 01).",
        "Follow the 14-day cadence — email, WhatsApp, call, repeat.",
        "Log replies and update your list as you go.",
    ], st, numbered=True))
    f += [
            P("5. A sensible weekly routine", st, "h1"),
            data_table(
                ["When", "What to do", "Time"],
                [
                    ["Monday", "Run the Lead Engine for 2–3 categories", "15 min"],
                    ["Mon pm", "Clean and de-duplicate the list", "15 min"],
                    ["Tue–Thu am", "Send first-touch emails, make calls", "1 hr/day"],
                    ["Tue–Thu pm", "WhatsApp follow-ups", "30 min/day"],
                    ["Friday", "Review the numbers, plan next week", "30 min"],
                ],
                st, widths=[3.0 * cm, 10.4 * cm, 3.6 * cm],
            ),
            P("6. Keeping it healthy (and legal)", st, "h1"),
            bullets([
                "Keep <b>--limit</b> sensible and don't run the tool in a loop — "
                "the free servers are shared.",
                "Respect each website's terms; the tool only reads public contact "
                "pages, lightly and politely.",
                "Store leads securely and never sell or share the list.",
                "Honour every opt-out immediately (POPIA).",
                "Re-run the engine every month to keep fresh leads coming in.",
            ], st),
            P("7. If something goes wrong", st, "h1"),
            data_table(
                ["Symptom", "Fix"],
                [
                    ["\"Overpass servers are busy\"", "Normal. Wait a minute and run it again — it retries automatically."],
                    ["No results for an area", "Try a bigger area, or a more common category."],
                    ["Few emails found", "Add --deep, or accept phone numbers and call instead."],
                    ["Command not found", "Make sure you're in the leadgen folder and typed python3."],
                ],
                st, widths=[6.0 * cm, 11.0 * cm],
            ),
            Spacer(1, 6),
            callout("The big idea",
                    "You now have the same job as an agency: a list, a message, "
                    "and a system. The Lead Engine fills the list. The Outreach "
                    "Plan works it. The pricing and objections docs close it. "
                    "That's the whole business, in four PDFs.", st),
        ]
    return cover, f


# --------------------------------------------------------------------------- #
# Build all
# --------------------------------------------------------------------------- #
def build():
    os.makedirs(OUT, exist_ok=True)
    st = styles()
    docs = [
        ("01 - Outreach Plan.pdf", "Outreach Plan", doc_outreach),
        ("02 - Pricing & Packages.pdf", "Pricing & Packages", doc_pricing),
        ("03 - Objection Handling Playbook.pdf", "Objection Handling", doc_objections),
        ("04 - Lead Engine - How It Works.pdf", "The Lead Engine", doc_engine),
    ]
    for fname, title, fn in docs:
        path = os.path.join(OUT, fname)
        cover, story = fn(st)
        doc = make_doc(path, title, cover)
        doc.build(story)
        print("wrote", path)
    print(f"\nDone. {len(docs)} PDFs in {OUT}")


if __name__ == "__main__":
    build()
