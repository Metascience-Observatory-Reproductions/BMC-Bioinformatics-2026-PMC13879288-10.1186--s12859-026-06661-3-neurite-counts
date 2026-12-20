"""Consistency checks on Table 3 and the supplementary tables (NumPy only).

Observations 1-2 and 5 use the published table only. Observations 3-4 compare the paper's own
Fig. 2 statistics with the table as printed and with the generator's value for the one cell
replay.py does not reproduce (it regenerates that one value the same way replay.py does).
Observation 6 reads the screen outputs saved in screen/. Observation 7 reads the transcription
of Supplementary Table S1 in screen/.
"""

import csv
import glob
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

with open(HERE / "table_3.csv", newline="") as f:
    rows = list(csv.reader(f))
cols = rows[0][1:]
samples = [r[0] for r in rows[1:]]
T = np.array([[int(v) for v in r[1:]] for r in rows[1:]], dtype=float)
FIRST, REST = slice(0, 10), slice(10, 30)

print("1. The normal parameters are the mean and population SD of rows Sample_1-Sample_10.")
rs = np.random.RandomState(42)
gen = np.zeros((20, 12))
for c, col in enumerate(cols):
    m, s0, s1 = T[FIRST, c].mean(), T[FIRST, c].std(ddof=0), T[FIRST, c].std(ddof=1)
    gen[:, c] = rs.normal(m, s0, 20)
    alt = np.random.RandomState(42).standard_normal(240)[20 * c:20 * c + 20]
    n_pop = int((np.maximum(np.round(gen[:, c]), 0) == T[REST, c]).sum())
    n_samp = int((np.maximum(np.round(m + s1 * alt), 0) == T[REST, c]).sum())
    print(f"   {col:<20} rows 1-10: mean {m:6.1f}, SD(ddof=0) {s0:7.3f}, SD(ddof=1) {s1:7.3f}; "
          f"cells of rows 11-30 matched: {n_pop}/20 with ddof=0, {n_samp}/20 with ddof=1")

print("\n2. Cells printed as 0 are negative draws.")
for c, col in enumerate(cols):
    for i in range(20):
        if T[10 + i, c] == 0:
            print(f"   {samples[10 + i]}, {col}: printed 0, generated {gen[i, c]:.2f}")
neg = int((gen < -0.5).sum())
zeros = int((T[REST] == 0).sum())
print(f"   draws below -0.5: {neg}; cells printed 0 in rows 11-30: {zeros}; cells printed 0 in rows 1-10: "
      f"{int((T[FIRST] == 0).sum())}")


def stats(x, y):
    d = x - y
    return d.mean(), d.std(ddof=1), np.corrcoef(x, y)[0, 1] ** 2


# Fig. 2 legend, as printed (bias, SD, R^2); compared at the printed number of decimals
PAPER = {"User_1 vs User_2": ("-41.97", "84.05", "0.55"), "User_1 vs DeNAT": ("-67.4", "68.62", "0.688"),
         "User_2 vs DeNAT": ("-25.43", "83.74", "0.574")}


def same(value, printed):
    decimals = len(printed.split(".")[1])
    return f"{value:.{decimals}f}" == printed

PAIRS = {"User_1 vs User_2": (0, 1), "User_1 vs DeNAT": (0, 2), "User_2 vs DeNAT": (1, 2)}


def fig2(M):
    tot = [M[:, 0:4].sum(1), M[:, 4:8].sum(1), M[:, 8:12].sum(1)]       # per-sample totals, 30 samples
    return {k: stats(tot[a], tot[b]) for k, (a, b) in PAIRS.items()}


M_alt = T.copy()
r20, c600 = samples.index("Sample_20"), cols.index("Above 600 (User_1)")
M_alt[r20, c600] = max(0, round(gen[r20 - 10, c600]))
print("\n3. Fig. 2D/E statistics (per-sample totals over the four bins, 30 samples; bias = mean of the")
print("   first minus the second; SD of the differences; R^2 of the Pearson correlation).")
print(f"   B = the table with Sample_20 'Above 600 (User_1)' = {int(M_alt[r20, c600])} (generator) instead of "
      f"{int(T[r20, c600])} (printed)")
A, B = fig2(T), fig2(M_alt)
for k in PAIRS:
    p = PAPER[k]
    print(f"   {k:<17} paper bias {p[0]:>7} SD {p[1]:>6} R2 {p[2]:<5} | table as printed "
          f"{A[k][0]:7.2f} {A[k][1]:6.2f} {A[k][2]:.3f} | B {B[k][0]:7.2f} {B[k][1]:6.2f} {B[k][2]:.3f}")
for label, S in (("the table as printed", A), ("B", B)):
    n = sum(same(S[k][j], PAPER[k][j]) for k in PAIRS for j in range(3))
    print(f"   printed Fig. 2D/E statistics equal to {label} at the printed precision: {n} of 9")

print("\n4. Agreement between raters, rows 1-10 against rows 11-30 (R^2, Pearson).")
for label, sl in (("rows 1-10", FIRST), ("rows 11-30", REST), ("all 30", slice(0, 30))):
    out = []
    for k, (a, b) in PAIRS.items():
        cells = np.corrcoef(T[sl, 4 * a:4 * a + 4].ravel(), T[sl, 4 * b:4 * b + 4].ravel())[0, 1] ** 2
        tot = np.corrcoef(T[sl, 4 * a:4 * a + 4].sum(1), T[sl, 4 * b:4 * b + 4].sum(1))[0, 1] ** 2
        out.append(f"{k}: cells {cells:.3f}, totals {tot:.3f}")
    print(f"   {label:<10} " + "; ".join(out))

print("\n5. The Discussion's example (sample 30, 0-200 um bin) and the Fig. 2B bin totals.")
r30 = samples.index("Sample_30")
for col in ("0-200 (User_1)", "0-200 (User_2)", "0-200 (DeNat)"):
    c = cols.index(col)
    print(f"   Sample_30 {col}: printed {int(T[r30, c])}, generated {gen[r30 - 10, c]:.2f}")
for c, col in enumerate(cols):
    print(f"   bin total {col:<20} {int(T[:, c].sum()):5d} (table as printed)")
print(f"   bin total Above 600 (User_1) with B: {int(M_alt[:, c600].sum())}")

print("\n6. rngdetect screen (CPU, main index) of Table 3 rows 1-10 and Supplementary Tables S1 and S4,")
print("   in files of at most 3 columns (screen/parts/), plus a positive control from Table 3 rows 11-30.")
for p in sorted(glob.glob(str(HERE / "screen" / "out" / "*.json"))):
    d = json.load(open(p))
    hits = d.get("hits") or []
    gens = sorted({f"{h.get('generator', h.get('spec', '?'))} seed {h.get('seed', '?')}" for h in hits})
    err = f"; {d['error']}" if d.get("error") else ""
    print(f"   {Path(d['file']).name:<34} sequences {d.get('n_sequences', '?'):>3}, hits {len(hits)}"
          f"{(' (' + ', '.join(gens) + ')') if gens else ''}{err}")

print("\n7. Supplementary Table S1 (per-sample CNN and ResNet50 metrics, 50 samples).")
with open(HERE / "screen" / "table_S1_metrics.csv", newline="") as f:
    s1 = list(csv.DictReader(f))
ctp = np.array([int(r["CNN TP"]) for r in s1]); cfn = np.array([int(r["CNN FN"]) for r in s1])
cfp = np.array([int(r["CNN FP"]) for r in s1])
rtp = np.array([int(r["ResNet TP"]) for r in s1]); rfn = np.array([int(r["ResNet FN"]) for r in s1])
rfp = np.array([int(r["ResNet FP"]) for r in s1])
print(f"   TP + FN = {sorted(set((ctp + cfn).tolist()))} (CNN), {sorted(set((rtp + rfn).tolist()))} (ResNet) in all 50 rows")
print(f"   CNN TP - ResNet TP takes values {sorted(set((ctp - rtp).tolist()))}; "
      f"ResNet FP - CNN FP takes values {sorted(set((rfp - cfp).tolist()))}")
print(f"   distinct (CNN TP, CNN FP) pairs: {len(set(zip(ctp.tolist(), cfp.tolist())))} of 50 rows")
