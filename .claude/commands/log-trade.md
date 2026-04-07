# /log-trade — Parse Webull Data and Journal All Trades

Your task is to take the user's Webull trade export, parse it into logical trades for the target date, write them to the journal immediately, enrich them automatically, and only then ask the user to fill in the remaining gaps.

**The flow is: Parse → Write → Enrich → Ask. Never ask before writing.**

---

## Step 1: Locate or Create Today's Journal

Determine today's date (or the date the user specifies) and construct the path:
`Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Read the file. **If it does not exist, create it automatically** using the standard journal template below — do not stop and ask the user to run `/journal` first. If it exists, note any trades already logged so you don't duplicate them.

**Template for new journal file:**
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

### Mental Check-In

- **Yesterday's result**: [Green / Red / Flat — $X P&L]
- **Current mindset**: [Calm / Cautious / Eager / Tired — one sentence]
- **Bias to watch for**: [e.g., "I want to make back yesterday's loss — stay disciplined"]
- **Max risk per trade today**: $[from Personal Rules in CLAUDE.md]
- **Daily max loss today**: $[from Personal Rules in CLAUDE.md]

---

## Trades

[No trades logged yet.]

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

---

## Step 2: Accept the Webull CSV Data

Ask the user to paste the contents of their Webull Orders Records CSV, or read it if a file path is provided.

**The CSV format is:**
```
Name, Symbol, Side, Status, Filled, Total Qty, Price, Avg Price, Time-in-Force, Placed Time, Filled Time
```

**Key columns to use:**
| Column | What it means |
|---|---|
| `Symbol` | Ticker symbol |
| `Side` | `Buy` or `Sell` |
| `Status` | `Filled` or `Cancelled` — see parsing rules below |
| `Filled` | Actual shares filled on this execution — **this is the authoritative number** |
| `Avg Price` | Actual fill price (ignore the `Price` column which is the limit price) |
| `Filled Time` | Actual execution time in `MM/DD/YYYY HH:MM:SS EDT` format |

**Important parsing rules:**
- **INCLUDE** any row where `Filled` > 0, regardless of `Status` — a "Cancelled" order with `Filled = 3` means 3 shares actually executed before the cancel; those are real fills
- **SKIP** any row where `Filled` = 0 — these are orders that were cancelled before any shares were touched
- Use `Avg Price` as the execution price, not `Price` (which is just the limit price placed)
- Use `Filled Time` for the timestamp, not `Placed Time`; if `Filled Time` is blank on a partial-cancelled row, use `Placed Time` as an approximation and note it
- The file is sorted newest-first and accumulates across all time; filter to the target date before doing anything else

---

## Step 3: Filter to the Target Date

Determine which date to journal. Default: the most recent date present in the data. If the user specifies a date ("yesterday", "April 1st", "04/01/2026"), filter to that date.

Extract only the rows where `Filled Time` matches the target date (`MM/DD/YYYY`). Work only with these rows.

Confirm: "I found [X] filled executions for [date]. Parsing into trades..."

---

## Step 4: Reconstruct Logical Trades

Each row in the CSV is a single order execution. Group them into logical trades using this algorithm.

**Important context**: This trader is long-only. All trades are Buy to open, Sell to close. There are no short positions.

### Grouping Rules

**A logical "trade" is a complete round-trip: net position opens from 0 and returns to 0.**

For each ticker on the target date:
1. Sort all executions chronologically (oldest first by `Filled Time`)
2. Maintain a running **net share count**: `Buy` adds, `Sell` subtracts
3. When net share count returns to **0** → end of one trade
4. If net goes to 0 and a new `Buy` appears later → new separate trade (same ticker, different setup)
5. If the net never reaches 0 by the end of the data → flag as potentially open position

### Three Valid Trade Patterns

**Pattern A — Simple (1 buy, 1 sell)**
```
Buy 100 @ $5.00  → net: 100
Sell 100 @ $5.50 → net: 0  ← trade closed
```

**Pattern B — Scale in (multiple buys, 1 sell)**
```
Buy 100 @ $5.00  → net: 100
Buy 100 @ $5.10  → net: 200   ← adding to a winner
Sell 200 @ $5.40 → net: 0     ← full exit
```

**Pattern C — Partial exits (1 buy, multiple sells)**
This is the "sell 75% of current position" hotkey in action:
```
Buy 100 @ $5.00  → net: 100
Sell 75  @ $5.30 → net: 25    ← partial exit, locking profit
Sell 25  @ $5.60 → net: 0     ← runner exit
```

Combinations of B and C are also valid (scale in, then partial out).

### Averaging Down — Flag It

If a new `Buy` occurs **after the net position has already started declining via sells**, or if the **buy prices are progressively lower** within the same trade block, that is averaging down — a rule violation. Flag it explicitly:

> "⚠️ Averaging down detected on [TICKER]: bought [X] shares @ $[price] after position was already at a loss. This violates the no-averaging-down rule."

### Per-Trade Calculations

For each completed trade:
- **Entry price**: Weighted average of ALL Buy executions in the trade: `sum(shares × price) / total_buy_shares`
- **Exit price**: Weighted average of ALL Sell executions in the trade: `sum(shares × price) / total_sell_shares`
- **Shares**: Use total Buy shares as the position size
- **Entry time**: Timestamp of the FIRST Buy execution
- **Exit time**: Timestamp of the LAST Sell execution
- **Direction**: Always Long (Buy to open, Sell to close)
- **P&L**: `(Weighted Exit Price − Weighted Entry Price) × Total Shares`

### Example — CYCN on 04/01 (two separate trades)

Chronologically sorted:
```
07:10:30 Buy  1 @ 2.1997  → net: 1   ← Trade 1 opens
07:10:38 Sell 1 @ 2.1700  → net: 0   ← Trade 1 closes | P&L: -$0.03
07:15:17 Buy  1 @ 2.5600  → net: 1   ← Trade 2 opens
07:15:29 Sell 1 @ 2.6411  → net: 0   ← Trade 2 closes | P&L: +$0.08
... (gap) ...
08:18:32 Buy  1 @ 4.0300  → net: 1   ← Trade 3 opens
08:20:00 Buy  1 @ 4.0100  → net: 2
08:20:15 Sell 2 @ 3.8802  → net: 0   ← Trade 3 closes | P&L: -$0.29
```

Each time net returns to 0 = a new trade entry in the journal.

---

## Step 5: Present the Parsed Trades

Show the user a clean summary of what was found:

```
Trades found for [DATE]:

Trade 1: $[TICKER] — Long — [X] shares
  Entry: $X.XX (avg) at [HH:MM ET]
  Exit:  $X.XX (avg) at [HH:MM ET]
  Raw P&L: [+/-$X.XX]
  Executions: [X buys, X sells]

Trade 2: ...
```

Then ask: "Does this look right? Any corrections before I write them?"

Handle any corrections, then proceed immediately to Step 6.

---

## Step 6: Write All Trades to the Journal — With Unknowns

**Write all trades now, before asking the user any questions.**

For each trade, write a complete entry using:
- All fields calculable from the CSV: Date, Time, Direction, Entry Price, Exit Price, P&L, Shares
- Auto-calculated fields using the **$0.25 default stop**: Stop Price, Target Price, Risk per share, Max Risk ($), R-Multiple
- `Unknown` for all fields the CSV cannot provide: Setup Type, Catalyst, Float, RVOL, Gain vs Prior Close, Gain vs Open, Market Condition, MACD at Entry, EMA Resistance, Halt Count, Execution Grade, Rules Followed, Rules Violated, Screenshot, Notes
- Emotional State: use the user's session-level comment if provided (e.g., "Calm" if they said "good mental state overall"), otherwise `Unknown`

**Default stop rule**: Stop Price = Entry Price − $0.25. Note it as "(default $0.25)". If the user later provides a different stop, update it.

Find the `## Trades` section in the journal file. Replace the placeholder or append after existing entries. Use this exact format:

```markdown
## Trade: [TICKER] — [HH:MM ET] — Unknown

| Field | Value |
|---|---|
| Date | [YYYY-MM-DD] |
| Time | [HH:MM ET] |
| Direction | Long |
| Setup Type | Unknown |
| Catalyst | Unknown |
| Float | Unknown |
| RVOL | Unknown |
| Gain vs Prior Close | Unknown |
| Gain vs Open | Unknown |
| Market Condition | Unknown |
| Entry Price | $[X.XX] |
| Stop Price | $[X.XX] (default $0.25) |
| Target Price | $[X.XX] |
| Risk (per share) | $[X.XX] |
| Shares | [X] |
| Max Risk ($) | $[X.XX] |
| Exit Price | $[X.XX] |
| P&L | [+/-$X.XX] |
| R-Multiple | [+/-X.X]r |
| MACD at Entry | Unknown |
| EMA Resistance | Unknown |
| Halt Count | Unknown |
| Execution Grade | Unknown |
| Rules Followed | Unknown |
| Rules Violated | Unknown |
| Emotional State | [Calm / Unknown] |
| Screenshot | pending |
| Notes | |
```

Confirm: "Wrote [X] trades to [file path]. Running enrich script..."

---

## Step 7: Run the Enrich Script

Immediately after writing, run:

```
cd Trading/tools
python enrich_journals.py [YYYY-MM-DD]
```

Use the specific date that was just journaled. Report the output: how many fields were filled and for which tickers. This auto-populates Float, Catalyst, RVOL, Gain vs Prior Close, Gain vs Open, and Market Condition.

If the script errors or returns 0 fields updated, note it and proceed without blocking.

---

## Step 8: Ask for Remaining Gaps — One Consolidated Batch

After enrichment, scan the journal for fields still showing `Unknown`. Present a single consolidated request — **not a per-trade questionnaire**. Group by ticker where the same answer applies to multiple trades.

Show the user a table of what's still needed:

```
Still needed after enrichment:

SKYQ (9 trades, 07:48–13:45):
  → Setup type, MACD at entry, EMA resistance, halt count, screenshot/notes
  → Note: if the same answer applies to multiple SKYQ trades, say so once (e.g., "all pre-market: MACD positive, no EMA, 0 halts")

TMDE @ 10:17:
  → Setup type, MACD at entry, EMA resistance, halt count, screenshot/notes

SKIL @ 16:18:
  → Setup type, MACD at entry, EMA resistance, halt count, screenshot/notes

Also: stop price override? Default $0.25 below entry was used for all trades. Override any?
```

Accept approximate, grouped, or partial answers. For anything unanswered, keep `Unknown`.

---

## Step 9: Update Trades and Finalize

Apply the user's answers to the correct entries in the journal. Then for each trade:

**Rule Violation Check** — cross-check against the methodology:

| Check | Flag If... |
|---|---|
| Catalyst required | No catalyst present or "not sure" |
| No averaging down | Multiple buys where prices are progressively lower — auto-detected from CSV |
| Scale-in vs averaging down | Progressively higher prices = valid scale-in. Progressively lower = averaging down. Name the difference clearly. |
| Stop defined | User said "none" for stop (hard violation) |
| No chasing | Entry significantly above the key setup level |
| No revenge trading | Emotional state is "Revenge" |
| EMA resistance | EMA resistance noted but trade entered anyway |
| Halt protocol | Trade entered on 3rd+ halt |

**Time of day is never flagged as a rule violation.** The trader is developing their session window and is intentionally open to trading any hours. Time distribution is tracked in `/analyze` and `/coach` for data purposes only — it is not a compliance item here.

**Assign Execution Grade:**

| Grade | Criteria |
|---|---|
| A | Clean setup, proper entry, MACD confirmed, stop defined, no EMA resistance, disciplined exit, no violations |
| B | Good setup with one minor issue — slight timing, small sizing error, overall disciplined |
| C | Marginal setup, slightly chased, emotional exit, or EMA resistance present but traded anyway |
| D | Rules violated — no catalyst, averaged down, FOMO, revenge trade, no stop, or 3rd halt chase |

Update Rules Followed, Rules Violated, and Execution Grade in each trade entry.

---

## Step 10: Session Summary

```
Session: [Date]
Trades logged: [X] ([X] green, [X] red)
Total P&L: [+/-$X.XX]
Average R: [X.Xr]
Rule violations: [X across Y trades — list them] or "None — clean session"
```

If violations exist, name them explicitly and reference the specific rule from the methodology.

Remind the user to complete the **Daily Recap** section in the journal before closing for the day.

---

## Edge Cases

**Unresolved open position** (net shares ≠ 0 at end of data): Tell the user: "It looks like [TICKER] may still have an open position — [X] shares net long. Did you close this? If so, paste the missing rows."

**Interleaved tickers**: If CYCN and RENX rows alternate in time, group each ticker independently. Interleaving is normal in fast pre-market sessions.

**Same ticker, multiple trade blocks**: CYCN may appear 7:15–7:17 (trade 1 closed) and again 8:18–8:51 (trade 2). Treat as two separate journal entries since position closed and re-opened.

**Partial-fill cancels**: If a row shows `Status = Cancelled` but `Filled > 0`, those shares executed before the cancel. Include them in the trade reconstruction with their `Avg Price` and `Filled` count. Mention to the user when this happens: "Note: [X] of your [TICKER] shares came from a partially-filled cancelled order — included in the trade calculation."
