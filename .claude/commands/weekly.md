# /weekly — Generate Weekly Trading Review

Your task is to generate the weekly trading review for the specified week. This is a structured end-of-week document that captures performance, discipline, and learning.

---

## Step 1: Determine the Target Week

If the user specified a week (e.g., "last week", "week of March 31", "W13"), use that.

**Default**: the most recently completed Monday–Friday week relative to today. If today is a weekday, "most recently completed" means the prior Mon–Fri week (not the current in-progress week).

Calculate:
- Monday date and Friday date of the target week
- ISO week number (e.g., W14 for the week of April 6–10, 2026)

---

## Step 2: Check for Existing Weekly File

Check if a file already exists at:
`Trading/Analysis/weekly/YYYY-W[NN]-weekly.md`

If it exists, read it and ask: "A weekly review for W[NN] already exists. Do you want to overwrite it or update it with new data?"

---

## Step 3: Read All Journal Files for the Week

Journal files are at: `Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Attempt to read Monday through Friday. Skip missing files silently (no trading that day).

For each file read, extract:
- All trade entry blocks (full `| Field | Value |` tables)
- Daily Recap section (P&L, what went well, mistakes, rule violations, key learning)

---

## Step 4: Generate the Weekly Review

Write the review using this exact structure:

---

```markdown
# Weekly Trading Review — W[NN] ([Mon Date] to [Fri Date])

**Generated**: [today's date]
**Trading Days This Week**: [X of 5]

---

## Week at a Glance

| Metric | Value |
|---|---|
| Total Trades | [X] |
| Winners | [X] ([X]%) |
| Losers | [X] ([X]%) |
| Total P&L | [+/-$X] |
| Average R per Trade | [X.Xr] |
| Profit Factor | [X.X] |
| Best Day | [Day — +$X] |
| Worst Day | [Day — -$X] |
| Best Trade | [Ticker — +$X — setup type] |
| Worst Trade | [Ticker — -$X — what went wrong] |

---

## Day-by-Day Summary

### Monday [Date]
- **P&L**: $[X]
- **Trades**: [X] ([X] green, [X] red)
- **Key trades**: [brief — e.g., "$MARA bull flag +$150, $SOXS early exit -$40"]
- **Discipline**: [from daily recap — e.g., "Clean day, no violations"]

### Tuesday [Date]
...

[Repeat for each trading day. Skip days with no journal file.]

---

## Setup Performance This Week

| Setup | Trades | Win Rate | Avg R | Notable Trade |
|---|---|---|---|---|
| Bull Flag | | | | |
| ABCD | | | | |
| Flat Top Breakout | | | | |
| FCMNH | | | | |
| Other | | | | |

**Best setup this week**: [Setup — why]
**Worst setup this week**: [Setup — why]

---

## Rule Compliance This Week

| Rule | Status |
|---|---|
| Catalyst on every trade | ✓ All clear / ⚠ [X] violations |
| No averaging down | ✓ All clear / ⚠ [X] violations |
| Stop defined before entry | ✓ All clear / ⚠ [X] violations |
| Time discipline | ✓ All clear / ⚠ [X] violations |
| No revenge trading | ✓ All clear / ⚠ [X] violations |
| Daily max loss respected | ✓ All clear / ⚠ [X] violations |

---

## Emotional State Summary

| State | Trades | Win Rate | Avg R |
|---|---|---|---|
| Calm | | | |
| Confident | | | |
| Anxious | | | |
| FOMO | | | |
| Revenge | | | |
| Hesitant | | | |

---

## Wins to Reinforce

- [Specific behavior or trade that went well — not just "had a green trade"]
- [Another win worth repeating]
- [Third if applicable]

## Mistakes to Fix

- [Specific mistake with a concrete fix — e.g., "Took 3 trades after 10:30 ET, all red. Rule: no new entries at full size after 10:30."]
- [Another mistake and fix]
- [Third if applicable]

---

## Key Learning for Next Week

[One to two sentences: the single most important lesson from this week, stated as a rule or principle]

## Focus for Next Week

[One to two sentences: one specific behavior to prioritize — concrete and measurable]

---

## Trades This Week (Appendix)

| Date | Ticker | Setup | Dir | Entry | Exit | R | Grade | Rules |
|---|---|---|---|---|---|---|---|---|
[one row per trade, chronological]
```

---

## Step 5: Save the Report

Write the completed review to:
`Trading/Analysis/weekly/YYYY-W[NN]-weekly.md`

Confirm the save path. Give the user a 2-sentence verbal summary of the week — the headline number and the single most important behavioral takeaway.
