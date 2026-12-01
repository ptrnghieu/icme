import re, html, json, sys, glob, collections
out = []
for f in sorted(glob.glob(sys.argv[1] + "/*.html")):
    ev = f.split("/")[-1][:-5]; t = open(f, encoding="utf-8", errors="ignore").read()
    for pid, title in re.findall(r'<strong><a class="?align-middle"? href="?/([0-9]{4}\.[a-z0-9\-]+\.[0-9]+)/?"?>(.*?)</a></strong>', t, re.S):
        title = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
        out.append(dict(ev=ev, id=pid, title=title))
json.dump(out, open(sys.argv[2], "w")); print(len(out), collections.Counter(o["ev"] for o in out))
