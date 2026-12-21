"""Transfer matrix for Agent-MER (k) and MultiMER (tau) relative to label-free BALANCE (descriptive, aggregate only): the value selected
on one set is applied to another set of the same backbone; entries are EW-F minus BALANCE (lambda = 1) on the column set.
Uses v40.json (BALANCE EW-F and selected values). Usage: python -I v42_lobo_balance.py SP SPEC.json V40.json OUT.json"""
import json, sys
import numpy as np
sys.path.insert(0, "/home/user/icme/explore/ovmer")
SP, SPEC, V40, OUT = sys.argv[1:5]
sys.argv = sys.argv[:1] + [SP, SPEC, "/dev/null"]
import v40_balance_paper as B  # noqa: E402
import v25_analyses as V  # noqa: E402
from p14_prior_aggregators import load_norm_map, mm_normalize, multimer_rule  # noqa: E402
from p16_density import Fast  # noqa: E402
from v7_addendum4 import kofn, TAUS  # noqa: E402

V.init(SP); NM = load_norm_map(f"{SP}/multimer/track2/build_ensemble_v16.py"); R = json.load(open(V40))["runs"]; sw = {}
for name, ds, lab, items in json.load(open(SPEC)):
    if name.split("/")[0] not in ("7B", "3B"):
        continue
    keys, X, Xs, GT = B.load(ds, lab, items); fast = Fast(V.EW_, GT); one = np.ones(len(keys))
    SN = [[[y for y in (mm_normalize(x, NM) for x in sm) if y] for sm in Xs[k]] for k in keys]
    sw[name] = dict(k={kk: Fast.f(fast.pr([kofn(Xs[q], kk) for q in keys]), one) for kk in range(1, 17)},
                    tau={str(t): Fast.f(fast.pr([multimer_rule(s, t) for s in SN]), one) for t in TAUS})
    print(name, flush=True)
out = {}
for rule, key in (("Agent-MER", "k"), ("MultiMER", "tau")):
    for r1 in sw:
        bb = r1.split("/")[0]; sel = R[r1]["best"][key]; sel = str(sel) if key == "tau" else sel
        out[f"{rule}|{r1}"] = dict(value=sel, row={r2.split("/")[1]: sw[r2][key][sel] - R[r2]["ewf"]["BALANCE"] for r2 in sw if r2.split("/")[0] == bb})
json.dump(out, open(OUT, "w"), indent=1)
for k, v in out.items():
    print(k, v["value"], {c: round(x, 2) for c, x in v["row"].items()})
