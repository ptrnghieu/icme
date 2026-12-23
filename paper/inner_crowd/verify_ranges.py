"""Recompute the ranges quoted in the text from the generated tables and data; prints every comparison and the number of mismatches. Usage: python verify_ranges.py"""
import re,json,sys,numpy as np
sys.path.insert(0,"."); from table_rows import rows,num,cis
T=" ".join(open(f).read() for f in ("sec_experiments.tex","sec_analysis.tex","sec_appendix.tex","sec_method.tex")); bad=0
def rng(v,d=1): a,b=min(v),max(v); return "%.*f--%.*f"%(d,a+1e-9,d,b+1e-9)
def chk(name,text,v,d=1):
    global bad
    r=rng(v,d); ok=r in text; bad+=not ok; print(("ok  " if ok else "DIFF"),name,"computed",r,"| text:",text[:90])
def R(f,label,block="",cols=(0,1,2)):
    o=[]
    for b,l,c in rows(f):
        if label==l.strip() and block in b: o+= [((cis(c[i]) or num(c[i])[:1] or [None])[0]) for i in cols if i<len(c)]
    assert o,(f,label,block); return [x for x in o if x is not None]
def find(s): assert s in T,s; i=T.index(s); return T[i:i+len(s)]
M={}
for b,l,c in rows("tab_main.tex"):
    if len(c)>=11:
        n=re.sub(r"\\textsc|[{}\\$^]|dagger|ddagger|star","",c[0]).strip(); v=[(num(x) or [None])[0] for x in c[1:]]
        if v[0] is not None and n not in M: M[n]=v[:3]+v[5:8]
        elif v[0] is not None: M[n+"*"]=v[:3]+v[5:8]
print(list(M)); B=M["balance (ours)"]; d=lambda k,s=1:[s*(a-b) for a,b in zip(B,M[k]) if b is not None]
chk("BALANCE-MBR",find("it gains 2.0--4.8 points over MBR"),d("MBR")); chk("BALANCE-greedy",find("8.3--14.8 points over greedy decoding"),d("Greedy decoding")); chk("BALANCE-ClipF",find("It amounts to 0.9--2.8 points"),d("Clip-F"))
chk("group majority",find("remains 4.9--9.5 points below"),d("Group majority")); chk("group maj - maj",find("gains 7.5--18.5 points over majority"),[a-b for a,b in zip(M["Group majority"],M["Majority voting"])]); chk("Top-k - Group Top-k",find("scores 4.4--6.5 points lower"),[a-b for a,b in zip(M["Top-k voting"],M["Group Top-k"])])
F=[]; 
for m in ("Threshold on words","Threshold on groups"): F+=[a-b for a,b in zip(R("app_threshold.tex","\\balance{}"),R("app_threshold.tex",m))]
chk("Kotte",find("\\balance{} scores 1.9--11.2 points higher in all 18"),F); print("   comparisons",len(F))
l2=[c for b,l,c in rows("app_measures.tex") if l.strip()=="\\balance{} $-$ MBR"]; g=lambda c:[cis(x)[0] for x in c[:6]]; chk("per clip - MBR",find("0.5--3.1 points higher than for MBR"),g(l2[0])); chk("level2 - MBR",find("exceeds MBR by 1.6--2.9 points"),g(l2[1])); print("   per-clip intervals excluding zero:",sum(cis(x)[1]>0 for x in l2[0][:6]))
f=[ [num(x)[0] for x in c[:6]] for b,l,c in rows("app_measures.tex") if l.strip() in ("Greedy decoding","\\balance{}") and "F-score of each clip" in b]; chk("per clip - greedy",find("is 6.7--12.7 points higher than for greedy"),[b-a for a,b in zip(*f)])
e=[(b,l,c) for b,l,c in rows("app_equalsize.tex")]; q=lambda b,l:[cis(x)[0] for bb,ll,c in e if bb.startswith(b) and ll.startswith(l) for x in c[:6] if cis(x)]
W7=[q("Equal number of words",l)[:3] for l in ("Agent","Top")]; WM=[q("Equal number of words",l)[3:] for l in ("Agent","Top")]; chk("equal words 7B",find("score 4.8--7.2 points lower with the main backbone"),sum(W7,[])); chk("equal words MC",find("6.6--12.7 points lower with MiniCPM"),sum(WM,[]))
G7=[q("Equal number of groups",l)[:3] for l in ("Agent","Top")]; GM=[q("Equal number of groups",l)[3:] for l in ("Agent","Top")]; chk("equal groups 7B",find("it narrows to 0.1--2.4 and 1.7--4.2"),sum(G7,[])); chk("equal groups MC",find("it narrows to 0.1--2.4 and 1.7--4.2"),sum(GM,[]))
c1,c2=q("Equal number of words","\\textsc{Clip-F}"),q("Equal number of groups","\\textsc{Clip-F}"); print("   Clip-F equal words mean %.2f (%.1f to %.1f); groups mean %.2f (%.1f to %.1f)"%(np.mean(c1),min(c1),max(c1),np.mean(c2),min(c2),max(c2)))
ab={l.replace("\\quad ","").strip():[] for b,l,c in rows("tab_ablation.tex") if len(c)==3}
for b,l,c in rows("tab_ablation.tex"):
    if len(c)==3: ab[l.replace("\\quad ","").strip()]+= [(num(x) or [0])[0] for x in c]
A=lambda k:[-x for x in next(v for kk,v in ab.items() if kk.startswith(k))]; chk("one answer",find("costs 1.6--3.6 points"),A("one sampled")); chk("per-clip objective",find("costs 0.9--2.8"),A("per-clip"));
chk("selection regret 7B",find("it averages 1.2--2.0 points with the main backbone"),R("app_regret.tex","Selection regret, $N=16$","7B")); chk("selection regret MC",find("and 1.5--2.2 with MiniCPM"),R("app_regret.tex","Selection regret, $N=16$","MiniCPM"))
h=[a-b for a,b in zip(R("app_regret.tex","EW-F of the best combination (oracle)"),R("app_regret.tex","EW-F of the best answer (oracle)"))]; chk("headroom 7B",find("gives up 4.7--8.3 points"),h[:3]); chk("headroom MC",find("and 6.0--9.1 with MiniCPM"),h[3:])
chk("closer",find("on 45--57\\% of the clips and further"),R("app_regret.tex","\\quad closer to the reference (\\%)"),0); chk("further",find("further from it on 38--47\\%"),R("app_regret.tex","\\quad further from the reference (\\%)"),0)
chk("new sets 7B",find("On 31--42\\% of clips"),R("app_novel.tex","Clips with a new set (\\%)","7B"),0); chk("new sets MC",find("and 43--56\\% with"),R("app_novel.tex","Clips with a new set (\\%)","MiniCPM"),0)
chk("hybrid",find("retains 97--99\\%"),[100*a/b for a,b in zip(R("app_novel.tex","Hybrid $-$ MBR","7B"),R("app_novel.tex","$\\Delta$, all clips","7B"))],0)
N={}
for b,l,c in rows("app_ncurve.tex"):
    pass
cal=json.load(open("data/calibrated_rate_v77.json")); C=[cal[f"{b}/{s}/run1"] for b in ("7B","MC") for s in ("MER2025-FG","MER2026-FG","OV-MERD+")]
chk("best rate calibrated",find("the best rate is 0.77--1.00"),[x["cal"]["best"] for x in C],2); chk("prescribed calibrated",find("0.67--0.95"),[x["cal"]["prescribed_own"] for x in C],2); chk("prescribed refs",find("at rates of 0.88--1.17"),[x["joint"]["prescribed_refs"] for x in C],2); chk("best rate",find("lies between 1.2 and 2.2").replace(" and ","--"),[x["joint"]["best"] for x in C]); chk("1.5 calibrated",find("lowers EW-F by 0.8--1.4 points in all six"),[-x["cal"]["change"]["1.5"][0] for x in C]); chk("simulated",find("the best rates are 1.2--2.1"),[x["loop"]["raw_best"] for x in C]); chk("other two",find("between 0.66 and 1.25").replace("between ","").replace(" and ","--"),[x["lobo"]["best"] for x in C],2); chk("other folds, logistic",find("lies between 0.71 and 1.02").replace("lies between ","").replace(" and ","--"),[x[k]["best"] for x in C for k in ("cal2","logi")],2)
th=json.load(open("data/thinned_mer_v78.json")); Q=[th[f"{b}/{s}"]["rows"]["1"] for b in ("7B","MC") for s in ("MER2025-FG","MER2026-FG","OV-MERD+")]; chk("thinned rate",find("to 0.8--1.2, and a rate of 2"),[x["best"] for x in Q]); chk("thinned 2",find("scores 0.5--2.4 points below $\\lambda=1$ (Table"),[-x["change"]["2.0"][0] for x in Q]); chk("thinned size",find("it covers 0.7--0.8 groups"),[x["groups"] for x in Q])
# values that have no table of their own
ag=json.load(open("data/agreement_v60.json")); S3=("MER2025-FG","MER2026-FG","OV-MERD+"); J=[ag[f"{b}/{s}/seed1"] for b in ("7B","MC") for s in S3]
chk("words shared",find("share 13--21\\% of their words"),[100*x["sim_words"] for x in J],0); chk("groups shared",find("but 41--53\\% of their groups"),[100*x["sim_groups"] for x in J],0); chk("no word in half",find("On 27--54\\% of the clips"),[100*(1-x["any_word"]) for x in J],0)
ex=json.load(open("data/clipf_exhaustive.json")); E=lambda b,k:[ex[f"{b}/{s}/seed1"][k] for s in S3]
chk("exhaustive 7B",find("by 1.31--2.32 points"),E("7B","balance_minus_exhaustive"),2); chk("exhaustive MC",find("and 1.04--3.07 with MiniCPM"),E("MC","balance_minus_exhaustive"),2); print("   largest effect of the search:",max(map(abs,E("7B","exh_minus_greedy"))),max(map(abs,E("MC","exh_minus_greedy"))))
g=lambda l,k:k*(1+l**.5)**2/((1+k)*(l+k)); w=lambda l,c:min(g(l,1/c),g(l,c)); find("$\\lambda=1$ guarantees 96\\% of the best score, whereas $\\lambda=2$ and $\\lambda=0.5$ guarantee 87\\%"); ok=[round(100*w(l,1.5)) for l in (1,2,.5)]==[96,87,87] and all(w(l,c)<w(1,c) for c in (1.05,1.2,1.5,2,3) for l in (.25,.5,.8,.95,1.05,1.25,1.5,2,4)); bad+=not ok; print("ok" if ok else "MISMATCH","guarantee of fixed rates")
RT=json.load(open("data/rate_v56.json")); q=[RT[f"{b}/{s}"][[k for k in RT[f"{b}/{s}"] if float(k)==1][0]] for b in ("7B","MC") for s in S3]; hi=sum(x["P"]>x["R"] for x in q); find("exceeds its recall in three of the six cases"); bad+=hi!=3; print("ok" if hi==3 else "MISMATCH","precision above recall in",hi,"of",len(q))
OM=json.load(open("data/own_measure_v80.json")); sgn=lambda x:("$-$" if x<0 else "")+f"{abs(x):.2f}"; tx=lambda e,s=1:f"{abs(e[0]):.2f} [{sgn(min(s*e[1],s*e[2]))}, {sgn(max(s*e[1],s*e[2]))}]"
for lab,t in (("EW-F, calibrated",f"leads by {tx(OM['7B']['cal/ewf']['mean'])} and {tx(OM['MC']['cal/ewf']['mean'])} points in EW-F"),("clip F, calibrated",f"by {tx(OM['7B']['cal/clip']['mean'],-1)} and {tx(OM['MC']['cal/clip']['mean'],-1)} points in the mean F-score")): ok=t in T; bad+=not ok; print("ok" if ok else "MISMATCH",lab,t)
ok=all(OM[b][k]["mean"][1]>0 for b in OM for k in ("raw/ewf","raw/clip")); bad+=not ok; print("ok" if ok else "MISMATCH","leads on both measures with the support as sampled")
print("mismatches:",bad)
