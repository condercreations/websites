#!/usr/bin/env python3
"""Build the Identity Shift(TM) masterclass deck from Chris's script.

Usage: python3 build_deck.py <script.txt> <images_dir> <out.pptx>
  script.txt  = pdftotext -layout of "Identity Shift Marketing Playbook.pdf"
  images_dir  = pdfimages -png -p output, with smask-merged *_a.png files
One sentence of the script = one slide. Annotations like "(show photo)" pick the
section's photo/model; everything else is a big statement slide.
"""
import re, sys, os, io, json
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

SCRIPT, IMGDIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(os.path.dirname(os.path.abspath(OUT)), "_imgcache")
os.makedirs(CACHE, exist_ok=True)

BG = RGBColor(0xEB, 0xEA, 0xEB); INK = RGBColor(0x0C, 0x09, 0x0D)
GOLD = RGBColor(0xF3, 0xBE, 0x53); GOLD_D = GOLD  # brand gold #F3BE53 everywhere
GRAY = RGBColor(0x63, 0x5D, 0x5C); LINE = RGBColor(0xD6, 0xD3, 0xD6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEAD, BODY = "Barlow", "Poppins"
W, H = 13.333, 7.5

def I(name):
    p = os.path.join(IMGDIR, name)
    return p

# ---------- images per section ("(show ...)" advances, "(repeat ...)" keeps) ----------
KID = I("i-004-000.png")
SECTION_IMGS = {
    "My Origin Story": [KID],
    "The Wake-Up Call": [I("i-006-001.png")],
    "My First Business": [I("i-007-002.png"), I("i-008-003.png"), I("i-009-004.png")],
    "Getting Into Sales": [I("i-010-005.png")],
    "My Back Was Against the Wall": [I("i-011-006.png"), I("i-012-007.png")],
    "The Discovery": [I("i-013-008.png")],
    "Fast-Forward to Today": [I("i-016-010.png"), I("i-017-011.png"), I("i-017-013.png"), I("i-018-014_a.png")],
    "STORY#1": [I("i-019-016.png"), I("i-020-017.png"), I("i-020-018.png")],
    "The Identity Thermostat": [I("i-022-019_a.png")],
    "The Pendulum Model": [I("i-023-021_a.png")],
    "Understanding Self-Sabotage": [I("i-025-023_a.png")],
    "The Results Formula": [I("i-026-025_a.png")],
    "A Real Example: Carrie": [I("i-027-027.png"), I("i-028-028_a.png")],
    "Meet Dylan": [I("i-030-030.png")],
    "STORY#2": [I("i-033-031.png")],
    "Identity Made Simple": [I("i-036-033_a.png")],
    "Identity Shifting Made Simple": [I("i-038-035_a.png"), I("i-039-037_a.png")],
    "Meet Aaron": [I("i-040-039.png")],
    "The Mirror Principle": [I("i-044-042_a.png"), I("i-045-044_a.png")],
    "But I've Tried Everything…": [I("i-046-046.png")],
    "The Cake Analogy": [I("i-048-047.png"), I("i-049-048.png")],
    "Stage 1: Awareness": [I("i-051-050.png")],
    "Stage 2: Alignment": [I("i-052-052.png")],
    "Stage 3: Actualization": [I("i-052-054_a.png")],
    "Meet BJ": [I("i-054-056.png")],
    "Core Component #1: The Identity Shift™ Accelerator": [I("i-060-058.png")],
    "Core Component #2: Your Vision → Results™ Playbook": [I("i-061-059.png")],
    "Core Component #3: Live Coaching": [I("i-062-060.png")],
}
# sentence-start -> image (switch the photo exactly where the story moves on)
FORCE = {
    "The Discovery|I made the money I needed": I("i-014-009.png"),
    "The Discovery|And, I even became the top": I("i-014-009.png"),
    "The Discovery|but top three": I("i-014-009.png"),
    "The Discovery|Top three": I("i-014-009.png"),
    "Fast-Forward to Today|I've been blessed": os.path.join(REPO, "site-src/assets/client-faces.png"),
    "STORY#2|But I kept getting in my own way": I("i-034-032.png"),
    "Identity Shifting Made Simple|Remember the Results Formula": I("i-039-037_a.png"),
    "Meet Aaron|When I first met Aaron": os.path.join(REPO, "slides/assets/aaron-pizza.jpg"),
    "Meet Aaron|Throughout our time": os.path.join(REPO, "slides/assets/aaron-pizza.jpg"),
    "Meet Aaron|He got into car sales": I("i-041-040.png"),
    "Meet Aaron|He got to the point": I("i-041-041.png"),
    "Meet Aaron|He even transformed": I("i-041-040.png"),
    "Meet Aaron|And he for sure": I("i-041-040.png"),
    "Meet Aaron|In fact, he's such": I("i-041-040.png"),
    "Meet BJ|And over the next 10 days": I("i-055-057.png"),
    "Meet BJ|He already knew how to sell": I("i-055-057.png"),
    "Meet Dylan|He had the skills": I("i-030-030.png"),
    "The Cake Analogy|Quick question": I("i-048-047.png"),
    "My Origin Story|By the time I was a teenager": os.path.join(REPO, "slides/assets/chris-teen.png"),
    "Core Component #1: The Identity Shift™ Accelerator|This is where I'm going to walk you": os.path.join(REPO, "slides/assets/accelerator-video-still.png"),
    "The Mirror Principle|Stop waiting": I("i-045-044_a.png"),
    "Core Component #1: The Identity Shift™ Accelerator|First, you'll get access": I("i-060-058.png"),
    "Core Component #2: Your Vision → Results™ Playbook|Throughout the accelerator": I("i-061-059.png"),
    "Core Component #3: Live Coaching|You're also going to get access": I("i-062-060.png"),
    "The Cake Analogy|We're going to find a recipe": I("i-049-048.png"),
    "A Real Example: Carrie|That's the identity": I("i-028-028_a.png"),
}
# from these sentences on, the photo stays up for the rest of the section
STICKY_FROM = ("By the time I was a teenager", "This is where I'm going to walk you")
# screenshots / graphics shown whole (contain) instead of cropped
CONTAIN = {"i-007-002.png", "i-009-004.png", "i-013-008.png", "i-014-009.png", "i-017-011.png",
           "i-017-013.png", "i-018-014_a.png", "i-041-041.png", "i-049-048.png", "i-055-057.png",
           "i-060-058.png", "i-062-060.png", "i-027-027.png", "client-faces.png", "i-012-007.png",
           "i-051-050.png", "i-052-052.png", "chris-teen.png", "accelerator-video-still.png"}
MODELS = {"i-022-019_a.png", "i-023-021_a.png", "i-025-023_a.png", "i-026-025_a.png", "i-028-028_a.png",
          "i-036-033_a.png", "i-038-035_a.png", "i-039-037_a.png", "i-044-042_a.png", "i-045-044_a.png",
          "i-052-054_a.png"}

# labels on the photo slides of client stories
PROOF = {"Meet Dylan": "Client Story · Dylan", "Meet Aaron": "Client Story · Aaron",
         "Meet BJ": "Client Story · BJ", "A Real Example: Carrie": "Real Example · Carrie"}

# ---------- parse ----------
META = ("Target duration:", "Objective:", "False belief:", "New belief:", "Strategy:", "Desired belief:")
raw = open(SCRIPT, encoding="utf-8").read().replace("\f", "\n").split("\n")

def is_header(line):
    s = line.rstrip()
    if not s.startswith("   ") or s.strip().startswith("●"):
        return False
    t = s.strip()
    if t.startswith("STOP GETTING"):
        return False
    if t == "But I've Tried Everything…":
        return True
    return not re.search(r"[.?!”\")]$", t) or t.startswith(("SECRET", "PART"))

items = []  # (kind, text)
i = 0
skip_meta = False
while i < len(raw):
    line = raw[i]
    s = line.strip()
    if not s:
        skip_meta = False; items.append(("blank", "")); i += 1; continue
    if skip_meta:
        i += 1; continue
    if s.startswith(META):
        skip_meta = True; i += 1; continue
    if s == "But I've Tried Everything…":
        items.append(("header", s)); i += 1; continue
    if is_header(line):
        t = s
        # secret headers wrap onto the next line
        if t.startswith("SECRET") and i + 1 < len(raw) and raw[i + 1].startswith("       "):
            t += " " + raw[i + 1].strip(); i += 1
        items.append(("header", t)); i += 1; continue
    if s.startswith("●"):
        items.append(("bullet", s.lstrip("●").strip().lstrip("​").strip())); i += 1; continue
    if s.startswith("["):
        while not s.endswith("]") and i + 1 < len(raw):
            i += 1; s += " " + raw[i].strip()
        items.append(("dir", s)); i += 1; continue
    # sentence: join wrapped lines
    t = s
    while i + 1 < len(raw):
        nxt = raw[i + 1].strip()
        if not nxt:
            # "(show\n\n\n\nphoto)" style breaks: join if we are inside parentheses
            if t.count("(") > t.count(")"):
                j = i + 1
                while j < len(raw) and not raw[j].strip():
                    j += 1
                i = j - 1; continue
            break
        if nxt.startswith(("[", "●")) or is_header(raw[i + 1]):
            break
        if len(raw[i].rstrip()) >= 72 or t.count("(") > t.count(")") or t.endswith("(show"):
            t += " " + nxt; i += 1; continue
        break
    items.append(("line", t)); i += 1

# ---------- slide specs ----------
slides = []
part = None; section = None; queue = []; cur = None; sticky = False
pending_notes = []; quote_next = None; dark_next = False
stack = []; stack_mode = None; number_label = None; protocol_mode = False

def secret_no(p):
    m = re.match(r"SECRET #(\d)", p or "")
    return m.group(1) if m else None

def pill_for():
    if part and part.startswith("SECRET"):
        return "Secret #" + secret_no(part)
    if part and part.startswith("PART 3"):
        return "Recap"
    if part and part.startswith("PART 4"):
        if section and re.match(r"(Core Component|Bonus) #\d", section):
            return re.match(r"((Core Component|Bonus) #\d)", section).group(1)
        if section in ("Scarcity and Urgency",): return "Masterclass Attendee Offer"
        if section and "Guarantee" in section: return "Money Where My Mouth Is Guarantee"
        if section in ("The Investment",): return "The Investment"
        return "Identity Shift™"
    if part and part.startswith("PART 5"):
        return "Q&A"
    return None

link_on = False  # once the offer link is dropped, every slide shows it small at the bottom

def add(spec):
    global pending_notes
    spec.setdefault("notes", [])
    spec["notes"] = pending_notes + spec["notes"]
    pending_notes = []
    global link_on
    if spec["t"] == "cta": link_on = True
    if link_on and spec["t"] not in ("cta", "final"): spec["footer"] = True
    slides.append(spec)

def clean(t):
    t = re.sub(r"\((this screenshot[^)]*)\)", "", t)
    ann = re.findall(r"\(([^)]*(?:show|repeat|photo)[^)]*)\)", t)
    t = re.sub(r"\(([^)]*(?:show|repeat|photo)[^)]*)\)", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = t.replace("..", ".") if t.endswith("..") else t
    if t and t[0].islower():
        t = t[0].upper() + t[1:]
        if not re.search(r"[.?!…]$", t): t += "."
    return t, " ".join(ann).lower()

TITLE_SUB = None
for kind, text in items:
    if kind == "blank":
        continue
    if kind == "header":
        if text.startswith(("SECRET", "PART")):
            part = text; section = None; queue = []; cur = None; sticky = False
            if text.startswith("SECRET"):
                n = secret_no(text)
                title = text.split(":", 1)[1].strip().title().replace("'S", "'s").replace("’S", "’s")
                add({"t": "divider", "pill": "Secret #" + n, "text": title})
            continue
        section = text
        if text in ("STORY",) and part and part.startswith("SECRET"):
            section = "STORY#" + secret_no(part)
        queue = list(SECTION_IMGS.get(section, [])); cur = None; sticky = False
        stack_mode = None; protocol_mode = False
        if section == "Introducing Identity Shift™":
            pass
        if section == "Your Next Step":
            add({"t": "cta", "text": "Book Your *Identity Audit™*"})
        if section == "Money Where My Mouth Is Guarantee":
            pass
        continue
    if kind == "dir":
        d = text
        if "masterclass title slide" in d:
            add({"t": "title"}); continue
        if "Big Domino" in d:
            dark_next = True; continue
        m = re.search(r"Show (Tony Robbins|Alex Hormozi|Maxwell Maltz|Harrington Emerson) quote", d)
        if m:
            quote_next = m.group(1); continue
        if "Reveal Identity Shift™ program graphic" in d:
            add({"t": "logo", "text": "Introducing *Identity Shift™*"}); continue
        if "8 spots / 7 days" in d:
            add({"t": "stat", "a": "8", "al": "Spots", "b": "7", "bl": "Days",
                 "text": "Only for this masterclass. Whichever comes first."}); continue
        if "$25 guarantee" in d:
            add({"t": "guarantee"}); continue
        if "complete offer stack with application URL" in d or "End on final offer stack" in d:
            stack_mode = "final"; stack = []
            if "End on" in d:
                add({"t": "final"})
            continue
        if "cumulative stack slide" in d or "complete offer stack" in d:
            stack_mode = "build"; stack = []; continue
        if re.search(r"Show (Three Secrets|Three Secrets recap)", d):
            continue
        if re.search(r"supporting evidence|before and after|Dylan's photo", d, re.I):
            sticky = True
        if "supporting evidence" in d:
            cur = I("i-014-009.png")
        if "Reveal full framework" in d or "Show Identity Shift™ Protocol" in d:
            protocol_mode = True
        if "Drop" in d or "Update" in d or "Engage" in d or "Answer" in d or "Coach" in d or "Give" in d or "Pause" in d:
            pending_notes.append(d)
        continue
    if kind == "bullet":
        t = text.rstrip()
        if section == "Breaking External Beliefs":
            add({"t": "statement", "text": "“" + t + "”", "pill": pill_for()}); continue
        stack.append(t)
        add({"t": "stack", "items": list(stack), "final": stack_mode == "final", "pill": pill_for()})
        continue
    # sentence
    t, ann = clean(text)
    if not t or t.lower().startswith("https://"):
        continue
    if t.startswith("Drop link in the chat"):
        pending_notes.append(t); add({"t": "cta", "text": "Book Your *Identity Audit™*"}); continue
    if t.startswith(("— Maxwell", "– Maxwell")):
        continue
    if t.startswith("STOP GETTING"):
        continue
    if TITLE_SUB is None and t.startswith("Discover why you keep"):
        TITLE_SUB = t; continue
    if re.fullmatch(r"Number (one|two|three)\.", t):
        number_label = {"one": "Secret #1", "two": "Secret #2", "three": "Secret #3"}[t.split()[1][:-1]]
        continue
    if number_label:
        add({"t": "secret", "pill": number_label, "text": t, "notes": [number_label]})
        number_label = None; continue
    if t in ("Awareness.", "Alignment.", "Actualization.", "Three stages."):
        add({"t": "protocol", "hl": t[:-1], "text": t}); continue
    if protocol_mode and re.match(r"(First|Second|Third)", t):
        hl = {"First": "Awareness", "Second": "Alignment", "Third": "Actualization"}[t.split(",")[0].split("…")[0].split()[0]]
        add({"t": "protocol", "hl": hl, "text": t}); continue
    if t == "That's the Identity Shift™ Protocol.":
        add({"t": "protocol", "hl": None, "text": t}); continue
    if quote_next or (t.startswith(("\"", "“")) and len(t) > 30 and section in ("STRATEGY", "Identity Made Simple", "The Cake Analogy")):
        who = quote_next
        mm = re.search(r"\s[–—]\s*([A-Z][\w. ]+)$", t)
        q = t
        if mm:
            who = mm.group(1).strip(); q = t[:mm.start()].strip()
        img = I("i-050-049.png") if who == "Harrington Emerson" else None
        add({"t": "quote", "text": q, "who": who, "img": img})
        if not (who == "Maxwell Maltz" and len(q) < 40):
            quote_next = None
        continue
    if dark_next:
        add({"t": "domino", "text": t}); dark_next = False; continue
    # picture?
    key = section or ""
    forced = None
    for k, v in FORCE.items():
        sec, start = k.split("|")
        if sec == key and t.startswith(start):
            forced = v
    img = None
    if forced:
        cur = forced; img = cur
        if any(t.startswith(x) for x in STICKY_FROM):
            sticky = True; queue = []
    elif ann or sticky:
        is_show = ann.startswith("show") and "with" not in ann and "underneath" not in ann
        if (is_show or cur is None) and queue:
            cur = queue.pop(0)
        img = cur
    if img:
        base = os.path.basename(img)
        lab = PROOF.get(section)
        if base in MODELS:
            add({"t": "model", "img": img, "text": t, "pill": pill_for()})
        else:
            add({"t": "photo", "img": img, "text": t, "label": lab, "pill": pill_for(),
                 "contain": base in CONTAIN})
        continue
    add({"t": "statement", "text": t, "pill": pill_for()})

# ---------- highlighting ----------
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
        "consistent", "confident", "enough", "Simplicity", "your own desires"]
MONEY = r"\$[\d,.]+(?:\s?(?:million|\+|/month))?\+?(?:\s(?:in sales|a month|in a single week))?|\d+ days|\d+,?\d* (?:people|years)|top salesperson|top three"

def split_hl(text):
    """returns list of (str, is_hl). *x* marks explicit highlight."""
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

def text(s, x, y, w, h, content, size, font=HEAD, bold=True, color=INK, hl=GOLD_D, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, spc=None, italic_hl=True, caps=False, line=None, name=None):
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
        for seg, is_hl in (split_hl(ptxt) if font == HEAD else [(ptxt, False)]):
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
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line: shp.line.color.rgb = line; shp.line.width = Pt(1)
    else: shp.line.fill.background()
    if shad: shadow(shp)
    if name: shp.name = name
    shp.text_frame.text = ""
    return shp

def pill(s, label, cx=None, y=0.55, x=None, dark_bg=False):
    if not label: return
    size = 13
    w = 0.55 + len(label) * 0.14
    if x is None: x = (cx if cx is not None else W / 2) - w / 2
    p = rrect(s, x, y, w, 0.46, fill=INK if not dark_bg else RGBColor(0x26, 0x22, 0x27), radius=0.23, shad=not dark_bg, name="Pill")
    tf = p.text_frame; tf.margin_left = tf.margin_right = Inches(0.1); tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.word_wrap = False
    para = tf.paragraphs[0]; para.alignment = PP_ALIGN.CENTER
    r = para.add_run(); r.text = label
    r.font.name = BODY; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = GOLD
    set_spc(r, 200); r.font._element.set("cap", "all")
    return w

def prep_image(path, box_w, box_h, mode="cover", radius_in=0.25, bg=None):
    """crop/fit to the box aspect, round the corners into alpha, cache as PNG."""
    key = "%s_%s_%.2f_%.2f_%s" % (os.path.basename(path).rsplit(".", 1)[0], mode, box_w, box_h, bg)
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
        im = im.resize((tw, th), Image.LANCZOS)
        canvas = im
    else:
        canvas = Image.new("RGBA", (tw, th), bg or (255, 255, 255, 255))
        pad = int(min(tw, th) * 0.06)
        sc = min((tw - 2 * pad) / im.size[0], (th - 2 * pad) / im.size[1])
        im = im.resize((max(1, int(im.size[0] * sc)), max(1, int(im.size[1] * sc))), Image.LANCZOS)
        canvas.alpha_composite(im, ((tw - im.size[0]) // 2, (th - im.size[1]) // 2))
    if radius_in:
        r = int(radius_in / box_w * tw)
        mask = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw - 1, th - 1), r, fill=255)
        a = canvas.getchannel("A")
        from PIL import ImageChops
        canvas.putalpha(ImageChops.multiply(a, mask))
    if mode == "cover" and radius_in == 0:
        canvas.convert("RGB").save(out.replace(".png", ".jpg"), quality=86); return out.replace(".png", ".jpg")
    canvas.save(out, optimize=True)
    return out

def picture(s, path, x, y, w, h, mode="cover", shad=True, radius=0.25, name="Photo"):
    if mode == "model":
        im = Image.open(path)
        iw, ih = im.size
        sc = min(w / iw, h / ih); pw, ph = iw * sc, ih * sc
        pic = s.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))
        pic.name = name
        return pic
    src = prep_image(path, w, h, mode, radius)
    pic = s.shapes.add_picture(src, Inches(x), Inches(y), Inches(w), Inches(h))
    pic.name = name
    if shad: shadow(pic, blur=30, dist=10, alpha=28)
    return pic

def fit_size(t, big=60, box_w=11.5, lines=3, min_size=26):
    """largest size (pt) that fits `lines` lines in box_w inches, Barlow bold approx 0.5em avg width."""
    for sz in range(big, min_size - 1, -2):
        cpl = box_w * 72 / (sz * 0.50)
        words = t.split(); n = 1; cur = 0
        for wd in words:
            L = len(wd) + (1 if cur else 0)
            if cur + L > cpl: n += 1; cur = len(wd)
            else: cur += L
        if n <= lines: return sz
    return min_size

def notes(s, spec, main=None):
    parts = []
    if main: parts.append(main)
    parts += spec.get("notes", [])
    if parts:
        s.notes_slide.notes_text_frame.text = "\n".join(parts)

CHECK = os.path.join(CACHE, "check.png")
_ci = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
ImageDraw.Draw(_ci).line([(30, 105), (80, 155), (170, 50)], fill=(12, 9, 13, 255), width=30, joint="curve")
_ci.save(CHECK)
LOGO = os.path.join(REPO, "site-src/assets/identity-shift-logo.png")
CHRIS = os.path.join(REPO, "personal-site/assets/chris.jpg")
SIG = os.path.join(REPO, "personal-site/assets/signature.png")

def plain(t):
    return t.replace("*", "")

# ---------- templates ----------
def r_title(spec):
    s = new_slide()
    picture(s, CHRIS, 0.8, 0.9, 4.6, 5.7, name="Chris Photo")
    pill(s, "Free Live Masterclass", x=6.1, y=1.25)
    text(s, 6.1, 1.95, 6.6, 2.3, "Stop Getting *In Your Own Way*", 62, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spc=-150, line=0.92)
    text(s, 6.1, 4.25, 6.4, 1.3, TITLE_SUB or "", 17, font=BODY, bold=False, color=GRAY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.25)
    s.shapes.add_picture(SIG, Inches(6.1), Inches(5.55), Inches(2.4))
    text(s, 8.75, 5.6, 4, 0.5, "Chris Conder · Founder, Identity Shift™", 13, font=BODY, bold=False, color=GRAY, align=PP_ALIGN.LEFT)
    notes(s, spec, "Title slide. Welcome everyone as they arrive.")

def r_statement(spec, dark=False):
    s = new_slide(INK if dark else BG)
    t = spec["text"]
    if spec.get("pill"): pill(s, spec["pill"], dark_bg=dark)
    sz = fit_size(plain(t), 66 if len(t) < 40 else 58, 11.2, 3, 30)
    text(s, 1.05, 1.35, 11.2, 4.9, t, sz, color=WHITE if dark else INK, hl=GOLD if dark else GOLD_D, spc=-100, line=1.0)
    notes(s, spec, plain(t))

def r_divider(spec):
    s = new_slide(INK)
    pill(s, spec["pill"], y=2.15, dark_bg=True)
    text(s, 1.0, 2.85, 11.3, 2.4, spec["text"], 60, color=WHITE, hl=GOLD, spc=-120, line=0.98, anchor=MSO_ANCHOR.TOP)
    notes(s, spec, spec["pill"] + ": " + spec["text"])

def r_secret(spec):
    s = new_slide()
    for k, lab in enumerate(["Secret #1", "Secret #2", "Secret #3"]):
        on = lab == spec["pill"]
        x = 4.0 + k * 1.9
        c = rrect(s, x, 1.35, 1.6, 0.12, fill=GOLD if on else LINE, radius=0.06, shad=False)
    pill(s, spec["pill"], y=2.0)
    text(s, 1.2, 2.8, 10.9, 2.8, "*" + spec["text"].rstrip(".") + "*" if False else spec["text"], 58, spc=-100, line=1.0, anchor=MSO_ANCHOR.TOP)
    notes(s, spec, spec["text"])

def r_photo(spec):
    s = new_slide()
    contain = spec.get("contain")
    pw, ph = (5.6, 5.9) if not contain else (6.0, 5.9)
    _iw, _ih = Image.open(spec["img"]).size
    if contain and _iw / _ih > 1.6:  # wide screenshots/video stills get a wide card
        pw, ph = 7.3, 4.6
    picture(s, spec["img"], 0.75, (H - ph) / 2, pw, ph, mode="contain" if contain else "cover")
    tx = 0.75 + pw + 0.65; tw = W - tx - 0.75
    t = spec["text"]
    top = 1.0
    lab = spec.get("label") or spec.get("pill")
    if lab:
        pill(s, lab, x=tx, y=1.1)
    sz = fit_size(plain(t), 48, tw, 5, 26)
    text(s, tx, 1.75, tw, 4.4, t, sz, align=PP_ALIGN.LEFT, spc=-80, line=1.02)
    notes(s, spec, plain(t))

def r_model(spec):
    s = new_slide()
    if spec.get("pill"): pill(s, spec["pill"], y=0.4)
    picture(s, spec["img"], 1.0, 0.95, 11.33, 4.15, mode="model", shad=False, name="Model")
    t = spec["text"]
    sz = fit_size(plain(t), 40, 11.0, 2, 24)
    text(s, 1.15, 5.25, 11.0, 1.8, t, sz, spc=-60, line=1.02, anchor=MSO_ANCHOR.TOP)
    notes(s, spec, plain(t))

def r_quote(spec):
    s = new_slide()
    has_img = bool(spec.get("img"))
    cx = 0.9 if not has_img else 4.6
    cw = W - cx - 0.9
    if has_img:
        picture(s, spec["img"], 0.9, 1.0, 3.3, 5.5)
    rrect(s, cx, 1.0, cw, 5.5, name="Quote Card")
    text(s, cx + 0.5, 1.15, 1.2, 1.2, "“", 120, color=GOLD, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
    q = spec["text"].strip("\"“” ")
    sz = fit_size(q, 40, cw - 1.2, 4, 18)
    if len(q) > 250: sz = 20
    text(s, cx + 0.6, 2.0, cw - 1.2, 3.4, "“" + q + "”", sz, spc=-40, line=1.08)
    if spec.get("who"):
        text(s, cx + 0.6, 5.55, cw - 1.2, 0.5, "— " + spec["who"], 16, font=BODY, bold=True, color=GRAY)
    notes(s, spec, spec["text"] + ((" — " + spec["who"]) if spec.get("who") else ""))

STAGES = [("Awareness", "Evaluate", "Stage 1"), ("Alignment", "Design", "Stage 2"), ("Actualization", "Plant & Water", "Stage 3")]
def r_protocol(spec):
    s = new_slide()
    pill(s, "The Identity Shift™ Protocol", y=0.7)
    hl = spec.get("hl")
    for k, (name, key, st) in enumerate(STAGES):
        x = 0.95 + k * 3.9
        on = hl in (name, None, "Three stages") or (hl and STAGES.index(next(z for z in STAGES if z[0] == hl)) > k if hl in [z[0] for z in STAGES] else False)
        active = hl == name
        card = rrect(s, x, 1.75, 3.55, 4.1, fill=INK if active else WHITE, name="Stage Card")
        text(s, x, 2.15, 3.55, 0.4, st, 14, font=BODY, bold=True, color=GOLD if active else GRAY, caps=True, spc=200)
        text(s, x + 0.2, 2.75, 3.15, 1.0, name, 40, color=WHITE if active else INK, spc=-80)
        circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 1.375), Inches(3.95), Inches(0.8), Inches(0.8))
        circ.fill.solid(); circ.fill.fore_color.rgb = GOLD; circ.line.fill.background()
        tf = circ.text_frame; tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = str(k + 1)
        r.font.name = HEAD; r.font.bold = True; r.font.size = Pt(26); r.font.color.rgb = INK
        text(s, x, 4.95, 3.55, 0.5, key, 18, font=BODY, bold=True, color=WHITE if active else GRAY)
    t = spec["text"]
    if t not in ("Awareness.", "Alignment.", "Actualization."):
        text(s, 0.95, 6.15, 11.45, 0.9, t, fit_size(t, 30, 11.4, 1, 20), spc=-40)
    notes(s, spec, t)

def r_stack(spec):
    s = new_slide()
    if spec.get("pill"): pill(s, spec["pill"], y=0.4)
    items = spec["items"]
    n = len(items)
    final = spec.get("final")
    cw = 7.3 if final else 10.4
    cx = 0.75 if final else (W - cw) / 2
    card = rrect(s, cx, 1.05, cw, 5.5 if spec.get("footer") and not final else 6.0, fill=RGBColor(0x5C, 0x56, 0x55), name="Offer Card")
    # gradient like the funnel offer card (#6E6766 -> #4A4544)
    card.fill.gradient(); card.fill.gradient_angle = 90
    st = card.fill.gradient_stops
    st[0].color.rgb = RGBColor(0x6E, 0x67, 0x66); st[0].position = 0
    st[1].color.rgb = RGBColor(0x4A, 0x45, 0x44); st[1].position = 1.0
    text(s, cx + 0.5, 1.3, cw - 1, 0.6, "Here's *Everything You Get*" if not final else "Your *Masterclass Attendee Offer*", 30, color=WHITE, hl=GOLD, spc=-60)
    rows = max(n, 4)
    rh = min(0.62, 4.6 / rows)
    fs = 17 if final else (20 if rh >= 0.55 else 17)
    for k, it in enumerate(items):
        y = 2.15 + k * rh
        c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx + 0.55), Inches(y + (rh - 0.38) / 2), Inches(0.38), Inches(0.38))
        c.fill.solid(); c.fill.fore_color.rgb = GOLD; c.line.fill.background()
        s.shapes.add_picture(CHECK, Inches(cx + 0.55 + 0.08), Inches(y + (rh - 0.38) / 2 + 0.08), Inches(0.22), Inches(0.22))
        last = k == n - 1
        text(s, cx + 1.15, y, cw - 1.6, rh, it.rstrip("."), fs, font=BODY, bold=last, color=WHITE if last else RGBColor(0xE6, 0xE3, 0xE3), align=PP_ALIGN.LEFT)
    if final:
        x2 = cx + cw + 0.45; w2 = W - x2 - 0.75
        text(s, x2, 2.0, w2, 1.6, "Book Your *Identity Audit™*", 36, spc=-80, line=1.0)
        b = rrect(s, x2, 3.8, w2, 0.8, fill=GOLD, radius=0.4, name="CTA Button")
        tf = b.text_frame; p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = "chrisconder.com/offer"; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(19); r.font.color.rgb = INK
        text(s, x2, 4.85, w2, 1.0, "Eight spots. Seven days.", 16, font=BODY, bold=True, color=GRAY)
    notes(s, spec, items[-1])

def r_cta(spec, final_stack=None):
    s = new_slide()
    pill(s, "Your Next Step", y=1.2)
    text(s, 1.0, 1.95, 11.3, 1.6, spec.get("text", "Book Your *Identity Audit™*"), 66, spc=-120)
    b = rrect(s, 3.9, 3.85, 5.53, 1.0, fill=GOLD, radius=0.5, name="CTA Button")
    tf = b.text_frame; p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "chrisconder.com/offer"; r.font.name = BODY; r.font.bold = True; r.font.size = Pt(26); r.font.color.rgb = INK
    text(s, 1.5, 5.15, 10.3, 0.6, "Only for the next 8 people to book a call and join.", 18, font=BODY, bold=False, color=GRAY)
    notes(s, spec, "Link: https://chrisconder.com/offer")

def r_logo(spec):
    s = new_slide()
    pw = 8.0; ph = pw * 172 / 900
    s.shapes.add_picture(LOGO, Inches((W - pw) / 2), Inches(2.3), Inches(pw), Inches(ph))
    text(s, 1.5, 4.35, 10.3, 0.8, "Shift your identity in 30 days or less, and make it stick.", 24, font=BODY, bold=False, color=GRAY)
    notes(s, spec, "Reveal the Identity Shift™ program.")

def r_stat(spec):
    s = new_slide(INK)
    pill(s, "Masterclass Attendee Offer", y=1.0, dark_bg=True)
    for k, (num, lab) in enumerate([(spec["a"], spec["al"]), (spec["b"], spec["bl"])]):
        x = 2.2 + k * 4.8
        text(s, x, 1.85, 4.1, 2.6, num, 180, color=GOLD, spc=-200)
        text(s, x, 4.35, 4.1, 0.7, lab, 34, color=WHITE)
    text(s, 1.5, 5.6, 10.3, 0.6, spec["text"], 18, font=BODY, bold=False, color=RGBColor(0xBD, 0xBD, 0xBD))
    notes(s, spec, "8 spots for today's attendees. 7 days, or until spots are filled.")

def r_guarantee(spec):
    s = new_slide()
    rrect(s, 1.4, 0.9, 10.53, 5.7, name="Guarantee Card")
    pill(s, "Money Where My Mouth Is Guarantee", y=1.35)
    text(s, 1.9, 2.05, 9.5, 1.9, "$25", 120, color=GOLD_D, hl=GOLD_D, spc=-200)
    text(s, 1.9, 4.05, 9.5, 0.8, "For Your Time If We Can't Help You", 34, spc=-60)
    text(s, 2.4, 4.95, 8.5, 1.1, "If you qualify, show up and complete your Identity Audit™, and my team determines we can't help you, I'll personally pay you $25. No purchase required.",
         15, font=BODY, bold=False, color=GRAY, line=1.3)
    notes(s, spec, "Money Where My Mouth Is Guarantee.")

def r_final(spec):
    r_stack({"items": ["The complete Identity Shift™ program", "An extra 10 months of FREE access",
                       "Live coaching and community support", "Private kickoff and graduation calls",
                       "My 2027 Battle Plan Workshop", "Exclusive Easy Pay options starting at $650",
                       "An opportunity to save up to 20% off"], "final": True, "pill": "Identity Shift™", "notes": spec.get("notes", [])})

R = {"title": r_title, "statement": r_statement, "domino": lambda sp: r_statement(sp, dark=True),
     "divider": r_divider, "secret": r_secret, "photo": r_photo, "model": r_model, "quote": r_quote,
     "protocol": r_protocol, "stack": r_stack, "cta": r_cta, "logo": r_logo, "stat": r_stat,
     "guarantee": r_guarantee, "final": r_final}

def link_footer(s):
    """small gold link pill along the bottom of every slide after the link is dropped"""
    w = 5.6
    b = rrect(s, (W - w) / 2, 6.78, w, 0.48, fill=GOLD, radius=0.24, shad=False, name="Link Footer")
    tf = b.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = False
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "Book Your Identity Audit™: "
    r.font.name = BODY; r.font.bold = False; r.font.size = Pt(13); r.font.color.rgb = INK
    r = p.add_run(); r.text = "chrisconder.com/offer"
    r.font.name = BODY; r.font.bold = True; r.font.size = Pt(13); r.font.color.rgb = INK

for sp in slides:
    R[sp["t"]](sp)
    if sp.get("footer") and not sp.get("final"):
        link_footer(prs.slides[len(prs.slides._sldIdLst) - 1])

prs.core_properties.title = "Identity Shift™ Masterclass: Stop Getting In Your Own Way"
prs.core_properties.author = "Chris Conder"
prs.save(OUT)
json.dump([{k: v for k, v in sp.items() if k != "notes"} for sp in slides], open(OUT + ".json", "w"), indent=0, ensure_ascii=False)
print(len(slides), "slides ->", OUT)
from collections import Counter
print(Counter(sp["t"] for sp in slides))
