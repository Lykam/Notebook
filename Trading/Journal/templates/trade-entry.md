# Trade Entry Template

This is the reference template for a single trade entry block. The `/log-trade` command fills this in automatically from your Webull data + guided Q&A. Use this as a reference if you ever need to create an entry manually.

---

## Trade: [TICKER] — [HH:MM ET] — [Setup Type]

| Field | Value |
|---|---|
| Date | YYYY-MM-DD |
| Time | HH:MM ET |
| Direction | Long / Short |
| Setup Type | Bull Flag / ABCD / Flat Top Breakout / Half Dollar / Month Candle / Parabolic / VWAP Break / New HOD Curl / Other |
| Catalyst | [Description of the news/catalyst] |
| Float | [X]M shares |
| RVOL | [X]x |
| Gain vs Prior Close | [X]% |
| Gain vs Open | [X]% |
| Market Condition | Hot / Cold / Choppy |
| Entry Price | $X.XX |
| Stop Price | $X.XX |
| Target Price | $X.XX |
| Risk (per share) | $X.XX |
| Shares | X,XXX |
| Max Risk ($) | $XXX |
| Exit Price | $X.XX |
| P&L | +$XXX / -$XXX |
| R-Multiple | +X.Xr / -X.Xr |
| MACD at Entry | Positive / Negative / Flat |
| EMA Resistance | None / [which EMA] |
| Halt Count | 0 / 1 / 2 / 3+ |
| Execution Grade | A / B / C / D |
| Rules Followed | Yes / Partial / No |
| Rules Violated | [List each violation, or "None"] |
| Emotional State | Calm / Anxious / FOMO / Revenge / Confident / Hesitant |
| Screenshot | [filename.png or "pending"] |
| Notes | [Free-form notes about the trade] |

---

## Execution Grade Rubric

| Grade | Criteria |
|---|---|
| A | Clean setup, proper entry at key level, stop defined before entry, exited with discipline, rules followed |
| B | Good setup with a minor issue — slight timing off, small sizing error, but overall disciplined |
| C | Marginal setup, slightly chased entry, emotional exit (panic sell or greedy hold), or hesitation at entry |
| D | Rules violated — no catalyst, averaged down, FOMO entry, revenge trade, or ignored stop |

---

## Calculation Reference

### R-Multiple
```
R-Multiple = P&L ÷ Max Risk

Examples:
  Max Risk = $100, P&L = +$200  →  +2.0r  (perfect 2:1 target hit)
  Max Risk = $100, P&L = +$100  →  +1.0r  (1R — should take partial here)
  Max Risk = $100, P&L = -$100  →  -1.0r  (full stop out)
  Max Risk = $100, P&L = -$50   →  -0.5r  (early exit before stop)
```

### Position Sizing
```
Shares = Max Risk ($) ÷ Risk Per Share

Risk Per Share = Entry Price − Stop Price

Example:
  Max Risk = $100
  Entry = $5.00, Stop = $4.75
  Risk Per Share = $0.25
  Shares = $100 ÷ $0.25 = 400 shares
```

### Target Price (2:1 minimum)
```
Target Price = Entry Price + (Risk Per Share × 2)

Example:
  Entry = $5.00, Risk Per Share = $0.25
  Target = $5.00 + ($0.25 × 2) = $5.50
```
