# Reproducing data in "Deep Neurite Analysis Tool (DeNAT): a machine-learning framework for high-sensitivity automated neurite outgrowth measurement" with a random number generator

**Summary**

- In Table 3, the per-sample neurite counts of rows Sample_11 to Sample_30 (240 cells: User 1,
  User 2 and DeNAT, four distance bins each) are reproduced in 239 of 240 cells by NumPy's legacy
  generator after `np.random.seed(42)`.
- The recipe: for each of the 12 columns in turn, 20 draws of `np.random.normal(mean, sd, 20)`,
  where mean and SD are the column's own mean and population SD over rows Sample_1 to Sample_10;
  each draw is rounded, and the five negative draws are printed as 0.
- The paper presents the table as per-image manual counts by two raters and automated DeNAT
  counts, and discusses one generated cell group (sample 30, 0–200 μm: 44, 119, 293) as a real
  dense-sprouting case.
- The Fig. 2 Bland–Altman and correlation statistics (nine numbers) are reproduced exactly by the
  generated table, including the generator's value 23 for the one cell where Table 3 prints 47.

**Paper.** Manojkumar Kumaran, Athul PS Narayan, Yogesh Sahu, Soupayan Banerjee, Anisha S Menon,
Shringika Soni, Ishwariya Venkatesh. "Deep Neurite Analysis Tool (DeNAT): a machine-learning
framework for high-sensitivity automated neurite outgrowth measurement." *BMC Bioinformatics*
2026; 27: 335.
[doi:10.1186/s12859-026-06661-3](https://doi.org/10.1186/s12859-026-06661-3) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13879288).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1186/s12859-026-06661-3](https://doi.org/10.1186/s12859-026-06661-3) and go to
   **Table 3**, "Comparison of DeNAT Neurite Counts with Manual Annotations from User 1 and
   User 2" (in the Results, section "Inter-rater reliability and sensitivity"). It has 30 rows
   (Sample_1 to Sample_30) and 12 count columns. The generated cells are rows Sample_11 to
   Sample_30 in all 12 columns. `table_3.csv` in this repository is a transcription of the whole
   table, all 30 rows, with the paper's column names, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/BMC-Bioinformatics-2026-PMC13879288-10.1186--s12859-026-06661-3-neurite-counts.git
   cd BMC-Bioinformatics-2026-PMC13879288-10.1186--s12859-026-06661-3-neurite-counts
   ```
3. **Install.** Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` and `np.random.normal`
   use), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table 3, rows Sample_11-Sample_30: np.random.seed(42); np.random.normal(mean, sd, 20) per column
     0-200 (User_1)       draws   0-19   mean  123.3  sd  55.9179  20 of 20 cells
     200-400 (User_1)     draws  20-39   mean   99.8  sd  48.4496  20 of 20 cells
     400-600 (User_1)     draws  40-59   mean   68.9  sd  40.6582  20 of 20 cells
     Above 600 (User_1)   draws  60-79   mean   38.2  sd  24.1694  19 of 20 cells
     0-200 (User_2)       draws  80-99   mean  132.6  sd  59.2135  20 of 20 cells
     200-400 (User_2)     draws 100-119  mean  106.4  sd  49.5463  20 of 20 cells
     400-600 (User_2)     draws 120-139  mean   76.7  sd  42.7506  20 of 20 cells
     Above 600 (User_2)   draws 140-159  mean   43.6  sd  25.2555  20 of 20 cells
     0-200 (DeNat)        draws 160-179  mean  132.8  sd  58.7925  20 of 20 cells
     200-400 (DeNat)      draws 180-199  mean  105.4  sd  49.9364  20 of 20 cells
     400-600 (DeNat)      draws 200-219  mean   77.4  sd  43.3133  20 of 20 cells
     Above 600 (DeNat)    draws 220-239  mean   48.8  sd  27.9743  20 of 20 cells
   not reproduced: Sample_20, Above 600 (User_1): published 47, generated 22.61 (prints as 23)
   239 of 239 claimed cells reproduced
   ```
   Success is the last line `239 of 239 claimed cells reproduced` and exit status 0. The script
   writes `compare.csv` with the published value, the exact generated value and their difference
   for every one of the 240 cells of rows Sample_11 to Sample_30.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   first10 = [48, 54, 61, 211, 202, 161, 126, 107, 107, 156]   # Table 3, "0-200 (User_1)", Sample_1-Sample_10
   np.random.seed(42)
   draws = np.random.normal(np.mean(first10), np.std(first10), 20)
   print(np.round(draws[:5]).astype(int))                        # Sample_11-Sample_15
   ```
   It prints `[151 116 160 208 110]`. Table 3, column "0-200 (User_1)":

   | printed by the snippet | Table 3 cell |
   |---|---|
   | 151 | Sample_11 |
   | 116 | Sample_12 |
   | 160 | Sample_13 |
   | 208 | Sample_14 |
   | 110 | Sample_15 |

## Table 3

Table 3 is captioned "Comparison of DeNAT Neurite Counts with Manual Annotations from User 1 and
User 2". Its columns are neurite counts in four distance bins (0-200, 200-400, 400-600 and Above
600) for User_1, User_2 and DeNAT.

- Methods, "Sample size and dataset allocation": "Finally, for the direct comparison between DeNAT
  automated counts and manual expert counts (Bland-Altman analysis and correlation assessment), 30
  images (Table 3) were analyzed. These 30 images were drawn from the 42-image set to span the full
  density range."
- Results, "Inter-rater reliability and sensitivity": "Furthermore, DeNAT’s correlation with User 1
  (R^2 = 0.688) was stronger than the inter-user correlation (R^2 = 0.55), suggesting it reduces the
  variability inherent in manual counting (Fig. 2E). The full inter-rater statistics are detailed in
  Table 3."
- Discussion: "The large inter-rater variance in Table 3 warrants explicit discussion. For certain
  dense-sprouting samples, User 1 and User 2 counts differed by a factor of two or more (e.g.,
  sample 30, 0–200 μm bin: User 1 = 44, User 2 = 119; DeNAT = 293)."
- Fig. 6 legend: "C Representative case from Table 3 (sample 30, 0–200 μm bin), showing fibre
  counts obtained by User 1 (44), User 2 (119), and DeNAT (293)".
- Data availability: the code is said to be at https://github.com/mano2991/Neurite-Analysis-Tool,
  and "The trained images used in this study have also been uploaded to the GitHub page."

The only random steps the paper describes are in model training (Methods, "Data training"): "Each
image was randomly flipped horizontally or vertically, and randomly shifted by up to 60 pixels along
either axis". We found no statement that any Table 3 values were simulated.

## Finding

The complete program that generates rows Sample_11 to Sample_30 of Table 3 from rows Sample_1 to
Sample_10:

```python
import csv

import numpy as np

# Table 3, rows Sample_1-Sample_10 as printed, one list per count column (left to right)
first_ten_rows = {
    '0-200 (User_1)':      [ 48,  54,  61, 211, 202, 161, 126, 107, 107, 156],
    '200-400 (User_1)':    [ 35,  40,  46, 173, 167, 137, 107,  80,  84, 129],
    '400-600 (User_1)':    [ 17,  22,  27, 143, 119, 102,  73,  46,  59,  81],
    'Above 600 (User_1)':  [  8,  12,  12,  78,  74,  55,  47,  20,  38,  38],
    '0-200 (User_2)':      [ 55,  63,  68, 234, 211, 175, 131, 113, 112, 164],
    '200-400 (User_2)':    [ 47,  45,  49, 184, 177, 146, 111,  88,  86, 131],
    '400-600 (User_2)':    [ 21,  29,  29, 157, 123, 109,  89,  55,  64,  91],
    'Above 600 (User_2)':  [ 10,  18,  15,  86,  80,  61,  52,  27,  42,  45],
    '0-200 (DeNat)':       [ 50,  61,  71, 227, 209, 184, 129, 119, 115, 163],
    '200-400 (DeNat)':     [ 39,  43,  51, 179, 176, 145, 114,  85,  87, 135],
    '400-600 (DeNat)':     [ 19,  30,  31, 159, 127, 111,  84,  57,  67,  89],
    'Above 600 (DeNat)':   [ 11,  25,  20,  99,  93,  61,  55,  31,  44,  49],
}

np.random.seed(42)                         # one seed, set once

# Rows Sample_11-Sample_30: for each column, left to right, 20 normal draws whose mean and SD
# are those of the column's first ten rows. Column 1 takes draws 0-19, column 2 draws 20-39,
# column 12 draws 220-239.
new_rows = {}
for column, values in first_ten_rows.items():
    mean = np.mean(values)                 # mean of Sample_1-Sample_10
    sd = np.std(values)                    # population SD (NumPy's default, ddof=0)
    draws = np.random.normal(mean, sd, 20)
    counts = np.round(draws)               # nearest whole count
    counts[counts < 0] = 0                 # negative draws printed as 0
    new_rows[column] = counts.astype(int)

# Write the 30-row table
with open("table_3_generated.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Sample"] + list(first_ten_rows))
    for i in range(10):
        writer.writerow([f"Sample_{i + 1}"] + [first_ten_rows[c][i] for c in first_ten_rows])
    for i in range(20):
        writer.writerow([f"Sample_{i + 11}"] + [new_rows[c][i] for c in first_ten_rows])
```

- **Distribution.** Each column of rows Sample_11 to Sample_30 is a normal sample whose mean and
  SD are the mean and population SD (NumPy's default `np.std`, `ddof=0`) of the same column's
  rows Sample_1 to Sample_10. The sample SD (`ddof=1`) does not work: it matches 0 to 8 of 20
  cells per column (`checks.py`, observation 1).
- **Stream positions.** One stream from seed 42: column 1 ("0-200 (User_1)") takes draws 0–19,
  and each following column the next 20, in the table's left-to-right order, to draw 239.
- **Rounding and the floor at 0.** Each draw is rounded to the nearest integer. The five negative
  draws (−2.78 to −25.12) are printed as 0; they are the only zeros in rows 11–30, and rows 1–10
  have none.
- **Result.** 239 of the 240 cells equal the printed values. The other cell, Sample_20 "Above 600
  (User_1)", is printed as 47; the generator gives 22.61, i.e. 23.
- **Rows Sample_1 to Sample_10** are inputs of the recipe, not outputs; no generator in the
  screen's index reproduces them (see *Supporting observations*, 6).
- The paper does not say that any of these values were simulated.

Run and check it as described in *How to reproduce*.

## Published vs generated values

Three rows from the start, middle and end of the generated block, for the 0–200 μm bin of each
rater and the "Above 600 (User_1)" column (generated values rounded as printed; ✗ marks the one
cell that differs). `compare.csv` has all 240 cells with the exact generated values.

<table>
<tr><th rowspan="2">Sample</th><th colspan="2">0-200 (User_1)</th><th colspan="2">0-200 (User_2)</th><th colspan="2">0-200 (DeNat)</th><th colspan="2">Above 600 (User_1)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Sample_11</td><td>151</td><td>151</td><td>120</td><td>120</td><td>75</td><td>75</td><td>27</td><td>27</td></tr>
<tr><td>Sample_12</td><td>116</td><td>116</td><td>154</td><td>154</td><td>179</td><td>179</td><td>34</td><td>34</td></tr>
<tr><td>Sample_13</td><td>160</td><td>160</td><td>220</td><td>220</td><td>201</td><td>201</td><td>11</td><td>11</td></tr>
<tr><td>Sample_19</td><td>97</td><td>97</td><td>101</td><td>101</td><td>118</td><td>118</td><td>47</td><td>47</td></tr>
<tr><td>Sample_20</td><td>154</td><td>154</td><td>163</td><td>163</td><td>88</td><td>88</td><td>47</td><td>23 ✗</td></tr>
<tr><td>Sample_21</td><td>97</td><td>97</td><td>138</td><td>138</td><td>81</td><td>81</td><td>47</td><td>47</td></tr>
<tr><td>Sample_28</td><td>141</td><td>141</td><td>148</td><td>148</td><td>218</td><td>218</td><td>31</td><td>31</td></tr>
<tr><td>Sample_29</td><td>73</td><td>73</td><td>133</td><td>133</td><td>117</td><td>117</td><td>40</td><td>40</td></tr>
<tr><td>Sample_30</td><td>44</td><td>44</td><td>119</td><td>119</td><td>293</td><td>293</td><td>0</td><td>0</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The draw parameters are the first ten rows' own mean and population SD.** For all 12
   columns, `normal(mean, SD)` with the rows 1–10 mean and `ddof=0` SD gives 20 of 20 cells (19 for
   "Above 600 (User_1)"); with `ddof=1` it gives 0–8 of 20.
2. **The zeros are negative draws.** The five cells printed as 0 in rows 11–30 (Sample_20
   "400-600 (User_1)", Sample_25 and Sample_30 "Above 600 (User_1)", Sample_12 and Sample_27
   "Above 600 (DeNat)") are draws of −2.78, −25.12, −9.84, −3.44 and −7.85. These are the only five
   draws below −0.5.
3. **Fig. 2D/E statistics follow the generated table, not the printed one.** The Fig. 2 legend
   gives, for per-sample totals over the four bins: User_1 vs User_2 bias −41.97, SD 84.05,
   R² 0.55; User_1 vs DeNAT bias −67.4, SD 68.62, R² 0.688; User_2 vs DeNAT bias −25.43, SD 83.74,
   R² 0.574.
   - From Table 3 as printed (30 samples): −41.17, 83.50, 0.554; −66.60, 67.55, 0.697; −25.43,
     83.74, 0.574. Four of the nine printed numbers agree.
   - From Table 3 with the generator's 23 in place of the printed 47 (Sample_20, "Above 600
     (User_1)"): −41.97, 84.05, 0.550; −67.40, 68.62, 0.688; −25.43, 83.74, 0.574. All nine agree.
4. **The rater agreement differs sharply between the two parts of the table.** For rows 1–10,
   R² between raters is 0.993–0.996 over the 40 cells and 0.998 over per-sample totals. For the
   generated rows 11–30 it is 0.093–0.137 over cells and 0.001–0.136 over totals. The paper's
   R² values (0.55, 0.688, 0.574) are those of all 30 rows together (observation 3).
5. **The Discussion's example is generated.** Sample_30, 0–200 μm: the printed 44, 119 and 293
   (User 1, User 2, DeNAT) are draws of 44.33, 118.71 and 292.73.
6. **Rows 1–10 and the supplementary tables are not reproduced by the screen.** `rngdetect screen`
   (CPU, main index, files of at most three columns) found no match in Table 3 rows 1–10 (12
   columns of only 10 values), Supplementary
   Table S1 (14 columns of 50 values) or the 21 count columns of Supplementary Table S4 (42
   values each). A positive control, Table 3 rows 11–30 columns 1–3, gives 3 hits for
   `numpy_legacy:normal:even` seed 42. Inputs are in `screen/parts/`, outputs in `screen/out/`.
7. **Supplementary Table S1 (per-sample CNN and ResNet50 metrics, 50 samples).** TP + FN = 200 in
   every row for both models; ResNet FP − CNN FP = 5 in every row; CNN TP − ResNet TP is 9, 10 or 11;
   and the 50 rows contain only 14 distinct (CNN TP, CNN FP) pairs. No generator was found for these
   values (observation 6).

## Figure 2

Table 3's per-sample values are what Fig. 2 plots (A: counts per sample; B: bin totals; C: count
distributions; D: Bland–Altman; E: correlations). The article is licensed CC BY-NC-ND 4.0, which
does not allow adapted figures, and Fig. 2 is a raster image, so there is no overlay. Instead,
observation 3 compares the nine statistics printed in the Fig. 2 legend with the table.

## Not explained

- **Sample_20, "Above 600 (User_1)".** Printed 47; the generator gives 22.61 (23). The neighbouring
  rows Sample_19 and Sample_21 also print 47 in this column, and both are reproduced (draws 46.94
  and 46.93, see `compare.csv`). The Fig. 2D/E statistics agree with 23, not 47
  (observation 3). We do not know how 47 entered the printed table.
- **Rows Sample_1 to Sample_10.** Not reproduced by any generator in the screen's index; they
  supply the recipe's means and SDs.

## Open checks

- The authors' GitHub repository (https://github.com/mano2991/Neurite-Analysis-Tool) was not
  checked for code that generates Table 3 or for the image-level counts; GitHub was not reachable
  from here.
- Fig. 2A–C were not measured against the table. The Fig. 2B bar for User_1 "Above 600" would be
  1188 from the printed table and 1164 with the generated cell (`checks.py`, observation 5); which
  of the two the bar shows was not measured.
- No earlier version (preprint or thesis) of the paper was searched for.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal(loc, scale, n)` on the legacy generator returns `loc + scale * z` for
  successive standard normal draws `z` from one stream, so the program's draw `k` is
  `np.random.RandomState(42).standard_normal(240)[k]`; column `c` (counting from 0) uses
  draws `20c` to `20c + 19`.
- The automated screen matched 209 of these cells as 11 separate blocks with fitted constants. Its
  block for "Above 600 (User_1)" was missing, and its blocks for "Above 600 (User_2)" and "Above 600
  (DeNat)" were partial (15 and 16 cells). The single recipe above covers all 12 columns.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(99.9, 48.5, 40)` | — | 20–39 | 20 of 20 |
| F1B2 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(106.38, 49.56, 120)` | — | 100–119 | 20 of 20 |
| F1B3 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(123.35, 55.88, 20)` | — | 0–19 | 20 of 20 |
| F1B4 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(133, 59, 100)` | — | 80–99 | 20 of 20 |
| F1B5 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(76.65, 42.82, 140)` | — | 120–139 | 20 of 20 |
| F1B6 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(132.83, 58.82, 180)` | — | 160–179 | 20 of 20 |
| F1B7 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(105.4, 49.9, 200)` | — | 180–199 | 20 of 20 |
| F1B8 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(77.5, 43.3, 220)` | — | 200–219 | 20 of 20 |
| F1B9 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(68.9, 40.7, 60)` | — | 40–59 | 18 of 18 |
| F1B10 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(48.9, 28, 240)` | — | 221–239 | 16 of 16 |
| F1B11 | PMC13879288.1.xml [Table 3], colu | `np.random.seed(42)`, then `np.random.normal(43.4, 25.4, 155)` | — | 140–154 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_3.csv` | Table 3 as printed, all 30 rows and 12 count columns |
| `replay.py` | regenerates rows Sample_11 to Sample_30 with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | for each of the 240 cells: published, exact generated value, difference |
| `checks.py` | recomputes the recipe's parameters, the zeros, the Fig. 2 statistics, rater agreement by row block, and the Table S1 patterns |
| `screen/` | CSVs of Table 3 rows 1–10 and Supplementary Tables S1 and S4; `parts/` the same split into files of at most three columns (plus the positive control); `out/` the `rngdetect screen` output for each part |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research was supported by funding from Council of Scientific and Industrial Research (CSIR)(HCP53201), Department of Biotechnology (DBT) (BT/PR51467/MED/122/358/2024), and Science and Engineering Research Board (SERB) (SRG00116)."
