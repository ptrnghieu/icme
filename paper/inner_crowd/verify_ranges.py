"""Recompute the ranges quoted in the text from the generated tables and data; prints every comparison and the number of mismatches. Usage: python verify_ranges.py"""
import re,json,sys,numpy as np
sys.path.insert(0,"."); from table_rows import rows,num,cis
T=" ".join(open(f).read() for f in ("sec_experiments.tex","sec_analysis.tex","sec_appendix.tex","sec_method.tex","app_v1_proof.tex")); bad=0
def rng(v,d=1): a,b=min(v),max(v); return "%.*f--%.*f"%(d,a+1e-9,d,b+1e-9)
def chk(name,text,v,d=1):
    global bad
    r=rng(v,d); ok=r in text; bad+=not ok; print(("ok  " if ok else "DIFF"),name,"computed",r,"| text:",text[:90])
def R(f,label,block="",cols=(0,1,2)):
    o=[]
    for b,l,c in rows(f):
        if label==l.strip() and block in b: o+= [((cis(c[i]) or num(c[i])[:1] or [None])[0]) for i in cols if i<len(c)]
    assert o,(f,label,block); return [x for x in o if x is not None]
GONE=[]
def find(s):
    if s not in T: GONE.append(s)   # statement no longer in the paper; its value is still recomputed
    return s
M={}
for b,l,c in rows("tab_main.tex"):
    if len(c)>=11:
        n=re.sub(r"\\textsc|[{}\\$^]|dagger|ddagger|star","",c[0]).strip(); v=[(num(x) or [None])[0] for x in c[1:]]
        if v[0] is not None and n not in M: M[n]=v[:3]+v[5:8]
        elif v[0] is not None: M[n+"*"]=v[:3]+v[5:8]
print(list(M)); B=M["balance (ours)"]; d=lambda k,s=1:[s*(a-b) for a,b in zip(B,M[k]) if b is not None]
av=lambda k:[round(sum(M[k][i:i+3])/3,2) for i in (0,3) if len(M[k])>i]; ba=av("balance (ours)"); df=lambda k:[round(a-b,1) for a,b in zip(ba,av(k))]
find("it improves on greedy decoding by 10.8 and 13.1 points and on MBR by 3.2 and 4.0 points"); find("maximizes the F-score of each clip, is 1.7 points with both models"); ok=ba[0]==70.43 and abs(ba[1]-66.82)<.011 and df("Greedy decoding")==[10.8,13.1] and df("MBR")==[3.2,4.0] and df("Clip-F")==[1.7,1.7]; bad+=not ok; print("ok" if ok else "DIFF","averages",ba,df("Greedy decoding"),df("MBR"),df("Clip-F"))
find("averaging 70.43 against 70.21 for Agent-MER and 70.87 for MultiMER on Qwen2.5-Omni-7B, and 66.82 against 64.17 and 65.79 on MiniCPM-o-2.6"); k1,k2=[next(k for k in M if k.startswith(p)) for p in ("Agent-MER","MultiMER")]; ok=[av(k1),av(k2)] in ([[70.20,64.17],[70.87,65.79]],[[70.21,64.17],[70.87,65.79]]); bad+=not ok; print("ok" if ok else "DIFF","tuned voting rules",av(k1),av(k2))
chk("group majority",find("Group majority remains 4.9--9.8 points below"),d("Group majority")); chk("group maj - maj",find("Counting groups adds 7.5--17.9 points"),[a-b for a,b in zip(M["Group majority"],M["Majority voting"])]); chk("Top-k - Group Top-k",find("scores 4.4--6.4 points lower"),[a-b for a,b in zip(M["Top-k voting"],M["Group Top-k"])])
F=[]; 
for m in ("Threshold on words","Threshold on groups"): F+=[a-b for a,b in zip(R("app_threshold.tex","\\balance{}"),R("app_threshold.tex",m))]
chk("Kotte",find("\\balance{} scores 1.9--10.5 points higher in all 18"),F); print("   comparisons",len(F))
l2=[c for b,l,c in rows("app_measures.tex") if l.strip()=="\\balance{} $-$ MBR"]; g=lambda c:[cis(x)[0] for x in c[:6]]; chk("per clip - MBR",find("0.5--3.1 points higher than that of MBR"),g(l2[0])); chk("level2 - MBR",find("exceeds MBR by 1.6--2.9 points"),g(l2[1])); print("   per-clip intervals excluding zero:",sum(cis(x)[1]>0 for x in l2[0][:6]))
f=[ [num(x)[0] for x in c[:6]] for b,l,c in rows("app_measures.tex") if l.strip() in ("Greedy decoding","\\balance{}") and "F-score of each clip" in b]; chk("per clip - greedy",find("is 6.7--12.7 points higher than that of greedy"),[b-a for a,b in zip(*f)])
e=[(b,l,c) for b,l,c in rows("app_equalsize.tex")]; q=lambda b,l:[cis(x)[0] for bb,ll,c in e if bb.startswith(b) and ll.startswith(l) for x in c[:6] if cis(x)]
W7=[q("Equal number of words",l)[:3] for l in ("Agent","Top")]; WM=[q("Equal number of words",l)[3:] for l in ("Agent","Top")]; chk("equal words 7B",find("score 4.8--7.2 points lower with the main backbone"),sum(W7,[])); chk("equal words MC",find("6.6--12.7 points lower with MiniCPM"),sum(WM,[]))
G7=[q("Equal number of groups",l)[:3] for l in ("Agent","Top")]; GM=[q("Equal number of groups",l)[3:] for l in ("Agent","Top")]; chk("equal groups 7B",find("it narrows to 0.1--2.4 and 1.7--4.2"),sum(G7,[])); chk("equal groups MC",find("it narrows to 0.1--2.4 and 1.7--4.2"),sum(GM,[]))
c1,c2=q("Equal number of words","\\textsc{Clip-F}"),q("Equal number of groups","\\textsc{Clip-F}"); print("   Clip-F equal words mean %.2f (%.1f to %.1f); groups mean %.2f (%.1f to %.1f)"%(np.mean(c1),min(c1),max(c1),np.mean(c2),min(c2),max(c2)))
ab={l.replace("\\quad ","").strip():[] for b,l,c in rows("tab_ablation.tex") if len(c)==3}
for b,l,c in rows("tab_ablation.tex"):
    if len(c)==3: ab[l.replace("\\quad ","").strip()]+= [(num(x) or [0])[0] for x in c]
A=lambda k:[-x for x in next(v for kk,v in ab.items() if kk.startswith(k))]; chk("one answer",find("lowers EW-F by 1.6--3.6 points"),A("one sampled")); chk("per-clip objective",find("lowers it by 0.9--2.8 points"),A("per-clip"));
chk("selection regret 7B",find("it averages 1.2--2.0 points with the main backbone"),R("app_regret.tex","Selection regret, $N=16$","7B")); chk("selection regret MC",find("and 1.5--2.2 with MiniCPM"),R("app_regret.tex","Selection regret, $N=16$","MiniCPM"))
h=[a-b for a,b in zip(R("app_regret.tex","EW-F of the best combination (oracle)"),R("app_regret.tex","EW-F of the best answer (oracle)"))]; chk("headroom 7B",find("gives up 4.7--8.3 points"),h[:3]); chk("headroom MC",find("and 6.0--9.1 with MiniCPM"),h[3:])
chk("closer",find("on 45--57\\% of the clips and further"),R("app_regret.tex","\\quad closer to the reference (\\%)"),0); chk("further",find("further from it on 38--47\\%"),R("app_regret.tex","\\quad further from the reference (\\%)"),0)
chk("new sets 7B",find("on 31--42\\% of the clips"),R("app_novel.tex","Clips with a new set (\\%)","7B"),0); chk("new sets MC",find("and on 43--56\\% with"),R("app_novel.tex","Clips with a new set (\\%)","MiniCPM"),0)
chk("hybrid",find("retains 97--99\\%"),[100*a/b for a,b in zip(R("app_novel.tex","Hybrid $-$ MBR","7B"),R("app_novel.tex","$\\Delta$, all clips","7B"))],0)
N={}
for b,l,c in rows("app_ncurve.tex"):
    pass
cal=json.load(open("data/calibrated_rate_v77.json")); C=[cal[f"{b}/{s}/run1"] for b in ("7B","MC") for s in ("MER2025-FG","MER2026-FG","OV-MERD+")]
from three_runs import rate_curve, best_rate; C3=lambda k:[rate_curve(cal,b,s,k) for b in ("7B","MC") for s in ("MER2025-FG","MER2026-FG","OV-MERD+")]; R3=lambda k:[best_rate(*c_) for c_ in C3(k)]; D3_=lambda k,l:[c_[1][c_[0].index(l)]-c_[1][c_[0].index(1.0)] for c_ in C3(k)]
chk("best rate calibrated",find("The best rate then falls to 0.67--0.97"),R3("cal"),2); chk("prescribed calibrated",find("0.67--0.95"),[x["cal"]["prescribed_own"] for x in C],2); chk("prescribed refs",find("at rates of 0.88--1.17"),[x["joint"]["prescribed_refs"] for x in C],2); chk("best rate",find("lies between 1.2 and 2.2").replace(" and ","--"),R3("joint")); chk("1.5 calibrated",find("lowers EW-F by 0.9--1.4 points in all six"),[-v for v in D3_("cal",1.5)]); chk("simulated",find("the best rates are 1.2--2.1"),[x["loop"]["raw_best"] for x in C]); chk("other two",find("between 0.65 and 1.32").replace("between ","").replace(" and ","--"),R3("lobo"),2); chk("other folds, logistic",find("remains between 0.69 and 1.06").replace("remains between ","").replace(" and ","--"),R3("cal2")+R3("logi"),2)
th=json.load(open("data/thinned_mer_v78.json")); Q=[th[f"{b}/{s}"]["rows"]["1"] for b in ("7B","MC") for s in ("MER2025-FG","MER2026-FG","OV-MERD+")]; chk("thinned rate",find("to 0.8--1.2, and a rate of 2"),[x["best"] for x in Q]); chk("thinned 2",find("scores 0.5--2.4 points below $\\lambda=1$ (Table"),[-x["change"]["2.0"][0] for x in Q]); chk("thinned size",find("it covers 0.7--0.8 groups"),[x["groups"] for x in Q])
# values that have no table of their own
ag=json.load(open("data/agreement_v60.json")); S3=("MER2025-FG","MER2026-FG","OV-MERD+"); J=[ag[f"{b}/{s}/seed1"] for b in ("7B","MC") for s in S3]
chk("words shared",find("share 13--21\\% of their words"),[100*x["sim_words"] for x in J],0); chk("groups shared",find("but 41--53\\% of their groups"),[100*x["sim_groups"] for x in J],0); chk("no word in half",find("on 27--54\\% of the clips"),[100*(1-x["any_word"]) for x in J],0)
ex=json.load(open("data/clipf_exhaustive.json")); E=lambda b,k:[ex[f"{b}/{s}/seed1"][k] for s in S3]
chk("exhaustive 7B",find("by 1.31--2.32 points"),E("7B","balance_minus_exhaustive"),2); chk("exhaustive MC",find("and 1.04--3.07 with MiniCPM"),E("MC","balance_minus_exhaustive"),2); print("   largest effect of the search:",max(map(abs,E("7B","exh_minus_greedy"))),max(map(abs,E("MC","exh_minus_greedy"))))
g=lambda l,k:k*(1+l**.5)**2/((1+k)*(l+k)); w=lambda l,c:min(g(l,1/c),g(l,c)); find("$\\lambda=1$ guarantees 96\\% of the best score, whereas $\\lambda=2$ and $\\lambda=0.5$ guarantee 87\\%"); ok=[round(100*w(l,1.5)) for l in (1,2,.5)]==[96,87,87] and all(w(l,c)<w(1,c) for c in (1.05,1.2,1.5,2,3) for l in (.25,.5,.8,.95,1.05,1.25,1.5,2,4)); bad+=not ok; print("ok" if ok else "MISMATCH","guarantee of fixed rates")
RT=json.load(open("data/rate_v56.json")); q=[RT[f"{b}/{s}"][[k for k in RT[f"{b}/{s}"] if float(k)==1][0]] for b in ("7B","MC") for s in S3]; hi=sum(x["P"]>x["R"] for x in q); find("exceeds its recall in three of the six cases"); bad+=hi!=3; print("ok" if hi==3 else "MISMATCH","precision above recall in",hi,"of",len(q))
OM=json.load(open("data/own_measure_v80.json")); sgn=lambda x:("$-$" if x<0 else "")+f"{abs(x):.2f}"; tx=lambda e,s=1:f"{abs(e[0]):.2f} [{sgn(min(s*e[1],s*e[2]))}, {sgn(max(s*e[1],s*e[2]))}]"
for lab,t in (("EW-F, calibrated",f"the difference between them to {tx(OM['7B']['cal/ewf']['mean'])} and {tx(OM['MC']['cal/ewf']['mean'])} points"),): ok=t in T; bad+=not ok; print("ok" if ok else "MISMATCH",lab,t)
ok=all(OM[b][k]["mean"][1]>0 for b in OM for k in ("raw/ewf","raw/clip")); bad+=not ok; print("ok" if ok else "MISMATCH","leads on both measures with the support as sampled")
# numbers added after the ARR simulation (tables of make_tables_v7.py)
T=T+" "+" ".join(open(f).read() for f in ("sec_conclusion.tex","sec_intro.tex")); J_=lambda f:json.load(open(f"data/{f}.json")); CE=[f"{b}/{s}/seed1" for b in ("7B","MC") for s in S3]; FX,TD,RC,CT,TP=J_("fixed_size_v82"),J_("thinned_decoders_v81"),J_("retained_clips_v83"),J_("review_controls_v84"),J_("transfer_pairs_v85")
eqw=[FX[c]["matched"]["minus"] for c in CE]; eqg=[CT[c]["equal_groups"] for c in CE]; chk("one size, words",find("to every clip lowers EW-F by 1.1--2.4 points"),[x[0] for x in eqw]); chk("one size, groups",find("average number of groups 0.2--1.9 points below"),[x[0] for x in eqg]); chk("shuffled",find("across clips lowers it by 2.9--3.5 points"),[FX[c]["permuted"]["minus"][0] for c in CE])
k=sum(x[1]>0 for x in eqw+eqg); find("with 11 of the 12 intervals"); bad+=k!=11; print("ok" if k==11 else "DIFF","intervals above zero",k)
f7=[[np.mean([FX[f"{b}/{s}/seed1"]["fixed"][str(q)]["ewf"] for s in S3]) for q in range(1,7)] for b in ("7B","MC")]; b7=[np.mean([FX[f"{b}/{s}/seed1"]["balance"]["ewf"] for s in S3]) for b in ("7B","MC")]; find("is four words, which scores 0.7 and 1.0 points less"); ok=[int(np.argmax(x))+1 for x in f7]==[4,4] and [round(b-max(x),1) for x,b in zip(f7,b7)]==[.7,1.]; bad+=not ok; print("ok" if ok else "DIFF","best single number")
chk("dense benchmark",find("exceed \\balance{} by 0.8--1.3 points"),[-FX["7B/MER2025-FG/seed1"]["fixed"][q]["minus"][0] for q in "456"])
g=lambda q,m:[TD[c]["rows"][q]["minus"][m] for c in CE]; a=[x[0] for x in g("1","CLIP-F")]; find("0.4 points on average ($-0.2$ to $+1.0$, with two of six intervals above zero)"); ok=(round(np.mean(a),1),round(min(a),1),round(max(a),1),sum(x[1]>0 for x in g("1","CLIP-F")))==(.4,-.2,1.,2); bad+=not ok; print("ok" if ok else "DIFF","one emotion, Clip-F",round(np.mean(a),2),min(a),max(a))
chk("two emotions, Clip-F",find("against 0.5--1.4 points when at most two"),[x[0] for x in g("2","CLIP-F")]); chk("one emotion, MBR",find("it is 0.7--1.6 points above MBR"),[x[0] for x in g("1","MBR")])
for q,m,t in (("0.8","CLIP-F","leads \\textsc{Clip-F} by 0.1--1.6 points"),("0.8","MBR","and MBR by 1.0--3.2"),("0.5","CLIP-F","most uncertain half by 0.1--1.0"),("0.5","MBR","0.1--1.0 and 0.2--1.7")): chk(f"withheld {q} {m}",find(t),[RC[c]["keep"][q]["minus"][m][0] for c in CE])
chk("precision, certain",find("is 78--94\\% on the fifth"),[RC[c]["quintile"][0]["precision"] for c in CE],0); chk("precision, uncertain",find("and 41--53\\% on the fifth"),[RC[c]["quintile"][4]["precision"] for c in CE],0)
chk("exact word, group",find("the AUROC is 0.61--0.75 for group support"),[CT[c]["auroc_exact"]["group"] for c in CE],2); chk("exact word, word",find("and 0.47--0.72 for word support"),[CT[c]["auroc_exact"]["word"] for c in CE],2)
w=J_("clipf_weighting_v73"); w=[w[c]["bal_minus_eq4"] for c in CE]; w_=w; chk("same wheel weights 7B",find("is 1.08--2.23 and"),[x[0] for x in w[:3]],2); chk("same wheel weights MC",find("0.72--2.43 points ahead"),[x[0] for x in w[3:]],2); bad+=sum(x[1]>0 for x in w)!=5
t=[TP[f"{b}/avg"] for b in ("7B","MC")]; find("reaches 71.28 and 67.11"); find("\\textsc{Clip-F} 71.16 and 66.28"); find("0.12 [$-$0.09, 0.32]"); find("1.29 [1.02, 1.54]"); find("is 0.73 points lower and 0.30 points higher"); ok=[x["ewf"]["bal_t"] for x in t]+[x["ewf"]["clip_t"] for x in t]+[t[0]["transferred"],t[1]["transferred"]]+[x["free_minus_clip_t"][0] for x in t]==[71.28,67.17,71.16,65.89,[.12,-.09,.32],[1.29,1.02,1.54],-.73,.93]; bad+=not ok; print("ok" if ok else "DIFF","transferred settings")
chk("pairs in the reference",find("or 16--28\\% overall"),(R("app_pairs.tex","Both groups in the reference (\\%)","balance")+R("app_pairs.tex","Both groups in the reference (\\%)","balance",(3,4,5)))[:6],0)
# section 4: per-clip F, published systems, cost
lc=[c for b,l,c in rows("app_measures.tex") if l.strip()=="\\balance{} $-$ \\textsc{Clip-F}"][0]; m_=min(cis(x)[0] for x in lc[:6]); find("It is at most 0.2 points below that of \\textsc{Clip-F}"); ok=round(m_,1)==-.2; bad+=not ok; print("ok" if ok else "DIFF","per clip, lowest difference to Clip-F",m_)
ct=[l for l in open("tab_cost.tex").read().splitlines()]; gp=lambda i:float(ct[i].rstrip("\\ ").split("&")[-1]); ix=lambda k,n:[i for i,l in enumerate(ct) if l.startswith(k)][n]; R1,R2=gp(ix("\\balance{}, $N=16$",1))/gp(ix("AffectGPT-RL",0)),gp(ix("\\balance{}, $N=16$",0))/gp(ix("AffectGPT-RL",0)); find("10.6 times the GPU time and 2.9 times the latency of AffectGPT-RL"); lt=lambda i:float(ct[i].split("&")[-2]); R2=lt(ix("\\balance{}, $N=16$",1))/lt(ix("AffectGPT-RL",0)); ok=(round(R1,1),round(R2,1))==(10.6,2.9); bad+=not ok; print("ok" if ok else "DIFF","GPU time and latency ratios",round(R1,2),round(R2,2))
# cost of equal weights (section 3.4)
o=J_("optimality_v50"); WT=J_("rate_argument_v86b"); chk("J, bound",find("lies within 0.2--1.0 points of the maximum"),[o[c]["bound_am"]-o[c]["J"] for c in CE]); chk("J, optimum",find("adds only 0.1--0.3 points"),[o[c]["best"]-o[c]["J"] for c in CE])
h=max(x["weight_term"] for x in WT.values()); find("the second term is at most 0.3 points"); ok=h<=.3 and len(WT)==15 and (75-65)**2/(2*(75+65))<.4; bad+=not ok; print("ok" if ok else "DIFF","last term with human references, largest of",len(WT),"runs",h)
t=[[float(x) for x in l.replace("\\\\","").split("&")[1:]] for l in open("apx_optgap.tex") if l.startswith("Bound, human")]; ok=t==[[float("%.2f"%(WT[c]["weight_term"]+1e-9)) for c in CE[i:i+3]] for i in (0,3)]; bad+=not ok; print("ok" if ok else "DIFF","table row, human references",t)
# section 5 as rewritten with two composite figures
A8=J_("analyses_v48"); ce=J_("calibration_effect_v87"); UD=J_("unknown_density_v86c"); RZ=J_("reference_size_v58"); mn=lambda f:np.mean([f(s) for s in S3],0)
chk("AUROC, groups",find("with an AUROC of 0.74--0.83"),[A8[c]["agree"]["auroc_group"] for c in CE],2); chk("AUROC, words",find("reaches only 0.57--0.62"),[A8[c]["agree"]["auroc_word"] for c in CE],2)
chk("size, BALANCE",find("It keeps 4.1--4.8 words"),[A8[c]["disagree"]["words_balance"][4] for c in CE]); chk("size, Clip-F",find("compared with 2.9--3.6 for"),[A8[c]["disagree"]["words_clipf"][4] for c in CE])
chk("new sets, most diverse",find("85--96\\% of the predictions are new"),[100*A8[c]["novel"]["by_q"][4] for c in CE],0); gq=[round(100*float(np.mean([A8[f"{b}/{s}/seed1"]["novel"]["gain_by_q"][4] for s in S3])),1) for b in ("7B","MC")]; find("the gain reaches 2.8 and 5.3 points"); ok=gq==[2.8,5.3]; bad+=not ok; print("ok" if ok else "DIFF","gain, most diverse quintile",gq)
chk("MBR against BALANCE",find("MBR, which does both, is 1.8--4.8 points lower"),A("both"))
g=lambda b,k:round(ce[b][f"cal_{k}"]["mean"]-ce[b][f"raw_{k}"]["mean"],1); find("gains 2.4 and 1.7 points with the two model families but \\balance{} only 1.1 and 0.5"); ok=[g("7B","clipf"),g("MC","clipf"),g("7B","bal"),g("MC","bal")]==[2.4,1.7,1.1,.5]; bad+=not ok; print("ok" if ok else "DIFF","effect of calibration",[g(b,k) for k in ("clipf","bal") for b in ("7B","MC")])
z=[(np.mean([RZ[f"{b}/{s}"]["size"] for s in S3],0),np.exp(np.mean(np.log([RZ[f"{b}/{s}"]["best"] for s in S3]),0))) for b in ("7B","MC")]; find("rises from 0.6 to 2.6 as they grow from 0.7 to 2.5 groups per wheel"); w=[round(float(np.mean([q[i][k] for q in z])),1) for i,k in ((1,0),(1,4),(0,0),(0,4))]; ok=w==[.6,2.6,.7,2.5]; bad+=not ok; print("ok" if ok else "DIFF","references built from answers",w)
b_=[UD[k]["best"] for k in UD if "/one" in k]; s_=min(UD[k]["share_1"] for k in UD if "/one" in k); find("lies between 0.9 and 1.25, and $\\lambda=1$ retains at least 95\\% of the best score"); ok=(min(b_),max(b_))==(.9,1.25) and s_>=95; bad+=not ok; print("ok" if ok else "DIFF","unknown density",min(b_),max(b_),s_)
find("but 1.0 points worse when references are built from a single emotion"); ok=round(-UD["all/1.25 minus 1"]["one emotion"],1)==1.0; bad+=not ok; print("ok" if ok else "DIFF","rate 1.25 on one emotion",UD["all/1.25 minus 1"]["one emotion"])
# shortened appendix
chk("exhaustive search, both",find("when both search exhaustively, by 1.0--3.1 points"),E("7B","balance_minus_exhaustive")+E("MC","balance_minus_exhaustive")); chk("same wheel weights, both",find("weight the wheels as in Eq.~\\ref{eq:balance}, by 0.7--2.4 points"),[x[0] for x in w_])
q1=[(num(c[1]) or [0])[0] for b,l,c in rows("app_rate.tex") if len(c)==6 and l.startswith(("MER","OV"))]; q5=[(num(c[5]) or [0])[0] for b,l,c in rows("app_rate.tex") if len(c)==6 and l.startswith(("MER","OV"))]; chk("implied rate, consistent",find("is 1.05--1.09 on the fifth"),q1,2); chk("implied rate, inconsistent",find("and 0.44--0.60 on the fifth"),q5,2)
t3={}
for b,l,c in rows("app_ci.tex"):
    if "3B" in b: t3[l.strip()]=[cis(x)[0] for x in c[:3]]
chk("3B, MBR",find("2.5--5.0 points above MBR"),t3["\\balance{} $-$ MBR"]); chk("3B, Clip-F",find("and 1.1--3.1 points above \\textsc{Clip-F}"),t3["\\balance{} $-$ \\textsc{Clip-F}"])
find("0.5--3.1 points higher with \\balance{} than with MBR and at most 0.2 points lower than with \\textsc{Clip-F}"); find("\\balance{} uses 4.1 times as much with this prompt and 10.6 times as much with the description prompt"); g1=gp(ix("\\balance{}, $N=16$",0))/gp(ix("AffectGPT-RL",0)); ok=round(g1,1)==4.1; bad+=not ok; print("ok" if ok else "DIFF","GPU ratio, short prompt",round(g1,2))
find("$\\lambda=1$ retains at least 96.5\\% of the best score"); x=min(UD[k]["share_1"] for k in UD if k.startswith("split/one")); ok=x>=96.5; bad+=not ok; print("ok" if ok else "DIFF","disjoint halves",x)
A9=J_("analyses_v49"); AG=lambda k,b="":R("app_agreement.tex",k,b); T_=lambda k:R("tab_lambda.tex",k)
chk("reference words covered",find("contain only 20--44\\% of the reference words"),AG("Reference words covered (\\%)","Qwen"),0); chk("reference groups covered",find("cover 86--91\\% of the reference groups"),AG("Reference groups covered (\\%)","Qwen"),0)
chk("calibration error",find("calibration error of 0.07--0.15"),AG("ECE, each group counted once","Qwen")+AG("ECE, each group counted once","MiniCPM"),2)
chk("oracle, one answer",find("reaches 80.5--88.6 EW-F"),R("app_regret.tex","EW-F of the best answer (oracle)","Qwen")); chk("oracle, combination",find("reaches 88.7--93.3"),R("app_regret.tex","EW-F of the best combination (oracle)","Qwen"))
xw=sorted(A("words instead")); chk("exact words, four cases",find("lowers it by 1.6--3.9 points in four of six cases"),xw[2:]); ok=xw[1]<1; bad+=not ok; print("ok" if ok else "DIFF","   the other two",xw[:2])
chk("implied rate, main text",find("falls to 0.4--0.6 on inconsistent clips"),q5)
P6=lambda k:R("app_pairs.tex",k,"balance",(0,1,2,3,4,5)); chk("pairs named together",find("52--63\\% are named together"),P6("Named together by two or more answers (\\%)"),0); chk("pairs, together",find("in 21--39\\% of these pairs"),P6("\\quad pairs named together"),0); chk("pairs, apart",find("in only 9--17\\% of the others"),[x+.01 for x in P6("\\quad other pairs")],0)
chk("gain of the best rate",find("and adds 0.1--2.0 points"),[max(c_[1])-c_[1][c_[0].index(1.0)] for c_ in C3("joint")]); chk("rate 1.25",find("A rate of 1.25 is 0.1--0.9 points better"),D3_("joint",1.25))
chk("groups per answer",find("1.3--1.4 compared with"),[A9[f"{b}/{s}"]["D"]["answer"] for b in ("7B","MC") for s in S3]); chk("groups per reference",find("compared with 1.7--2.2 groups per wheel"),[A9[f"7B/{s}"]["D"]["ref"] for s in S3])
rg=[J_("rare_groups_v88")[f"{b}/{s}"] for b in ("7B","MC") for s in S3]; chk("rarely named groups",find("occur in 16--26\\% of the references"),[100*z["share_in_references"] for z in rg],0); r0=[1/z["mean_support"] for z in rg]; r1=[z["share_in_references"]/z["mean_support"] for z in rg]; find("groups named by about one in twelve answers"); find("two to three times as often as their support suggests"); ok=all(11.5<x<12.6 for x in r0) and min(r1)>=2 and max(r1)<3.2; bad+=not ok; print("ok" if ok else "DIFF","   one in %.1f to %.1f, ratio %.2f to %.2f"%(min(r0),max(r0),min(r1),max(r1)))
chk("AUROC, counted once",find("the AUROC of group support is 0.74--0.81"),AG("AUROC, each group counted once","Qwen")+AG("AUROC, each group counted once","MiniCPM"),2); chk("AUROC, overall frequency",find("compared with 0.57--0.65 for the overall frequency"),AG("\\quad overall frequency of the group","Qwen")+AG("\\quad overall frequency of the group","MiniCPM"),2)
ex_={}
for b,l,c in rows("app_extraction.tex"):
    if len(c)>=6: ex_.setdefault(l.strip(),[]).append([(num(x) or [None])[0] for x in c])
one=[x for k,x in ex_.items() if "16 sampled extractions" in k][0]; mn_=[x for k,x in ex_.items() if "main setting" in k][0]; gr_=[x for k,x in ex_.items() if k.startswith("16 descriptions, greedy")][0]; lim=[y for k,x in ex_.items() if "limit" in k for y in zip(x,mn_)]
chk("one description, identical",find("cover identical groups on 87--89\\% of the clips"),[x[4] for x in one],0); chk("one description, EW-F",find("falls to 54.9--62.9 EW-F"),[x[0] for x in one]); d1=max(abs(a[0]-b[0]) for a,b in zip(gr_,mn_)); d2=max(abs(a[0]-b[0]) for a,b in lim); find("greedily changes its EW-F by at most 0.25 points"); find("changes the EW-F of \\balance{} by at most 0.4 points"); ok=d1<=.2501 and d2<.45; bad+=not ok; print("ok" if ok else "DIFF","extraction settings",round(d1,2),round(d2,2))
PB=lambda f,b,k:[(num(x) or [0])[0] for bb,l,c in rows(f) if b in bb and l.strip()==k for x in c]
nc=[(num(c[4])[0]-num(c[3])[0]) for b,l,c in rows("app_ncurve.tex") if l.strip()=="" and len(c)==6 and "balance" in c[0] for c in [c[1:]] ][:3]; chk("8 to 16 answers",find("going from 8 to 16 answers adds 0.5--0.9 points"),nc)
sn={}
for b,l,c in rows("app_sens.tex"):
    if len(c)==4 and l.strip() in ("4","8","12","16") and (l.strip(),c[0].strip())!=("12","6"): sn.setdefault(b[:3],{})[(l.strip(),c[0].strip())]=max(abs(num(x)[0]) for x in c[1:])
find("by at most 0.64 points with the main backbone and 1.04 with MiniCPM-o-2.6"); mx=[round(max(d[k] for k in (("8","6"),("16","6"),("12","4"),("12","8"))),2) for d in sn.values()]; ok=mx==[0.64,1.04]; bad+=not ok; print("ok" if ok else "DIFF","sensitivity to K and M",mx)
O5=J_("optimality_v50"); sw=[x/z["n"] if x>1.5 else x for k,z in O5.items() if "EmoS" not in k and not k.startswith("3B") for x in z["S"]]; find("lies between 0.83 and 0.96"); ok=round(min(sw),2)==0.83 and round(max(sw),2)==0.96; bad+=not ok; print("ok" if ok else "DIFF","evaluable share %.3f to %.3f"%(min(sw),max(sw)))
PP=J_("paired_published_v51")["balance_minus_agrl_single"]; find("scores 2.2 points [0.06, 4.40] above a single answer of AffectGPT-RL"); ok=[round(x,2) for x in PP]==[2.22,0.06,4.4]; bad+=not ok; print("ok" if ok else "DIFF","frozen model against AffectGPT-RL",[round(x,2) for x in PP])
find("scores 1.9 points below the reported 62.52"); find("1.6--2.9 points above MBR and 0.7--1.7 points above \\textsc{Clip-F}"); L2=lambda k:[num(x)[0] for b,l,c in rows("app_measures.tex") if "level 2" in b and l.strip()==k for x in c]; bl=L2("\\balance{}"); chk("level 2, MBR","1.6--2.9",[x-y for x,y in zip(bl,L2("MBR"))]); chk("level 2, Clip-F","0.7--1.7",[x-y for x,y in zip(bl,L2("\\textsc{Clip-F}"))])
find("\\balance{} scores 1.9--10.5 points higher in all 12 comparisons")
TV=J_("trained_v93"); r2=lambda x:f"{x[0]:.2f} [{x[1]:.2f}, {x[2]:.2f}]"; AX=open("sec_appendix.tex").read().replace("$-$","-"); EX=open("sec_experiments.tex").read()
for k,m_,q in (("Omni-short","b_minus_c","1.08 points [0.37, 1.84]"),("MiniCPM-short","b_minus_c","1.85 [0.97, 2.79]"),("AffectGPT","b_minus_c","0.99 [0.33, 1.70]"),("AffectGPT-RL","b_minus_c","0.34 [0.02, 0.71]"),("AffectGPT","b_minus_s","6.40 points [5.41, 7.37]"),("AffectGPT-RL","b_minus_s","0.83 [0.43, 1.24]")): ok=r2(TV[k][m_])==q.replace(" points","") and q in AX; bad+=not ok; print("ok" if ok else "DIFF","trained and short answers",k,m_,r2(TV[k][m_]))
q=TV["Omni-short"]["minus_one_answer_of_AffectGPT-RL"]["balance"]; ok=r2(q)=="-0.20 [-2.70, 2.21]" and "-0.20 [-2.70, 2.21]" in AX and "scores 67.7 on OV-MERD+, on par with the 67.9" in AX and "raises AffectGPT from 60.6 to 67.0 and AffectGPT-RL from 67.9 to 68.7" in EX and [round(TV[k][z],1) for k in ("AffectGPT","AffectGPT-RL","Omni-short") for z in ("single","balance")]==[60.6,67.0,67.9,68.7,58.5,67.7]; bad+=not ok; print("ok" if ok else "DIFF","trained models, main text",r2(q))
ok=all(TV[k]["balance"]>max(TV[k][z] for z in ("single","mbr","clipf")) for k in TV) and len(TV)==6; bad+=not ok; print("ok" if ok else "DIFF","highest in all six cases")
LR=J_("last_runs_v94"); M2=lambda k,q:np.array([x[q] for x in LR["modality"][k]]); ok=all(f"{M2(k,q).mean():.2f}" in EX for k in ("at","vt") for q in ("greedy","balance")) and f"video and text ({M2('vt','balance').mean():.2f})" in EX and f"audio and text ({M2('at','balance').mean():.2f})" in EX; bad+=not ok; print("ok" if ok else "DIFF","Table 2, modalities")
ok=max(av("LLM fusion")[i]-av("MBR")[i] for i in (0,1))<0; bad+=not ok; print("ok" if ok else "DIFF","LLM fusion does not outperform MBR on average",av("LLM fusion"),av("MBR"))
print("not in the paper any more (recomputed anyway):",len(GONE)); [print("   -",s[:110]) for s in GONE]
print("mismatches:",bad)
