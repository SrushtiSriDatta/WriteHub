from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

# ── COLORS ────────────────────────────────────────────────────────────────────
C_DARK_GREEN  = RGBColor(0x1B, 0x43, 0x32)   # dark green (primary)
C_GREEN       = RGBColor(0x2D, 0x6A, 0x4F)   # medium green
C_ORANGE      = RGBColor(0xF4, 0xA2, 0x61)   # accent orange
C_WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
C_BLACK       = RGBColor(0x1A, 0x1A, 0x2E)
C_LIGHT_GRAY  = RGBColor(0xF8, 0xF9, 0xFA)
C_MID_GRAY    = RGBColor(0xDE, 0xE2, 0xE6)
C_HEADER_BG   = RGBColor(0x1B, 0x43, 0x32)
C_SUBTEXT     = RGBColor(0x44, 0x44, 0x44)

blank_layout = prs.slide_layouts[6]   # completely blank

# ── HELPERS ───────────────────────────────────────────────────────────────────
def add_rect(slide, x, y, w, h, fill_color=None, line_color=None, line_width=Pt(0)):
    shape = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.line.fill.background()
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape

def add_text(slide, text, x, y, w, h, size=Pt(14), bold=False, color=C_BLACK,
             align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txBox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = size
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = "Calibri"
    return txBox

def add_logo_placeholder(slide, x, y, w, h, label="[College Logo]"):
    rect = add_rect(slide, x, y, w, h, fill_color=C_LIGHT_GRAY, line_color=C_MID_GRAY, line_width=Pt(1))
    add_text(slide, label, x+0.02, y+h*0.3, w-0.04, h*0.4,
             size=Pt(7), color=C_SUBTEXT, align=PP_ALIGN.CENTER)

def add_header_bar(slide):
    """Top green bar used on all content slides"""
    add_rect(slide, 0, 0, 13.33, 0.55, fill_color=C_DARK_GREEN)
    add_logo_placeholder(slide, 0.08, 0.07, 0.85, 0.4, "[GSSS Logo]")
    add_logo_placeholder(slide, 12.38, 0.07, 0.87, 0.4, "[VTU Logo]")

def add_footer_line(slide, page_num):
    add_rect(slide, 0, 7.2, 13.33, 0.005, fill_color=C_MID_GRAY)
    add_text(slide, f"{page_num}", 12.8, 7.25, 0.4, 0.2,
             size=Pt(9), color=C_SUBTEXT, align=PP_ALIGN.RIGHT)

def add_slide_title(slide, title):
    add_text(slide, title, 1.1, 0.62, 11.1, 0.55,
             size=Pt(28), bold=False, color=C_WHITE, align=PP_ALIGN.CENTER)

def add_bullet_para(tf, text, level=0, size=Pt(14), color=C_BLACK, bold=False, space_before=Pt(6)):
    from pptx.util import Pt
    p = tf.add_paragraph()
    p.level = level
    p.space_before = space_before
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = text
    run.font.size = size
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Calibri"
    if level == 0:
        p.bullet = True
    return p

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — TITLE
# ══════════════════════════════════════════════════════════════════════════════
s1 = prs.slides.add_slide(blank_layout)

# Full top header band
add_rect(s1, 0, 0, 13.33, 1.45, fill_color=C_DARK_GREEN)

# Logo placeholders
add_logo_placeholder(s1, 0.1, 0.08, 1.1, 0.9, "[GSSS\nLogo]")
add_logo_placeholder(s1, 5.3, 0.08, 1.5, 0.55, "[NBA Logo]")
add_logo_placeholder(s1, 6.9, 0.08, 1.5, 0.55, "[NAAC Logo]")
add_logo_placeholder(s1, 12.13, 0.08, 1.1, 0.9, "[VTU\nLogo]")

# College name
add_text(s1, "GEETHA SHISHU SHIKSHANA SANGHA(R)",
         1.3, 0.06, 9.8, 0.28, size=Pt(11), bold=True, color=C_ORANGE, align=PP_ALIGN.LEFT)
add_text(s1, "INSTITUTE OF ENGINEERING AND TECHNOLOGY FOR WOMEN",
         1.3, 0.31, 9.8, 0.35, size=Pt(14), bold=True, color=C_WHITE, align=PP_ALIGN.LEFT)
add_text(s1, "(Affiliated to Visvesvaraya Technological University, Belagavi  |  Approved by AICTE New Delhi & Govt. of Karnataka)",
         1.3, 0.65, 10.0, 0.25, size=Pt(8), color=C_LIGHT_GRAY, align=PP_ALIGN.LEFT)
add_text(s1, "KRS ROAD, METAGALLI  |  MYSURU - 570 016  |  KARNATAKA  |  INDIA",
         1.3, 0.88, 10.0, 0.25, size=Pt(9), bold=True, color=C_ORANGE, align=PP_ALIGN.LEFT)

# Thin separator line below header
add_rect(s1, 0, 1.45, 13.33, 0.025, fill_color=C_ORANGE)

# Department
add_text(s1, "Department of Electronics and Communication Engineering",
         1.0, 1.6, 11.3, 0.45, size=Pt(17), bold=True, color=C_BLACK, align=PP_ALIGN.CENTER)

# Course & presentation type
add_text(s1, "Internship (BEC803)  Review II Presentation",
         1.0, 2.1, 11.3, 0.4, size=Pt(14), bold=True, color=C_GREEN, align=PP_ALIGN.CENTER)

# Orange separator
add_rect(s1, 3.5, 2.58, 6.33, 0.03, fill_color=C_ORANGE)

# Project title
add_text(s1, "WriteHub — Blog Platform",
         1.0, 2.7, 11.3, 0.65, size=Pt(30), bold=True, color=C_DARK_GREEN, align=PP_ALIGN.CENTER)
add_text(s1, "Full Stack Web Development",
         1.0, 3.32, 11.3, 0.35, size=Pt(14), bold=False, color=C_SUBTEXT, align=PP_ALIGN.CENTER)

add_rect(s1, 3.5, 3.75, 6.33, 0.03, fill_color=C_MID_GRAY)

# Student info
add_text(s1, "By", 1.0, 3.88, 11.3, 0.28, size=Pt(12), color=C_SUBTEXT, align=PP_ALIGN.CENTER)
add_text(s1, "Srushti SriDatta", 2.0, 4.18, 4.5, 0.4, size=Pt(16), bold=True, color=C_BLACK, align=PP_ALIGN.LEFT)
add_text(s1, "4GW22EC153", 6.8, 4.18, 4.5, 0.4, size=Pt(16), bold=True, color=C_BLACK, align=PP_ALIGN.LEFT)

# Guide info
add_text(s1, "Under the guidance of", 1.0, 4.72, 11.3, 0.28, size=Pt(12), bold=True, color=C_DARK_GREEN, align=PP_ALIGN.CENTER)
add_text(s1, "______________________________", 3.0, 5.05, 7.3, 0.28, size=Pt(12), color=C_SUBTEXT, align=PP_ALIGN.CENTER)
add_text(s1, "[Guide Name]", 3.0, 5.05, 7.3, 0.28, size=Pt(12), color=C_SUBTEXT, align=PP_ALIGN.CENTER)
add_text(s1, "[Designation]", 3.5, 5.35, 6.3, 0.28, size=Pt(11), color=C_SUBTEXT, align=PP_ALIGN.CENTER)
add_text(s1, "Dept. of ECE, GSSSIETW, Mysuru", 3.5, 5.62, 6.3, 0.28, size=Pt(11), color=C_SUBTEXT, align=PP_ALIGN.CENTER)

# Bottom orange bar
add_rect(s1, 0, 7.1, 13.33, 0.4, fill_color=C_DARK_GREEN)
add_text(s1, "1", 12.8, 7.18, 0.4, 0.25, size=Pt(9), color=C_WHITE, align=PP_ALIGN.RIGHT)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — PROJECT INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
s2 = prs.slides.add_slide(blank_layout)
add_header_bar(s2)
add_slide_title(s2, "Project Introduction")
add_footer_line(s2, 2)

txBox = s2.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(12.1), Inches(5.7))
tf = txBox.text_frame
tf.word_wrap = True

bullets = [
    ("WriteHub is a dynamic, full-stack blog platform developed as part of the internship at "
     "Vrishanksoft (OPC) Pvt. Ltd., Chikodi, Karnataka.", False),
    ("Built using Node.js and Express.js for the backend, MongoDB with Mongoose for the database, "
     "and EJS templates for server-side rendered frontend pages.", False),
    ("The platform serves two types of users:", False),
    ("Readers — can browse posts by category, search content, read articles, post comments, and send messages via contact form.", True),
    ("Admin — can securely log in to manage all blog content through a dashboard with statistics.", True),
    ("Key technical implementations include:", False),
    ("Session-based authentication with bcrypt password hashing for secure admin login.", True),
    ("CRUD operations (Create, Read, Update, Delete) on blog posts with draft/published status.", True),
    ("Pagination, reading time estimation, view counter, and category-based filtering.", True),
    ("Comment system with database relationships and a Contact message management system.", True),
]

first = True
for text, is_sub in bullets:
    if first:
        p = tf.paragraphs[0]
        first = False
    else:
        p = tf.add_paragraph()
    p.level = 1 if is_sub else 0
    p.space_before = Pt(3 if is_sub else 8)
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = ("      • " if is_sub else "• ") + text
    run.font.size = Pt(12.5 if is_sub else 13.5)
    run.font.color.rgb = C_SUBTEXT if is_sub else C_BLACK
    run.font.name = "Calibri"
    run.font.bold = not is_sub

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — KEY FEATURES
# ══════════════════════════════════════════════════════════════════════════════
s3 = prs.slides.add_slide(blank_layout)
add_header_bar(s3)
add_slide_title(s3, "Key Features")
add_footer_line(s3, 3)

# Left column — User Side
add_rect(s3, 0.5, 1.3, 5.9, 0.38, fill_color=C_GREEN)
add_text(s3, "  User Side", 0.5, 1.3, 5.9, 0.38, size=Pt(13), bold=True, color=C_WHITE, align=PP_ALIGN.LEFT)

user_features = [
    "Browse blog posts by category (Technology, Productivity, Student Life, Books & Learning, Project Showcase)",
    "Search posts by keyword — matches title, excerpt, and tags",
    "Read full blog posts with reading time estimate and view counter",
    "Post comments on articles (stored in MongoDB)",
    "Podcast section with audio episodes",
    "Contact Us form — messages saved to database",
]

left_box = s3.shapes.add_textbox(Inches(0.5), Inches(1.75), Inches(5.9), Inches(5.3))
ltf = left_box.text_frame
ltf.word_wrap = True
first = True
for feat in user_features:
    if first:
        p = ltf.paragraphs[0]; first = False
    else:
        p = ltf.add_paragraph()
    p.space_before = Pt(6)
    run = p.add_run()
    run.text = "✔  " + feat
    run.font.size = Pt(12)
    run.font.color.rgb = C_BLACK
    run.font.name = "Calibri"

# Right column — Admin Side
add_rect(s3, 6.95, 1.3, 5.9, 0.38, fill_color=C_DARK_GREEN)
add_text(s3, "  Admin Side", 6.95, 1.3, 5.9, 0.38, size=Pt(13), bold=True, color=C_WHITE, align=PP_ALIGN.LEFT)

admin_features = [
    "Secure login with bcrypt-hashed password stored in MongoDB",
    "Dashboard with live stats — Total Posts, Published, Drafts, Comments, Messages",
    "Create new blog posts with title, content, category, tags, excerpt and status",
    "Edit and update existing posts; delete posts (also removes linked comments)",
    "View all contact form messages from users; delete after review",
    "Logout with proper session destruction",
]

right_box = s3.shapes.add_textbox(Inches(6.95), Inches(1.75), Inches(5.9), Inches(5.3))
rtf = right_box.text_frame
rtf.word_wrap = True
first = True
for feat in admin_features:
    if first:
        p = rtf.paragraphs[0]; first = False
    else:
        p = rtf.add_paragraph()
    p.space_before = Pt(6)
    run = p.add_run()
    run.text = "✔  " + feat
    run.font.size = Pt(12)
    run.font.color.rgb = C_BLACK
    run.font.name = "Calibri"

# Vertical divider
add_rect(s3, 6.62, 1.3, 0.04, 5.7, fill_color=C_ORANGE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — TECHNOLOGY STACK
# ══════════════════════════════════════════════════════════════════════════════
s4 = prs.slides.add_slide(blank_layout)
add_header_bar(s4)
add_slide_title(s4, "Technology Stack")
add_footer_line(s4, 4)

tech_data = [
    ("BACKEND",    C_DARK_GREEN, [
        ("Node.js",          "JavaScript runtime environment — executes server-side code"),
        ("Express.js",       "Web framework — handles routing, middleware, and HTTP requests"),
        ("bcryptjs",         "Password hashing library — secures admin credentials"),
        ("express-session",  "Session management — maintains admin login state"),
        ("helmet",           "Security middleware — sets HTTP security headers"),
        ("morgan",           "HTTP request logger — logs every incoming request"),
    ]),
    ("DATABASE",   C_GREEN, [
        ("MongoDB",          "NoSQL database — stores Posts, Comments, Admin, Contact documents"),
        ("Mongoose",         "ODM library — defines schemas, models, and performs DB queries"),
    ]),
    ("FRONTEND",   RGBColor(0x6B, 0x46, 0xC1), [
        ("EJS",              "Embedded JavaScript templating — renders dynamic HTML pages"),
        ("HTML5 & CSS3",     "Page structure and responsive styling with CSS variables"),
        ("JavaScript",       "Client-side interactions and form handling"),
    ]),
]

y_pos = 1.3
for section_title, color, items in tech_data:
    # Section header
    add_rect(s4, 0.5, y_pos, 12.33, 0.33, fill_color=color)
    add_text(s4, f"  {section_title}", 0.5, y_pos, 12.33, 0.33,
             size=Pt(12), bold=True, color=C_WHITE, align=PP_ALIGN.LEFT)
    y_pos += 0.33

    for tech, desc in items:
        # Alternating light background
        add_rect(s4, 0.5, y_pos, 12.33, 0.38, fill_color=C_LIGHT_GRAY)
        add_rect(s4, 0.5, y_pos, 12.33, 0.38, line_color=C_MID_GRAY, line_width=Pt(0.5))
        add_text(s4, tech,  0.6,  y_pos+0.04, 2.3, 0.3, size=Pt(12), bold=True,  color=color)
        add_text(s4, desc,  3.1,  y_pos+0.04, 9.5, 0.3, size=Pt(11), bold=False, color=C_SUBTEXT)
        y_pos += 0.38

    y_pos += 0.12

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — SYSTEM MODULES & DATABASE DESIGN
# ══════════════════════════════════════════════════════════════════════════════
s5 = prs.slides.add_slide(blank_layout)
add_header_bar(s5)
add_slide_title(s5, "System Modules & Database Design")
add_footer_line(s5, 5)

# Modules section
add_rect(s5, 0.5, 1.3, 12.33, 0.35, fill_color=C_DARK_GREEN)
add_text(s5, "  System Modules", 0.5, 1.3, 12.33, 0.35, size=Pt(13), bold=True, color=C_WHITE)

modules = [
    ("User Module",    C_GREEN,       "Home · Post View · Category Filter · Search · Comments · Podcast · Contact Form"),
    ("Admin Module",   C_DARK_GREEN,  "Login · Dashboard Stats · Add Post · Edit Post · Delete Post · View Messages · Logout"),
    ("Database Module",RGBColor(0x6B,0x46,0xC1), "Post · Comment · Admin · Contact — all stored in MongoDB via Mongoose"),
    ("Frontend Module",C_ORANGE,      "EJS Templates · HTML5 · CSS3 · Responsive Design · Session Feedback"),
]

y = 1.68
for title, color, desc in modules:
    add_rect(s5, 0.5, y, 2.8, 0.35, fill_color=color)
    add_text(s5, title, 0.55, y+0.04, 2.7, 0.28, size=Pt(11), bold=True, color=C_WHITE)
    add_rect(s5, 3.3, y, 9.55, 0.35, fill_color=C_LIGHT_GRAY, line_color=C_MID_GRAY, line_width=Pt(0.5))
    add_text(s5, desc, 3.4, y+0.04, 9.3, 0.28, size=Pt(10.5), color=C_BLACK)
    y += 0.4

# Database schema section
add_rect(s5, 0.5, 3.4, 12.33, 0.35, fill_color=C_DARK_GREEN)
add_text(s5, "  Database Schema (MongoDB Collections)", 0.5, 3.4, 12.33, 0.35, size=Pt(13), bold=True, color=C_WHITE)

schemas = [
    ("Post",    C_GREEN,       "title · content · excerpt · category · tags · status · readingTime · views · author · createdAt"),
    ("Comment", C_DARK_GREEN,  "postId (ref: Post) · name · content · createdAt"),
    ("Admin",   RGBColor(0x6B,0x46,0xC1), "username · password (bcrypt hashed)"),
    ("Contact", C_ORANGE,      "name · email · subject · message · createdAt"),
]

y = 3.78
for model, color, fields in schemas:
    add_rect(s5, 0.5, y, 2.1, 0.38, fill_color=color)
    add_text(s5, model, 0.55, y+0.05, 2.0, 0.3, size=Pt(12), bold=True, color=C_WHITE)
    add_rect(s5, 2.6, y, 10.25, 0.38, fill_color=C_LIGHT_GRAY, line_color=C_MID_GRAY, line_width=Pt(0.5))
    add_text(s5, fields, 2.7, y+0.05, 10.1, 0.3, size=Pt(10), color=C_SUBTEXT)
    y += 0.43

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — LEARNING OUTCOME & CONCLUSION
# ══════════════════════════════════════════════════════════════════════════════
s6 = prs.slides.add_slide(blank_layout)
add_header_bar(s6)
add_slide_title(s6, "Learning Outcome & Conclusion")
add_footer_line(s6, 6)

# Learning Outcome column
add_rect(s6, 0.4, 1.3, 6.1, 0.35, fill_color=C_DARK_GREEN)
add_text(s6, "  Learning Outcome", 0.4, 1.3, 6.1, 0.35, size=Pt(12), bold=True, color=C_WHITE)

outcomes = [
    "Built a complete full-stack web application using Node.js, Express.js, MongoDB, and EJS",
    "Designed MongoDB schemas and performed CRUD operations using Mongoose",
    "Implemented secure session-based authentication with bcrypt password hashing",
    "Developed dynamic, server-side rendered pages with EJS templating",
    "Applied responsive UI design with CSS variables and media queries",
    "Understood real-world software development workflow, debugging, and project structuring",
]

lo_box = s6.shapes.add_textbox(Inches(0.4), Inches(1.7), Inches(6.1), Inches(5.2))
ltf = lo_box.text_frame; ltf.word_wrap = True
first = True
for o in outcomes:
    p = ltf.paragraphs[0] if first else ltf.add_paragraph()
    first = False
    p.space_before = Pt(7)
    run = p.add_run()
    run.text = "✔  " + o
    run.font.size = Pt(11.5)
    run.font.color.rgb = C_BLACK
    run.font.name = "Calibri"

add_rect(s6, 6.7, 1.3, 0.04, 5.7, fill_color=C_ORANGE)

# Conclusion column
add_rect(s6, 6.83, 1.3, 6.1, 0.35, fill_color=C_GREEN)
add_text(s6, "  Conclusion", 6.83, 1.3, 6.1, 0.35, size=Pt(12), bold=True, color=C_WHITE)

conclusion = (
    "WriteHub successfully demonstrates how modern full-stack web technologies can be combined "
    "to build a complete, functional content management system.\n\n"
    "The project integrates Node.js, Express.js, MongoDB, and EJS to deliver a platform that "
    "supports blog post management, user interaction through comments, secure admin access, "
    "and a contact message system.\n\n"
    "Through this internship project, practical knowledge was gained in server creation, "
    "database design, session management, routing, and frontend design — skills directly "
    "applicable to real-world software development.\n\n"
    "The system provides a strong foundation for scalable blogging and content platforms "
    "and highlights the importance of full-stack development in building data-driven web applications."
)

add_rect(s6, 6.83, 1.7, 6.1, 5.15, fill_color=C_LIGHT_GRAY)
con_box = s6.shapes.add_textbox(Inches(6.95), Inches(1.78), Inches(5.85), Inches(4.95))
ctf = con_box.text_frame; ctf.word_wrap = True
p = ctf.paragraphs[0]
p.alignment = PP_ALIGN.LEFT
run = p.add_run()
run.text = conclusion
run.font.size = Pt(11.5)
run.font.color.rgb = C_BLACK
run.font.name = "Calibri"

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — THANK YOU
# ══════════════════════════════════════════════════════════════════════════════
s7 = prs.slides.add_slide(blank_layout)

add_rect(s7, 0, 0, 13.33, 0.5, fill_color=C_DARK_GREEN)
add_logo_placeholder(s7, 0.08, 0.06, 0.85, 0.38, "[GSSS Logo]")
add_logo_placeholder(s7, 12.38, 0.06, 0.87, 0.38, "[VTU Logo]")

add_text(s7, "Thank You", 1.0, 2.6, 11.3, 1.8,
         size=Pt(72), bold=False, color=C_BLACK, align=PP_ALIGN.CENTER)

add_rect(s7, 3.5, 4.55, 6.33, 0.04, fill_color=C_ORANGE)
add_text(s7, "Srushti SriDatta  |  4GW22EC153", 1.0, 4.7, 11.3, 0.4,
         size=Pt(14), color=C_SUBTEXT, align=PP_ALIGN.CENTER)
add_text(s7, "Dept. of ECE  |  GSSSIETW, Mysuru", 1.0, 5.1, 11.3, 0.35,
         size=Pt(12), color=C_SUBTEXT, align=PP_ALIGN.CENTER)

add_rect(s7, 0, 7.1, 13.33, 0.4, fill_color=C_DARK_GREEN)
add_text(s7, "7", 12.8, 7.18, 0.4, 0.25, size=Pt(9), color=C_WHITE, align=PP_ALIGN.RIGHT)

# ── SAVE ─────────────────────────────────────────────────────────────────────
out = r"e:\Engineering\8th\Blog\Blog Platform\Blog Platform\WriteHub_Presentation.pptx"
prs.save(out)
print(f"Saved: {out}")
