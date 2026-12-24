"""A small drawing layer on top of python-pptx: every line, marker, bar and label is a native, editable PowerPoint object placed at exact coordinates.
Coordinates are printed inches with the origin at the bottom left; the slide is S times larger, so that a figure is comfortable to edit and is scaled down by LaTeX."""
import math, os, re, subprocess
from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

S, IN, FONT, ASC = 2.0, 914400, "Arial", 0.965   # ASC: first baseline below the top of a text box, in em (LibreOffice 1.00, PowerPoint about 0.95)
TTF = {(b, i): ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/LiberationSans-{n}.ttf", 1000) for (b, i), n in {(0, 0): "Regular", (1, 0): "Bold", (0, 1): "Italic", (1, 1): "BoldItalic"}.items()}   # same widths as Arial
rgb = lambda c: RGBColor.from_string(c.lstrip("#").upper())  # noqa: E731


def mix(c, t, other="#ffffff"):
    """t parts of colour c, 1 - t parts of the other colour."""
    a, b = (([int(x[i:i + 2], 16) for i in (1, 3, 5)]) for x in (c, other)); return "#" + "".join(f"{round(t * x + (1 - t) * y):02x}" for x, y in zip(a, b))


def runs_of(t, **k):
    """A string, or a list of strings and (string, style) pairs -> paragraphs of runs."""
    out = [[]]
    for r in ([t] if isinstance(t, (str, tuple)) else t):
        s, st = r if isinstance(r, tuple) else (r, {})
        for j, piece in enumerate(s.split("\n")):
            if j: out.append([])
            if piece: out[-1].append((piece, {**k, **st}))
    return out


def width(t, size, **k):
    """Width in printed inches of the widest paragraph."""
    return max(sum(TTF[int(bool(s.get("b"))), int(bool(s.get("i")))].getlength(p) / 1000 * size * (0.66 if s.get("sub") else 1) for p, s in par) for par in runs_of(t, **k)) / 72


class Fig:
    def __init__(self, name, W, H, palette):
        self.name, self.W, self.H = name, W, H; p = self.prs = Presentation(); p.slide_width, p.slide_height = self.e(W), self.e(H); self.theme(palette); self.slide = p.slides.add_slide(p.slide_layouts[6]); self.at = self.slide.shapes; self.n = {}

    e = staticmethod(lambda v: Emu(int(round(v * S * IN))))
    y = lambda self, v: self.H - v  # noqa: E731

    def theme(self, pal):
        """Put the palette of the paper and Arial into the theme, so that they show up in PowerPoint's colour picker."""
        part = self.prs.slide_masters[0].part.part_related_by(RT.THEME); t = etree.fromstring(part.blob); a = "{http://schemas.openxmlformats.org/drawingml/2006/main}"; t.set("name", "Paper figures"); cs = t.find(f".//{a}clrScheme"); cs.set("name", "Paper figures")
        for el in cs:
            k = etree.QName(el).localname
            if k in pal: [el.remove(c) for c in list(el)]; etree.SubElement(el, a + "srgbClr").set("val", pal[k].lstrip("#").upper())
        for f in ("majorFont", "minorFont"): t.find(f".//{a}{f}/{a}latin").set("typeface", FONT)
        part._blob = etree.tostring(t, xml_declaration=True, encoding="UTF-8", standalone=True)

    def panel(self, name, descr=""):
        """All following objects go into one named group (one panel)."""
        g = self.slide.shapes.add_group_shape(); g.name = name; g._element.nvGrpSpPr.cNvPr.set("descr", descr or name); self.at = g.shapes; return g

    def tag(self, sh, name):
        self.n[name] = self.n.get(name, 0) + 1; sh.name = name if self.n[name] == 1 else f"{name} {self.n[name]}"; return sh

    def pen(self, sh, color, w, dash=None, cap=None, arrow=False):
        l = sh.line
        if color is None: l.fill.background(); return sh
        l.color.rgb = rgb(color); l.width = Pt(w * S); ln = l._get_or_add_ln()
        if dash: d = etree.SubElement(ln, qn("a:prstDash")); d.set("val", dash)
        etree.SubElement(ln, qn("a:round"))
        if cap: ln.set("cap", cap)
        if arrow: t = etree.SubElement(ln, qn("a:tailEnd")); t.set("type", "triangle"); t.set("w", "med"); t.set("len", "med")
        return sh

    def flat(self, sh, fill):
        """Fill colour (or none), no shadow."""
        if fill is None: sh.fill.background()
        else: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        st = sh._element.find(qn("p:style"))
        if st is not None: sh._element.remove(st)
        return sh

    def text(self, x, y, t, size=7, ha="l", va="m", color="#1a1a1a", name=None, **k):
        """va: m = centred on the digits, base = baseline at y, t = top of the capitals at y."""
        par = runs_of(t, **k); w = width(t, size, **k) + 0.03; line = 1.149 * size / 72; h = line * len(par); top = self.y(y) - {"m": ASC - 0.358 + (len(par) - 1) * 0.575, "base": ASC, "t": ASC - 0.716}[va] * size / 72; left = x - {"l": 0, "c": w / 2, "r": w}[ha]
        b = self.at.add_textbox(self.e(left), self.e(top), self.e(w), self.e(h)); self.fill_text(b.text_frame, par, size, {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[ha], color); return self.tag(b, name or "label: " + "".join(p for p, _ in par[0])[:30])

    def fill_text(self, f, par, size, align, color, anchor=MSO_ANCHOR.TOP):
        f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0; f.word_wrap = False; f.auto_size = MSO_AUTO_SIZE.NONE; f.vertical_anchor = anchor
        for j, rs in enumerate(par):
            p = f.paragraphs[0] if j == 0 else f.add_paragraph(); p.alignment = align
            for s, st in rs:
                r = p.add_run(); r.text = s; r.font.size = Pt(size * S); r.font.name = FONT; r.font.bold = bool(st.get("b")); r.font.italic = bool(st.get("i")); r.font.color.rgb = rgb(st.get("color", color))
                if st.get("sub"): r._r.get_or_add_rPr().set("baseline", "-25000")

    def line(self, x1, y1, x2, y2, color, w=0.7, dash=None, arrow=False, name="line"):
        c = self.at.add_connector(MSO_CONNECTOR.STRAIGHT, self.e(x1), self.e(self.y(y1)), self.e(x2), self.e(self.y(y2))); st = c._element.find(qn("p:style"))
        if st is not None: c._element.remove(st)
        return self.tag(self.pen(c, color, w, dash, arrow=arrow), name)

    def poly(self, pts, color=None, w=1.0, dash=None, fill=None, close=False, name="curve"):
        P = [(int(round(x * S * IN)), int(round(self.y(y) * S * IN))) for x, y in pts]; b = self.at.build_freeform(*P[0], scale=1.0); b.add_line_segments(P[1:], close=close); return self.tag(self.pen(self.flat(b.convert_to_shape(), fill), color, w, dash), name)

    def shape(self, kind, x, y, w, h, fill=None, color=None, lw=0.5, dash=None, adj=None, name="shape"):
        """x, y: centre."""
        s = self.at.add_shape(kind, self.e(x - w / 2), self.e(self.y(y) - h / 2), self.e(w), self.e(h))
        if adj is not None:
            for i, v in enumerate(adj): s.adjustments[i] = v
        return self.tag(self.pen(self.flat(s, fill), color, lw, dash), name)

    def sector(self, x, y, r, a0, a1, fill=None, color="#ffffff", lw=0.6, arc=False, name="sector"):
        """Sector (or arc) between two angles, counter-clockwise in degrees."""
        s = self.shape(MSO_SHAPE.ARC if arc else MSO_SHAPE.PIE, x, y, 2 * r, 2 * r, None if arc else fill, color, lw, name=name); g = s._element.spPr.find(qn("a:prstGeom")); av = g.find(qn("a:avLst")); av = etree.SubElement(g, qn("a:avLst")) if av is None else av; [av.remove(c) for c in list(av)]
        for n, v in (("adj1", -a1), ("adj2", -a0)): q = etree.SubElement(av, qn("a:gd")); q.set("name", n); q.set("fmla", f"val {int(round(v % 360 * 60000))}")
        return s

    def box(self, x, y, w, h, fill, color, lw=0.5, dash=None, r=1.5, t=None, size=7.5, name="box", **k):
        """Rounded rectangle with its top left corner at (x, y), text inside the shape."""
        s = self.shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + w / 2, y - h / 2, w, h, fill, color, lw, dash, adj=(min(0.5, r / 72 / min(w, h)),), name=name)
        if t is not None: self.fill_text(s.text_frame, runs_of(t, **k), size, PP_ALIGN.CENTER, "#1a1a1a", MSO_ANCHOR.MIDDLE)
        return s

    def picture(self, path, x, y, w, h, name):
        q = self.at.add_picture(path, self.e(x), self.e(self.y(y)), self.e(w), self.e(h)); q._element.nvPicPr.cNvPr.set("descr", name); return self.tag(q, name)

    def save(self, out):
        c = self.prs.core_properties; c.title = self.name; c.author = ""; c.last_modified_by = ""; c.comments = ""; f = f"{out}/{self.name}.pptx"; self.prs.save(f); return f


MARK = dict(o=(MSO_SHAPE.OVAL, 4.7), s=(MSO_SHAPE.RECTANGLE, 4.2), D=(MSO_SHAPE.DIAMOND, 5.6), t=(MSO_SHAPE.ISOSCELES_TRIANGLE, 4.9), v=(MSO_SHAPE.FLOWCHART_MERGE, 4.9), X=(MSO_SHAPE.MATH_MULTIPLY, 9.0))


class Ax:
    """One panel: axes in printed inches (left, bottom, width, height) with ticks, grid, labels, and data coordinates."""
    INK, SUB, GRID = "#1a1a1a", "#4a4a4a", "#e6e6e6"

    def __init__(self, fig, box, xlim, ylim, xt=(), yt=(), xl=None, yl=None, xlabel=None, ylabel=None, title=None, grid="xy", log=False, xtick=True, ytick=True, group=None, size=7):
        self.f, (self.x0, self.y0, self.w, self.h), self.log = fig, box, log; g = math.log2 if log else float; self.g = g; self.xl, self.yl = (g(xlim[0]), g(xlim[1])), ylim; F, x0, y0, w, h = fig, *box
        if group: F.panel(group)
        for v in xt:
            if "x" in grid and abs(self.X(v) - x0) > 0.01: F.line(self.X(v), y0, self.X(v), y0 + h, self.GRID, 0.5, name="grid")
        for v in yt:
            if "y" in grid and abs(self.Y(v) - y0) > 0.01: F.line(x0, self.Y(v), x0 + w, self.Y(v), self.GRID, 0.5, name="grid")
        F.line(x0, y0, x0 + w, y0, self.SUB, 0.7, name="x axis"); F.line(x0, y0, x0, y0 + h, self.SUB, 0.7, name="y axis")
        for i, v in enumerate(xt):
            if xtick: F.line(self.X(v), y0, self.X(v), y0 - 0.032, self.SUB, 0.7, name="tick")
            if xl is not False: F.text(self.X(v), y0 - 0.095, str((xl or xt)[i]), size, "c", name=f"x tick label {i + 1}")
        for i, v in enumerate(yt):
            if ytick: F.line(x0, self.Y(v), x0 - 0.032, self.Y(v), self.SUB, 0.7, name="tick")
            if yl is not False: F.text(x0 - 0.055, self.Y(v), re.sub(r"^-(?=[\d.])", "−", str((yl or yt)[i])), size, "r", name=f"y tick label {i + 1}")
        if xlabel: F.text(x0 + w / 2, y0 - 0.225, xlabel, 7.5, "c", name="x label")
        if title: F.text(x0, y0 + h + 0.065, [(title[0], dict(b=1)), " "] + list(title[1:]), 8, va="base", name="title")

    X = lambda s, v: s.x0 + (s.g(v) - s.xl[0]) / (s.xl[1] - s.xl[0]) * s.w  # noqa: E731
    Y = lambda s, v: s.y0 + (v - s.yl[0]) / (s.yl[1] - s.yl[0]) * s.h  # noqa: E731

    def curve(s, x, y, color, w=1.5, dash=None, name="curve"): return s.f.poly([(s.X(a), s.Y(b)) for a, b in zip(x, y)], color, w, dash, name=name)

    def band(s, x, lo, hi, color, name="range"): return s.f.poly([(s.X(a), s.Y(b)) for a, b in zip(x, hi)] + [(s.X(a), s.Y(b)) for a, b in reversed(list(zip(x, lo)))], None, fill=color, close=True, name=name)

    def seg(s, x1, y1, x2, y2, color, w=0.7, dash=None, name="line", arrow=False): return s.f.line(s.X(x1), s.Y(y1), s.X(x2), s.Y(y2), color, w, dash, arrow, name)

    def mark(s, x, y, kind, color, full=True, k=1.0, name="marker"):
        """Filled marker, or an open one of the same outer size."""
        q, d = MARK[kind]; d = d * k / 72; lw = 1.0; d2 = d if full else d - lw / 72
        for a, b in zip(x, y): s.f.shape(q, s.X(a), s.Y(b), d2, d2, color if full else "#ffffff", None if full else color, lw, name=name)

    def bar(s, x, v, w, fill, edge, name="bar"): x1, x2, y1, y2 = s.X(x - w / 2), s.X(x + w / 2), s.y0, s.Y(v); return s.f.shape(MSO_SHAPE.RECTANGLE, (x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1, fill, edge, 0.5, name=name)

    def note(s, x, y, t, ha="l", va="m", size=7, **k): return s.f.text(s.X(x), s.Y(y), t, size, ha, va, **k)


def to_pdf(files, out):
    """PDF of every file (LibreOffice through the wrapper of the pptx skill); page size = slide size."""
    w = os.environ.get("SOFFICE_WRAPPER"); cmd = ["python3", w] if w else ["soffice"]; subprocess.run(cmd + ["--headless", "--convert-to", "pdf", "--outdir", out] + files, check=True, capture_output=True)
