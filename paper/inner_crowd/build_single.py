"""Merge the paper into one self-contained main.tex and a refs.bib with the cited entries only. Usage: python build_single.py OUTDIR
Full-line comments are removed; the case study reads fig1_data.tex when present and otherwise uses inline placeholder content."""
import os, re, shutil, sys
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
strip = lambda t: "\n".join(l for l in t.splitlines() if not re.match(r"\s*%", l))  # noqa: E731


def flat(name, depth=0):
    t = strip(open(name).read())
    t = t.replace("\\InputIfFileExists{fig1_data}{}{\\input{fig1_data_placeholder}}", "\\InputIfFileExists{fig1_data}{}{%\n" + strip(open("fig1_data_placeholder.tex").read()).strip() + "}")
    return re.sub(r"\\input\{([^}]+)\}", lambda m: flat(m.group(1) + ".tex", depth + 1).strip("\n"), t)


t = flat("main_v2.tex"); t = re.sub(r"[ \t]+\n", "\n", t); t = re.sub(r"\n{3,}", "\n\n", t); open(f"{O}/main.tex", "w").write(t.strip() + "\n")
cited = {k.strip() for m in re.findall(r"\\cite[a-z]*(?:\[[^\]]*\])*\{([^}]+)\}", t) for k in m.split(",")}
E = [e for e in re.split(r"(?m)^(?=@)", open("refs.bib").read()) if e.startswith("@")]; K = {re.match(r"@\w+\{([^,]+),", e).group(1): e.strip() for e in E}
print("cited", len(cited), "missing", sorted(cited - set(K)), "entries", len(E)); open(f"{O}/refs.bib", "w").write("\n\n".join(K[k] for k in sorted(cited)) + "\n")
for f in sorted(set(re.findall(r"includegraphics(?:\[[^\]]*\])?\{(fig_[^}]+)\}", t))):
    shutil.copy(f, O); print(f)
