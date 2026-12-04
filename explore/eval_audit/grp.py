import sys,csv,json,re,collections,numpy as np
sys.path.insert(0,'/home/user/icme/explore/ovmer')
from ew_metric import EW
SP='/tmp/claude-0/-home-user-icme/cb585641-8d97-5d0b-8ad0-edd998b81446/scratchpad/'
ew=EW(SP+'deep/affectgpt/AffectGPT-RL/emotion_wheel/wheel_mapping.npz')
gt={r['name']:[x.strip().lower() for x in r['openset'].split(',') if x.strip()] for r in csv.DictReader(open(SP+'deep/affectgpt/AffectGPT-RL/dataset/ovmerdplus-emotion.csv'))}
def parse(s):
    if not s: return []
    if '[' in s and ']' in s: s=s[s.rfind('[')+1:s.rfind(']')]
    return [x for x in (y.strip().strip('.').lower() for y in re.split(r'[,;]',s)) if x and re.fullmatch(r"[a-z \-']+",x)]
for f,tag in [('p17r/labels.jsonl','7B'),('t2ov/labels_S2_X0.jsonl','3B')]:
    R=[json.loads(l) for l in open(SP+f)]; K=[r['key'].split(':',1)[1] for r in R]
    for w in ['wheel1','wheel2']:
        cg=collections.Counter(g for k in K for g in ew.groups(gt[k],w)); cp=collections.Counter(g for r in R for g in ew.groups(parse(r['greedy']),w))
        cs=collections.Counter(g for r in R for s in r['samples'] for g in ew.groups(parse(s),w))
        n=len(K); allg=sorted(set(cg)|set(cp))
        print(tag,w,' '.join(f"{g}:{cg[g]/n:.2f}/{cp[g]/n:.2f}/{cs[g]/n/16:.2f}" for g in allg),' (GT/greedy/sample, share of clips)')
