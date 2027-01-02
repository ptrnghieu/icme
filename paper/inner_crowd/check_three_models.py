"""Check of the paper with three models: cells of the first two models unchanged, and the ranges in Section 5 and its appendix recomputed from data/*.json.
Usage: python check_three_models.py OLD.tex NEW.tex"""
import json, re, sys
import numpy as np
H = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/data/"; J = lambda f: json.load(open(H + f + ".json")); old, new = open(sys.argv[1]).read(), open(sys.argv[2]).read(); G = J("gemma_analysis_v101"); S = ("MER2025-FG", "MER2026-FG", "OV-MERD+"); bad = 0
def ok(n, c, *i):
    global bad; bad += not c; print("ok  " if c else "BAD ", n, *i)
def tab(t, lab): i = t.index(f"\\label{{{lab}}}"); a = max(t.rfind("\\begin{table}", 0, i), t.rfind("\\begin{table*}", 0, i)); return t[a:i]
num = lambda x: re.findall(r"\$?-?\$?\d+\.\d+", re.sub(r"\\caption.*", "", x, flags=re.S))
def rows(t): return [l for l in re.sub(r"\n(?=&|\s&)", " ", t).split("\n") if l.rstrip().endswith(("\\\\", "\\\\[4pt]"))]
# 1. cells of the first two models: every old row's numbers are the head of some new row's numbers (or the same multiset for the transposed Table 4)
for lab in ("tab:profile", "tab:rates", "tab:equalsize", "tab:emos", "tab:agreement", "tab:pairs", "tab:votes", "tab:grid", "tab:source"):
    o, n = [num(r) for r in rows(tab(old, lab))], [num(r) for r in rows(tab(new, lab))]; miss = [r for r in o if r and not any(x[:len(r)] == r for x in n)]; print(lab, "rows with numbers", sum(bool(r) for r in o), "not found as row heads:", len(miss), miss[:2] if lab != "tab:rates" else "(part a transposed)")
from collections import Counter
o, n = Counter(re.findall(r"[+-]?\$?-?\$?\d\.\d\d(?:\$\^\*\$)?", tab(old, "tab:cardinality"))), Counter(re.findall(r"[+-]?\$?-?\$?\d\.\d\d(?:\$\^\*\$)?", tab(new, "tab:cardinality"))); ok("Table 4 keeps all 30 old cells", not (o - n) and sum(o.values()) == 30, sum(n.values()))
# 2. ranges
A8, A9, E67, FX, H63, RC = J("analyses_v48"), J("analyses_v49"), J("equal_size_v67"), J("fixed_size_v82"), J("hedging_v63"), J("review_controls_v84"); M = ("7B", "MC")
def R(f, g): return [f(b, s) for b in M for s in S] + [g(s) for s in S]
def rng(n, v, lo, hi, d): a, b = min(v), max(v); ok(n, abs(a - lo) <= .5 * 10 ** -d + 1e-3 * 10 ** -d and abs(b - hi) <= .5 * 10 ** -d + 1e-3 * 10 ** -d, f"{a:.3f}..{b:.3f}", "text", lo, hi)
k = lambda b, s: f"{b}/{s}/seed1"; AG = J("agreement_v60")
rng("words shared", R(lambda b, s: 100 * AG[k(b, s)]["sim_words"], lambda s: 100 * G["agreement"][s]["sim_words"]), 13, 21, 0); rng("groups shared", R(lambda b, s: 100 * AG[k(b, s)]["sim_groups"], lambda s: 100 * G["agreement"][s]["sim_groups"]), 41, 53, 0)
for o_, q, lo, hi in (("own", "groups", 79, 91), ("own", "words", 20, 44), ("other", "groups", 57, 71)): rng(f"coverage {o_} {q}", R(lambda b, s: E67[k(b, s)]["coverage"][o_][q], lambda s: G["equal_size"][s]["coverage"][o_][q]), lo, hi, 0)
for q, lo, hi in (("auroc_group", .73, .83), ("auroc_word", .56, .62)): rng(q, R(lambda b, s: A8[k(b, s)]["agree"][q], lambda s: G["analyses"][s]["agree"][q]), lo, hi, 2)
con = R(lambda b, s: A9[f"{b}/{s}"]["O"]["con"], lambda s: G["checklist"][s]["O"]["con"]); sel = R(lambda b, s: A9[f"{b}/{s}"]["O"]["sel"], lambda s: G["checklist"][s]["O"]["sel"]); rng("combination", con, 83.1, 93.3, 1); rng("above selection", [a - b for a, b in zip(con, sel)], 4.7, 9.1, 1)
rng("new sets", R(lambda b, s: 100 * A8[k(b, s)]["novel"]["share"], lambda s: 100 * G["analyses"][s]["novel"]["share"]), 26, 56, 0)
eg = R(lambda b, s: RC[k(b, s)]["equal_groups"], lambda s: G["review_controls"][s]["equal_groups"]); ok("eight of nine", sum(x[1] > 0 for x in eg) == 8 and all(x[0] > 0 for x in eg))
ew = R(lambda b, s: FX[k(b, s)]["matched"]["minus"], lambda s: G["fixed_size"][s]["matched"]["minus"]); ok("equal words all significant", all(x[1] > 0 for x in ew))
rng("shuffled", R(lambda b, s: FX[k(b, s)]["permuted"]["minus"][0], lambda s: G["fixed_size"][s]["permuted"]["minus"][0]), 2.5, 3.5, 1)
for b in (*M, "G4"): f = (lambda s: G["fixed_size"][s]) if b == "G4" else (lambda s: FX[k(b, s)]); v = {i: np.mean([f(s)["fixed"][str(i)]["minus"][0] for s in S]) for i in range(1, 7)}; ok(f"best common size below BALANCE on average ({b})", min(v.values()) > 0, round(min(v.values()), 2))
q5 = lambda d: d["words_balance"][-1] - d["words_clipf"][-1]; rng("more words, least consistent fifth", R(lambda b, s: q5(A8[k(b, s)]["disagree"]), lambda s: q5(G["analyses"][s]["disagree"])), .5, 1.4, 1)
cg = R(lambda b, s: E67[k(b, s)]["equal"]["CLIPF"]["groups"]["diff"], lambda s: G["equal_size"][s]["equal"]["CLIPF"]["groups"]["diff"]); rng("Clip-F equal groups", [x[0] for x in cg], -.66, .63, 2); ok("one for Clip-F, two for BALANCE", (sum(x[2] < 0 for x in cg), sum(x[1] > 0 for x in cg)) == (1, 2))
cw = R(lambda b, s: E67[k(b, s)]["equal"]["CLIPF"]["words"]["diff"], lambda s: G["equal_size"][s]["equal"]["CLIPF"]["words"]["diff"]); ok("five significant at equal words", (sum(x[2] < 0 for x in cw), sum(x[1] > 0 for x in cw)) == (0, 5))
for q, lo, hi in (("named_together_twice", 52, 77), ("ref_both_if_together_twice", 21, 39), ("ref_both_if_not", 9, 17)): rng(q, R(lambda b, s: H63[k(b, s)]["BALANCE"][q], lambda s: G["hedging"][s]["BALANCE"][q]), lo, hi, 0)
CS = J("count_or_spread_v95"); m = [CS["7B/mean"], CS["MC/mean"], G["count_or_spread"]["G4/mean"]]
for q, lo, hi in (("raw", 1.15, 1.64), ("count", .14, .35), ("spread", -.47, .13), ("cal", .25, .55)): rng("gap " + q, [x[q]["diff"][0] for x in m], lo, hi, 2)
al = [CS[f"{b}/{s}"] for b in M for s in S] + [G["count_or_spread"][f"G4/{s}"] for s in S]
for n_, v, lo, hi in (("count best", [x["count"]["best"] for x in al], 1.16, 2.26), ("spread best", [x["spread"]["best"] for x in al], .57, .83), ("cal best", [x["cal"]["best"] for x in al], .67, .99), ("count gap", [x["count"]["diff"][0] for x in al], -.03, .49), ("spread gap", [x["spread"]["diff"][0] for x in al], -.97, .53), ("gain BALANCE", [x["cal"]["balance_gain"][0] for x in al], -.16, 2.69), ("gain Clip-F", [x["cal"]["clipf_gain"][0] for x in al], .84, 4.46)): rng(n_, v, lo, hi, 2)
rr = J("rare_groups_v88"); rng("rare groups", R(lambda b, s: 100 * rr[f"{b}/{s}"]["share_in_references"], lambda s: 100 * G["rare_groups"][s]["share_in_references"]), 16, 28, 0)
kp = [x for c, v in G["kappa"].items() for x in v["wheels"]]; rng("kappa", kp, .70, .97, 2); U = [J("universal_rate_v57")[b] for b in M] + [G["universal_rate"]]; ok("transfer means, no interval excludes 0", all(u["transfer_mean"][1] < 0 < u["transfer_mean"][2] for u in U), [[round(x, 2) for x in u["transfer_mean"]] for u in U]); rng("EmoS losses", [-u["transfer_gain"][3] for u in U], 1.2, 2.4, 1)
T = [J("thinned_transfer_v69"), J("thinned_transfer_v69_MC"), G["thinned_rate"]]; rng("thinned to one", [t["rows"]["group1"]["lam"] for t in T], .8, 1.4, 1); rng("full references", [t["rows"]["full"]["lam"] for t in T], 2., 3., 1)
ip = [np.interp(.98, [t["rows"][f"group{i}"]["groups"] for i in (1, 2, 3)], [t["rows"][f"group{i}"]["lam"] for i in (1, 2, 3)]) for t in T]; rng("rate at density 0.98", ip, .9, 1.9, 1)
V = [J("votes_v62")["7B"], J("votes_v62")["MC"], G["votes"]]; ok("votes", [(v["one"]["best"], v["two"]["best"], v["three"]["best"]) for v in V] == [(1.25, .8, .8), (1.1, .8, .7), (1.75, .7, .6)])
TH = J("thinned_mer_v78"); rng("one emotion, best", R(lambda b, s: TH[f"{b}/{s}"]["rows"]["1"]["best"], lambda s: G["thinned"][s]["rows"]["1"]["best"]), .74, 1.51, 2); TD = J("thinned_decoders_v81")
rng("one emotion, over MBR", R(lambda b, s: TD[k(b, s)]["rows"]["1"]["minus"]["MBR"][0], lambda s: G["thinned_decoders"][s]["rows"]["1"]["minus"]["MBR"][0]), .74, 1.59, 2); rng("one emotion, over Clip-F", R(lambda b, s: TD[k(b, s)]["rows"]["1"]["minus"]["CLIP-F"][0], lambda s: G["thinned_decoders"][s]["rows"]["1"]["minus"]["CLIP-F"][0]), -.22, 1.03, 2)
rng("AUROC once per clip", R(lambda b, s: H63[k(b, s)]["auroc"]["clip"], lambda s: G["hedging"][s]["auroc"]["clip"]), .73, .81, 2); rng("AUROC prior", R(lambda b, s: H63[k(b, s)]["auroc"]["prior"], lambda s: G["hedging"][s]["auroc"]["prior"]), .56, .65, 2)
u = G["unknown_density_all_models"]; ok("96.3% with halves", min(v["share_1"] for q, v in u.items() if q.startswith("split/") and "1.25" not in q) == 96.3); rg = J("regression_v79"); rng("R2", [x[1] for b in M for x in rg[b]] + [x[1] for x in G["regression"]], -.33, -.01, 2)
# tuning gain from Table 1, recall and precision from Table 3
t1 = tab(new, "tab:main"); v = lambda key: [float(x) for x in re.findall(r"\d+\.\d\d", [l for l in t1.split("\n") if key in l][0].split("&", 2)[2])]; a, b = v("\\textbf{\\balance{}} (ours)"), v("($\\lambda$, ours)"); d = [y - x for i, (x, y) in enumerate(zip(a, b)) if i % 5 != 3]; rng("tuning gain", d, .1, 2.7, 1)
K = J("gemma_checks_v99"); DP = J("decoder_profile_v95"); g = lambda q: [DP[f"{b}/{s}"][q]["jmax"] - DP[f"{b}/{s}"][q]["clipf"] for b in M for s in S] + [K[s]["profile"]["JMAX"][("precision", "recall").index(q)] - K[s]["profile"]["CLIP-F"][("precision", "recall").index(q)] for s in S]; rng("recall gain", g("recall"), 1.5, 2.7, 1); ok("precision cost", min(g("precision")) > -.95, round(min(g("precision")), 2))
ok("recall and groups rise with equal weights, nine cases", all(DP[f"{b}/{s}"][q]["balance"] > DP[f"{b}/{s}"][q]["jmax"] for b in M for s in S for q in ("recall", "groups")) and all(K[s]["profile"]["BALANCE"][i] > K[s]["profile"]["JMAX"][i] for s in S for i in (1, 2))); print("problems:", bad)
