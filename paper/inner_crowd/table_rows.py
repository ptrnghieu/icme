"""Read the generated tables back as (block, label, cells); used by verify_ranges.py."""
import re,json,numpy as np
P="./"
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
