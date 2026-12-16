#!/usr/bin/env python3
"""Build the Identity Shift(TM) masterclass deck V1.2 (build-up slides).

Usage: python3 build_deck_v2.py beats-v1.2.txt out.pptx
The beats file (see its header) holds the on-screen words, one sentence per click.
Within an idea ("beat") each click adds the next sentence: earlier lines turn gray,
the newest line is dark with its key phrase in gold. The text clears at the next idea
while the photo or model stays in the same place. Images come from slides/assets/.
"""
import re, sys, os, json
from PIL import Image, ImageDraw, ImageChops
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

BEATS, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
ASSETS = os.path.join(HERE, "assets")
CACHE = os.path.join(os.path.dirname(os.path.abspath(OUT)), "_imgcache_v2")
os.makedirs(CACHE, exist_ok=True)

BG = RGBColor(0xEB, 0xEA, 0xEB); INK = RGBColor(0x0C, 0x09, 0x0D)
GOLD = RGBColor(0xF3, 0xBE, 0x53)  # brand gold #F3BE53
GRAY = RGBColor(0x63, 0x5D, 0x5C); LINE = RGBColor(0xD6, 0xD3, 0xD6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); DIM = RGBColor(0x8C, 0x85, 0x88)
HEAD, BODY = "Barlow", "Poppins"
W, H = 13.333, 7.5
FOOT_TOP = 6.4  # text stays above the link footer

LOGO = os.path.join(REPO, "site-src/assets/identity-shift-logo.png")
CHRIS = os.path.join(REPO, "personal-site/assets/chris.jpg")
SIG = os.path.join(REPO, "personal-site/assets/signature.png")
TITLE_SUB = ("Discover why you keep procrastinating, second-guessing and holding yourself back, "
             "even when you know you're capable of more.")

# ---------- highlighting (one key phrase per sentence) ----------
KEYS = ["outperform, outgrow or outearn your identity", "Identity Shift™ Protocol", "Identity Audit™",
        "Identity Shift™ Accelerator", "Vision → Results™ Playbook", "Identity Shift™", "identity shifting",
        "shift your identity", "shift their identities", "your identity", "my identity", "new identity",
        "current identity", "ideal identity", "identity", "act as if", "self-image", "beliefs",
        "capable of more", "in your own way", "in my own way", "your own way", "thermostat", "sprinting", "spiraling",
        "self-sabotage", "subconscious program", "foundation", "recipe", "principles", "evaluate", "design",
        "plant", "water", "Riley", "for FREE", "FREE", "kickoff call", "graduation call", "2027 Battle Plan Workshop",
        "community", "live coaching", "coaching", "eight", "seven days", "Eight spots", "Seven days",
        "fair", "heroin overdose", "wake-up call", "now or never", "it worked", "become", "becoming",
        "state", "behavior", "results", "reflection", "smile first", "money", "impact", "higher level",
        "consistent", "confident", "enough", "Simplicity", "your own desires", "Easy Pay", "VIP"]
MONEY = (r"\$[\d,.]+(?:\s?(?:million|\+|/month))?\+?(?:\s(?:in sales|a month|in a single week))?"
         r"|\d+ days|\d+,?\d* (?:people|years)|top salesperson|top three|20% off")

def split_hl(text):
    if "*" in text:
        parts = re.split(r"\*(.+?)\*", text)
        return [(p, i % 2 == 1) for i, p in enumerate(parts) if p]
    m = re.search(MONEY, text)
    if not m:
        for k in KEYS:
            m = re.search(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", text, re.I)
            if m: break
    if not m:
        return [(text, False)]
    a, b = m.span()
    out = []
    if a: out.append((text[:a], False))
    out.append((text[a:b], True))
    if b < len(text): out.append((text[b:], False))
    return out

def plain(t):
    return t.replace("*", "")

# ---------- drawing helpers ----------
prs = Presentation()
prs.slide_width = Inches(W); prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]

def new_slide(bg=BG):
    s = prs.slides.add_slide(BLANK)
    f = s.background.fill; f.solid(); f.fore_color.rgb = bg
    return s

def set_spc(run, spc):
    run.font._element.set("spc", str(spc))

def text(s, x, y, w, h, content, size, font=HEAD, bold=True, color=INK, hl=GOLD, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, spc=None, italic_hl=True, caps=False, line=None, name=None, use_hl=True):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    paras = content if isinstance(content, list) else [content]
    for pi, ptxt in enumerate(paras):
        p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
        p.alignment = align
        if line: p.line_spacing = line
        segs = split_hl(ptxt) if (font == HEAD and use_hl) else [(plain(ptxt), False)]
        for seg, is_hl in segs:
            r = p.add_run(); r.text = seg
            r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
            r.font.color.rgb = hl if is_hl else color
            if is_hl and italic_hl: r.font.italic = True
            if spc is not None: set_spc(r, spc)
            if caps: r.font._element.set("cap", "all")
    return tb

def shadow(shape, blur=18, dist=6, alpha=22):
    spPr = shape._element.spPr
    eff = etree.SubElement(spPr, qn("a:effectLst"))
    sh = etree.SubElement(eff, qn("a:outerShdw"), blurRad=str(int(blur * 12700)), dist=str(int(dist * 12700)),
                          dir="5400000", algn="t", rotWithShape="0")
    c = etree.SubElement(sh, qn("a:srgbClr"), val="0C090D")
    etree.SubElement(c, qn("a:alpha"), val=str(alpha * 1000))

def rrect(s, x, y, w, h, fill=WHITE, radius=0.25, line=None, shad=True, name=None):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = min(0.5, radius / min(w, h))
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line: shp.line.color.rgb = line; shp.line.width = Pt(1.25)
    else: shp.line.fill.background()
    if shad: shadow(shp)
    if name: shp.name = name
    shp.text_frame.text = ""
    return shp

def gradient(card):
    """offer-card gradient from the funnel (#6E6766 -> #4A4544)"""
    card.fill.gradient(); card.fill.gradient_angle = 90
    st = card.fill.gradient_stops
    st[0].color.rgb = RGBColor(0x6E, 0x67, 0x66); st[0].position = 0
    st[1].color.rgb = RGBColor(0x4A, 0x45, 0x44); st[1].position = 1.0

def pill(s, label, cx=None, y=0.55, x=None, dark_bg=False):
    if not label: return 0
    w = 0.55 + len(label) * 0.14
    if x is None: x = (cx if cx is not None else W / 2) - w / 2
    p = rrect(s, x, y, w, 0.46, fill=INK if not dark_bg else RGBColor(0x26, 0x22, 0x27), radius=0.23,
              shad=not dark_bg, name="Pill")
    tf = p.text_frame; tf.margin_left = tf.margin_right = Inches(0.1); tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.word_wrap = False
    para = tf.paragraphs[0]; para.alignment = PP_ALIGN.CENTER
    r = para.add_run(); r.text = label
    r.font.name = BODY; r.font.bold = True; r.font.size = Pt(13); r.font.color.rgb = GOLD
    set_spc(r, 200); r.font._element.set("cap", "all")
    return w

def num_circle(s, x, y, d, label, size=22, fill=GOLD, color=INK):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = fill; c.line.fill.background()
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    r.font.name = HEAD; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = color
    return c

def prep_image(path, box_w, box_h, mode="cover", radius_in=0.25):
    key = "%s_%s_%.2f_%.2f" % (os.path.basename(path).rsplit(".", 1)[0], mode, box_w, box_h)
    out = os.path.join(CACHE, key + ".png")
    if os.path.exists(out): return out
    im = Image.open(path).convert("RGBA")
    ar = box_w / box_h
    PX = 1400
    tw, th = (PX, int(PX / ar)) if ar >= 1 else (int(PX * ar), PX)
    if mode == "cover":
        iw, ih = im.size
        if iw / ih > ar:
            nw = int(ih * ar); x0 = (iw - nw) // 2; im = im.crop((x0, 0, x0 + nw, ih))
        else:
            nh = int(iw / ar); y0 = int((ih - nh) * 0.25); im = im.crop((0, y0, iw, y0 + nh))
        canvas = im.resize((tw, th), Image.LANCZOS)
    else:
        canvas = Image.new("RGBA", (tw, th), (255, 255, 255, 255))
        pad = int(min(tw, th) * 0.06)
        sc = min((tw - 2 * pad) / im.size[0], (th - 2 * pad) / im.size[1])
        im = im.resize((max(1, int(im.size[0] * sc)), max(1, int(im.size[1] * sc))), Image.LANCZOS)
        canvas.alpha_composite(im, ((tw - im.size[0]) // 2, (th - im.size[1]) // 2))
    r = int(radius_in / box_w * tw)
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw - 1, th - 1), r, fill=255)
    canvas.putalpha(ImageChops.multiply(canvas.getchannel("A"), mask))
    canvas.save(out, optimize=True)
    return out

def picture(s, path, x, y, w, h, mode="cover", shad=True, name="Photo"):
    if mode == "model":
        iw, ih = Image.open(path).size
        sc = min(w / iw, h / ih); pw, ph = iw * sc, ih * sc
        pic = s.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))
        pic.name = name
        return pic
    pic = s.shapes.add_picture(prep_image(path, w, h, mode), Inches(x), Inches(y), Inches(w), Inches(h))
    pic.name = name
    if shad: shadow(pic, blur=30, dist=10, alpha=28)
    return pic

def wrap_count(t, sz, w, em=0.44):
    cpl = w * 72 / (sz * em)
    n, cur = 1, 0
    for wd in plain(t).split():
        L = len(wd) + (1 if cur else 0)
        if cur + L > cpl: n += 1; cur = len(wd)
        else: cur += L
    return n

def fit_size(t, big=60, box_w=11.5, lines=3, min_size=26):
    for sz in range(big, min_size - 1, -2):
        if wrap_count(t, sz, box_w, 0.50) <= lines: return sz
    return min_size

LH, GAP = 1.24, 0.42  # line height and paragraph gap, in ems

def block_h(lines, sz, w):
    n = sum(wrap_count(l, sz, w) for l in lines)
    return (n * LH + (len(lines) - 1) * GAP) * sz / 72

def fit_block(lines, w, h, big, small):
    for sz in range(big, small - 1, -2):
        if block_h(lines, sz, w) <= h: return sz
    return small

def build_text(s, lines, k, box, big, small, align=PP_ALIGN.CENTER, dark=False, vcenter=True):
    """draw lines[:k] in a block sized and placed for all lines (so nothing jumps)"""
    x, y0, w, h = box
    sz = fit_block(lines, w, h, big, small)
    bh = block_h(lines, sz, w)
    y = y0 + (max(0, (h - bh) / 2) if vcenter else 0)
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(bh + 0.25))
    tb.name = "Build Text"
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(lines[:k]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = 1.0
        if i: p.space_before = Pt(sz * GAP)
        newest = i == k - 1
        segs = split_hl(ln) if newest else [(plain(ln), False)]
        for seg, is_hl in segs:
            r = p.add_run(); r.text = seg
            r.font.name = HEAD; r.font.bold = True; r.font.size = Pt(sz)
            if newest:
                r.font.color.rgb = GOLD if is_hl else (WHITE if dark else INK)
                if is_hl: r.font.italic = True
            else:
                r.font.color.rgb = DIM if dark else GRAY
            set_spc(r, -60 if sz >= 34 else -30)
    return sz

def notes(s, txt):
    if txt: s.notes_slide.notes_text_frame.text = txt

CHECK = os.path.join(CACHE, "check.png")
_ci = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
ImageDraw.Draw(_ci).line([(30, 105), (80, 155), (170, 50)], fill=(12, 9, 13, 255), width=30, joint="curve")
_ci.save(CHECK)

# ---------- visuals held behind a beat ----------
STAGES = [("Awareness", "Evaluate", "Stage 1"), ("Alignment", "Design", "Stage 2"), ("Actualization", "Plant & Water", "Stage 3")]

def draw_proto_cards(s, hl):
    pill(s, "The Identity Shift™ Protocol", y=0.5)
    for k, (name, key, st) in enumerate(STAGES):
        x = 0.95 + k * 3.9
        active = hl == name
        rrect(s, x, 1.25, 3.55, 2.35, fill=INK if active else WHITE, name="Stage Card")
        text(s, x, 1.45, 3.55, 0.35, st, 13, font=BODY, bold=True, color=GOLD if active else GRAY, caps=True, spc=200)
        text(s, x + 0.15, 1.85, 3.25, 0.8, name, 36, color=WHITE if active else INK, spc=-80, use_hl=False)
        text(s, x, 2.75, 3.55, 0.45, key, 17, font=BODY, bold=True, color=WHITE if active else GRAY)

def draw_months(s, full):
    t = "*12 Months* Of Identity Shift™" if full else "An *8-Week* Implementation Period"
    text(s, 0.9, 1.1, 11.5, 0.7, t, 38, spc=-80)
    bw, gap, x0, y = 0.82, 0.155, 0.9, 2.0
    for m in range(12):
        x = x0 + m * (bw + gap)
        core = m < 2
        if core: fill, col, ln = INK, WHITE, None
        elif full: fill, col, ln = GOLD, INK, None
        else: fill, col, ln = None, GRAY, LINE
        b = rrect(s, x, y, bw, 1.0, fill=fill, radius=0.16, line=ln, shad=core or full, name="Month")
        text(s, x, y + 0.08, bw, 0.4, str(m + 1), 26, color=col, use_hl=False)
        text(s, x, y + 0.55, bw, 0.3, "Month", 10, font=BODY, bold=True, color=col)
    text(s, x0, 3.12, 2 * bw + gap, 0.4, "8-Week Program", 14, font=BODY, bold=True, color=INK)
    if full:
        text(s, x0 + 2 * (bw + gap), 3.08, 10 * bw + 9 * gap, 0.5, "+10 Months FREE", 22, color=INK, use_hl=False)

CARDS = {
    "vip": ("VIP Only", "Additional *Private Support*",
            ["4 Additional Private Coaching Calls", "Unlimited DM Coaching", "Weekly Accountability For 8 Weeks",
             "Plus Your Kickoff & Graduation Calls"]),
    "battle": ("Live Workshop", "2027 *Battle Plan* Workshop",
               ["Review How 2026 Went", "Get Clear On Your 2027 Vision", "Design Your Goals & Action Plan",
                "Install The Playbook"]),
}

def draw_card(s, which):
    lab, title, items = CARDS[which]
    x, y, w, h = 0.75, 0.8, 5.6, 5.9
    rrect(s, x, y, w, h, fill=INK, radius=0.3, name="Feature Card")
    pill(s, lab, x=x + 0.5, y=y + 0.55, dark_bg=True)
    text(s, x + 0.5, y + 1.2, w - 1.0, 1.5, title, 40, color=WHITE, hl=GOLD, align=PP_ALIGN.LEFT, spc=-80, line=0.95,
         anchor=MSO_ANCHOR.TOP)
    for k, it in enumerate(items):
        yy = y + 2.85 + k * 0.72
        num_circle(s, x + 0.5, yy, 0.46, str(k + 1), 18)
        text(s, x + 1.15, yy - 0.05, w - 1.6, 0.56, it, 15, font=BODY, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

def photo_geom(v):
    if v.get("size"):
        pw, ph = v["size"]
    elif v.get("contain"):
        iw, ih = Image.open(v["img"]).size
        pw, ph = (7.3, 4.6) if iw / ih > 1.6 else (6.0, 5.9)
    else:
        pw, ph = 5.6, 5.9
    return pw, ph

def r_beat(lines, vis, pill_lab, footer, dark=False):
    """one slide per click"""
    kind = vis["k"]
    bottom = FOOT_TOP if footer else 6.95
    for k in range(1, len(lines) + 1):
        s = new_slide(INK if dark else BG)
        if kind == "none" or dark:
            top = 1.3 if pill_lab else 0.7
            if pill_lab: pill(s, pill_lab, dark_bg=dark)
            big = 64 if (len(lines) == 1 and len(plain(lines[0])) < 60) else 56
            build_text(s, lines, k, (1.05, top, 11.2, min(bottom, 6.6) - top), big, 26, dark=dark)
        elif kind in ("photo", "card"):
            if kind == "photo":
                pw, ph = photo_geom(vis)
                picture(s, vis["img"], 0.75, (H - ph) / 2 - (0.12 if footer else 0), pw, ph,
                        mode="contain" if vis.get("contain") else "cover")
            else:
                pw = 5.6; draw_card(s, vis["which"])
            tx = 0.75 + pw + 0.6; tw = W - tx - 0.7
            lab = vis.get("label") or pill_lab
            top = 1.0
            if lab:
                pill(s, lab, x=tx, y=1.0); top = 1.7
            build_text(s, lines, k, (tx, top, tw, min(bottom, 6.5) - top), 46, 20, align=PP_ALIGN.LEFT)
        elif kind == "model":
            if pill_lab: pill(s, pill_lab, y=0.35)
            picture(s, vis["img"], 1.0, 0.9, 11.33, 3.75, mode="model", shad=False, name="Model")
            build_text(s, lines, k, (1.0, 4.85, 11.33, bottom - 4.85), 38, 20)
        elif kind == "proto":
            hl = vis["hl"]
            if hl == "auto":
                last = plain(lines[k - 1]).rstrip(".")
                hl = last if last in [z[0] for z in STAGES] else None
            draw_proto_cards(s, hl)
            build_text(s, lines, k, (1.0, 3.95, 11.33, bottom - 3.95), 44, 22)
        elif kind == "months":
            if pill_lab: pill(s, pill_lab, y=0.4)
            draw_months(s, vis["full"])
            build_text(s, lines, k, (1.0, 3.85, 11.33, bottom - 3.85), 40, 22)
        notes(s, plain(lines[k - 1]))
        if footer: link_footer(s)

# ---------- single-slide templates ----------
def r_title():
    s = new_slide()
    picture(s, CHRIS, 0.8, 0.9, 4.6, 5.7, name="Chris Photo")
    pill(s, "Free Live Masterclass", x=6.1, y=1.25)
    text(s, 6.1, 1.95, 6.6, 2.3, "Stop Getting *In Your Own Way*", 62, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spc=-150, line=0.92)
    text(s, 6.1, 4.25, 6.4, 1.3, TITLE_SUB, 17, font=BODY, bold=False, color=GRAY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.25)
    s.shapes.add_picture(SIG, Inches(6.1), Inches(5.55), Inches(2.4))
    text(s, 8.75, 5.6, 4, 0.5, "Chris Conder · Founder, Identity Shift™", 13, font=BODY, bold=False, color=GRAY, align=PP_ALIGN.LEFT)
    notes(s, "Title slide. Welcome everyone as they arrive.")

def r_divider(pl, t):
    s = new_slide(INK)
    pill(s, pl, y=2.15, dark_bg=True)
    text(s, 1.0, 2.85, 11.3, 2.4, t, 60, color=WHITE, hl=GOLD, spc=-120, line=0.98, anchor=MSO_ANCHOR.TOP)
    notes(s, pl + ": " + plain(t))

SECRETS = ["Why You Keep Getting In Your Own Way", "How To Become The Person Your Next Level Requires",
           "How To Make The Shift Without Overhauling Your Life"]
TAKEAWAYS = ["You can't consistently outperform, outgrow or outearn your identity.",
             "Who you've become doesn't have to dictate who you become next.",
             "You have a process you can follow: evaluate your current identity, design your new identity, and plant and water the seeds."]

def r_secret_cards(pl, shown, takes, footer=False):
    s = new_slide()
    pill(s, pl, y=0.6)
    cw, ch, y = 3.8, 5.0 if takes is not None else 4.3, 1.45
    for k in range(3):
        x = 0.75 + k * (cw + 0.267)
        if k >= shown:
            rrect(s, x, y, cw, ch, fill=None, line=LINE, shad=False, name="Card Placeholder")
            continue
        rrect(s, x, y, cw, ch, name="Secret Card")
        num_circle(s, x + 0.4, y + 0.4, 0.75, str(k + 1), 28)
        text(s, x + 1.3, y + 0.55, cw - 1.5, 0.45, "Secret #%d" % (k + 1), 13, font=BODY, bold=True, color=GRAY,
             caps=True, spc=200, align=PP_ALIGN.LEFT)
        text(s, x + 0.4, y + 1.4, cw - 0.8, 1.6, SECRETS[k], 24, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
             spc=-40, line=0.98, use_hl=False)
        if takes is not None and k < takes:
            text(s, x + 0.4, y + 3.25, cw - 0.8, 1.6, TAKEAWAYS[k], 15, font=BODY, bold=k == takes - 1,
                 color=INK if k == takes - 1 else GRAY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.2)
    notes(s, SECRETS[shown - 1] if takes is None or takes < shown else TAKEAWAYS[takes - 1])
    if footer: link_footer(s)

OBJECTIONS = ["I don't have enough time.", "I don't have a lot of money.", "I've already tried everything.",
              "The people around me are holding me back.", "I've tried changing before, but it never sticks.",
              "What if this doesn't work for me?"]

def r_objections(pl, shown):
    s = new_slide()
    pill(s, pl, y=0.55)
    cw, ch = 3.8, 2.45
    for k in range(6):
        x = 0.75 + (k % 3) * (cw + 0.267); y = 1.35 + (k // 3) * (ch + 0.3)
        if k >= shown:
            rrect(s, x, y, cw, ch, fill=None, line=LINE, shad=False, name="Card Placeholder"); continue
        new = k == shown - 1
        rrect(s, x, y, cw, ch, fill=INK if new else WHITE, name="Objection Card")
        text(s, x + 0.3, y + 0.1, 1, 0.9, "“", 80, color=GOLD, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, use_hl=False)
        text(s, x + 0.35, y + 0.75, cw - 0.7, ch - 1.0, OBJECTIONS[k], 26, color=WHITE if new else INK,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spc=-40, line=1.0, use_hl=False)
    notes(s, OBJECTIONS[shown - 1])

def r_quote(who, q, img=None, footer=False):
    s = new_slide()
    cx = 0.9 if not img else 4.6
    cw = W - cx - 0.9
    if img: picture(s, img, 0.9, 1.0, 3.3, 5.5)
    rrect(s, cx, 1.0, cw, 5.5, name="Quote Card")
    text(s, cx + 0.5, 1.15, 1.2, 1.2, "“", 120, color=GOLD, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, use_hl=False)
    sz = fit_size(q, 40, cw - 1.2, 4, 18)
    if len(q) > 250: sz = 20
    text(s, cx + 0.6, 2.0, cw - 1.2, 3.4, "“" + q + "”", sz, spc=-40, line=1.08)
    if who:
        text(s, cx + 0.6, 5.55, cw - 1.2, 0.5, "— " + who, 16, font=BODY, bold=True, color=GRAY)
    notes(s, q + ((" — " + who) if who else ""))

def r_logo():
    s = new_slide()
    pw = 8.0; ph = pw * 172 / 900
    s.shapes.add_picture(LOGO, Inches((W - pw) / 2), Inches(2.3), Inches(pw), Inches(ph))
    text(s, 1.5, 4.35, 10.3, 0.8, "Shift your identity in 30 days or less, and make it stick.", 24, font=BODY, bold=False, color=GRAY)
    notes(s, "Reveal the Identity Shift™ program.")

def r_stat():
    s = new_slide(INK)
    pill(s, "Masterclass Attendee Offer", y=1.0, dark_bg=True)
    for k, (num, lab) in enumerate([("8", "Spots"), ("7", "Days")]):
        x = 2.2 + k * 4.8
        text(s, x, 1.85, 4.1, 2.6, num, 180, color=GOLD, spc=-200, use_hl=False)
        text(s, x, 4.35, 4.1, 0.7, lab, 34, color=WHITE, use_hl=False)
    text(s, 1.5, 5.6, 10.3, 0.6, "Only for this masterclass. Whichever comes first.", 18, font=BODY, bold=False,
         color=RGBColor(0xBD, 0xBD, 0xBD))
    notes(s, "8 spots for today's attendees. 7 days, or until spots are filled.")

def r_cta():
    s = new_slide()
    pill(s, "Your Next Step", y=1.2)
    text(s, 1.0, 1.95, 11.3, 1.6, "Book Your *Identity Audit™*", 66, spc=-120)
    b = rrect(s, 3.9, 3.85, 5.53, 1.0, fill=GOLD, radius=0.5, name="CTA Button")
    p = b.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "chrisconder.com/offer"; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(26); r.font.color.rgb = INK
    text(s, 1.5, 5.15, 10.3, 0.6, "Only for the next 8 people to book a call and join.", 18, font=BODY, bold=False, color=GRAY)
    notes(s, "Drop the link in the chat now: https://chrisconder.com/offer")

def r_guarantee():
    s = new_slide()
    rrect(s, 1.4, 0.75, 10.53, 5.75, name="Guarantee Card")
    pill(s, "Money Where My Mouth Is Guarantee", y=1.2)
    text(s, 1.9, 1.9, 9.5, 1.9, "$25", 120, color=GOLD, hl=GOLD, spc=-200, use_hl=False)
    text(s, 1.9, 3.9, 9.5, 0.8, "For Your Time If We Can't Help You", 34, spc=-60, use_hl=False)
    text(s, 2.4, 4.8, 8.5, 1.1, "If you qualify, show up and complete your Identity Audit™, and my team determines we can't help you, "
         "I'll personally pay you $25. No purchase required.", 15, font=BODY, bold=False, color=GRAY, line=1.3)
    notes(s, "Money Where My Mouth Is Guarantee.")
    link_footer(s)

STACKS = {
    "core": ("Here's What You're Getting *So Far*",
             ["The 30-day Identity Shift™ Accelerator", "Your personalized Vision → Results™ Playbook",
              "Live coaching and accountability", "Our private Identity Shift™ community"]),
    "full": ("Here's *Everything You Get*",
             ["The 30-day Identity Shift™ Accelerator", "Your personalized Vision → Results™ Playbook",
              "Live coaching and accountability", "Access to our private community",
              "10 additional months of Identity Shift™ access for FREE", "A private kickoff call with me",
              "A private graduation call with me", "Access to my live 2027 Battle Plan Workshop"]),
    "final": ("Your *Masterclass Attendee Offer*",
              ["The complete Identity Shift™ program", "An extra 10 months of FREE access",
               "Live coaching and community support", "Private kickoff and graduation calls",
               "My 2027 Battle Plan Workshop", "Exclusive Easy Pay options starting at $650",
               "An opportunity to save up to 20% off"]),
}

def r_stack(which, pill_lab):
    title, items = STACKS[which]
    s = new_slide()
    final = which == "final"
    if pill_lab: pill(s, pill_lab, y=0.4)
    n = len(items)
    cw = 7.3 if final else 10.4
    cx = 0.75 if final else (W - cw) / 2
    card = rrect(s, cx, 1.05, cw, 6.0, name="Offer Card"); gradient(card)
    text(s, cx + 0.5, 1.3, cw - 1, 0.6, title, 30, color=WHITE, hl=GOLD, spc=-60)
    rh = min(0.7, 4.6 / max(n, 4))
    fs = 17 if final else (24 if n <= 4 else 20)
    y0 = 2.15 + (4.6 - rh * n) / 2 if n <= 4 else 2.15
    for k, it in enumerate(items):
        y = y0 + k * rh
        num_circle(s, cx + 0.55, y + (rh - 0.38) / 2, 0.38, "")
        s.shapes.add_picture(CHECK, Inches(cx + 0.63), Inches(y + (rh - 0.38) / 2 + 0.08), Inches(0.22), Inches(0.22))
        text(s, cx + 1.15, y, cw - 1.6, rh, it, fs, font=BODY, bold=False, color=RGBColor(0xF2, 0xF0, 0xF0), align=PP_ALIGN.LEFT)
    if final:
        x2 = cx + cw + 0.45; w2 = W - x2 - 0.75
        text(s, x2, 2.0, w2, 1.6, "Book Your *Identity Audit™*", 36, spc=-80, line=1.0)
        b = rrect(s, x2, 3.8, w2, 0.8, fill=GOLD, radius=0.4, name="CTA Button")
        p = b.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = "chrisconder.com/offer"; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(19); r.font.color.rgb = INK
        text(s, x2, 4.85, w2, 1.0, "Eight spots. Seven days.", 16, font=BODY, bold=True, color=GRAY)
    notes(s, title.replace("*", "") + ": " + "; ".join(items))

def link_footer(s):
    w = 5.6
    b = rrect(s, (W - w) / 2, 6.78, w, 0.48, fill=GOLD, radius=0.24, shad=False, name="Link Footer")
    tf = b.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = False
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    for t, bold in (("Book Your Identity Audit™: ", False), ("chrisconder.com/offer", True)):
        r = p.add_run(); r.text = t
        r.font.name = BODY; r.font.bold = bold; r.font.size = Pt(13); r.font.color.rgb = INK

# ---------- parse the beats file and build ----------
SPLIT = re.compile(r"(?<=[.?!])\s+(?=[A-Z“\"$])")
vis = {"k": "none"}; pill_lab = None; footer = False; dark_next = False
beat = []
count_beats = 0

def flush():
    global beat, dark_next, count_beats
    if beat:
        r_beat(beat, vis, pill_lab, footer, dark=dark_next)
        dark_next = False; count_beats += 1
    beat = []

def asset(f):
    return f if os.path.isabs(f) else os.path.join(ASSETS, f)

for raw in open(BEATS, encoding="utf-8").read().split("\n"):
    line = raw.strip()
    if line.startswith("#"):
        continue
    if not line:
        flush(); continue
    if line.startswith(":"):
        flush()
        cmd, _, arg = line[1:].partition(" ")
        arg = arg.strip()
        if cmd == "pill": pill_lab = arg or None
        elif cmd == "none": vis = {"k": "none"}
        elif cmd == "photo":
            parts = arg.split(" ", 1)
            v = {"k": "photo", "img": asset(parts[0])}
            rest = parts[1] if len(parts) > 1 else ""
            if "contain" in rest.split(): v["contain"] = True
            m = re.search(r"label=(.+?)(?=\s\w+=|$)", rest)
            if m: v["label"] = m.group(1).strip()
            m = re.search(r"size=([\d.]+)x([\d.]+)", rest)
            if m: v["size"] = (float(m.group(1)), float(m.group(2)))
            vis = v
        elif cmd == "model": vis = {"k": "model", "img": asset(arg)}
        elif cmd == "proto": vis = {"k": "proto", "hl": None if arg == "all" else arg}
        elif cmd == "months": vis = {"k": "months", "full": arg == "b"}
        elif cmd == "card": vis = {"k": "card", "which": arg}
        elif cmd == "dark": dark_next = True
        elif cmd == "footer": footer = True
        elif cmd == "title": r_title()
        elif cmd == "divider": r_divider(*arg.split("|", 1))
        elif cmd == "secrets":
            for n in range(1, 4): r_secret_cards("What You'll Learn", n, None)
        elif cmd == "recap":
            for n in range(1, 4):
                r_secret_cards("Recap", n, n - 1); r_secret_cards("Recap", n, n)
        elif cmd == "objections":
            for n in range(1, 7): r_objections(pill_lab, n)
        elif cmd == "quote":
            who, q = arg.split("|", 1); r_quote(who.strip() or None, q, footer=footer)
        elif cmd == "quoteimg":
            f, who, q = arg.split("|", 2); r_quote(who, q, img=asset(f))
        elif cmd == "logo": r_logo()
        elif cmd == "stat": r_stat()
        elif cmd == "cta": r_cta()
        elif cmd == "guarantee": r_guarantee()
        elif cmd == "stack": r_stack(arg, pill_lab)
        else: raise SystemExit("unknown command: " + line)
        continue
    if line.startswith("="):
        beat.append(line[1:].strip())
    else:
        beat.extend(x.strip() for x in SPLIT.split(line) if x.strip())
flush()

prs.core_properties.title = "Identity Shift™ Masterclass: Stop Getting In Your Own Way (V1.2)"
prs.core_properties.author = "Chris Conder"
prs.save(OUT)
print(len(prs.slides._sldIdLst), "slides,", count_beats, "build-up ideas ->", OUT)
