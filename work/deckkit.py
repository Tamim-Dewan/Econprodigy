"""Tiny dual-backend slide kit: one layout spec -> editable PPTX + PDF.

Coordinates are inches from the top-left of a 13.333 x 7.5 in slide.
Text supports light inline markup: **bold**, ^^accent bold^^.
"""
import os, re, io, struct, zipfile, shutil
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

from reportlab import rl_config
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(HERE, "fonts")
W, H = 13.333, 7.5
PT = 72.0

# ---- theme (sampled from the case booklet) ----
NAVY_DEEP = "#030738"
NAVY = "#0A1480"
NAVY_2 = "#102197"
ACCENT = "#4971FB"
PANEL = "#E9EEFE"
PANEL_LINE = "#C9D3FB"
CREAM = "#F9F8F4"
INK = "#0B0E35"
MUTED = "#64688B"
WHITE = "#FFFFFF"
RED = "#D9483B"
AMBER = "#E9A23B"
GREEN = "#2E9E6A"

FONTS = {
    # logical -> (pptx typeface, bold flag, reportlab font name)
    "body": ("Inter", False, "Inter"),
    "bold": ("Inter", True, "Inter-Bold"),
    "semi": ("Inter SemiBold", False, "Inter-SemiBold"),
    "display": ("Inter Display ExtraBold", False, "InterDisplay-ExtraBold"),
}
pdfmetrics.registerFont(TTFont("Inter", os.path.join(FONTDIR, "Inter-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Inter-Bold", os.path.join(FONTDIR, "Inter-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Inter-SemiBold", os.path.join(FONTDIR, "Inter-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("InterDisplay-ExtraBold", os.path.join(FONTDIR, "InterDisplay-ExtraBold.ttf")))
from reportlab.lib.fonts import addMapping
rl_config.canvas_basefontname = "Inter"
addMapping("Inter", 0, 0, "Inter"); addMapping("Inter", 1, 0, "Inter-Bold")
addMapping("Inter", 0, 1, "Inter"); addMapping("Inter", 1, 1, "Inter-Bold")
for f in ("Inter-SemiBold", "InterDisplay-ExtraBold", "Inter-Bold"):
    addMapping(f, 0, 0, f); addMapping(f, 1, 0, f); addMapping(f, 0, 1, f); addMapping(f, 1, 1, f)

WARNINGS = []


def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


TOKEN = re.compile(r"(\*\*.+?\*\*|\^\^.+?\^\^)")


def parse_runs(text):
    out = []
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            out.append((part[2:-2], "bold", None))
        elif part.startswith("^^"):
            out.append((part[2:-2], "bold", "accent"))
        else:
            out.append((part, None, None))
    return out


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self.ops = []  # list of slides, each a list of ops
        self.blank = self.prs.slide_layouts[6]

    # ------------------------------------------------------------------ slides
    def new_slide(self, bg=CREAM):
        s = self.prs.slides.add_slide(self.blank)
        f = s.background.fill
        f.solid(); f.fore_color.rgb = rgb(bg)
        self.cur = s
        self.ops.append([("bg", bg)])
        return s

    def _op(self, *a):
        self.ops[-1].append(a)

    # ------------------------------------------------------------------ shapes
    def rect(self, x, y, w, h, fill=None, line=None, lw=0.75, radius=0.0, grad=None, grad_angle=0):
        shp_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
        sh = self.cur.shapes.add_shape(shp_type, Inches(x), Inches(y), Inches(w), Inches(h))
        sh.shadow.inherit = False
        if radius:
            sh.adjustments[0] = min(0.5, radius / min(w, h))
        if grad:
            sh.fill.gradient()
            sh.fill.gradient_angle = grad_angle
            stops = sh.fill.gradient_stops
            stops[0].color.rgb = rgb(grad[0]); stops[0].position = 0.0
            stops[1].color.rgb = rgb(grad[1]); stops[1].position = 1.0
        elif fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else:
            sh.line.fill.background()
        sh.text_frame.text = ""
        self._op("rect", x, y, w, h, fill, line, lw, radius, grad, grad_angle)
        return sh

    def oval(self, x, y, d, fill, line=None, lw=0.75):
        sh = self.cur.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
        sh.shadow.inherit = False
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        if line:
            sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
        else:
            sh.line.fill.background()
        self._op("oval", x, y, d, fill, line, lw)
        return sh

    def line(self, x1, y1, x2, y2, color=MUTED, lw=1.0, arrow=False, dash=False):
        c = self.cur.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        c.line.color.rgb = rgb(color); c.line.width = Pt(lw)
        ln = c.line._get_or_add_ln()
        if dash:
            d = etree.SubElement(ln, qn("a:prstDash")); d.set("val", "dash")
        if arrow:
            t = etree.SubElement(ln, qn("a:tailEnd")); t.set("type", "triangle"); t.set("w", "med"); t.set("len", "med")
        self._op("line", x1, y1, x2, y2, color, lw, arrow, dash)
        return c

    def image(self, path, x, y, w, h=None):
        pic = self.cur.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h) if h else None)
        hh = pic.height / 914400.0
        self._op("image", path, x, y, w, hh)
        return pic

    # ------------------------------------------------------------------ text
    def text(self, x, y, w, h, paras, size=12, color=INK, font="body", align="l",
             valign="t", ls=1.25, space=0.0, bullet=False, accent=ACCENT):
        """paras: str or list. A list item may be a str or a dict overriding
        size/color/font/align/space/bullet for that paragraph."""
        if isinstance(paras, str):
            paras = [paras]
        norm = []
        for p in paras:
            d = dict(t=p) if isinstance(p, str) else dict(p)
            d.setdefault("size", size); d.setdefault("color", color); d.setdefault("font", font)
            d.setdefault("align", align); d.setdefault("space", space); d.setdefault("bullet", bullet)
            d.setdefault("ls", ls)
            norm.append(d)
        tb = self.cur.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[valign]
        bodyPr = tf._txBody.find(qn("a:bodyPr"))
        for child in list(bodyPr):
            bodyPr.remove(child)
        etree.SubElement(bodyPr, qn("a:noAutofit"))
        for i, d in enumerate(norm):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT, "j": PP_ALIGN.JUSTIFY}[d["align"]]
            p.line_spacing = Pt(d["size"] * d["ls"])
            if i < len(norm) - 1:
                p.space_after = Pt(d["space"])
            pPr = p._p.get_or_add_pPr()
            if d["bullet"]:
                ind = int(Pt(d["size"] * 1.0))
                pPr.set("marL", str(ind)); pPr.set("indent", str(-ind))
                bc = etree.SubElement(pPr, qn("a:buClr")); sc = etree.SubElement(bc, qn("a:srgbClr")); sc.set("val", accent.lstrip("#"))
                bf = etree.SubElement(pPr, qn("a:buFont")); bf.set("typeface", "Arial")
                bu = etree.SubElement(pPr, qn("a:buChar")); bu.set("char", "•")
            else:
                etree.SubElement(pPr, qn("a:buNone"))
            for txt, style, col in parse_runs(d["t"]):
                r = p.add_run(); r.text = txt
                fk = d["font"] if style is None else ("bold" if d["font"] in ("body", "semi") else d["font"])
                face, b, _ = FONTS[fk]
                r.font.name = face; r.font.bold = b; r.font.size = Pt(d["size"])
                r.font.color.rgb = rgb(accent if col == "accent" else d["color"])
                rPr = r._r.get_or_add_rPr()
                for tag in ("a:latin", "a:ea", "a:cs"):
                    el = rPr.find(qn(tag))
                    if el is None:
                        el = etree.SubElement(rPr, qn(tag))
                    el.set("typeface", face)
        self._op("text", x, y, w, h, norm, valign, accent)
        return tb

    # ------------------------------------------------------------------ output
    def save(self, pptx_path, pdf_path, embed=True):
        self.prs.save(pptx_path)
        if embed:
            embed_fonts(pptx_path)
        render_pdf(self.ops, pdf_path)
        return WARNINGS


# ====================================================================== PDF
def _para_style(d, accent):
    _, _, fname = FONTS[d["font"]]
    return ParagraphStyle(
        "p", fontName=fname, fontSize=d["size"], leading=d["size"] * d["ls"],
        textColor=HexColor(d["color"]),
        alignment={"l": TA_LEFT, "c": TA_CENTER, "r": TA_RIGHT, "j": TA_JUSTIFY}[d["align"]],
        leftIndent=d["size"] if d["bullet"] else 0, bulletIndent=0,
        bulletFontName="Inter", bulletFontSize=d["size"], bulletColor=HexColor(accent),
        spaceAfter=d["space"], allowWidows=1, allowOrphans=1,
    )


def _para_markup(d, accent):
    out = []
    bold_face = "Inter-Bold" if d["font"] in ("body", "semi", "bold") else FONTS[d["font"]][2]
    for txt, style, col in parse_runs(d["t"]):
        t = esc(txt)
        if style:
            c = accent if col == "accent" else d["color"]
            t = f'<font name="{bold_face}" color="{c}">{t}</font>'
        out.append(t)
    return "".join(out)


def render_pdf(slides, path):
    c = rl_canvas.Canvas(path, pagesize=(W * PT, H * PT))
    c.setTitle("EconProdigy 8.0 Round 1 deck")
    for si, ops in enumerate(slides):
        for op in ops:
            kind = op[0]
            if kind == "bg":
                c.setFillColor(HexColor(op[1])); c.rect(0, 0, W * PT, H * PT, stroke=0, fill=1)
            elif kind == "rect":
                _, x, y, w, h, fill, line, lw, radius, grad, gangle = op
                X, Y, Wd, Ht = x * PT, (H - y - h) * PT, w * PT, h * PT
                r = min(radius, min(w, h) / 2) * PT if radius else 0
                p = c.beginPath()
                if r:
                    p.roundRect(X, Y, Wd, Ht, r)
                else:
                    p.rect(X, Y, Wd, Ht)
                if grad:
                    c.saveState(); c.clipPath(p, stroke=0, fill=0)
                    import math
                    a = math.radians(gangle)
                    cx, cy = X + Wd / 2, Y + Ht / 2
                    L = (abs(Wd * math.cos(a)) + abs(Ht * math.sin(a))) / 2
                    # pptx angle: 0 = left->right, 90 = top->bottom
                    x0, y0 = cx - L * math.cos(a), cy + L * math.sin(a)
                    x1, y1 = cx + L * math.cos(a), cy - L * math.sin(a)
                    c.linearGradient(x0, y0, x1, y1, (HexColor(grad[0]), HexColor(grad[1])), extend=True)
                    c.restoreState()
                    if line:
                        c.setStrokeColor(HexColor(line)); c.setLineWidth(lw); c.drawPath(p, stroke=1, fill=0)
                else:
                    if fill:
                        c.setFillColor(HexColor(fill))
                    if line:
                        c.setStrokeColor(HexColor(line)); c.setLineWidth(lw)
                    c.drawPath(p, stroke=1 if line else 0, fill=1 if fill else 0)
            elif kind == "oval":
                _, x, y, d, fill, line, lw = op
                c.setFillColor(HexColor(fill))
                if line:
                    c.setStrokeColor(HexColor(line)); c.setLineWidth(lw)
                c.circle((x + d / 2) * PT, (H - y - d / 2) * PT, d / 2 * PT, stroke=1 if line else 0, fill=1)
            elif kind == "line":
                _, x1, y1, x2, y2, color, lw, arrow, dash = op
                c.setStrokeColor(HexColor(color)); c.setLineWidth(lw)
                c.setDash(4, 3) if dash else c.setDash()
                X1, Y1, X2, Y2 = x1 * PT, (H - y1) * PT, x2 * PT, (H - y2) * PT
                import math
                if arrow:
                    ang = math.atan2(Y2 - Y1, X2 - X1)
                    al = max(6, lw * 4.5)
                    bx, by = X2 - al * math.cos(ang), Y2 - al * math.sin(ang)
                    c.line(X1, Y1, bx, by)
                    c.setDash()
                    p = c.beginPath()
                    p.moveTo(X2, Y2)
                    p.lineTo(bx + al * 0.5 * math.sin(ang), by - al * 0.5 * math.cos(ang))
                    p.lineTo(bx - al * 0.5 * math.sin(ang), by + al * 0.5 * math.cos(ang))
                    p.close(); c.setFillColor(HexColor(color)); c.drawPath(p, stroke=0, fill=1)
                else:
                    c.line(X1, Y1, X2, Y2)
                c.setDash()
            elif kind == "image":
                _, pth, x, y, w, h = op
                c.drawImage(pth, x * PT, (H - y - h) * PT, w * PT, h * PT, mask="auto")
            elif kind == "text":
                _, x, y, w, h, norm, valign, accent = op
                paras = []
                total = 0
                for i, d in enumerate(norm):
                    st = _para_style(d, accent)
                    if i == len(norm) - 1:
                        st.spaceAfter = 0
                    pa = Paragraph(_para_markup(d, accent), st, bulletText="•" if d["bullet"] else None)
                    _, ph = pa.wrap(w * PT, 10000)
                    paras.append((pa, ph, st.spaceAfter))
                    total += ph + st.spaceAfter
                if total > h * PT + 2:
                    snippet = re.sub(r"\s+", " ", norm[0]["t"])[:50]
                    WARNINGS.append(f"slide {si}: text overflow {total/PT:.2f}in > {h:.2f}in :: {snippet}")
                top = (H - y) * PT
                if valign == "m":
                    top -= (h * PT - total) / 2
                elif valign == "b":
                    top -= (h * PT - total)
                cur = top
                for pa, ph, sa in paras:
                    pa.drawOn(c, x * PT, cur - ph)
                    cur -= ph + sa
        c.showPage()
    c.save()


# ====================================================================== font embedding (EOT in .fntdata)
def _eot(ttf_path):
    from fontTools.ttLib import TTFont as FT
    data = open(ttf_path, "rb").read()
    f = FT(ttf_path)
    os2, name, head = f["OS/2"], f["name"], f["head"]
    def nm(i):
        return (name.getDebugName(i) or "").encode("utf-16-le")
    fam, sty, ver, full = nm(1), nm(2), nm(5), nm(4)
    panose = os2.panose
    pan = bytes([panose.bFamilyType, panose.bSerifStyle, panose.bWeight, panose.bProportion,
                 panose.bContrast, panose.bStrokeVariation, panose.bArmStyle, panose.bLetterForm,
                 panose.bMidline, panose.bXHeight])
    italic = 1 if (os2.fsSelection & 1) else 0
    body = b""
    body += struct.pack("<I", 0x00020001)  # version
    body += struct.pack("<I", 0)  # flags
    body += pan
    body += struct.pack("<B", 1)  # charset DEFAULT
    body += struct.pack("<B", italic)
    body += struct.pack("<I", os2.usWeightClass)
    body += struct.pack("<H", os2.fsType)
    body += struct.pack("<H", 0x504C)
    body += struct.pack("<IIII", os2.ulUnicodeRange1, os2.ulUnicodeRange2, os2.ulUnicodeRange3, os2.ulUnicodeRange4)
    body += struct.pack("<II", os2.ulCodePageRange1, os2.ulCodePageRange2)
    body += struct.pack("<I", head.checkSumAdjustment)
    body += struct.pack("<IIII", 0, 0, 0, 0)
    body += struct.pack("<H", 0)
    for s in (fam, sty, ver, full):
        body += struct.pack("<H", len(s)) + s + struct.pack("<H", 0)
    body = body[:-2]  # last padding belongs before root string
    body += struct.pack("<H", 0)  # Padding5
    body += struct.pack("<H", 0)  # RootStringSize = 0
    header_len = 8 + len(body)
    total = header_len + len(data)
    return struct.pack("<II", total, len(data)) + body + data


EMBED = [  # (typeface, slot, file)
    ("Inter", "regular", "Inter-Regular.ttf"),
    ("Inter", "bold", "Inter-Bold.ttf"),
    ("Inter SemiBold", "regular", "Inter-SemiBold.ttf"),
    ("Inter Display ExtraBold", "regular", "InterDisplay-ExtraBold.ttf"),
]


def embed_fonts(pptx_path):
    tmp = pptx_path + ".tmp"
    zin = zipfile.ZipFile(pptx_path)
    zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    rels_name = "ppt/_rels/presentation.xml.rels"
    rels = etree.fromstring(zin.read(rels_name))
    ns_r = "http://schemas.openxmlformats.org/package/2006/relationships"
    existing = {e.get("Id") for e in rels}
    n = 1000
    fam_slots = {}
    font_parts = {}
    for i, (face, slot, fn) in enumerate(EMBED, 1):
        while f"rId{n}" in existing:
            n += 1
        rid = f"rId{n}"; existing.add(rid)
        part = f"fonts/font{i}.fntdata"
        e = etree.SubElement(rels, f"{{{ns_r}}}Relationship")
        e.set("Id", rid)
        e.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/font")
        e.set("Target", part)
        font_parts["ppt/" + part] = _eot(os.path.join(FONTDIR, fn))
        fam_slots.setdefault(face, {})[slot] = rid
    pres = etree.fromstring(zin.read("ppt/presentation.xml"))
    P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    pres.set("embedTrueTypeFonts", "1")
    lst = etree.Element(f"{{{P}}}embeddedFontLst")
    for face, slots in fam_slots.items():
        ef = etree.SubElement(lst, f"{{{P}}}embeddedFont")
        fe = etree.SubElement(ef, f"{{{P}}}font"); fe.set("typeface", face)
        for slot in ("regular", "bold", "italic", "boldItalic"):
            if slot in slots:
                s = etree.SubElement(ef, f"{{{P}}}{slot}"); s.set(f"{{{R}}}id", slots[slot])
    notes = pres.find(f"{{{P}}}notesSz")
    notes.addnext(lst)
    ct = etree.fromstring(zin.read("[Content_Types].xml"))
    CT = "http://schemas.openxmlformats.org/package/2006/content-types"
    if not any(e.get("Extension") == "fntdata" for e in ct):
        d = etree.Element(f"{{{CT}}}Default"); d.set("Extension", "fntdata"); d.set("ContentType", "application/x-fontdata")
        ct.insert(0, d)
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == rels_name:
            data = etree.tostring(rels, xml_declaration=True, encoding="UTF-8", standalone=True)
        elif item.filename == "ppt/presentation.xml":
            data = etree.tostring(pres, xml_declaration=True, encoding="UTF-8", standalone=True)
        elif item.filename == "[Content_Types].xml":
            data = etree.tostring(ct, xml_declaration=True, encoding="UTF-8", standalone=True)
        zout.writestr(item, data)
    for k, v in font_parts.items():
        zout.writestr(k, v)
    zout.close(); zin.close()
    shutil.move(tmp, pptx_path)
