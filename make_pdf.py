#!/usr/bin/env python3
"""Build the Claude Wrapped PDF from a data JSON file.

Usage: python make_pdf.py data.json output.pdf
Pages are skipped when their data is missing. Page size is 8 x 6 inches.
Credit to the concept creator is fixed on purpose.
"""
import json, os, sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth

CREATOR = "Malik Yakub"
CREDIT_FOOTER = f"Concept by {CREATOR}  |  Built with Claude"

D = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2]

def needs_unicode(o):
    if isinstance(o, str): return any(ord(ch) > 255 and ch not in "\u2019\u201c\u201d\u2014\u2013\u2022" for ch in o)
    if isinstance(o, dict): return any(needs_unicode(v) for v in o.values())
    if isinstance(o, list): return any(needs_unicode(v) for v in o)
    return False

SANS, BOLD, SERIF = "Helvetica", "Helvetica-Bold", "Times-Roman"
if needs_unicode(D):
    base_dir = "/usr/share/fonts/truetype/dejavu/"
    if os.path.exists(base_dir + "DejaVuSans.ttf"):
        pdfmetrics.registerFont(TTFont("DJ", base_dir + "DejaVuSans.ttf"))
        pdfmetrics.registerFont(TTFont("DJB", base_dir + "DejaVuSans-Bold.ttf"))
        pdfmetrics.registerFont(TTFont("DJS", base_dir + "DejaVuSerif.ttf"))
        SANS, BOLD, SERIF = "DJ", "DJB", "DJS"

W, H = 8 * inch, 6 * inch
X0, X1 = 52, W - 52
CW = X1 - X0
paper = HexColor("#FAF9F5"); ink = HexColor("#1F1E1D"); sec = HexColor("#5F5E5A"); mute = HexColor("#8A8780")
rowbg = HexColor("#F4F2EC"); pillbg = HexColor("#E6F1FB"); pilltx = HexColor("#185FA5"); clay = HexColor("#D97757")

c = canvas.Canvas(OUT, pagesize=(W, H))
c.setTitle(f"Claude Wrapped - {D.get('name', '')}"); c.setAuthor(CREATOR)
c.setSubject(f"Claude Wrapped, concept by {CREATOR}, built with Claude")

def Y(y): return H - y

def wrap(text, font, size, maxw):
    out, cur = [], ""
    for w in str(text).split():
        t = (cur + " " + w).strip()
        if stringWidth(t, font, size) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur)
    return out

def lines(text, font, size, x, y, maxw, lead, color):
    c.setFillColor(color); c.setFont(font, size)
    for ln in wrap(text, font, size, maxw):
        c.drawString(x, Y(y), ln); y += lead
    return y

def pill(x, ytop, text, bg=pillbg, tx=pilltx, size=10):
    w = stringWidth(text, SANS, size) + 22
    c.setFillColor(bg); c.roundRect(x, Y(ytop) - 20, w, 20, 5, fill=1, stroke=0)
    c.setFillColor(tx); c.setFont(SANS, size); c.drawString(x + 11, Y(ytop) - 14, text)
    return w

def pills(items, ytop):
    x = X0
    for t in items: x += pill(x, ytop, t) + 8

def title(t):
    c.setFillColor(ink); c.setFont(BOLD, 22); c.drawString(X0, Y(98), t)

def row(ytop, h, t, s, left=None):
    c.setFillColor(rowbg); c.roundRect(X0, Y(ytop) - h, CW, h, 7, fill=1, stroke=0)
    tx = X0 + 18
    if left:
        c.setFillColor(mute); c.setFont(BOLD, 20); c.drawString(X0 + 18, Y(ytop) - h / 2 - 7, left); tx = X0 + 54
    c.setFillColor(ink); c.setFont(BOLD, 14); c.drawString(tx, Y(ytop) - h / 2 + 3, t)
    c.setFillColor(sec); c.setFont(SANS, 10.5); c.drawString(tx, Y(ytop) - h / 2 - 12, s)

def panel(ytop, h, label, t, s=""):
    c.setFillColor(rowbg); c.roundRect(X0, Y(ytop) - h, CW, h, 8, fill=1, stroke=0)
    c.setFillColor(sec); c.setFont(SANS, 10); c.drawString(X0 + 20, Y(ytop + 24), label.upper())
    yy = lines(t, BOLD, 17, X0 + 20, ytop + 48, CW - 44, 22, ink)
    if s: lines(s, SANS, 11, X0 + 20, yy + 2, CW - 44, 15, sec)

pages = []
def page(label, fn): pages.append((label, fn))

ch = D.get("character")
name, loc = D.get("name", ""), D.get("location", "")

def identity(y1=330, y2=346):
    c.setFillColor(ink); c.setFont(BOLD, 13); c.drawString(X0, Y(y1), name)
    c.setFillColor(mute); c.setFont(SANS, 10); c.drawString(X0, Y(y2), loc)

if D.get("quote"):
    def p():
        lines("\u201C" + D["quote"] + "\u201D", SERIF, 32, X0, 170, CW, 42, ink); identity()
    page("Opening" if D.get("period") else "Your year", p)

if ch:
    def p():
        c.setFillColor(sec); c.setFont(SANS, 12); c.drawString(X0, Y(130), "Your top character is")
        c.setFillColor(ink); c.setFont(BOLD, 56); c.drawString(X0, Y(196), ch["name"])
        c.setFillColor(sec); c.setFont(SANS, 15); c.drawString(X0, Y(228), ch.get("trait", ""))
        identity()
    page("Top character", p)

nc = D.get("characters", [])
if nc:
    def p():
        title("Your next characters"); yt = 116
        for i, it in enumerate(nc[:4], 2):
            row(yt, 56, it["name"], it.get("trait", ""), left=str(i)); yt += 64
    page("Next characters", p)

if D.get("superpower") and D.get("weakness"):
    def p():
        s, w = D["superpower"], D["weakness"]
        panel(90, 126, "Superpower", s["title"], s.get("sub", ""))
        panel(228, 126, "Weakness", w["title"], w.get("sub", ""))
    page("Superpower and weakness", p)

pr = D.get("projects")
if pr and len(pr.get("items", [])) >= 2:
    def p():
        title("Your top projects"); yt = 116
        for i, it in enumerate(pr["items"][:4], 1):
            row(yt, 56, it["title"], it.get("sub", ""), left=str(i)); yt += 64
    page("Top projects" + (" | " + pr["label"] if pr.get("label") else ""), p)

if D.get("tools"):
    def p():
        title(D.get("tools_label", "Your tools and skills")); yt = 126
        for g in D["tools"][:3]:
            c.setFillColor(sec); c.setFont(SANS, 10); c.drawString(X0, Y(yt), g["group"].upper())
            x = X0
            for t in g["items"][:6]: x += pill(x, yt + 10, t, bg=rowbg, tx=ink, size=11) + 8
            yt += 76
    page(D.get("tools_label", "Your tools and skills"), p)

tl = D.get("timeline", [])
if len(tl) >= 3:
    def p():
        title("Your " + D["period"] + " story" if D.get("period") else "Where you started vs now"); yt = 138; xl = X0 + 98
        for it in tl[:6]:
            hi = it.get("highlight")
            c.setFillColor(pilltx if hi else sec); c.setFont(SANS, 11); c.drawString(X0, Y(yt) - 4, it["when"])
            c.setFillColor(pilltx if hi else clay); c.circle(xl, Y(yt), 4, fill=1, stroke=0)
            c.setFillColor(pilltx if hi else ink); c.setFont(SANS, 13); c.drawString(xl + 18, Y(yt) - 4, it["text"])
            yt += 44
    page("Story" if D.get("period") else "Growth", p)

aw = D.get("awards", [])
if len(aw) >= 2:
    def p():
        title("Your awards"); yt = 116
        for it in aw[:4]: row(yt, 56, it["title"], it.get("sub", "")); yt += 64
    page("Awards", p)

sg = D.get("signature")
if sg:
    def p():
        lines(sg["line"], BOLD, 30, X0, 165, CW, 38, ink)
        if sg.get("proof"): lines(sg["proof"], SANS, 13, X0, 300, CW, 18, sec)
    page("Signature move", p)

if D.get("roast") and D.get("toast"):
    def p():
        panel(90, 126, "Roast", D["roast"]); panel(228, 126, "Toast", D["toast"])
    page("Roast and toast", p)

t = D.get("tier")
if t and t.get("bars"):
    def p():
        c.setFillColor(ink); c.setFont(BOLD, 48); c.drawString(X0, Y(130), t["name"])
        c.setFillColor(sec); c.setFont(SANS, 14); c.drawString(X0, Y(156), t.get("line", ""))
        yt = 200
        for b in t["bars"][:3]:
            c.setFillColor(ink); c.setFont(BOLD, 12); c.drawString(X0, Y(yt), b["label"])
            c.setFillColor(sec); c.setFont(SANS, 10); c.drawRightString(X1, Y(yt), b.get("note", ""))
            c.setFillColor(rowbg); c.roundRect(X0, Y(yt + 16), CW, 10, 5, fill=1, stroke=0)
            c.setFillColor(clay); c.roundRect(X0, Y(yt + 16), CW * max(0, min(100, b["pct"])) / 100, 10, 5, fill=1, stroke=0)
            yt += 48
        c.setFillColor(mute); c.setFont(SANS, 9)
        c.drawString(X0, Y(352), "Claude's estimate from your history, not a test result.")
    page("Your tier", p)

if D.get("note"):
    def p():
        lines(D["note"], SERIF, 21, X0, 140, CW, 30, ink)
        c.setFillColor(sec); c.setFont(BOLD, 12); c.drawString(X0, Y(346), "Claude")
    page("A note from Claude", p)

contact = D.get("contact", [])
def contact_lines(y):
    c.setFillColor(sec); c.setFont(SANS, 11)
    for ln in contact[:3]: c.drawString(X0, Y(y), ln); y += 18

if D.get("tagline"):
    def p():
        c.setFillColor(rowbg); c.roundRect(X0, Y(110) - 120, CW, 120, 10, fill=1, stroke=0)
        lines(D["tagline"], BOLD, 18, X0 + 24, 148, CW - 48, 26, ink)
        c.setFillColor(mute); c.setFont(SANS, 10); c.drawString(X0, Y(264), "Ready for LinkedIn or a bio.")
        contact_lines(306)
    page("Your shareable tagline", p)

def recap():
    c.setFillColor(ink); c.setFont(BOLD, 26); c.drawString(X0, Y(104), D.get("recap_headline", "Your recap"))
    tags = D.get("recap_tags") or (([ch["name"]] + [x["name"] for x in D.get("characters", [])[:2]]) if ch else [])
    pills(tags[:4], 122)
    if D.get("goal"):
        c.setFillColor(rowbg); c.roundRect(X0, Y(158) - 70, CW, 70, 8, fill=1, stroke=0)
        c.setFillColor(sec); c.setFont(SANS, 10); c.drawString(X0 + 18, Y(180), "NEXT GOAL")
        lines(D["goal"], SANS, 13, X0 + 18, 200, CW - 36, 18, ink)
    if contact and not D.get("tagline"): contact_lines(262)
    oy = 0 if (contact and not D.get("tagline")) else -50
    c.setFillColor(rowbg); c.roundRect(X0, Y(300 + oy) - 62, CW, 62, 8, fill=1, stroke=0)
    c.setFillColor(mute); c.setFont(SANS, 9); c.drawString(X0 + 18, Y(318 + oy), "CREDIT")
    c.setFillColor(ink); c.setFont(BOLD, 13); c.drawString(X0 + 18, Y(336 + oy), f"Claude Wrapped, created by {CREATOR}")
    c.setFillColor(sec); c.setFont(SANS, 10); c.drawString(X0 + 18, Y(350 + oy), "Built with Claude")
page("Recap", recap)

total = len(pages)
for n, (label, fn) in enumerate(pages, 1):
    c.setFillColor(paper); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(mute); c.setFont(SANS, 8.5)
    c.drawString(X0, Y(52), "CLAUDE WRAPPED" + ((" " + D["period"]) if D.get("period") else "") + "  |  " + label.upper())
    c.drawRightString(X1, Y(52), f"{n} / {total}")
    c.setFont(SANS, 8); c.drawString(X0, Y(396), CREDIT_FOOTER)
    fn(); c.showPage()
c.save()
print(f"Wrote {OUT} ({total} pages)")
