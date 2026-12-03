"""IST 737 NFL project: cap spending vs. winning, 2020-2025 (team-season level, n = 192)."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
SRC = "data/Salary_Data.xlsx"
d = pd.read_excel(SRC, sheet_name="ALL")
d["Team"] = d["Team"].str.replace("\xa0", "").str.strip()
d["Record"] = d["Record"].astype(str).str.replace("\xa0", "").str.strip()
w = d["Record"].str.extract(r"(\d+)-(\d+)-(\d+)").astype(float)
d["win_pct"] = (w[0] + 0.5 * w[2]) / w.sum(axis=1)
all_seasons = d.copy()
# 2020-2022 rows list 49-151 "players" per team (offseason transactions are counted), so totals are inflated.
# 2023-2025 rows are consistent (51-54 players), so the headline uses those 96 team-seasons.
d = d[d.Season >= 2023].copy()
cols = {"Total Cap Allocations": "Total cap spending", "Active 53-Man": "Cap on active 53-man roster",
        "Reserves (IR/PUP/NFI/SUSP)": "Cap on injured reserve & similar", "Dead Cap": "Dead cap"}
rows = []
for c, lab in cols.items():
    r, p = stats.pearsonr(d[c], d.win_pct); rows.append((lab, round(r, 2), round(p, 4), len(d)))
res = pd.DataFrame(rows, columns=["measure", "pearson_r", "p_value", "n"])
res["sample"] = "2023-2025 (clean)"
rows2 = [(lab, round(stats.pearsonr(all_seasons[c], all_seasons.win_pct)[0], 2), round(stats.pearsonr(all_seasons[c], all_seasons.win_pct)[1], 4), len(all_seasons)) for c, lab in cols.items()]
res2 = pd.DataFrame(rows2, columns=res.columns[:4]); res2["sample"] = "2020-2025 (all, inflated early totals)"
res = pd.concat([res, res2]); res.to_csv("output/cap_vs_winning.csv", index=False); print(res)
ORANGE, GREY, BLUE = "#F76900", "#9aa0a6", "#1f4e79"
fig, ax = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
for a, c, col, t in [(ax[0], "Total Cap Allocations", GREY, "Total cap spending"),
                     (ax[1], "Reserves (IR/PUP/NFI/SUSP)", ORANGE, "Cap tied up on injured reserve & similar")]:
    a.scatter(d[c] / 1e6, d.win_pct, s=14, color=col, alpha=.75)
    m, b = np.polyfit(d[c] / 1e6, d.win_pct, 1); xs = np.linspace(d[c].min() / 1e6, d[c].max() / 1e6, 50)
    a.plot(xs, m * xs + b, color="black", lw=1.2)
    r = stats.pearsonr(d[c], d.win_pct)[0]
    a.set_title(f"{t}\nr = {r:.2f}", fontsize=11, loc="left"); a.set_xlabel("$ millions per team-season")
    for s in ("top", "right"): a.spines[s].set_visible(False)
ax[0].set_ylabel("Win percentage")
fig.suptitle("Spending more does not win more. Paying injured players does the opposite (NFL 2023-2025, 96 team-seasons)", fontsize=10.5, x=0.01, ha="left")
fig.tight_layout(); fig.savefig("output/cap_vs_winning.png", dpi=160)
