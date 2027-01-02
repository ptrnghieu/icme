"""Caption changes that go with the redrawn Figures 1 and 2 (fig_redraw.py). Usage: python redraw_items_2027-01-02.py MAIN.tex (edited in place)"""
import sys
f = sys.argv[1]; t = open(f).read()
for a, b in (("(d) Share of groups found in the reference, by the share of answers naming them. Dashed line: equality. First run; (a), (c), (d): Qwen2.5-Omni-7B.}",
              "(d) Share of groups found in the reference, by the share of answers naming them (dashed: equality). First run of Qwen2.5-Omni-7B; (b) adds MiniCPM-o-2.6 (hollow) and Gemma~4 E4B (light).}"),
             ("dashed box: no group on wheel~1.}", "dashed box: no group on wheel~1. No candidate set reaches the shaded area.}")):
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
open(f, "w").write(t)
