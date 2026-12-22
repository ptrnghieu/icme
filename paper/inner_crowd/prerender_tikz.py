"""Pre-render the two TikZ figures as PDFs, so that the paper compiles without loading TikZ (Overleaf free plan: 10 s per compile).
Writes OUT/fig_method.pdf (Figure 2) and OUT/fig_wheel.pdf plus their standalone sources, and prints where the two frames of Figure 2 sit, in
fractions of the figure width. Usage: python prerender_tikz.py OUTDIR CONTENT.tex   (CONTENT: fig1_data_placeholder.tex for the repository,
the real fig1_data.tex only for the submitted PDF, never committed)."""
import os, re, subprocess, sys

O, D = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
HEAD = r"""\documentclass[11pt]{standalone}
\usepackage{times}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,graphicx}
\usepackage[scaled=0.92]{helvet}
\usepackage{tikz,pifont}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.symbols,backgrounds}
\DeclareRobustCommand{\balance}{\textsc{Balance}}
"""
strip = lambda t: "\n".join(l for l in t.splitlines() if not re.match(r"\s*%", l))  # noqa: E731


def make(name, src, extra=""):
    t = strip(open(src).read()); i = t.index("\\begin{tikzpicture}"); t = t.replace("\\resizebox{\\textwidth}{!}{%\n", "", 1) if "\\resizebox" in t else t
    i = t.index("\\begin{tikzpicture}"); body = t[i:]; body = body.replace("\\end{tikzpicture}}", "\\end{tikzpicture}")
    log = "\\path let \\p1=(current bounding box.south west), \\p2=(current bounding box.north east) in \\pgfextra{\\typeout{BBOX \\x1 \\y1 \\x2 \\y2}};\n\\end{tikzpicture}"
    body = body[: body.rindex("\\end{tikzpicture}")] + log
    open(f"{O}/{name}.tex", "w").write(HEAD + extra + t[:i] + "\\begin{document}%\n" + body + "%\n\\end{document}\n")
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"], cwd=O, capture_output=True, text=True, errors="replace")
    assert r.returncode == 0, r.stdout[-1500:]
    return [float(x) / 72.27 * 2.54 for x in re.findall(r"(-?[\d.]+)pt", re.search(r"BBOX (.+)", r.stdout).group(1))]


x0, y0, x1, y1 = make("fig_method", "fig_method_tikz.tex", strip(open(D).read()) + "\n"); W = x1 - x0
print("fig_method size %.3f x %.3f cm" % (W, y1 - y0)); [print(f"frame {i}: left {(0 - x0) / W:.5f} top {(y - y0) / W:.5f} width {1.05 / W:.5f} height {0.59 / W:.5f}") for i, y in ((1, 4.42), (2, 3.79))]
b = make("fig_wheel", "fig_wheel_tikz.tex"); print("fig_wheel size %.3f x %.3f cm" % (b[2] - b[0], b[3] - b[1]))
for n in ("fig_method", "fig_wheel"):
    [os.remove(f"{O}/{n}.{e}") for e in ("aux", "log") if os.path.exists(f"{O}/{n}.{e}")]
