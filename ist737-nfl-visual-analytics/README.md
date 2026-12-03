# What the NFL salary cap does (and does not) buy: visual analytics, 2020–2025

**Team project · Visual Analytic Dashboards (IST 737, Spring 2026) · Syracuse University**

**Team:** Maddy Forster, Hunter Geise, Akuete Giana Mathey-Apossan and Srikanth Mannepalli. This is the team's work; the portfolio shows it as a shared project.

**One-line result:** across 96 NFL team-seasons (2023–2025), total cap spending has no relationship with win percentage (r = −0.01), but cap money tied up on injured reserve and similar lists does (r = −0.58). Cap spent on the active 53-man roster moves the other way (r = +0.51).

![Cap spending vs winning](output/cap_vs_winning.png)

[Analysis script](salary_analysis.py) · [Correlation table](output/cap_vs_winning.csv) · [Salary data](data/Salary_Data.xlsx) · [Tableau workbooks](tableau/)

---

## 1. Problem
Where does money help a team win, and where is it wasted? The audience is a front office deciding how to spend a fixed cap. The team's wider dashboard work also asked how defenses respond to formations, blitzes and pressure (play-by-play, 2020–2025).

## 2. Data
- **Salary and record:** one row per team-season (32 teams × 6 seasons = 192 rows, 11 columns): total cap allocation, active 53-man cap, injured-reserve cap, dead cap, cap space, average age, record.
- **Play-by-play:** about 203,000 plays × 335 columns for 2020–2025 (from Pro Football Reference). **Not published here** because of the source's terms.
- **Cleaning:** removed non-breaking spaces from team and record fields, converted records to win percentage (a tie counts half), and reconciled header spellings across sheets. Team codes differ between the salary and play-by-play files (for example "LA" and "HST") and need a mapping table to join.
- **Data-quality finding:** in 2020–2022 many teams list 49–151 "players" and totals above $300M, so those years count offseason transactions and inflate totals. One 2022 row (KC: 23 players, $62.9M) is incomplete. 2023–2025 are consistent (51–54 players per team), so the headline uses those 96 team-seasons.

## 3. Method
Pearson correlation between each cap measure and win percentage, with p-values. The same test on all 192 rows is reported as a sensitivity check.

## 4. Result
| Cap measure | r, 2023–2025 (n = 96) | r, all years (n = 192) |
|---|---|---|
| Total cap spending | −0.01 | −0.08 |
| Active 53-man roster | +0.51 | +0.37 |
| Injured reserve, PUP, NFI, suspended | **−0.58** | −0.57 |
| Dead cap | −0.11 (p = 0.28) | −0.24 |

**Limits:** team-season correlations do not show cause. Injured-reserve money is partly the result of losing, not only its cause. The cap columns come from a third-party salary site and were not audited.

## 5. Decision it supports
Judge a roster by how much cap sits on healthy, playing players, not by total spend. A front office can track injured-reserve cap as an early warning and favor depth and injury resilience in contract planning.

## Tableau workbooks
The team built two workbooks: `teams_spending_impacts_winning.twb` and `project-view.twb`. Personal file paths were removed. They point to `data/Salary_Data.xlsx` and to the play-by-play file, which is not published, so the play-by-play views will not load without that file.

## Reproduce
```
pip install pandas openpyxl scipy matplotlib
python salary_analysis.py   # writes output/cap_vs_winning.csv and .png
```

## Skills shown
Data cleaning and validation (finding the inflated 2020–2022 totals) · correlation analysis · honest sensitivity checks · dashboard design in Tableau (the team's two workbooks are in `tableau/`) · teamwork on a four-person project (this page is the team's work, not one person's).
