"""Restrict the generated tables to the three OV-MER benchmarks of the paper (EmoS-MELD was dropped on 2026-12-23).
make_tables_v4.py, make_tables_v5.py and make_rate_table.py still write four benchmarks; run this script after them, then make_tables_v6.py for the tables whose averages or content change.
It deletes the EmoS-MELD columns or rows and skips files that no longer have any. Usage: python three_benchmarks.py [DIR]"""
import os, re, sys
D = sys.argv[1] if len(sys.argv) > 1 else "."


def cells(row):
    out, buf, d = [], "", 0
    for c in row:
        d += (c == "{") - (c == "}")
        if c == "&" and d == 0: out.append(buf); buf = ""
        else: buf += c
    return out + [buf]


def split_rows(t):  # at row ends outside braces, because some cells contain line breaks
    out, buf, d, i = [], "", 0, 0
    while i < len(t):
        if t[i:i + 2] == "\\\\" and d == 0:
            m = re.match(r"\\\\(\[-?\d+pt\])?\n?", t[i:]); out += [buf, m.group(0)]; buf = ""; i += m.end(); continue
        if t[i] == "\\" and t[i + 1:i + 2] not in ("\\",): buf += t[i:i + 2]; i += 2; continue
        d += (t[i] == "{") - (t[i] == "}"); buf += t[i]; i += 1
    return out + [buf]


def columns(f, drop, n, spec, label, heads=(), nth=0):
    """delete the cells `drop` of every row with n cells in the nth tabular of a file"""
    p = f"{D}/{f}.tex"; s = open(p).read(); i = [m.start() for m in re.finditer(r"\\begin\{tabular\}", s)][nth]; j = s.index("\\end{tabular}", i); t = s[i:j]
    if "EmoS" not in t: print("kept  ", f); return
    assert spec[0] in t, (f, spec); t = t.replace(*spec, 1); k = t.index("\n") + 1; o = []
    for r in split_rows(t[k:]):
        c = cells(r); o.append("&".join(x for q, x in enumerate(c) if q not in drop).rstrip(" ") + " " if len(c) == n else r)
    t = t[:k] + "".join(o)
    for a, b in heads: assert a in t, (f, a); t = t.replace(a, b)
    t = t.replace("\\multicolumn{%d}{l}" % label, "\\multicolumn{%d}{l}" % (label - len(drop))); assert "EmoS" not in t, f; open(p, "w").write(s[:i] + t + s[j:]); print("cut   ", f)


def rows(f, pattern, count):
    p = f"{D}/{f}.tex"; s = open(p).read(); n, k = re.subn(pattern, "", s, flags=re.S)
    if k: assert k == count, (f, k); open(p, "w").write(n)
    print("cut   " if k else "kept  ", f, "(rows)")


TWO = [("\\multicolumn{4}{c}{Qwen2.5-Omni-7B}", "\\multicolumn{3}{c}{Qwen2.5-Omni-7B}"), ("\\multicolumn{4}{c}{MiniCPM-o-2.6}", "\\multicolumn{3}{c}{MiniCPM-o-2.6}"), ("\\cmidrule(lr){2-5}\\cmidrule(lr){6-9}", "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}")]
if __name__ == "__main__":
    for f in ("app_agreement", "app_ci", "app_ci2", "app_threshold", "app_regret", "app_novel", "tab_ablation", "app_3b"):
        columns(f, (4,), 5, ("{l cccc}", "{l ccc}"), 5, [("\\cmidrule(l){1-5}", "\\cmidrule(l){1-4}")] if f == "tab_ablation" else ())
    for f in ("app_words", "app_pairs", "app_measures", "app_equalsize"): columns(f, (4, 8), 9, ("{l cccc cccc}", "{l ccc ccc}"), 9, TWO)
    columns("app_sens", (5,), 6, ("{cc cccc}", "{cc ccc}"), 6); columns("app_rate", (4,), 5, ("{l cccc}", "{l ccc}"), 5, nth=1)
    rows("app_rate", r"EmoS-MELD & 0\.89[^\n]*\n", 1); rows("app_ncurve", r"\\midrule\nEmoS-MELD.*?(?=\\bottomrule)", 2); rows("app_lamsweep", r"\\midrule\nEmoS-MELD.*?(?=\\bottomrule)", 1)
    rows("app_extraction", r"\\midrule\n\\multicolumn\{8\}\{l\}\{\\emph\{EmoS-MELD\}\}.*?(?=\\bottomrule)", 1); rows("app_lobo", r"\n & EmoS &[^\n]*", 3)
    columns("app_lobo", (6, 11), 12, ("{ll c cccc c cccc}", "{ll c ccc c ccc}"), 0, [("\\multicolumn{5}{c}{Qwen2.5-Omni-7B}", "\\multicolumn{4}{c}{Qwen2.5-Omni-7B}"), ("\\multicolumn{5}{c}{MiniCPM-o-2.6}", "\\multicolumn{4}{c}{MiniCPM-o-2.6}"), ("\\cmidrule(lr){3-7}\\cmidrule(lr){8-12}", "\\cmidrule(lr){3-6}\\cmidrule(lr){7-10}")])
