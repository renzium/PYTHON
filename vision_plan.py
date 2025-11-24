from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# ============================================================
#  CHIBIKEM & BABE – NOVEMBER–DECEMBER 2025 VISION PLAN
# ============================================================

pdf_path = "Chibikem_&_Babe_November–December_2025_Vision_Automation_&_AI_Growth_Plan.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=A4, title="Chibikem & Babe – November–December 2025 Vision, Automation & AI Growth Plan")

# --------------------------
# Define Styles
# --------------------------
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CustomTitle", fontSize=16, leading=20, spaceAfter=14, textColor=colors.HexColor("#003366"), alignment=1))
styles.add(ParagraphStyle(name="CustomSubtitle", fontSize=11, leading=16, spaceAfter=10, textColor=colors.HexColor("#666666"), alignment=1))
styles.add(ParagraphStyle(name="CustomHeading", fontSize=13, leading=18, spaceAfter=8, textColor=colors.HexColor("#004488")))
styles.add(ParagraphStyle(name="CustomBody", fontSize=10, leading=14, spaceAfter=6))
styles.add(ParagraphStyle(name="CustomLink", fontSize=10, leading=14, textColor=colors.HexColor("#1155CC"), spaceAfter=6))

content = []

# --------------------------
# Cover Page
# --------------------------
content.append(Paragraph("Chibikem & Babe – November–December 2025 Vision, Automation & AI Growth Plan", styles["CustomTitle"]))
content.append(Paragraph("“Faith, Focus, and Innovation – Building Growth through AI & Purpose.”", styles["CustomSubtitle"]))
content.append(Spacer(1, 12))
content.append(Paragraph(
    "This joint plan captures our shared journey of spiritual growth, professional development, and mastering automation & AI tools "
    "to achieve financial freedom and build purposeful systems that last.", styles["CustomBody"]
))
content.append(Spacer(1, 12))
content.append(Paragraph(
    "<b>Encouragement & Admonition:</b><br/>"
    "Every great result is born from consistency, faith, and discipline. Each day’s small progress compounds into a lifetime of impact. "
    "Remember: results follow those who prepare in prayer, plan with wisdom, and act with persistence. "
    "Stay aligned, stay focused, and stay grateful. God has gone ahead of you—He’s your strength, your strategy, and your supply. "
    "Trust the process, and every seed of effort will yield a harvest of success and testimonies.", styles["CustomBody"]
))
content.append(PageBreak())

# --------------------------
# Goals Summary
# --------------------------
content.append(Paragraph("🎯 Joint Goals Summary", styles["CustomHeading"]))
goals = """
<b>Primary Goals</b><br/>
- <b>Chibikem:</b> Earn $10K through freelance software development, automation, and AI integration projects.<br/>
- <b>Babe:</b> Earn $1K through tailoring, Figma design, and automation-based fashion systems.<br/><br/>
<b>Shared Goals</b><br/>
- Master automation and AI tools (Make, Zapier, n8n, Airtable, Notion, OpenAI).<br/>
- Strengthen daily devotion, prayer, and teamwork.<br/>
- Complete <i>No Excuses</i> and <i>Atomic Habits</i> before year-end.<br/>
- Launch at least one AI-powered project and one automation-based workflow by Dec 31.<br/>
"""
content.append(Paragraph(goals, styles["CustomBody"]))

# --------------------------
# Daily Routine
# --------------------------
content.append(Paragraph("📅 Daily Routine (Monday–Saturday)", styles["CustomHeading"]))
routine_data = [
    ["Time", "Chibikem", "Babe"],
    ["5:30 – 6:00 AM", "Church Prayer", "Church Prayer"],
    ["6:00 – 7:00 AM", "Devotion & Bible Study", "Devotion & Bible Study"],
    ["7:00 – 8:00 AM", "Exercise, Breakfast", "Domestic Chores / Breakfast"],
    ["8:00 – 12:00 PM", "Project Work / Freelance Development", "Tailoring / Figma Design Work"],
    ["12:00 – 12:45 PM", "Lunch + Short Rest", "Lunch + Short Rest"],
    ["12:45 – 2:15 PM", "Automation/AI Learning (Make, n8n, Zapier)", "Automation/AI Learning (Make, n8n, Airtable)"],
    ["2:15 – 3:00 PM", "Tech Trend Reading / AI Study", "Design Trends / Fashion Research"],
    ["3:00 – 6:00 PM", "Project Development / DevOps Practice", "Tailoring / Fashion Orders"],
    ["6:00 – 7:00 PM", "Dinner + Rest", "Dinner + Rest"],
    ["7:00 – 8:00 PM", "Python / Backend Study", "Figma Practice or Client Communication"],
    ["8:00 – 8:45 PM", "Joint Growth: Review + Prayer + Planning", "Joint Growth: Review + Prayer + Planning"],
]
table = Table(routine_data, repeatRows=1, hAlign="LEFT")
table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#004488")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("ALIGN", (0,0), (-1,-1), "CENTER"),
    ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
]))
content.append(table)
content.append(Spacer(1, 12))

# --------------------------
# Tuesday Notes (updated)
# --------------------------
content.append(Paragraph("📅 Tuesday Special Schedule", styles["CustomHeading"]))
content.append(Paragraph(
    "<b>Babe:</b> Attends <i>When Women Pray</i> from <b>8:30 AM – 12:30 PM</b>. This time is set apart for fellowship, "
    "spiritual renewal, and receiving inspiration for the week.<br/><br/>"
    "<b>Chibikem:</b> Attends <i>Students’ Fellowship</i> from <b>5:30 PM – 8:15 PM</b>. "
    "This is a period of leadership, service, and mentoring involvement.",
    styles["CustomBody"]
))

# --------------------------
# Sunday Routine
# --------------------------
content.append(Paragraph("☀️ Sunday Routine", styles["CustomHeading"]))
content.append(Paragraph(
    "8:50 AM – 3:30 PM: Church Service<br/>"
    "6:30 PM – 8:30 PM: Weekly Reflection, Planning, Gratitude, and Prayer Together.",
    styles["CustomBody"]
))

# --------------------------
# Learning Resources
# --------------------------
content.append(Paragraph("📘 Learning Resources & Tools", styles["CustomHeading"]))
resources = """
<b>For Both (Automation & AI Integration)</b><br/>
- <a href='https://www.make.com/en/academy'>Make.com – AI & ChatGPT Tutorials</a><br/>
- <a href='https://www.youtube.com/watch?v=JTT2E8Lr1QA'>n8n AI Automation Guide</a><br/>
- <a href='https://zapier.com/blog/chatgpt-automation/'>Zapier + ChatGPT Workflows</a><br/>
- <a href='https://github.com/FlowiseAI/Flowise'>Flowise AI (Open Source Visual Builder)</a><br/>
- <a href='https://www.youtube.com/@Airtable'>Airtable Official Channel</a><br/>
- <a href='https://www.youtube.com/@augustbradley'>Notion Systems (August Bradley)</a><br/><br/>

<b>For Chibikem</b><br/>
- <a href='https://www.youtube.com/@TechWithTim'>Tech With Tim – FastAPI & AI Projects</a><br/>
- <a href='https://www.youtube.com/watch?v=V8xk1Y0E6z8'>LangChain for Beginners</a><br/>
- <a href='https://www.youtube.com/c/Freecodecamp'>FreeCodeCamp – DevOps & AI</a><br/>
- <a href='https://www.youtube.com/c/Fireship'>Fireship – Modern Dev Trends</a><br/>
- <a href='https://platform.openai.com/docs/introduction'>OpenAI API Documentation</a><br/><br/>

<b>For Babe</b><br/>
- <a href='https://www.youtube.com/watch?v=dUuI5LRx-m0'>Figma + AI Plugins – DesignCourse</a><br/>
- <a href='https://www.youtube.com/watch?v=nhZmHj6R8As'>10 AI Tools for Designers – Flux Academy</a><br/>
- <a href='https://www.youtube.com/watch?v=qDEQpP1xNcs'>ChatGPT for Small Business – Vanessa Lau</a><br/>
- <a href='https://www.youtube.com/watch?v=COyGrt_9pjI'>Notion AI for Designers</a><br/>
- <a href='https://www.briefbox.me/'>Briefbox – Practice Client Projects</a><br/>
"""
content.append(Paragraph(resources, styles["CustomLink"]))

# --------------------------
# Mini Projects
# --------------------------
content.append(Paragraph("🤖 Mini AI & Automation Projects (for November–December)", styles["CustomHeading"]))
projects = """
1. <b>AI-Powered Client Assistant</b> – Create a WhatsApp or Telegram bot that automatically responds to customer inquiries.<br/>
2. <b>Automated Design/Order Tracker</b> – Integrate Make + Airtable + OpenAI to manage orders and generate summaries.<br/>
3. <b>AI-Powered Portfolio Helper</b> – Use Notion + AI to generate post captions, client briefs, and weekly reports.<br/>
4. <b>Joint Automation Product</b> – Build and deploy one automation SaaS workflow together (by Dec 31).<br/>
"""
content.append(Paragraph(projects, styles["CustomBody"]))

# --------------------------
# Books
# --------------------------
content.append(Paragraph("📚 Book Goals", styles["CustomHeading"]))
books = """
- <b>No Excuses</b> by Brian Tracy – Finish by Dec 15.<br/>
- <b>Atomic Habits</b> by James Clear – Read Dec 16–31.<br/>
- Optional: <b>The 7 Habits of Highly Effective People</b> by Stephen Covey (selected chapters).<br/>
"""
content.append(Paragraph(books, styles["CustomBody"]))

# --------------------------
# Reading & Reflection (new)
# --------------------------
content.append(Paragraph("📖 Reading & Reflection Time", styles["CustomHeading"]))
reading = """
<b>Monday–Friday:</b> 8:45 PM – 9:15 PM — Focused reading or audiobook (alternate between <i>No Excuses</i> and <i>Atomic Habits</i>).<br/>
<b>Saturday:</b> 7:30 PM – 8:00 PM — Light reading or creative reflection.<br/>
<b>Sunday:</b> 6:00 PM – 6:30 PM — Quiet journaling and gratitude reflection.<br/><br/>
After each reading session, write one action step and one thing you are grateful for to reinforce progress.
"""
content.append(Paragraph(reading, styles["CustomBody"]))

# --------------------------
# Reflection Checklist
# --------------------------
content.append(Paragraph("✅ Weekly Reflection Checklist", styles["CustomHeading"]))
checklist = """
- Did we make visible progress on AI/automation projects?<br/>
- Did we maintain consistency in prayer and devotion?<br/>
- Did we move closer to $10K (Chibikem) and $1K (Babe) goals?<br/>
- Did we apply one new idea from our books this week?<br/>
- What are 3 things we’re grateful for?<br/>
- What can we improve or simplify next week?<br/>
"""
content.append(Paragraph(checklist, styles["CustomBody"]))

# --------------------------
# Faith Declaration
# --------------------------
content.append(PageBreak())
content.append(Paragraph("🕊️ FAITH DECLARATION & CONFESSION – NOVEMBER 2025", styles["CustomHeading"]))
confession = """
I am the righteousness of God in Christ Jesus, and I function from my position of rest and victory. I walk in wisdom, favor, and divine speed. The works of my hands prosper, and I have insight for excellence and solutions in all I do.<br/><br/>

The Lord goes before us and makes every path straight (Psalm 121). He gives us success not by our strength or skills, but because His light shines upon us (Psalm 44:3). We decree that divine favor surrounds us like a shield, and the works of our hands attract provision, resources, and recognition.<br/><br/>

By the Spirit of the Lord upon us (Isaiah 61), we build, restore, and innovate. We receive revelation knowledge like Daniel (Daniel 9:2-18), and through diligence and grace, we accomplish every goal we’ve set this month. We are vessels of wisdom, light, and excellence in our generation.<br/><br/>

Let everything that has breath praise the Lord! (Psalm 150). Our lives, projects, and results bring glory to God. Every plan for November and December prospers supernaturally, and all things work together for our good.<br/><br/>

<b>We walk in divine favor, divine ideas, divine connections, and divine results — and we testify this month of God’s goodness and abundance. Amen.</b>
"""
content.append(Paragraph(confession, styles["CustomBody"]))

# --------------------------
# Build the PDF
# --------------------------
doc.build(content)
print(f"✅ PDF successfully created: {pdf_path}")
