"""Re-evaluate the numeric claims of the paper on the three MER benchmarks (cells of the generated tables; EmoS-MELD columns dropped)."""
import re,json,numpy as np
P="/home/user/icme/paper/inner_crowd/"
num=lambda s:[float(x.replace("$-$","-").replace("$+$","").replace("+","")) for x in re.findall(r"(?:\$-\$|-|\+)?\d+(?:\.\d+)?",re.sub(r"\\sd\{[^}]*\}|\\ci\{([^}]*)\}\{[^}]*\}\{[^}]*\}",lambda m:m.group(1) or "",s.replace("{,}","")))]
def rows(f):
    """list of (block, label, [cell strings])"""
    t=open(P+f).read(); t=re.sub(r"\\shortstack\{((?:\$-\$|\+|-)?[\d.]+)\\\\\[-1pt\]\{\\scriptsize\[([^,\]]*), ([^\]]*)\]\}\}",r"\\ci{\1}{\2}{\3}",t); out=[]; b=""
    for r in re.split(r"\\\\(?:\[\d+pt\])?",t):
        m=re.search(r"\\multicolumn\{\d+\}\{l\}\{(.*)\}\s*$",r.strip(),re.S)
        if m and "&" not in r: b=re.sub(r"\\emph|[{}]|\\cmidrule.*|\\midrule","",m.group(1)).strip(); continue
        c=[x.strip() for x in r.split("&")]
        if len(c)>=4: out.append((b,re.sub(r"\\(midrule|toprule|cmidrule(\([^)]*\))?\{[^}]*\})","",c[0]).strip(),c[1:]))
    return out
def cis(s): m=re.search(r"\\ci\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}",s); return [float(x.replace("$-$","-").replace("+","")) for x in m.groups()] if m else None
if __name__=="__main__":
    M={}
    for b,l,c in rows("tab_main.tex"):
        if len(c)>=13:
            f=lambda x:num(x)[0] if num(x) else None; v=[f(x) for x in c[1:]]
            if v[0] is None: continue
            M[(("T:" if "($" in c[0] else "")+re.sub(r"\\textsc|\\emph|[{}$\\]|\(ours\)|dagger|ddagger|\^|\(k\)|\(tau\)|\(beta\)|\(lambda, ours\)","",c[0]).strip())]=(v[:3],v[3],v[6:9],v[9])
    for k,v in M.items(): print("%-18s 7B avg3 %.2f | MC avg3 %s"%(k,np.mean(v[0]),"--" if v[2][0] is None else "%.2f"%np.mean(v[2])),v)
