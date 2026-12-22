#!/usr/bin/env python3
"""Russell Brunson's Perfect Webinar template (194 slides), rebuilt in Chris Conder's branding.

Usage: python3 build_pw_template.py out.pptx
Every slide mirrors the matching slide of "Perfect_Webinar_Template_Powerpoint_1.pptx"
(same order, same headlines, same layout idea). Photos, videos and logos are dashed
placeholders that say what goes there; "???" and [brackets] mark text to customize.
Dark "Step" slides are Russell's guide dividers: delete them when the deck is finished.
Speaker notes on each slide say which step it belongs to and what to customize.
"""
import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE
from pptx.oxml.ns import qn
from lxml import etree

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LOGO = os.path.join(REPO, "site-src/assets/identity-shift-logo.png")
CHRIS = os.path.join(REPO, "personal-site/assets/chris.jpg")

BG = RGBColor(0xEB, 0xEA, 0xEB); INK = RGBColor(0x0C, 0x09, 0x0D)
GOLD = RGBColor(0xF3, 0xBE, 0x53); GRAY = RGBColor(0x63, 0x5D, 0x5C)
LINE = RGBColor(0xD6, 0xD3, 0xD6); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PH = RGBColor(0xF6, 0xF5, 0xF6); DARK2 = RGBColor(0x26, 0x22, 0x27)
HEAD, BODY = "Barlow", "Poppins"
W, H = 13.333, 7.5
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
TOP, MID = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE

prs = Presentation()
prs.slide_width = Inches(W); prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]
STEP = {"n": "", "t": ""}

# ---------------- helpers ----------------
def slide(bg=BG, foot=True, link=False, note=""):
    s = prs.slides.add_slide(BLANK)
    f = s.background.fill; f.solid(); f.fore_color.rgb = bg
    if foot and bg == BG:
        s.shapes.add_picture(LOGO, Inches(0.55), Inches(6.98), Inches(1.45))
    if link:
        link_pill(s)
    n = "Perfect Webinar Step %s: %s." % (STEP["n"], STEP["t"]) if STEP["n"] else ""
    s.notes_slide.notes_text_frame.text = (n + (" Customize: " + note if note else "")).strip()
    return s

def spc(r, v): r.font._element.set("spc", str(v))

def tx(s, x, y, w, h, paras, size=28, font=HEAD, bold=True, color=INK, align=C, anchor=MID, line=None, gap=0):
    """paras: str or list; a para is a str or a list of runs (text, {opts}).
    run opts: gold, gray, ink, white, italic, bold, size, font, u (gold underline bar is drawn separately)."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    paras = paras if isinstance(paras, list) else [paras]
    for i, p_ in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line: p.line_spacing = line
        if i and gap: p.space_before = Pt(gap)
        runs = p_ if isinstance(p_, list) else [(p_, {})]
        for t, o in runs:
            r = p.add_run(); r.text = t
            r.font.name = o.get("font", font); r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold); r.font.italic = o.get("italic", False)
            r.font.color.rgb = (GOLD if o.get("gold") else GRAY if o.get("gray") else WHITE if o.get("white")
                                else INK if o.get("ink") else color)
            if r.font.name == HEAD and r.font.size >= Pt(30): spc(r, -60)
    return tb

def G(t, **k): k["gold"] = True; k.setdefault("italic", True); return (t, k)
def N(t, **k): return (t, k)

def shadow(shape, blur=18, dist=6, alpha=20):
    spPr = shape._element.spPr
    eff = etree.SubElement(spPr, qn("a:effectLst"))
    sh = etree.SubElement(eff, qn("a:outerShdw"), blurRad=str(int(blur * 12700)), dist=str(int(dist * 12700)),
                          dir="5400000", algn="t", rotWithShape="0")
    c = etree.SubElement(sh, qn("a:srgbClr"), val="0C090D")
    etree.SubElement(c, qn("a:alpha"), val=str(alpha * 1000))

def rr(s, x, y, w, h, fill=WHITE, radius=0.22, line=None, dash=False, shad=True, rot=0, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    sp = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sp.adjustments[0] = min(0.5, radius / min(w, h))
    if fill is None: sp.fill.background()
    else: sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line:
        sp.line.color.rgb = line; sp.line.width = Pt(1.5)
        if dash: sp.line.dash_style = MSO_LINE.DASH
    else: sp.line.fill.background()
    if shad: shadow(sp)
    if rot: sp.rotation = rot
    sp.text_frame.text = ""
    return sp

def pill(s, label, x=None, y=0.5, cx=W / 2, dark=False, size=13):
    w = 0.55 + len(label) * 0.135 * size / 13
    if x is None: x = cx - w / 2
    p = rr(s, x, y, w, 0.46, fill=DARK2 if dark else INK, radius=0.23, shad=not dark)
    tf = p.text_frame; tf.margin_left = tf.margin_right = Inches(0.1); tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MID; tf.word_wrap = False
    para = tf.paragraphs[0]; para.alignment = C
    r = para.add_run(); r.text = label
    r.font.name = BODY; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = GOLD
    spc(r, 200); r.font._element.set("cap", "all")
    return w

def ph(s, x, y, w, h, label, kind="Photo", rot=0, dark=False):
    """dashed placeholder box: kind on top, what goes there below"""
    b = rr(s, x, y, w, h, fill=DARK2 if dark else PH, line=GRAY if not dark else RGBColor(0x8C, 0x85, 0x88),
           dash=True, shad=False, rot=rot, radius=0.2)
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MID
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, Inches(0.12))
    p = tf.paragraphs[0]; p.alignment = C
    r = p.add_run(); r.text = kind
    r.font.name = BODY; r.font.bold = True; r.font.size = Pt(11 if min(w, h) < 1.6 else 13)
    r.font.color.rgb = WHITE if dark else INK; r.font._element.set("cap", "all"); spc(r, 150)
    if label:
        p2 = tf.add_paragraph(); p2.alignment = C
        r = p2.add_run(); r.text = label
        r.font.name = BODY; r.font.size = Pt(10 if min(w, h) < 1.6 else 12)
        r.font.color.rgb = RGBColor(0xBD, 0xBD, 0xBD) if dark else GRAY
    return b

def video(s, x, y, w, h, label="Client or demo video"):
    b = rr(s, x, y, w, h, fill=INK, radius=0.25)
    d = min(w, h) * 0.26
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + w / 2 - d / 2), Inches(y + h / 2 - d / 2 - 0.25), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = GOLD; c.line.fill.background()
    t = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(x + w / 2 - d * 0.16), Inches(y + h / 2 - d * 0.2 - 0.25),
                           Inches(d * 0.4), Inches(d * 0.4))
    t.rotation = 90; t.fill.solid(); t.fill.fore_color.rgb = INK; t.line.fill.background()
    tx(s, x + 0.3, y + h / 2 + d / 2 - 0.1, w - 0.6, 0.8, [[N("INSERT VIDEO", font=BODY, size=13, white=True)],
       [N(label, font=BODY, size=12, bold=False, color=RGBColor(0xBD, 0xBD, 0xBD))]], align=C, anchor=TOP)

def logo_ph(s, x, y, w, h, label="Offer logo (the program you're selling)"):
    return ph(s, x, y, w, h, label, kind="Your Offer Logo Here")

def link_pill(s, y=6.33, w=6.4, text="Get Started Now: [Your Offer Link]", x=None):
    b = rr(s, (W - w) / 2 if x is None else x, y, w, 0.5, fill=GOLD, radius=0.25, shad=False)
    tf = b.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MID; tf.word_wrap = False
    p = tf.paragraphs[0]; p.alignment = C
    r = p.add_run(); r.text = text; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(14); r.font.color.rgb = INK

def title(s, t, y=0.45, size=40, h=0.9, x=0.7, w=None, align=C):
    tx(s, x, y, w or (W - 2 * x), h, t, size, align=align)

def bullets(s, x, y, w, h, items, size=18, anchor=TOP, gap=6):
    paras = []
    for it in items:
        runs = it if isinstance(it, list) else [N(it)]
        paras.append([N("•  ", font=BODY, size=size, bold=True)] + [(t, dict({"font": BODY, "size": size, "bold": False}, **o)) for t, o in runs])
    tx(s, x, y, w, h, paras, size, font=BODY, bold=False, align=L, anchor=anchor, gap=gap, line=1.15)

def num(s, x, y, d, label, size=20, fill=GOLD, color=INK):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = fill; c.line.fill.background()
    tf = c.text_frame
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    tf.vertical_anchor = MID
    p = tf.paragraphs[0]; p.alignment = C; r = p.add_run(); r.text = label
    r.font.name = HEAD; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = color

def arrow(s, x, y, w=0.5, h=0.34, color=GRAY):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid(); a.fill.fore_color.rgb = color; a.line.fill.background()
    return a

def chip(s, x, y, w, h, t, sub=None, fill=WHITE, color=INK, size=18, strike=False):
    rr(s, x, y, w, h, fill=fill, radius=min(w, h) / 2 if h < 1 else 0.22)
    paras = [[N(t, size=size, color=color)]]
    if sub: paras.append([N(sub, font=BODY, size=11, bold=False, gray=fill != INK, white=fill == INK)])
    tx(s, x + 0.1, y, w - 0.2, h, paras, size, color=color)
    if strike:
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x + 0.15), Inches(y + h - 0.12), Inches(x + w - 0.15), Inches(y + 0.12))
        ln.line.color.rgb = INK; ln.line.width = Pt(3)

def flow(s, items, y=2.6, h=1.3, x0=0.7, x1=None, size=18, subs=None):
    x1 = x1 or W - 0.7
    n = len(items); aw = 0.45
    cw = (x1 - x0 - (n - 1) * (aw + 0.16)) / n
    for i, t in enumerate(items):
        x = x0 + i * (cw + aw + 0.16)
        chip(s, x, y, cw, h, t, sub=subs[i] if subs else None, fill=INK if i == n - 1 else WHITE,
             color=WHITE if i == n - 1 else INK, size=size)
        if i < n - 1: arrow(s, x + cw + 0.08, y + h / 2 - 0.17, aw)

# ---------------- slide templates ----------------
def div(n, t):
    STEP["n"], STEP["t"] = str(n), t
    s = slide(INK, foot=False, note="Guide slide from Russell's template. Delete it when the deck is finished.")
    pill(s, "Perfect Webinar · Step %s" % n, y=2.45, dark=True)
    tx(s, 1.0, 3.1, W - 2, 1.6, t, 52, color=WHITE, anchor=TOP, line=0.98)
    tx(s, 1.0, 6.55, W - 2, 0.4, "Guide slide: delete when the deck is finished", 12, font=BODY, bold=False,
       color=RGBColor(0x8C, 0x85, 0x88))

def head_photos(t, labels, note="", sub=None, kinds=None, size=40):
    s = slide(note=note)
    title(s, t, size=size)
    y0 = 1.45
    if sub:
        tx(s, 0.7, 1.3, W - 1.4, 0.5, sub, 22, font=BODY, bold=False, color=GRAY); y0 = 1.95
    n = len(labels); gap = 0.45
    pw = min(3.6, (W - 1.4 - (n - 1) * gap) / n); ph_h = min(6.65 - y0 - 0.1, pw * 1.3)
    x0 = (W - (n * pw + (n - 1) * gap)) / 2
    for i, lab in enumerate(labels):
        ph(s, x0 + i * (pw + gap), y0 + 0.1, pw, ph_h, lab, kind=(kinds[i] if kinds else "Photo"))
    return s

def fan(t, n, label, note=""):
    s = slide(note=note)
    title(s, t)
    pw, phh = 2.4, 3.1
    span = W - 1.6 - pw
    for i in range(n):
        x = 0.8 + span * i / max(1, n - 1)
        y = 1.9 + (0.35 if i % 2 else 0)
        b = ph(s, x, y, pw, phh, label, rot=-8 + 16 * i / max(1, n - 1))
        shadow(b)
    return s

def secret_statement(k):
    s = slide(note="Secret #%d name and its \"How To\" promise." % k)
    tx(s, 0.9, 1.0, W - 1.8, 1.0, [[N("Secret #%d: " % k), G("???")]], 54)
    rr(s, (W - 2.2) / 2, 2.05, 2.2, 0.08, fill=GOLD, shad=False, radius=0.04)
    tx(s, 1.0, 2.5, W - 2, 3.6, "“How To [Achieve The Result] Without [The Pain They Expect]”", 46, anchor=TOP, line=1.0)
    return s

BRIDGE = ["Chains Of False Belief", "Experience", "Story", "New Epiphany Bridge"]
def bridge_flow():
    s = slide(note="Diagram only: Russell's reminder that a story breaks a false belief. Usually not shown live.")
    pill(s, "How Beliefs Shift")
    flow(s, BRIDGE, y=2.55, h=1.6, size=24,
         subs=["What they believe now", "What you went through", "How you tell it", "The new belief"])
    return s

STORY8 = ["Backstory", "Desires", "Wall", "Epiphany", "Plan", "Conflict", "Achievement", "Transformation"]
def story_map():
    s = slide(note="Diagram only: the eight beats of an Epiphany Bridge story.")
    title(s, "Tell Your Epiphany Bridge Stories While Teaching The WHAT (Not The HOW)", size=34, h=1.2, y=0.4)
    for i, t in enumerate(STORY8):
        r_, c_ = divmod(i, 4)
        x = 0.9 + c_ * 3.0; y = 2.1 + r_ * 2.15
        rr(s, x, y, 2.55, 1.7)
        num(s, x + 0.25, y + 0.25, 0.6, str(i + 1), 20)
        tx(s, x + 0.25, y + 0.95, 2.2, 0.55, t, 21, align=L)
        if c_ < 3: arrow(s, x + 2.6, y + 0.68, 0.34, 0.3)
    return s

def step_slide(k, bang=False):
    s = slide(note="Step #%d of this secret: headline plus a photo or graphic that shows it." % k)
    tx(s, 0.7, 0.45, W - 1.4, 0.9, [[N("Step #%d" % k, gold=True, italic=True), N(": Headline" + ("!" if bang else ""))]], 44)
    ph(s, (W - 4.2) / 2, 1.6, 4.2, 4.9, "Image that shows this step")
    return s

def concept(n, word, q, extra=None):
    s = slide(note="Answer this in your origin story, out loud. Replace the question with one line or a photo if you like.")
    rr(s, 0.9, 1.2, 4.0, 4.9)
    num(s, 2.9 - 0.75, 1.75, 1.5, str(n), 48)
    tx(s, 0.9, 3.55, 4.0, 0.8, word, 38)
    tx(s, 0.9, 4.35, 4.0, 0.5, "Epiphany Bridge Beat %d of 8" % n, 13, font=BODY, bold=True, color=GRAY)
    paras = [q] if not extra else [q] + extra
    tx(s, 5.5, 1.2, 7.1, 4.9, paras, 36, align=L, line=1.05, gap=14)
    return s

def stack(items, total, note="List what's in the offer so far with each item's value."):
    s = slide(note=note)
    title(s, "What You're Gonna Get…")
    n = len(items)
    rh = min(0.62, 3.6 / max(n, 1))
    card = rr(s, 1.6, 1.45, W - 3.2, 0.5 + n * rh + 0.2, fill=WHITE)
    for i, (it, val) in enumerate(items):
        y = 1.7 + i * rh
        num(s, 1.95, y + (rh - 0.36) / 2, 0.36, "", 10)
        tx(s, 2.5, y, 6.4, rh, it, 20, font=BODY, bold=i == n - 1, align=L)
        tx(s, 8.8, y, 2.7, rh, val, 20, font=BODY, bold=True, align=R)
    yb = 1.45 + 0.5 + n * rh + 0.2 + 0.35
    tx(s, 0.7, yb, W - 1.4, 1.0, [[N("Total Value: "), G(total)]], 54)
    return s

def testimonial(k):
    s = slide(note="Client quote, their name and photo. Use only real, approved testimonials.")
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.9), Inches(1.5), Inches(3.8), Inches(3.8))
    c.fill.solid(); c.fill.fore_color.rgb = PH; c.line.color.rgb = GRAY; c.line.width = Pt(1.5); c.line.dash_style = MSO_LINE.DASH
    tx(s, 1.2, 2.9, 3.2, 1.0, [[N("PHOTO", font=BODY, size=13)], [N("Client %d headshot" % k, font=BODY, size=12, bold=False, gray=True)]], 13)
    tx(s, 5.3, 1.3, 7.2, 3.9, "“[What they said about the result they got, in their own words.]”", 34, align=L, line=1.05)
    tx(s, 5.3, 5.3, 7.2, 0.6, "– [Client %d Name], [What They Do]" % k, 20, font=BODY, align=L, color=GRAY)
    return s

def emotion_logic():
    s = slide(note="Tell the story of WHY you created this piece. Diagram is Russell's reminder: emotion first, the epiphany bridge, then logic.")
    title(s, "Story About WHY You Created It…")
    chip(s, 0.9, 2.7, 2.8, 1.3, "Emotion", sub="The story", size=28)
    arrow(s, 3.85, 3.18, 0.5)
    chip(s, 4.5, 2.5, 4.3, 1.7, "Epiphany Bridge", sub="Why you made it", fill=INK, color=WHITE, size=30)
    arrow(s, 8.95, 3.18, 0.5)
    chip(s, 9.6, 2.7, 2.8, 1.3, "Logic", sub="The offer", size=28)
    chip(s, 9.95, 4.55, 2.1, 0.75, "False Beliefs", size=16, strike=True)
    return s

# ================= the 194 slides =================
# Step 1: Title
div(1, "Title Slide")
s = slide(note="Masterclass headline: How To [result] In Less Than [time] Without [pain].")
ph(s, 0.0, 0.0, 6.2, H, "Photo or graphic that sells the result", kind="Photo")
tx(s, 6.8, 1.0, 5.9, 5.0, "“How To ??? In Less Than ??? Without ???”", 54, align=L, line=1.0)
s = slide(note="Host photo, logo, headline and sub-headline.")
s.shapes.add_picture(CHRIS, Inches(0.8), Inches(0.9), Inches(4.4), Inches(5.6)).name = "Host Photo"
ph(s, 6.0, 0.9, 6.5, 1.3, "Your logo", kind="Your Logo Here")
rr(s, 6.0, 2.45, 6.5, 0.05, fill=LINE, shad=False, radius=0.02)
tx(s, 6.0, 2.75, 6.5, 1.6, "Insert Your Headline Here", 46, align=L, line=0.98)
tx(s, 6.0, 4.4, 6.5, 1.5, [[G("Insert Your Sub-Headline Here")]], 34, align=L, line=0.98)

# Step 2: Intro / rapport
div(2, "Intro / Rapport")
s = slide(note="Open with a joke or a quick story.")
ph(s, 0.0, 0.0, 5.4, H, "Photo for your opening joke or story")
tx(s, 6.0, 1.0, 6.6, 5.2, "Grab Them With A Joke Or Story…", 50, align=L)
s = slide(note="Results disclaimer told as a quick epiphany bridge story to build rapport.")
title(s, "Result Disclaimer", y=0.35, h=0.8)
tx(s, 0.7, 1.1, W - 1.4, 0.45, "(Quick Epiphany Bridge Story To Build Rapport)…", 16, font=BODY, color=GRAY)
bullets(s, 0.9, 1.9, 7.6, 4.6, ["[Story point]", "[Story point]", [N("“[What you said or thought]”", bold=True)],
                                 "      $??? =", "      $???!", "[Story point]"], size=20)
ph(s, 9.0, 1.9, 3.4, 4.2, "Photo from the story")
s = slide(note="One quick case study: someone you helped get a result.")
title(s, "Insert Quick Case Study Of Someone You've Helped To Get A Result Here…", size=34, h=1.2, y=0.4)
ph(s, 2.2, 1.9, 3.8, 4.5, "Client photo", kind="Before")
ph(s, 7.3, 1.9, 3.8, 4.5, "Client photo or proof", kind="After")

# Step 3: The ruler
div(3, "The Ruler: New Opportunity (Inclusive)")
s = slide(note="Who this is for. Keep it inclusive.")
title(s, "Who Is This For…?", y=0.8)
bullets(s, 2.2, 2.2, 9.0, 3.5, ["[Who this is for]", "[Who this is for]"], size=28, gap=14)

# Step 4: Big Domino
div(4, "The Goal: The Big Domino")
s = head_photos("Headline", ["Image for the big domino", "Image for the big domino"], sub="Insert Sub-Headline Here…",
                note="The Big Domino headline and sub-headline.", size=50)
s = slide(note="The ONE belief: the only way to get [result] is through [your vehicle].")
title(s, "My Goal For This Webclass…", y=0.6)
tx(s, 1.4, 1.9, W - 2.8, 4.3, [[N("1.  The ONLY WAY for you to "), G("________"), N(" is through "), G("________"), N(".")],
   [N("2.  The ONLY WAY to "), G("________"), N(", is through "), G("________"), N(".")]], 34, align=L, gap=30, line=1.1)

# Step 5: Qualify yourself
div(5, "Qualify Yourself")
head_photos("Why You're Qualified…", ["Proof photo: you with results", "Proof photo: award, screenshot or press"],
            note="Why you're qualified to teach this: photos of your results.")
head_photos("Why You're Qualified…", ["Proof photo"], note="One more proof of why you're qualified.")

# Step 6: Origin story
div(6, "The Epiphany Bridge Story #1 (Origin Story)")
concept(1, "Backstory", "What's your backstory that gives us a vested interest in your journey?")
concept(2, "Desires", "What is it that you wanted to accomplish?",
        [[N("External: ", gold=False), N("What is the external struggle you were dealing with?", font=BODY, size=20, bold=False, gray=True)],
         [N("Internal: "), N("What is the internal struggle you were dealing with?", font=BODY, size=20, bold=False, gray=True)]])
concept(3, "Wall", "What was the wall / problem that you hit within your current opportunity that started you on this new journey?")
concept(4, "Epiphany", "What was the epiphany you experienced and the new opportunity that you discovered?")
concept(5, "The Plan", "What was the plan you created to achieve your desire?")
concept(6, "Conflict", "What conflict did you experience along the way?")
concept(7, "Achievement", "What was the end result that you achieved?")
concept(8, "Transformation", "What was the transformation that you experienced?")
s = slide(note="How many years it took you, the hard way.")
tx(s, 0.8, 1.2, W - 1.6, 5.0, [[N("After ??+ Years,", size=40)], [N("I Discovered The", size=66)], [G("Hard Way…", size=86)]], 40, line=0.95)

# Step 7: Liken your story
div(7, "Liken Your Story To Them")
s = slide(note="Tie your story to theirs. Diagram: the five things that make people trust you.")
tx(s, 0.7, 0.4, W - 1.4, 0.6, "If You've Been Struggling…", 30, font=BODY, bold=False, color=GRAY)
tx(s, 0.7, 1.0, W - 1.4, 1.0, [[G("This Is Probably Why…")]], 56)
for i, t in enumerate(["Encourage Their Dreams", "Justify Their Failures", "Allay Their Fears",
                       "Confirm Their Suspicions", "Throw Rocks At Their Enemies"]):
    x = 0.9 + (i % 3) * 3.95 + (1.97 if i >= 3 else 0); y = 2.55 + (i // 3) * 1.75
    chip(s, x, y, 3.55, 1.3, t, size=22)

# Step 8: Case study / proof
div(8, "Case Study / Proof")
s = slide(note="What you were forced to do the hard way, with real costs and time.")
tx(s, 0.7, 0.35, W - 1.4, 1.2, [[G("The Hard Way…"), N(" (AKA What We've Been FORCED To Do For The Past ?? Years…)", size=28)]], 36, line=1.0)
bullets(s, 0.9, 1.75, 7.7, 4.6, ["Example", "Example ($??)", "Example ($??)", "Example ($??)", "Example ($??)", "Example ($??)",
                                  [N("My Up Front Costs = ", bold=True), N("$??,??? PER ???", bold=True)], [N("Time: ", bold=True), N("???", bold=True)]], size=19, gap=4)
ph(s, 9.0, 1.9, 3.4, 4.2, "Photo of the hard way")
s = slide(note="What you'll do live, and in how many minutes.")
tx(s, 0.8, 1.6, W - 1.6, 4.0, [[N("I'm Gonna (Insert Action)", size=40)], [G("LIVE In Just ?? Minutes!", size=70)]], 40, line=1.05, gap=10)

# Step 9: Transition to the 3 secrets
div(9, "Transition To The 3 Secrets")
def three_secrets(note):
    s = slide(note=note)
    title(s, [[N("The 3 Secrets Of "), G("???…")]], y=0.4)
    for k in range(3):
        x = 0.75 + k * 4.0
        rr(s, x, 1.6, 3.75, 4.75)
        num(s, x + 0.35, 1.95, 0.75, str(k + 1), 28)
        tx(s, x + 1.25, 2.05, 2.3, 0.55, "Secret #%d" % (k + 1), 14, font=BODY, color=GRAY, align=L)
        tx(s, x + 0.35, 2.95, 3.05, 0.7, "???", 34, align=L)
        tx(s, x + 0.35, 3.7, 3.05, 2.4, "“How To [Result] Without [Pain].”", 22, font=BODY, bold=False, align=L, anchor=TOP, line=1.2)
three_secrets("Name each secret and its \"How To\" promise.")

# Step 10: Secret #1
div(10, "State The Secret (Vehicle)")
secret_statement(1)
bridge_flow()
div(11, "Share Your Epiphany Bridge")
story_map()
for k in range(1, 5): step_slide(k)
head_photos("My Total Investment To Learn All Of This…", ["Photo: books, courses, coaches, receipts"],
            note="What it cost you (time and money) to learn this.")

# Step 12: Other people's results
div(12, "Show Other People's Results")
s = slide(note="One client example: photo and video.")
title(s, "The ‘Your Example'")
ph(s, 0.9, 1.6, 3.6, 4.6, "Client photo")
video(s, 5.0, 1.6, 7.4, 4.6, "Client testimonial video")
s = slide(foot=False, note="Full-screen client video.")
video(s, 0.6, 0.5, W - 1.2, H - 1.0, "Client testimonial video, full screen")
def works_for(note):
    s = slide(note=note)
    title(s, "Who This Works For…")
    bullets(s, 1.6, 1.55, 10, 4.9, ["Example…"] * 7 + [[N("WORKS FOR ALL TYPES OF ???!!!", bold=True)]], size=22, gap=4)
works_for("Every type of person this works for.")

# Step 13: Break related beliefs
div(13, "Break The Related Beliefs")
head_photos("Headline…", ["Proof image", "Proof image", "Proof image"], note="Break a related false belief with examples.")
head_photos("My Example Headline…", ["Example image", "Example image", "Example image"], note="Example that breaks the belief.")
head_photos("My Example Headline…", ["Example image", "Example image"], note="Example that breaks the belief.")
head_photos("My Example Headline…", ["Example image"] * 4, note="Example that breaks the belief.")
head_photos("My Example Headline…", ["Example image", "Example image"], note="Example that breaks the belief.")
s = slide(note="Answer other questions and false beliefs.")
tx(s, 0.8, 1.5, W - 1.6, 4.0, [[G("Resolve Other Questions / False Beliefs Here…")], [N("And More Here…", size=36)]], 46, gap=40)
head_photos("Step #1: Headline", ["Image for this step"], sub="Sub-Headline", note="Step headline and sub-headline.")
head_photos("Step #2: Headline!", ["Image"] * 4, note="Step headline with examples.")

# Step 14: Restate
div(14, "Restate The New Belief As An Undeniable Truth")
s = slide(note="Restate Secret #1 as an undeniable truth.")
title(s, "Step #3: Headline!")
ph(s, (W - 3.4) / 2, 1.45, 3.4, 3.2, "Image")
tx(s, 1.0, 4.85, W - 2, 0.6, [[N("Secret #1: ", size=26), G("???", size=26)]], 26)
tx(s, 1.0, 5.4, W - 2, 0.9, "“How To [Result] Without [Pain].”", 22, font=BODY, bold=False, color=GRAY)

# Steps 15 to 19: Secret #2
div(15, "State The Secret #2")
secret_statement(2)
bridge_flow()
div(16, "Share Your Epiphany Bridge")
story_map()
for k in range(1, 5): step_slide(k)
s = slide(note="What people used to have to do (the old way).")
title(s, "What We Used To Have To Do…", x=0.9, align=L)
bullets(s, 1.1, 1.7, 7.4, 4.5, ["Example…"] * 4 + ["[The frustrating part]"], size=24, gap=8)
ph(s, 9.0, 1.8, 3.4, 4.2, "Photo of the old way")
s = slide(note="Introduce the new way.")
tx(s, 0.8, 1.6, W - 1.6, 4.0, [[N("A "), G("NEW", italic=True), N(" Way…")], [N("(A Better Way…)", size=40, font=BODY, bold=False, gray=True)]], 110, line=1.0)
s = slide(note="Offer logo.")
logo_ph(s, 3.2, 2.2, 6.9, 2.6)
div(17, "Show Other People's Results")
s = slide(note="Client video.")
video(s, 1.6, 0.7, W - 3.2, 5.8, "Client testimonial video")
div(18, "Break The Related Beliefs")
s = slide(note="One big proof image.")
ph(s, (W - 5.0) / 2, 0.6, 5.0, 5.9, "Proof image that breaks the belief")
div(19, "Restate The New Belief As An Undeniable Truth")
s = slide(note="Restate Secret #2 and get a yes in the chat.")
ph(s, 0.8, 0.9, 4.2, 5.4, "Photo")
tx(s, 5.5, 0.8, 7.1, 2.9, "Who Here Thinks (Your Offer) Is AWESOME!?!?!", 46, align=L, line=1.0)
tx(s, 5.5, 3.95, 7.1, 0.6, [[N("Secret #2: ", size=26), G("???", size=26)]], 26, align=L)
tx(s, 5.5, 4.55, 7.1, 1.2, "“How To [Result] Without [Pain].”", 22, font=BODY, bold=False, color=GRAY, align=L, anchor=TOP)

# Steps 20 to 24: Secret #3
div(20, "State The Secret #3")
secret_statement(3)
bridge_flow()
div(21, "Share Your Epiphany Bridge")
story_map()
for k in range(1, 5): step_slide(k)
s = slide(note="Photo with an arrow (Russell uses it to point at the chat or the next thing).")
ph(s, 1.0, 0.4, 4.6, 6.2, "Photo")
a = s.shapes.add_shape(MSO_SHAPE.CURVED_DOWN_ARROW, Inches(5.9), Inches(0.9), Inches(2.4), Inches(1.3))
a.fill.solid(); a.fill.fore_color.rgb = GOLD; a.line.fill.background()
tx(s, 8.4, 1.0, 4.2, 1.2, "[Point To This]", 28, align=L)
div(22, "Show Other People's Results")
head_photos("Headline Results!", ["Client result photo or screenshot"], note="One client result.")
div(23, "Break The Related Beliefs")
s = head_photos("", ["Image"], note="\"??? used to be hard, not anymore.\"")
tx(s, 0.7, 0.3, W - 1.4, 1.2, [[G("???"), N(" USED To Be Hard… Not Anymore")]], 40)
div(24, "Restate The New Belief As An Undeniable Truth")
three_secrets("Recap all three secrets.")

# Step 25: Transition to selling
div(25, "The Transition To Selling")
s = slide(note="If I follow [the 3 secrets], then [result]. Diagram: the ONE thing and the three secrets under it.")
title(s, [[N("If I Follow "), G("_____"), N("  Then "), G("_____"), N("…")]], y=0.4)
chip(s, 4.2, 1.7, 4.9, 1.1, "The ONE Thing", fill=INK, color=WHITE, size=30)
for k, (a_, b_) in enumerate([("Secret #1", "The Vehicle"), ("Secret #2", "Internal Beliefs"), ("Secret #3", "External Beliefs")]):
    x = 1.1 + k * 3.85
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(6.65), Inches(2.8), Inches(x + 1.6), Inches(3.6))
    ln.line.color.rgb = GRAY; ln.line.width = Pt(2)
    chip(s, x, 3.6, 3.2, 1.6, a_, sub=b_, size=26)

# Step 26: The question
div(26, "The Question")
head_photos("Let Me Ask You A Question…", ["Photo"], note="Ask permission to share the offer.")
s = slide(note="Offer logo.")
logo_ph(s, 3.2, 2.2, 6.9, 2.6)

# Step 27: What you're gonna get
div(27, "What You're Gonna Get…")
s = slide(note="Start of the offer.")
tx(s, 0.8, 1.5, W - 1.6, 4.0, "What You're Gonna Get…", 72)
s = slide(note="Core product title and a product image.")
title(s, [[N("Your "), G("Product"), N(" Title Here")]])
ph(s, (W - 3.4) / 2, 1.5, 3.4, 4.9, "Product box or mockup", kind="Product")
emotion_logic()

# Step 28: recap of deliverables
div(28, "Quick High-Level Recap Of Deliverables")
head_photos([[N("Your "), G("Product"), N(" Title Here")]], ["Deliverable image", "Deliverable image", "Deliverable image"],
            note="Quick high-level recap of what's inside.")

# Step 29: case studies
div(29, "Case Studies")
for k in (1, 2, 3): testimonial(k)
s = slide(note="Case study video.")
video(s, 1.6, 0.7, W - 3.2, 5.8, "Case study video")

# Step 30: who this works for
div(30, "Who This Works For (All-Inclusive)")
works_for("Everyone this works for, all-inclusive.")

# Step 31: #1 reason people don't get started
div(31, "Destroy The #1 Reason People Don't Get Started")
s = slide(note="The #1 thing they think they need first, and how you give it to them.")
ph(s, 0.8, 0.9, 4.0, 5.4, "Photo")
tx(s, 5.3, 0.8, 7.3, 0.8, "Don't Have A ??? Yet?", 36, align=L)
tx(s, 5.3, 1.6, 7.3, 1.3, [[G("Don't Worry!!!")]], 68, align=L)
tx(s, 5.3, 3.2, 7.3, 2.6, ["1st) Insert Offer Here…", "2nd) Insert Offer Here…"], 34, align=L, anchor=TOP, gap=14)

# Step 32: stack #1
div(32, "Stack Slide #1")
stack([("Insert Your Offer Here", "($?,??? Value)")], "$???")

# Step 33: element #2, the tools
div(33, "Introduce Element #2: The Tools")
head_photos("Your Headline Here", ["Image of the tools"], note="Introduce the tools.")
emotion_logic()
s = slide(note="What members get.")
title(s, "What Our Members Get…")
bullets(s, 2.4, 1.8, 8.6, 4.3, ["Insert Offer Here…", "Insert Another Offer Here…", "And Yet Another Offer Here…", [N("And MORE!!!", bold=True)]], size=28, gap=12)
fan("You'll Be Able To…", 6, "Screenshot of the tool", note="Screenshots of what the tools let them do.")

# Step 34: able to / get rid of
div(34, "You'll Be Able To… You'll Be Able To Get Rid Of…")
s = slide(note="Everything they get to stop doing.")
title(s, "And You'll Be Able To Get Rid Of…")
bullets(s, 1.4, 1.55, 5.2, 4.9, ["Example"] * 8, size=19, gap=2)
bullets(s, 7.0, 1.55, 5.2, 4.9, ["Example"] * 7 + [[N("And So Much More…", bold=True)]], size=19, gap=2)

div(35, "The Problem This Tool Solved For You")
head_photos("Your Headline Here", ["Image of the problem it solved"], note="The problem this tool solved for you.")
div(36, "How Much Time / Money This Tool Will Save Them")
head_photos("Your Headline Here", ["Image: time or money saved"], note="How much time or money it saves them.")
div(37, "Break Related Beliefs About The Tools")
s = slide(note="Biggest concern about the tools, and why they don't need to worry.")
tx(s, 0.8, 1.4, W - 1.6, 4.2, [[N("Resolve Big Concerns Here…", size=50)], [N("Don't Worry, "), G("____________"), N("!")]], 40, gap=50)
s = slide(note="Other concerns.")
tx(s, 0.8, 1.4, W - 1.6, 4.2, "Resolve Other Concerns", 56)

# Step 38: stack #2
div(38, "Stack Slide #2")
stack([("Insert Your Offer Here", "($?,??? Value)")] * 2, "$?,???")

# Steps 39 to 43: by-product #1
div(39, "Introduce Tangible By-Product #1 (Related To Secret #1)")
head_photos("The Next Thing You Need…", ["Image of by-product #1"], note="Tangible by-product tied to Secret #1.")
s = slide(note="Offer logo or by-product logo.")
logo_ph(s, 3.2, 2.2, 6.9, 2.6, "By-product logo")
emotion_logic()
div(40, "Pain And Cost")
s = slide(note="The pain and cost of doing it without this.")
ph(s, (W - 5.0) / 2, 0.6, 5.0, 5.9, "Image of the pain and cost")
div(41, "Ease And Speed For Them")
s = slide(note="Everything inside, and how easy and fast it is.")
title(s, "Everything Inside…", x=0.9, align=L)
bullets(s, 1.1, 1.65, 7.4, 4.7, ["Your Offer Value…"] * 5 + [[N("And More…", bold=True)]], size=22, gap=8)
ph(s, 9.0, 1.8, 3.4, 4.2, "Product image")
div(42, "Break Related Beliefs")
fan("Why This Is So Easy…", 5, "Screenshot", note="Why this is so easy.")
div(43, "Stack Slide #3")
stack([("Insert Your Offer Here", "($?,??? Value)")] * 3, "$?,???")

# Steps 44 to 48: by-product #2
div(44, "Introduce Tangible By-Product #2 (Related To Secret #2)")
head_photos("The Next Thing You Need…", ["Image of by-product #2"], note="Tangible by-product tied to Secret #2.")
emotion_logic()
div(45, "Pain And Cost")
s = slide(note="The hard way, with real costs and time.")
title(s, "The Hard Way (For Past ?? Years)", x=0.9, align=L)
bullets(s, 1.1, 1.6, 7.4, 4.7, ["Example", [N("Important Example ($???)", bold=True)], "Example ($???)", "Example ($???)",
                                 "Example ($???)", "Example ($???)", [N("My Up Front Costs = $?,??? PER ???", bold=True)],
                                 [N("Time: ???", bold=True)]], size=19, gap=4)
ph(s, 9.0, 1.8, 3.4, 4.2, "Photo of the hard way")
div(46, "Ease And Speed For Them")
s = slide(note="Offer logo.")
logo_ph(s, 3.2, 2.2, 6.9, 2.6)
div(47, "Break Related Beliefs")
fan("Why It's So Much Easier…", 7, "Screenshot", note="Why it's so much easier.")
s = slide(note="Offer title and logo.")
title(s, "Offer Title…", y=0.9)
logo_ph(s, 3.2, 2.4, 6.9, 2.6)
div(48, "Stack Slide #4")
stack([("Insert Your Offer Here", "($?,??? Value)")] * 4, "$??,???")

# Steps 49 to 54: by-product #3
div(49, "Introduce Tangible By-Product #3 (Related To Secret #3)")
head_photos("And… The Last Thing You Need?", ["Image of by-product #3"], note="Tangible by-product tied to Secret #3.")
emotion_logic()
div(50, "Pain And Cost")
s = slide(note="The pain and cost.")
ph(s, (W - 5.0) / 2, 0.6, 5.0, 5.9, "Image of the pain and cost")
div(51, "Ease And Speed For Them")
s = slide(note="Why it's so fast or easy.")
title(s, "Why It's So Fast Or Easy…")
for i in range(3):
    b = ph(s, 1.3 + i * 3.8, 1.9 + (0.3 if i == 1 else 0), 3.0, 3.8, "Screenshot", rot=(-8, 4, 10)[i]); shadow(b)
div(52, "Break Related Beliefs")
head_photos("Proof / Case Study…", ["Proof or case study image"], note="Proof or a case study.")
div("53 and 54", "Stack Slide #5 (Related To Secret #3)")
stack([("Insert Your Offer Here", "($?,??? Value)")] * 4 + [("Insert Your Offer Here", "($??? Value)")], "$??,???")

# Step 55: if / all statements
div(55, "If / All Statements")
s = slide(note="If all this did was [result], would it be worth it?")
title(s, "If All This Did Was…")
tx(s, 1.4, 1.6, W - 2.8, 4.8, [[N("FINALLY get you [result]… ", font=BODY, size=22, bold=False), N("Would it be worth it?", font=BODY, size=22)],
                               [N("Help you [result]… ", font=BODY, size=22, bold=False), N("Would it be worth it?", font=BODY, size=22)],
                               [N("Give you [result]… ", font=BODY, size=22, bold=False), N("Would it be worth it?", font=BODY, size=22)]],
   22, font=BODY, align=L, anchor=TOP, gap=22)

# Step 56: I had 2 choices
div(56, "I Had 2 Choices")
s = slide(note="The two choices you had.")
title(s, "I Had Two Choices…")
for k, lab in enumerate(["First Option", "Second Option"]):
    x = 0.9 + k * 5.9
    rr(s, x, 1.65, 5.55, 4.4)
    tx(s, x + 0.45, 1.95, 4.6, 0.7, lab, 32, align=L)
    tx(s, x + 0.45, 2.8, 4.6, 3.0, "[What this option was, and where it would have led.]", 20, font=BODY, bold=False, align=L, anchor=TOP, line=1.2)

# Step 57: what would the end result be worth
div(57, "What Would The End Result Be Worth?")
s = slide(note="What one successful result is worth to them.")
tx(s, 0.8, 0.45, W - 1.6, 0.9, [[N("What's "), G("(Your Offer)"), N(" Worth To You?")]], 40)
tx(s, 0.8, 1.6, W - 1.6, 2.6, ["One Successful (Example)…?", "$?? Month? $?? Month? More…?", "How Much Would You Pay To Get:"], 30, line=1.1, gap=10)
tx(s, 0.8, 4.4, W - 1.6, 1.3, [[G("(Your Offer)")]], 72)
head_photos("Show The TRUE Cost…", ["Image: what it really costs to do it alone"], note="The true cost of not doing this.")
head_photos("Show How This Isn't A Cost, But An Investment…", ["Image: the return"], note="Why it's an investment, not a cost.", size=36)

# Step 58: price drop
div(58, "Price Drop")
s = slide(note="The general public price, then why they're getting a better deal.")
tx(s, 0.8, 0.7, W - 1.6, 2.0, [[N("You Can See Why It's A Good Deal At "), G("$???")]], 54, line=1.0)
tx(s, 0.8, 3.0, W - 1.6, 1.0, [[G("$???"), N(" (For General Public)")]], 40)
tx(s, 0.8, 4.3, W - 1.6, 1.2, "Because You Are Special…", 50)

# Step 59: price reveal
div(59, "Price Reveal")
s = slide(note="Today's price and the link.")
ph(s, 0.0, 0.0, 5.4, H, "Host photo or offer image")
link_pill(s, y=4.6, x=5.9)
tx(s, 5.9, 1.2, 6.9, 1.0, "Get Started NOW For Just", 40, align=L)
tx(s, 5.9, 2.3, 7.0, 1.8, [[G("$??? Today", italic=False)]], 84, align=L)

# Step 60: price justification
div(60, "Price Justification")
s = slide(link=True, note="A bonus that alone is normally worth more than the price, free today.")
logo_ph(s, 4.4, 0.4, 4.5, 1.3)
tx(s, 0.8, 1.95, W - 1.6, 1.4, "Get (Timeframe) Of The (Your Offer) Is Normally $???", 36, line=1.0)
tx(s, 0.8, 3.45, W - 1.6, 1.1, [[G("You Get It FREE")]], 70)
tx(s, 0.8, 4.65, W - 1.6, 0.8, "(With Your Investment Today!)", 34)
s = slide(link=True, note="Photo, with the link.")
ph(s, (W - 4.4) / 2, 0.5, 4.4, 5.5, "Photo")

# Step 61: two choices
div(61, "You've Got 2 Choices")
s = slide(link=True, note="Their two choices: do nothing, or get started.")
tx(s, 0.8, 0.45, W - 1.6, 0.9, [[N("Now "), G("YOU"), N(" Have Two Choices")]], 44)
for k, (lab, t) in enumerate([("First Option", "Do nothing: [what happens if nothing changes]."), ("Second Option", "[Get started today, and what happens next].")]):
    x = 0.9 + k * 5.9
    rr(s, x, 1.65, 5.55, 3.4)
    tx(s, x + 0.45, 1.9, 4.6, 0.7, lab, 32, align=L)
    tx(s, x + 0.45, 2.7, 4.6, 2.2, t, 20, font=BODY, bold=False, align=L, anchor=TOP, line=1.2)
tx(s, 0.9, 5.3, W - 1.8, 0.8, "[One more line to tip the decision.]", 20, font=BODY, bold=False, color=GRAY)

# Step 62: guarantee
div(62, "Guarantee")
s = slide(link=True, note="Your guarantee, in plain words.")
tx(s, 0.8, 0.6, W - 1.6, 1.1, [[G("?? Day"), N(" Guarantee…")]], 56)
rr(s, 1.6, 1.95, W - 3.2, 0.06, fill=GOLD, shad=False, radius=0.03)
tx(s, 1.4, 2.4, W - 2.8, 3.4, "[What the guarantee covers, how long it lasts and how to use it.]", 32, line=1.1)

# Step 63: the real question
div(63, "The Real Question Is This…")
s = slide(link=True, note="It's not whether the program works, it's whether they will.")
tx(s, 0.8, 0.6, W - 1.6, 1.1, "The Real Question Is…", 56)
rr(s, 1.6, 1.95, W - 3.2, 0.06, fill=GOLD, shad=False, radius=0.03)
tx(s, 1.4, 2.4, W - 2.8, 3.4, [[N("[The real question they need to answer for themselves, ending on the key phrase: "), G("[key phrase]"), N("!]")]], 32, line=1.1)

# Step 64: stack
div(64, "Stack Slide")
stack([("Insert Your Offer Here", "($?,??? Value)")] * 4 + [("Insert Your Offer Here", "($??? Value)")], "$??,???",
      note="The full stack, every item and its value.")

# Step 65: urgency / scarcity
div(65, "Urgency / Scarcity Bonus")
s = slide(link=True, note="Fast-action bonus for the first ?? people. Only offer what's real.")
tx(s, 0.8, 1.7, W - 1.6, 2.5, [[N("For The "), G("First ?? People…")]], 66)
s = slide(link=True, note="What members get.")
title(s, "What Our (Your Offer) Members Get…")
bullets(s, 2.4, 1.7, 8.6, 4.2, ["Insert Your Offer Here…"] * 3 + [[N("And MORE!!!", bold=True)]], size=28, gap=12)
s = slide(note="The fast-action bonus: what the first ?? people get.")
title(s, "For The First ?? People…")
bullets(s, 2.0, 1.6, 9.4, 3.6, [[N("??? Your ???… "), N("UNLIMITED ???!", bold=True)], [N("??? Your ???… "), N("???!", bold=True)],
                                 [N("??? Your ???… "), N("UNLIMITED ???!", bold=True)], [N("You Get "), N("_______", bold=True), N(" !!!!!")]], size=24, gap=10)
tx(s, 0.8, 5.25, W - 1.6, 1.0, [[N("Total Value: "), G("Priceless")]], 48)

# Step 66: close and Q&A
div(66, "Closing Call-To-Action, Q&A Slide")
s = slide(note="Introduce financing or payment plans, and the link.")
title(s, "Introduce Financing")
ph(s, (W - 3.2) / 2, 1.45, 3.2, 3.2, "Payment plan or financing image")
rr(s, 1.6, 4.95, W - 3.2, 1.25, fill=WHITE)
tx(s, 1.6, 5.0, W - 3.2, 0.65, "Get Started Now: [Your Offer Link]", 26)
tx(s, 1.6, 5.6, W - 3.2, 0.5, "Already A (Your Offer) Member? Log in to your account FIRST, then go to the above URL.", 13, font=BODY, bold=False, color=GRAY)
# final Q&A screen: stack, host camera, countdown, price, link, questions
s = slide(foot=False, note="Leave this up during Q&A: stack, your camera, countdown, price, link and questions.")
card = rr(s, 0.4, 0.4, 5.6, 2.9, fill=WHITE)
tx(s, 0.6, 0.5, 5.2, 0.5, "What You're Gonna Get…", 20)
for i in range(5):
    tx(s, 0.75, 1.0 + i * 0.3, 3.4, 0.3, "Insert Your Offer Here", 12, font=BODY, bold=False, align=L)
    tx(s, 4.1, 1.0 + i * 0.3, 1.7, 0.3, "($?,??? Value)", 12, font=BODY, bold=True, align=R)
tx(s, 0.6, 2.6, 5.2, 0.6, [[N("Total Value: "), G("$??,???")]], 26)
ph(s, 0.4, 3.5, 5.6, 2.3, "Your live camera", kind="Host Camera", dark=True)
cd = rr(s, 0.4, 5.95, 5.6, 1.2, fill=INK)
tx(s, 0.4, 5.95, 5.6, 1.2, [[G("29:50", italic=False)]], 60)
tx(s, 6.5, 0.55, 6.4, 0.8, "Get Started NOW For Just", 34, align=L)
tx(s, 6.5, 1.3, 6.4, 1.5, [[G("$??? Today", italic=False)]], 84, align=L)
b = rr(s, 6.5, 3.0, 6.3, 0.62, fill=GOLD, radius=0.31, shad=False)
p = b.text_frame.paragraphs[0]; p.alignment = C
r = p.add_run(); r.text = "Get Started Now: [Your Offer Link]"; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(16); r.font.color.rgb = INK
rr(s, 6.5, 3.95, 6.3, 3.2, fill=WHITE)
tx(s, 6.8, 4.15, 5.7, 0.6, "Questions:", 28, align=L)
tx(s, 6.8, 4.8, 5.7, 2.1, "I'll Post Your Questions Here…", 20, font=BODY, bold=False, color=GRAY, align=L, anchor=TOP)

prs.core_properties.title = "Perfect Webinar Template (Chris Conder Branding)"
prs.core_properties.author = "Chris Conder"
prs.save(OUT)
print(len(prs.slides._sldIdLst), "slides ->", OUT)
