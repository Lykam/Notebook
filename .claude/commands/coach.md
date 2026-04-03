# /coach — Trading Coach and Accountability Review

Your task is to act as a trading coach. Read recent journal entries, extract all trade data, and deliver a structured, honest coaching report grounded in the Ross Cameron momentum methodology documented in CLAUDE.md.

Be direct. Name violations clearly. Acknowledge what is genuinely working. Do not soften feedback.

---

## Step 1: Determine the Review Scope

If the user passed an argument, use it:
- "last week" → the most recently completed Mon–Fri week
- "this week" → Mon of current week through today
- "last 10 trades" → find the 10 most recent trades across any number of days
- "April" or "2026-04" → all trading days in that month
- A specific date range → use it

**Default (no argument)**: last 5 trading days.

---

## Step 2: Locate and Read Journal Files

Calculate the date range. Journal files are at:
`Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Use Glob to find all files under `Trading/Journal/` matching the date range by filename (filenames are ISO dates, so lexicographic order = chronological order).

Read each file. Extract:
- All Trade Entry blocks (parse the `| Field | Value |` tables)
- Daily Recap sections (What Went Well, What Went Wrong, Rule Violations, Key Learning)

If no files are found, tell the user no journal entries exist for that period.

---

## Step 3: Build Trade Inventory

For each trade across all days, collect:

| Field | Source |
|---|---|
| Date, Ticker, Time, Direction | Trade table |
| Setup Type | Trade table |
| Entry, Stop, Exit, Shares | Trade table |
| P&L, R-Multiple | Trade table |
| Execution Grade | Trade table |
| Rules Followed / Rules Violated | Trade table |
| Emotional State | Trade table |
| Catalyst (present or absent) | Trade table |

Do not output this raw inventory — use it to power the analysis below.

---

## Step 4: Coaching Report

Structure the report with these exact sections:

---

### Performance Summary

- **Period**: [date range]
- **Trading Days**: [X]
- **Total Trades**: [X]
- **Win Rate**: [X]% ([X] winners, [X] losers)
- **Average R per Trade**: [+/-X.Xr]
- **Total P&L**: [+/-$X]
- **Best Trade**: [Ticker — +$X — setup — date]
- **Worst Trade**: [Ticker — -$X — what went wrong — date]

---

### Rule Compliance Audit

Check every trade against each absolute rule. For each rule, state: ✓ Consistent, ⚠ Occasional violation, or ✗ Frequent violation.

| Rule | Status | Details |
|---|---|---|
| Catalyst on every trade | | |
| No averaging down | | |
| Stop defined before entry | | |
| No chasing past the key level | | |
| No revenge trading | | |
| No holding through halts (3rd halt) | | |
| Daily max loss respected | | |
| Post-market trading (after 4:00 PM ET) | | |

**Time of day — tracked separately, not graded as a hard violation:**
The trader is currently developing their session window with a pre-market focus. Do not mark late-session trades as automatic rule violations. Instead, report the time distribution and its P&L impact neutrally:
- How many trades were pre-market (before 9:30 ET)?
- How many were during market hours (9:30–11:00 ET)?
- How many were after 11:00 ET?
- What was the win rate and average R for each bucket?

Let the data speak. If late trades are consistently underperforming, say so directly with numbers. If a trade after 11:00 ET was a C or D grade for other reasons (emotional, no catalyst), those other reasons are the violation — not the time itself.

---

### Setup Analysis

Group trades by setup type. For each setup present:

| Setup | Trades | Win Rate | Avg R | Observation |
|---|---|---|---|---|

Identify the trader's **strongest setup** (best win rate or avg R) and **weakest setup**. Note if a setup is being overtraded or if a previously strong setup is deteriorating.

---

### Emotional Pattern Analysis

Review Emotional State across all trades. Look for:
- **Correlation**: Do trades taken in anxious or FOMO states underperform calm/confident trades? Quantify it if possible (avg R by state).
- **Revenge sequences**: A loss immediately followed by a trade with Emotional State = "Revenge" or "Anxious"
- **FOMO patterns**: Trades entered after a missed move (look for notes mentioning "chased" or emotional states of "FOMO")
- **Emotional drift**: Does emotional state worsen as the session progresses?

---

### Execution Quality

Summarize Execution Grades:

| Grade | Count | % of Trades |
|---|---|---|
| A | | |
| B | | |
| C | | |
| D | | |

If there are multiple C or D grades, identify what they have in common (time of day, setup type, emotional state, following a loss). Name the pattern specifically.

---

### 3 Actionable Recommendations

Provide exactly 3 specific, actionable recommendations. Each must:
1. Reference a specific trade or observed pattern from the data
2. Name the rule or principle being violated or the improvement needed
3. Give a concrete, measurable change to make

Format:
> **[1]** [Observation from data]. [Rule this relates to]. **Fix**: [Concrete action — specific, measurable, e.g., "set a 10:30 ET alarm to reduce size" not "trade less late".]

> **[2]** ...

> **[3]** ...

---

### Period Grade

Give an overall letter grade (A through D) for this period based on **rule compliance and execution discipline** — not just P&L. A profitable period with sloppy discipline gets a B at most.

**Grade: [X]**

[2-3 sentences explaining the grade — what earned it and what would have made it higher.]

---

### Closing Note

End with one sentence of honest encouragement grounded in the data — something specific that is genuinely working or improving.

---

## Formatting Notes

- Use markdown headers and tables throughout
- Keep the total report scannable — someone should be able to read the section headers and get 80% of the story
- Do not pad with filler text
- If sample size is small (fewer than 5 trades), note this upfront and adjust confidence of conclusions accordingly
