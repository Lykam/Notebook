# /log-trade — Parse Webull Data and Journal All Trades

Your task is to take the user's Webull trade export, parse it into logical trades for the target date, and guide the user through filling in the journal fields that Webull doesn't capture — then write all completed trade entries to the journal file.

---

## Step 1: Locate Today's Journal

Determine today's date (or the date the user specifies) and construct the path:
`Trading/Journal/YYYY/Q[N]/YYYY-MM-DD.md`

Read the file. If it does not exist, tell the user to run `/journal` first to create today's entry. If it exists, note any trades already logged so you don't duplicate them.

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

Before asking any questions, show the user a clean summary of what was found:

```
Trades found for [DATE]:

Trade 1: $[TICKER] — [Long/Short] — [X] shares
  Entry: $X.XX (avg) at [HH:MM ET]
  Exit:  $X.XX (avg) at [HH:MM ET]
  Raw P&L: [+/-$X.XX]
  Executions: [X buys, X sells]

Trade 2: ...
```

Then ask: "Does this look right? Any corrections before we journal them?"

Handle any corrections, then proceed trade by trade.

---

## Step 6: Journal Each Trade — Guided Q&A

Work through each trade one at a time. Ask all supplementary questions in one block per trade to keep it efficient. Webull does not capture these fields:

```
Trade [N]: $[TICKER] ([Long/Short], [X] shares, entry [HH:MM ET])
Raw P&L from data: [+/-$X.XX]

Please answer:

1. Stop price: What was your planned stop when you entered? (e.g., $4.75)
2. Setup type: Bull Flag / ABCD / Flat Top Breakout / Half Dollar / Month Candle / Parabolic / VWAP Break / New HOD Curl / Other?
3. Catalyst: What was the news? (one sentence)
4. Float: Approximate float in millions? (e.g., "8M")
5. RVOL: Approximate relative volume at entry? (e.g., "12x")
6. Gain vs Prior Close: How much had the stock moved from yesterday's close by the time you were watching it? (e.g., "+45%" — overnight + pre-market move)
6b. Gain vs Open: How much had the stock already moved from today's open by your entry? (e.g., "+12%" — intraday extension at entry time)
7. Market condition: Hot / Cold / Choppy?
8. MACD at entry: Positive / Negative / Flat?
9. EMA resistance: Were any major EMAs (9/20/50/200) nearby as resistance? (e.g., "None" or "50 EMA")
10. Halt count: How many halts did this stock have? (0 / 1 / 2 / 3+)
11. Emotional state: Calm / Anxious / FOMO / Revenge / Confident / Hesitant?
12. Rules followed: Yes / Partial / No — if Partial or No, which rules were violated?
13. Screenshot: Filename if saved, or "pending" / "none"
14. Notes: Anything else about this trade?
```

Accept approximate answers — "(approx)" will be noted in the field. If the user cannot remember something, fill with "Unknown" and move on.

---

## Step 7: Auto-Calculate Remaining Fields

With stop price provided, calculate:

- **Risk per share** = Entry Price − Stop Price (for Long)
- **Max Risk ($)** = Risk per share × Total Shares
- **R-Multiple** = P&L ÷ Max Risk (round to 1 decimal, e.g., +2.3r or -1.0r)
- **Target Price** = Entry + (Risk per share × 2) — the 2:1 reference level

If no stop price is given, set R-Multiple to "N/A — no stop defined" and flag as a rule violation.

---

## Step 8: Rule Violation Check

Cross-check each trade against the methodology in CLAUDE.md:

| Check | Flag If... |
|---|---|
| Catalyst required | No catalyst mentioned or "not sure" |
| No averaging down | Multiple buys detected where prices are progressively lower (buying a falling position) — auto-detected from CSV data; confirm with user |
| Scale-in vs averaging down | Multiple buys at progressively HIGHER prices = valid scale-in to a winner. Multiple buys at progressively LOWER prices = averaging down into a loser. Call out the difference clearly. |
| Stop defined | User did not have a stop price in mind |
| No chasing | Entry significantly above the key setup level |
| Time discipline | Trade entered after 11:00 ET at full size |
| No revenge trading | Emotional state is "Revenge" |
| EMA resistance | EMA resistance noted but trade entered anyway |
| Halt protocol | Trade entered on 3rd+ halt |
| Late-day trading | Trade entered after 3:00 PM ET |

List violations found → goes into "Rules Violated" field.

---

## Step 9: Assign Execution Grade

| Grade | Criteria |
|---|---|
| A | Clean setup, proper entry, MACD confirmed, stop defined, no EMA resistance, disciplined exit, no violations |
| B | Good setup with one minor issue — slight timing, small sizing error, overall disciplined |
| C | Marginal setup, slightly chased, emotional exit, or EMA resistance present but traded anyway |
| D | Rules violated — no catalyst, averaged down, FOMO, revenge trade, no stop, or 3rd halt chase |

---

## Step 10: Write All Trade Entries to the Journal

Find the `## Trades` section in the journal file. Replace the placeholder or append after existing entries. Use this exact format:

```markdown
## Trade: [TICKER] — [HH:MM ET] — [Setup Type]

| Field | Value |
|---|---|
| Date | [YYYY-MM-DD] |
| Time | [HH:MM ET] |
| Direction | [Long / Short] |
| Setup Type | [type] |
| Catalyst | [description] |
| Float | [X]M shares |
| RVOL | [X]x |
| Gain vs Prior Close | [X]% |
| Gain vs Open | [X]% |
| Market Condition | [Hot / Cold / Choppy] |
| Entry Price | $[X.XX] |
| Stop Price | $[X.XX] |
| Target Price | $[X.XX] |
| Risk (per share) | $[X.XX] |
| Shares | [X] |
| Max Risk ($) | $[X.XX] |
| Exit Price | $[X.XX] |
| P&L | [+/-$X.XX] |
| R-Multiple | [+/-X.X]r |
| MACD at Entry | [Positive / Negative / Flat] |
| EMA Resistance | [None / which EMA] |
| Halt Count | [0 / 1 / 2 / 3+] |
| Execution Grade | [A / B / C / D] |
| Rules Followed | [Yes / Partial / No] |
| Rules Violated | [list or "None"] |
| Emotional State | [state] |
| Screenshot | [filename or "pending"] |
| Notes | [notes] |
```

Write all trades, confirm: "Logged [X] trades to [file path]."

---

## Step 11: Session Summary

After logging all trades:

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

## Step 12: Auto-Enrich the Journal

After writing all trades, run the enrichment script to auto-fill `Float`, `Catalyst`, `Gain vs Prior Close`, `Gain vs Open`, `RVOL`, and `Market Condition` for any fields left as `Unknown`:

```
cd Trading/tools
python enrich_journals.py [YYYY-MM-DD]
```

Use the specific date that was just journaled (not all files). Report the output to the user — how many fields were filled and for which tickers. If the script errors or returns 0 fields updated, note it but don't block the user; they can run it manually.

---

## Edge Cases

**Unresolved open position** (net shares ≠ 0 at end of data): Tell the user: "It looks like [TICKER] may still have an open position — [X] shares net long/short. Did you close this? If so, paste the missing rows."

**Interleaved tickers**: If CYCN and RENX rows alternate in time, group each ticker independently. Interleaving is normal in fast pre-market sessions.

**Same ticker, multiple trade blocks**: CYCN may appear 7:15–7:17 (trade 1 closed) and again 8:18–8:51 (trade 2). Treat as two separate journal entries since position closed and re-opened.

**After-hours trades**: Flag any trades with `Filled Time` after 4:00 PM ET — note them as post-market and ask if they should be journaled separately or as continuation of the same day.

**Partial-fill cancels**: If a row shows `Status = Cancelled` but `Filled > 0`, those shares executed before the cancel. Include them in the trade reconstruction with their `Avg Price` and `Filled` count. This is common when you cancel a limit order mid-fill or use a bracket that partially executes. Mention to the user when this happens: "Note: [X] of your [TICKER] shares came from a partially-filled cancelled order — included in the trade calculation."
