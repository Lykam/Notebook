# /analyze — Quantitative Performance Analysis

Your task is to run a quantitative analysis of trading performance across multiple grouping dimensions. Read all journal files in the specified period, extract every trade, and produce a structured report with statistical breakdowns.

---

## Step 1: Determine Scope

Parse any argument provided:
- `April` or `2026-04` → all of April 2026
- `Q2` or `q2` → Q2 2026 (April–June)
- `last 30 days` → 30 calendar days back from today
- `2026-03-01 to 2026-04-03` → explicit date range
- `by setup` → run only the setup-type grouping (skip others unless otherwise implied)

**Default (no argument)**: last 30 calendar days, all groupings.

---

## Step 2: Collect All Trade Data

Locate all journal files in the date range:
`Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Use Glob on `Trading/Journal/` and filter to files whose names (YYYY-MM-DD) fall within the date range.

Read each file. For every `## Trade:` block found, extract the full `| Field | Value |` table.

Before the analysis, state: "Reading [X] journal files — found [Y] trades."

If fewer than 10 trades are available, note: "Small sample size — findings are directional only."

---

## Step 3: Compute All Groupings

### Grouping 1 — Overall Statistics

| Metric | Value |
|---|---|
| Total Trades | |
| Winners | [X] ([X]%) |
| Losers | [X] ([X]%) |
| Average Winner | +$X (+X.Xr) |
| Average Loser | -$X (-X.Xr) |
| Expectancy (avg R per trade) | X.Xr |
| Profit Factor | X.X (gross profit ÷ gross loss) |
| Total P&L | +/-$X |
| Largest Single Win | +$X ([Ticker], [date]) |
| Largest Single Loss | -$X ([Ticker], [date]) |

---

### Grouping 2 — By Setup Type

For each setup type found (Bull Flag, ABCD, Flat Top Breakout, FCMNH, Other):

| Setup | Trades | Win Rate | Avg R | Avg P&L | Verdict |
|---|---|---|---|---|---|

Verdict: "Working well", "Marginal edge", "Losing setup — investigate or avoid", "Insufficient data".

Call out the **best-performing setup** and **worst-performing setup** explicitly.

---

### Grouping 3 — By Session Time

Group entries into these buckets based on the Time field:

| Time Bucket | Trades | Win Rate | Avg R |
|---|---|---|---|
| 9:30–9:45 ET | | | |
| 9:45–10:00 ET | | | |
| 10:00–10:30 ET | | | |
| 10:30–11:00 ET | | | |
| After 11:00 ET | | | |

Highlight where performance drops off and where the edge is strongest.

---

### Grouping 4 — By Day of Week

| Day | Trades | Win Rate | Avg R | Best Setup on This Day |
|---|---|---|---|---|
| Monday | | | | |
| Tuesday | | | | |
| Wednesday | | | | |
| Thursday | | | | |
| Friday | | | | |

Identify best and worst trading days. Note if any day shows a consistent pattern (e.g., "Fridays are consistently negative").

---

### Grouping 5 — By Float Category

| Float Category | Trades | Win Rate | Avg R |
|---|---|---|---|
| Micro float (< 5M) | | | |
| Low float (5M–20M) | | | |
| Mid float (20M–50M) | | | |
| High float (50M+) | | | |

Note where the edge is concentrated. If trades outside the preferred float range are underperforming, flag it.

---

### Grouping 6 — By Emotional State

| Emotional State | Trades | Win Rate | Avg R | Dollar P&L |
|---|---|---|---|---|
| Calm | | | | |
| Confident | | | | |
| Hesitant | | | | |
| Anxious | | | | |
| FOMO | | | | |
| Revenge | | | | |

This directly quantifies the cost of trading emotionally. If Revenge or FOMO trades are significantly underperforming, call it out with the dollar amount lost.

---

### Grouping 7 — Rule Compliance Impact

| Compliance | Trades | Win Rate | Avg R | Total P&L |
|---|---|---|---|---|
| Rules Followed: Yes | | | | |
| Rules Followed: Partial | | | | |
| Rules Followed: No | | | | |

Calculate: **"Non-compliant trades cost $X over this period."** This is the most important single number in the analysis.

---

### Grouping 8 — Trend Over Time (if period spans multiple weeks)

If the date range covers 2+ weeks, compute week-by-week P&L and win rate:

| Week | Trades | Win Rate | Avg R | Total P&L |
|---|---|---|---|---|

Note the trend: improving, declining, or flat.

---

## Step 4: Top Findings

After all groupings, state the **Top 3 findings** — the insights most likely to change behavior:

> **Finding 1**: [specific observation with numbers] → [implication for how to trade]
> **Finding 2**: ...
> **Finding 3**: ...

---

## Step 5: Write the Report File

Save the report to:
`Trading/Analysis/[period-label]-analysis.md`

Where `[period-label]` is descriptive:
- Last 30 days → `2026-03-04-to-2026-04-03-analysis.md`
- A month → `2026-04-analysis.md`
- A quarter → `2026-Q2-analysis.md`

The file should contain: the period header, overall stats table, all grouping sections, and the Top 3 findings.

Also include an appendix at the end:

**Appendix — All Trades Analyzed**

| Date | Ticker | Setup | Direction | Entry | Exit | R | Grade | Rules |
|---|---|---|---|---|---|---|---|---|

---

## Step 6: Confirm and Summarize

Tell the user:
- The file path where the report was saved
- A 2-3 sentence verbal summary of the single most actionable finding
