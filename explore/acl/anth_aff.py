import json, re, collections, sys
T = {o["id"]: o for o in json.load(open(sys.argv[1]))}
MAIN = re.compile(r"^(20\d\d)\.(acl-long|acl-short|emnlp-main|naacl-long|naacl-short|eacl-long|eacl-short|findings-acl|findings-emnlp|findings-naacl|findings-eacl)\.")
AFF = re.compile(r"\b(emotion\w*|affect(ive)?|sentiment\w*|empath\w*|mood|sarcas\w*|iron(y|ic)|feeling|valence|arousal|humor|humour|stress|depress\w*|mental health|well-being|wellbeing|loneliness|psychotherap\w*|emotional support)\b", re.I)
THEME = re.compile(r"\b(homogeni\w*|monocultur\w*|diversity|collapse|pluralis\w*|disagree\w*|label variation|human label variation|perspectiv\w*|annotator\w*|subjectiv\w*|calibrat\w*)\b", re.I)
rows = []
for pid, o in T.items():
    m = MAIN.match(pid)
    if not m: continue
    o["year"] = m.group(1); o["vol"] = m.group(2); rows.append(o)
tot = collections.Counter(o["year"] for o in rows)
aff = [o for o in rows if AFF.search(o["title"])]
print("main+findings papers by year:", dict(tot)); print("affect-titled:", dict(collections.Counter(o["year"] for o in aff)))
CL = collections.OrderedDict([
 ("LLM/MLLM", r"\b(LLMs?|large language|GPT|language models?|MLLMs?|multimodal large|vision-language|VLMs?|audio-language|speech LLM|LALM)\b"),
 ("multimodal", r"\b(multimodal|multi-modal|audio|speech|video|visual|vision|image|acoustic|facial|meme)"),
 ("conversation/ERC", r"\b(conversation\w*|dialogue\w*|dialog)\b"),
 ("support/empathy/mental", r"\b(support\w*|empath\w*|mental|counsel\w*|therap\w*|depress\w*|well-being|wellbeing|stress|suicid\w*)\b"),
 ("aspect/ABSA", r"\b(aspect\w*|ABSA|opinion)\b"),
 ("benchmark/eval", r"\b(benchmark\w*|evaluat\w*|dataset|corpus)\b"),
 ("generation/steer", r"\b(generat\w*|steer\w*|control\w*|express\w*|persona\w*|role-?play\w*)\b"),
 ("interpretability/neurons", r"\b(neuron\w*|interpret\w*|probing|representation\w*|circuit\w*|mechanis\w*)\b"),
 ("reasoning/cause", r"\b(reason\w*|cause\w*|causal|appraisal|explain\w*|explanation\w*)\b"),
 ("multilingual/culture", r"\b(multilingual|cross-lingual|cultur\w*|low-resource|languages)\b"),
 ("subjectivity/disagreement", r"\b(disagree\w*|subjectiv\w*|perspectiv\w*|annotator\w*|label variation|ambigu\w*|pluralis\w*|distribution\w*)\b"),
])
print("\ncluster counts among affect-titled main/findings papers (2025 | 2026):")
for c, pat in CL.items():
    r = re.compile(pat, re.I); n = collections.Counter(o["year"] for o in aff if r.search(o["title"]))
    print(f"  {c:28s} {n.get('2025',0):4d} | {n.get('2026',0):4d}")
th = [o for o in rows if THEME.search(o["title"])]
inter = [o for o in aff if THEME.search(o["title"])]
print("\ntheme-keyword titles (all topics):", dict(collections.Counter(o["year"] for o in th)), "| intersect with affect:", len(inter))
for o in sorted(inter, key=lambda z: z["id"]): print("  ", o["id"], "|", o["title"][:120])
json.dump(aff, open(sys.argv[2], "w"))
