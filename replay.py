"""Regenerate Table 3, rows Sample_11 to Sample_30, with NumPy's legacy generator and compare.

Recipe (one program, one seed, columns drawn in table order):
    np.random.seed(42)
    for each of the 12 count columns, left to right:
        mean, sd = mean and population SD (np.std, ddof=0) of the column's rows Sample_1-Sample_10
        draws    = np.random.normal(mean, sd, 20)       # rows Sample_11-Sample_30
        printed  = round(draw), with negative draws printed as 0

Reads table_3.csv (the published table), writes compare.csv (published, generated, diff for
every generated cell) and exits non-zero unless every claimed cell is reproduced. The one cell
that does not reproduce (Sample_20, "Above 600 (User_1)") is listed in NOT_REPRODUCED and is
reported, not claimed; the script also fails if it unexpectedly matches.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NOT_REPRODUCED = {("Sample_20", "Above 600 (User_1)")}

with open(HERE / "table_3.csv", newline="") as f:
    rows = list(csv.reader(f))
header, body = rows[0], rows[1:]
columns = header[1:]
samples = [r[0] for r in body]
table = np.array([[int(v) for v in r[1:]] for r in body], dtype=float)   # 30 x 12

rs = np.random.RandomState(42)                  # np.random.seed(42)
generated = {}                                  # column -> 20 unrounded draws
params = {}
for c, col in enumerate(columns):
    first10 = table[:10, c]                     # Sample_1-Sample_10
    mean, sd = first10.mean(), first10.std()    # np.std: ddof=0
    params[col] = (mean, sd)
    generated[col] = rs.normal(mean, sd, 20)    # draws 20*c to 20*c+19


def printed(x):
    """Integer as printed in Table 3: nearest integer, negatives shown as 0."""
    return max(0, int(np.round(x)))


claimed_ok = claimed = 0
failures = []
out_rows = []
for i in range(20):
    r = 10 + i
    line = {"sample": samples[r], "stream_row": i}
    for c, col in enumerate(columns):
        pub = int(table[r, c])
        g = float(generated[col][i])
        d = pub - g
        line[f"{col}_published"] = pub
        line[f"{col}_generated"] = repr(g)
        line[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        match = printed(g) == pub
        if (samples[r], col) in NOT_REPRODUCED:
            if match:
                failures.append(f"{samples[r]} {col}: listed as not reproduced but matches")
            continue
        claimed += 1
        if match:
            claimed_ok += 1
        else:
            failures.append(f"{samples[r]} {col}: published {pub}, generated {g:.4f}")
    out_rows.append(line)

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
    w.writeheader()
    w.writerows(out_rows)

print("Table 3, rows Sample_11-Sample_30: np.random.seed(42); np.random.normal(mean, sd, 20) per column")
for c, col in enumerate(columns):
    mean, sd = params[col]
    n_ok = sum(printed(generated[col][i]) == int(table[10 + i, c]) for i in range(20))
    print(f"  {col:<20} draws {20 * c:>3}-{20 * c + 19:<3}  mean {mean:6.1f}  sd {sd:8.4f}  {n_ok:>2} of 20 cells")
for s, col in sorted(NOT_REPRODUCED):
    i = samples.index(s) - 10
    print(f"not reproduced: {s}, {col}: published {int(table[10 + i, columns.index(col)])}, "
          f"generated {generated[col][i]:.2f} (prints as {printed(generated[col][i])})")
for msg in failures:
    print("MISMATCH:", msg)
print(f"{claimed_ok} of {claimed} claimed cells reproduced")
sys.exit(0 if (claimed_ok == claimed and not failures) else 1)
