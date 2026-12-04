import json,csv,collections,math,re,sys,numpy as np
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
gt={r['name']:[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in csv.DictReader(open(SP+'deep/affectgpt/AffectGPT-RL/dataset/ovmerdplus-emotion.csv'))}
def parse(s):
    if not s: return []
    if '[' in s: s=s[s.rfind('[')+1:s.rfind(']')] if ']' in s else s
    out=[x.strip().strip('.').lower() for x in re.split(r'[,;]',s)]
    return [x for x in out if x and len(x)<25 and re.fullmatch(r"[a-z \-']+",x)]
def stats(name,lists):
    c=collections.Counter(x for l in lists for x in l); N=sum(c.values())
    p=np.array(list(c.values()))/N; H=-(p*np.log2(p)).sum()
    top10=sum(v for _,v in c.most_common(10))/N
    print(f"{name:28s} clips={len(lists):4d} labels/clip={N/len(lists):.2f} types={len(c):4d} H={H:.2f} bits eff={2**H:6.1f} top10={top10:.2f} top5={[k for k,_ in c.most_common(6)]}")
for f,tag in [('p17r/labels.jsonl','7B'),('t2ov/labels_S2_X0.jsonl','3B')]:
    R=[json.loads(l) for l in open(SP+f)]
    keys=[r['key'].split(':',1)[1] for r in R]
    if tag=='7B': stats('GT OV-MERD+',[gt[k] for k in keys])
    stats(f'{tag} greedy',[parse(r['greedy']) for r in R])
    stats(f'{tag} sample#0',[parse(r['samples'][0]) for r in R])
    stats(f'{tag} sample#1',[parse(r['samples'][1]) for r in R])
    stats(f'{tag} all16 pooled/16',[[x for s in r['samples'] for x in parse(s)] for r in R])
