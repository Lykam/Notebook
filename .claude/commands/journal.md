# /journal — Open or Create Today's Trading Journal

Determine today's date. Today is: $CURRENT_DATE

Your task is to open or create the daily trading journal for today (or a user-specified date if one was provided as an argument to this command).

---

## Step 1: Determine the Target Date

If the user passed a date argument (e.g., "yesterday", "2026-04-01", "Monday"), parse it to a specific date.
Otherwise, use today's date.

Calculate the correct quarter:
- January, February, March → Q1
- April, May, June → Q2
- July, August, September → Q3
- October, November, December → Q4

Construct the full file path:
`Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Example: April 3, 2026 → `Trading/Journal/2026/Q2/2026-04-03.md`

---

## Step 2: Check If the File Exists

Use the Read tool to attempt to open the file.

**If the file EXISTS:**
- Read the full contents
- Tell the user:
  - How many trades have been logged today
  - The current total P&L (if any trades are logged)
  - Whether the Daily Recap section has been filled in
  - Whether the watchlist and mental check-in are complete
- Offer next steps:
  - "Upload your Webull data and run `/log-trade` to journal trades"
  - "Fill in the Daily Recap when done for the day"
  - "Run `/coach` for feedback on today's trades"

**If the file does NOT exist:**
- Create it using the template in Step 3
- Confirm creation and tell the user the file is ready

---

## Step 3: Create New Journal File (if needed)

Create the file at the correct path with this exact content, substituting the actual date values:

```markdown
# Trading Journal — [YYYY-MM-DD]

## Pre-Market Plan

**Date**: [YYYY-MM-DD]
**Day**: [Day of week]
**Market Conditions**: [S&P futures up/down X%, VIX: XX, sentiment: bullish / neutral / bearish]
**Major Events Today**: [FOMC, CPI, earnings, etc. — or "None"]

### Watchlist

| Ticker | Catalyst | Float | RVOL | Gain vs Prior Close | Pre-Market High | Plan |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

### Mental Check-In

- **Yesterday's result**: [Green / Red / Flat — $X P&L]
- **Current mindset**: [Calm / Cautious / Eager / Tired — one sentence]
- **Bias to watch for**: [e.g., "I want to make back yesterday's loss — stay disciplined"]
- **Max risk per trade today**: $[from Personal Rules in CLAUDE.md]
- **Daily max loss today**: $[from Personal Rules in CLAUDE.md]

---

## Trades

[No trades logged yet. Upload Webull data and run /log-trade to add trades.]

---

## Daily Recap

**Completed**: [HH:MM ET]
**Total P&L**: $[X]
**Trades Taken**: [X]
**Green Trades**: [X]
**Red Trades**: [X]
**Biggest Winner**: [Ticker — +$X — Setup Type]
**Biggest Loser**: [Ticker — -$X — what went wrong]

### What Went Well

[Specific behaviors or trades to reinforce]

### What Went Wrong / Mistakes

[Specific behaviors to correct — be honest]

### Rule Violations Today

[List each violation specifically, or "None — clean day"]

### Key Learning

[One sentence: the most important thing to take away from today]

### Tomorrow's Focus

[One sentence: what to prioritize or watch for tomorrow]
```

After creating the file, confirm the full path and remind the user:
- Fill in Watchlist and Mental Check-In before market open
- After the session, upload Webull trade data and run `/log-trade`
- Complete the Daily Recap before closing for the day
