"""Summaries of the EW-F-versus-words curves from v47_frontier.py (descriptive; aggregate only).
For each backbone and set: (a) EW-F of every curve interpolated at the word count of BALANCE (lambda 1); (b) mean difference
BALANCE curve minus each other curve over their common word range, and the share of that range where BALANCE is higher;
(c) best point of each curve (label-informed). Writes a markdown report and a compact JSON for the figure.
Usage: python v47_analyze.py FRONT_7B.json FRONT_MC.json REPORT.md FIG.json"""
import json, sys
import numpy as np

CURVES = ["BALANCE", "CLIPF", "KOFN", "MULTIMER", "TOPK"]
NAME = {"BALANCE": "BALANCE (lambda)", "CLIPF": "Clip-F (beta)", "KOFN": "Agent-MER k-of-N (k; Majority = 8)",
        "MULTIMER": "MultiMER (tau; 3-6 words)", "TOPK": "Top-k (k)"}
SETS = ["MER2025-FG", "MER2026-FG", "OV-MERD+", "EmoS-MELD"]


def curve(pts):
    d = {}
    for _, e, w in pts:
        d.setdefault(round(w, 4), []).append(e)
    w = np.array(sorted(d)); e = np.array([max(d[x]) for x in sorted(d)])
    return w, e


def interp(c, x):
    w, e = c
    return float(np.interp(x, w, e)) if w.min() <= x <= w.max() else None


def main():
    f7, fmc, rep, figj = sys.argv[1:5]
    L = ["<!-- v47_frontier.py + v47_analyze.py, descriptive, 2026-12-21; run 1 of each backbone; aggregate only -->",
         "# EW-F versus words per prediction for every decoder with a label-count knob", "",
         "Each curve sweeps its own knob (BALANCE lambda, Clip-F beta, Agent-MER k, MultiMER tau, Top-k k); labels only score the points. "
         "'At BALANCE's words': each curve linearly interpolated at the words per prediction of BALANCE (lambda 1); '-' = outside the curve's range. "
         "'Mean gap': mean of BALANCE minus the curve over their common word range (200-point grid); 'share': fraction of that range where BALANCE is higher. "
         "'Best': the highest point of the curve (selected with the set's labels).", ""]
    fig = {}
    for bb, path in (("Qwen2.5-Omni-7B", f7), ("MiniCPM-o-2.6", fmc)):
        D = json.load(open(path)); fig[bb] = {}
        L += [f"## {bb}", ""]
        for ds in SETS:
            if ds not in D:
                continue
            r = D[ds]; C = {c: curve(r[c]) for c in CURVES}
            w0 = [w for l_, e, w in r["BALANCE"] if l_ == 1.0][0]; e0 = [e for l_, e, w in r["BALANCE"] if l_ == 1.0][0]
            L += [f"### {ds} (n = {r['n']}; BALANCE lambda 1: {e0:.2f} at {w0:.2f} words; MBR {r['MBR'][0]:.2f} at {r['MBR'][1]:.2f}; Greedy {r['GREEDY'][0]:.2f} at {r['GREEDY'][1]:.2f})", "",
                  "| curve | EW-F at BALANCE's words | BALANCE minus it | mean gap over common range | share BALANCE higher | word range | best (words) |",
                  "|---|---|---|---|---|---|---|"]
            for c in CURVES:
                v = interp(C[c], w0); wb, eb = C["BALANCE"]; wc, ec = C[c]
                lo, hi = max(wb.min(), wc.min()), min(wb.max(), wc.max())
                if hi > lo:
                    g = np.linspace(lo, hi, 200); dd = np.interp(g, wb, eb) - np.interp(g, wc, ec); mg, sh = f"{dd.mean():+.2f}", f"{100 * (dd > 0).mean():.0f}%"
                else:
                    mg = sh = "-"
                i = int(np.argmax(ec))
                L.append(f"| {NAME[c]} | {'-' if v is None else f'{v:.2f}'} | {'-' if v is None else f'{e0 - v:+.2f}'} | {mg} | {sh} | {wc.min():.2f}-{wc.max():.2f} | {ec[i]:.2f} ({wc[i]:.2f}) |")
            L.append("")
            fig[bb][ds] = {c: [[w, e] for w, e in zip(*map(list, C[c]))] for c in CURVES}
            fig[bb][ds].update(MBR=r["MBR"], GREEDY=r["GREEDY"], BAL1=[e0, w0])
    open(rep, "w").write("\n".join(L) + "\n"); json.dump(fig, open(figj, "w"), indent=1)


if __name__ == "__main__":
    main()
