# Trading Playbook — Momentum / Ross Cameron Style

> This is my living methodology document. I update it as I refine my approach. The agents in this system use CLAUDE.md as their working reference; this document is the long-form version with full rationale for each rule.

**Last Updated**: [DATE]
**Account Size**: $[USER TO FILL IN]
**Max Risk Per Trade**: $[USER TO FILL IN]
**Daily Max Loss**: $[USER TO FILL IN]

---

## Section 1: The Philosophy

### Why Momentum Trading Works

Small-cap stocks move on catalysts. When a company announces news the market did not expect — FDA approval, a major contract, a short squeeze trigger — the stock can move 50–200% in minutes. The momentum trader's edge is:

1. Identifying the right stock early (scanner + catalyst analysis)
2. Waiting for a clean, defined setup before entering
3. Riding the momentum with strict risk management
4. Exiting before the move exhausts itself

### Why Most Traders Lose

The reasons momentum traders fail are well-documented and consistent:
- They FOMO in after the move is already extended
- They average down into losing positions
- They hold through reversals hoping for recovery
- They revenge trade after losses, compounding the damage
- They trade in choppy conditions with no catalyst and no edge

Every rule in this playbook addresses one of these failure modes directly.

---

## Section 2: Stock Selection — The Scanner Criteria

### Scanner
**Day Trade Dash** (Warrior Trading) — this is the only scanner used. It surfaces stocks with high RVOL and news catalysts in real-time, both pre-market and at the open.

### Must-Have Criteria (all required before considering a trade)

- [ ] Clear catalyst in the last 24 hours (news, not speculation)
- [ ] Gaining significantly vs prior close (gapping up pre-market, ideally 10%+)
- [ ] Track how much it has extended from today's open by entry time (Gain vs Open) — earlier entry = less extended = better R
- [ ] RVOL elevated vs. 30-day average at that time of day (5x+ preferred)

### Strong-to-Have Criteria (prefer all of these)

- Float under 20M shares (under 10M is ideal)
- Gain vs prior close of 10%+ (overnight + pre-market move)
- Gain vs open at entry: ideally entering early in the intraday move, not chasing extended
- RVOL of 5x or higher
- Price under $20 (best range: $1–$10 for percentage move potential)
- Pre-market volume building from 7:00 AM ET onward

### Float Flexibility
Float is a spectrum, not a hard cutoff:
- **Under 10M**: Ideal. Can move 50-200%+ on strong catalyst.
- **10M–20M**: Strong preferred range. Still very playable.
- **20M–100M**: Acceptable if the stock is moving cleanly and with controlled momentum. Requires proportionally stronger catalyst. The trade may be slower and more methodical.
- **Over 100M**: Avoid. Too much supply to generate the kind of move the methodology depends on.

### Disqualifying Criteria (avoid if any of these are present)

- No catalyst, or catalyst is weak (product update, routine press release)
- Float over 100M shares
- Stock already up 100%+ in pre-market with no consolidation and no clean setup forming — the move may be over
- Spread wider than what's reasonable for the price level
- Stock has a history of pump-and-dump behavior with no follow-through

---

## Section 3: Catalyst Hierarchy

Not all catalysts are equal. Rank what you're trading by tier:

| Tier | Catalyst Type | Example |
|---|---|---|
| 1 — Strongest | FDA approval or Phase 3 clinical data | Drug trial success |
| 1 | Merger or acquisition announcement | Company being bought out at premium |
| 2 | Government contract award | Department of Defense contract |
| 2 | Major earnings surprise (revenue 20%+ beat) | Revenue 3x analyst estimates |
| 3 | Licensing deal or major partnership | Pharma licensing agreement |
| 3 | Positive analyst initiation with Strong Buy | Major firm initiates coverage |
| 4 | CEO change, strategic restructuring | New leadership, turnaround announcement |
| 4 | Share buyback announcement | Reduces float, bullish signal |
| 5 — Weakest | Product launch or feature update | New software version |
| 5 | Industry conference presentation | Press release about attending a show |

**Rule**: Trade Tier 1–3 catalysts. Tier 4–5 catalysts require exceptional float/RVOL to be worth considering. If you're not sure of the tier, assume it's weaker than it looks.

---

## Section 3B: Timeframes and Chart Stack

Trading decisions use multiple timeframes together:

| Timeframe | Role |
|---|---|
| 10-second | Precise entry timing — micropullback identification within a single 1-minute candle |
| 1-minute | Primary setup chart — where setups are identified, managed, and exited |
| 5-minute | Broader trend context — is the current move part of a larger uptrend or fading? |
| Daily | Overall stock health — is this a trending stock or a falling knife? |
| Daily 200 EMA | Major macro level — stocks below the 200 EMA are in long-term downtrends; require much stronger catalyst |

### How to Use the 10-Second Chart
Ross trades micropullbacks — small pauses or dips within a single 1-minute candle. On the 10-second chart, this appears as a brief consolidation or shallow pullback before continuation. The entry is inside what looks like one green candle on the 1-minute, giving a tighter stop and better R.

---

## Section 4: Setup Playbook

### Setup 1: Bull Flag

**What it looks like**: A strong impulse move up (the flagpole) on high volume, followed by a tight consolidation (the flag) on declining volume, then a breakout above the flag.

**Entry**: Break above the high of the flag (the flag top).

**Stop**: Below the low of the flag (the flag bottom).

**Target**: Measured move — add the flagpole length to the breakout point.

**Signs of a valid bull flag**:
- Volume noticeably dries up during the flag (consolidation on low volume = good)
- Candles are small and overlapping — tight price range
- Price holds above the 9 EMA on the 1-minute chart
- Consolidation takes 3–10 candles before breaking

**Signs a bull flag is failing**:
- Volume stays elevated during consolidation (distribution, not rest)
- Price keeps making lower lows within the flag
- Multiple failed attempts to break the flag top
- Flag takes too long to form (>15 minutes on a 1-min chart) — momentum is fading

---

### Setup 2: ABCD Pattern

**What it looks like**: A four-leg structure. A = first impulse high, B = pullback low, C = second push to approximately the same level as A (or slightly higher), D = breakout above C to new high.

**Entry**: Break above C (the second high / resistance level).

**Stop**: Below B (the pullback low between C and A).

**Target**: D = C + (A − B). Measured move from the breakout at C.

**Key requirement**: C must hold above the original A breakout point. If C is below A, the pattern structure is broken — do not trade it.

**Why it works**: Each A, B, C leg shakes out weak holders. By the time D breaks, the remaining holders are committed, and shorts who sold the A–B pullback are being squeezed again.

---

### Setup 3: Flat Top Breakout

**What it looks like**: The stock tests the same resistance level two or more times, failing to break through each time, then breaks above with volume.

**Entry**: Break above the flat top resistance level.

**Stop**: Below the most recent candle low before the breakout.

**Target**: Measured move based on the height of the base below the resistance.

**Signs of a valid flat top**:
- At least 2 tests of the same price level (within a few cents)
- Volume is contracting or building with each test
- When the actual break occurs, volume surges — that's the confirmation

**Why it works**: Multiple failed tests create a known level where sellers are positioned. When that level breaks, sellers are wrong and buyers take control rapidly.

---

### Setup 4: Half Dollar / Whole Dollar Breakout

**What it looks like**: The stock approaches a psychologically significant price level — a half dollar ($X.50) or whole dollar ($X.00 or $X.00) — and breaks through it with volume.

**Market condition**: Works best in **hot markets** when overall momentum is elevated and stocks are making large moves.

**Entry**: Break above the half/whole dollar level.

**Stop**: Below the candle low immediately before the break.

**Target**: Next half/whole dollar level above.

**Why it works**: Retail traders and algorithms cluster limit orders at round numbers. When a stock approaches $5.00 or $5.50, there's significant resistance from sellers positioned there. A break through these levels forces those sellers to cover and pulls in buyers, accelerating the move.

---

### Setup 5: Month Candle Resistance Breakout

**What it looks like**: The stock approaches the high of a prior monthly candle — a significant resistance level visible on the daily or monthly chart — and breaks through it.

**Market condition**: Works best in **cold markets** where momentum is lower and setups need to be more structurally significant.

**Entry**: Break above the prior monthly candle high.

**Stop**: Below the daily candle low on the breakout day, or below the level that was broken.

**Target**: Next monthly candle high above, or measured move.

**Why it works**: Monthly candle highs represent points where sellers overwhelmed buyers over a full month. These are major supply zones. When a catalyst is strong enough to push through, it traps a large number of sellers and creates significant buying pressure.

---

### Setup 6: Parabolic Momentum

**What it looks like**: A stock making an extended, near-vertical move — seemingly "too extended" — but still tradeable when approached correctly.

**This is NOT a raw chase.** Two valid entries on a parabolic:
1. **Pullback entry**: The stock makes a parabolic move, then pulls back to a support level (prior candle high, VWAP, EMA). Enter on the reclaim of that level.
2. **Resistance anticipation**: Identify the next key resistance level above (prior high, half dollar, etc.) and position ahead of the break, with a stop below the current consolidation.

**Entry**: On reclaim of support after pullback, or on break of anticipated resistance.

**Stop**: Below the pullback low or consolidation low.

**Target**: Next resistance level above; measure the prior leg to estimate.

**Why it works**: Strong momentum stocks often make their biggest moves in multiple waves. The skill is identifying where a parabolic move is likely to pause and what the re-entry looks like.

---

### Setup 7: VWAP Break

**What it looks like**: The stock breaks above (bullish) or below (bearish) the VWAP (Volume Weighted Average Price) with a volume surge.

**Entry**: On the confirmed break and hold of VWAP. Look for a candle that closes above VWAP, then enters on the first pullback to VWAP that holds (VWAP reclaim).

**Stop**: Below the VWAP level at time of entry (if it breaks back below, thesis is wrong).

**Target**: HOD or next key resistance level.

**Why it works**: VWAP represents the average price paid by all traders that day. Institutions use it as a benchmark. Stocks trading above VWAP are in "institutional buy" territory; below is "institutional sell." A clean reclaim signals a shift in intraday control.

---

### Setup 8: New HOD Curl

**What it looks like**: The stock has made a high of day (HOD), pulled back and consolidated tightly (the curl), then shows signs of rotating back toward that prior high. The entry is on the curl — the resumption of momentum toward HOD — not after HOD is already broken.

**Entry**: As the stock begins rotating back up from the curl consolidation, anticipating the re-test and break of prior HOD. Can use the 10-second chart for precise entry.

**Stop**: Below the low of the curl consolidation.

**Target**: Break of prior HOD, then extension above.

**Why it works**: Similar to FCMNH but focuses on the curling price action before the break rather than the break itself. Gives a better entry price and tighter stop at the cost of being early — you need the curl to hold.

---

## Section 4B: Technical Confirmation Requirements

Every entry needs technical confirmation beyond just the setup forming. These are filters — if they're not aligned, the setup grade drops.

### MACD
- **Required at entry**: MACD histogram positive and ideally increasing on the 1-minute chart
- A negative or decreasing MACD during an entry attempt is a warning sign — the setup may be losing momentum before the break
- MACD crossing from negative to positive is itself a potential entry signal when combined with a setup

### Volume
- **Required at entry**: Volume on the breakout candle must be noticeably higher than the consolidation candles
- Dry volume on consolidation = good (sellers are not active)
- Expanding volume on the break = good (buyers are committing)
- If the break happens on thin volume, it is more likely to fail — take smaller size or wait for confirmation

### EMA Stack (1-Minute Chart: 9, 20, 50, 200)
- Check all four EMAs before entry
- **Price above EMAs**: Bullish — EMAs are support, not resistance
- **Price approaching an EMA from below**: This EMA is now resistance. Entering into resistance is a lower-probability trade
- **Key rule**: Do not enter a long trade when the stock is running directly into a major EMA (especially the 50 or 200 on the 1-minute). Either wait for the EMA to be broken cleanly, or pass on the trade
- **EMA curl**: When all EMAs are stacked (9 > 20 > 50 > 200 on the 1-min) and price is above all of them, this is the strongest technical environment

### Daily 200 EMA
- A stock trading below its daily 200 EMA is in a long-term downtrend
- These can still have explosive intraday moves on catalyst, but they fade faster and are riskier to hold
- Require a Tier 1–2 catalyst to trade a stock below the daily 200 EMA

### Halt Count
- **0–1 halts**: Trade normally
- **2 halts**: Continue with smaller size, increasing caution
- **3+ halts**: Avoid new entries; if already in, watch for exit on the resume

---

## Section 5: Entry Execution

### Order Types

- **Use**: Limit orders placed slightly above the break level (e.g., if the break is at $5.00, place a limit at $5.03–$5.05)
- **Why**: Protects from getting filled at a terrible price on a fast-moving stock
- **Never**: Market orders on small-cap stocks — the spread will eat the trade

### Micropullback Entries (10-Second Chart)

Ross enters micropullbacks — small pauses or shallow dips within a single developing 1-minute candle. On the 1-minute chart, this looks like one large green candle. On the 10-second chart, it shows a brief 1–3 bar pause or dip before continuation.

**Why use it**: Tighter stop (below the 10-second pullback low rather than the full 1-minute candle low), better R-multiple, earlier positioning before the 1-minute candle close triggers everyone else's entry.

**Risk**: Being early. If the pullback continues into a real reversal, the stop is hit faster. Use the 10-second chart for entry timing, the 1-minute chart for setup confirmation.

### The 7-Question Pre-Entry Checklist

Before clicking buy, all 7 must be YES:

1. Is the setup type clearly identified?
2. Is the entry level clearly defined (the exact price that triggers my entry)?
3. Is the stop level clearly defined (the exact price that exits my trade)?
4. Have I calculated my share size based on my max risk?
5. Is this trade within my max risk per trade limit?
6. Is the catalyst still valid? (No contradictory news since the pre-market scan?)
7. Is MACD positive and volume increasing? Are there any EMA resistance levels directly above?

If any answer is NO: do not trade.

### The Anti-FOMO Rule

If I am asking myself "should I chase this?" — the answer is no. The moment I feel urgency to enter above the setup level, the trade has passed me. I wait for the next consolidation. There will always be another trade.

---

## Section 6: Stop Loss Management

### Stop Placement

- **Bull Flag**: Below the flag low (lowest point of the consolidation)
- **ABCD**: Below the B point (the pullback low)
- **Flat Top**: Below the most recent test of the flat top
- **FCMNH**: Below the low of the FCMNH candle

Never place a fixed dollar stop that ignores the chart structure. The chart tells me where the trade is wrong — the stop honors that.

### Stop Discipline

Once the stop is set, it does not move against the trade. Period.

The only direction a stop moves is **toward the trade** (trailing stop as the stock moves in my favor). I move it to break-even once the trade hits 1R. I trail it further as the stock extends.

If the stock hits my stop: I exit. All shares. Immediately. I do not wait to see if it recovers. The stop was placed for a reason — if that level breaks, my thesis is wrong.

### The Cost of Moving Stops

Every time I move a stop lower to "give it more room," I am increasing my risk beyond what I planned. This is exactly how small losses ($100) become large losses ($400). The original stop was placed based on the chart. Overriding it is overriding the trade plan. Don't do it.

---

## Section 7: Position Sizing

### The Formula

```
Shares = Max Risk Dollar Amount ÷ (Entry Price − Stop Price)
```

**Example**: Max risk = $100, Entry = $5.00, Stop = $4.75
Shares = $100 ÷ $0.25 = 400 shares

### Sizing Down Rules

Apply these multipliers to normal share size:

| Condition | Size Multiplier |
|---|---|
| Cold market (low volume, few runners) | 50% |
| Choppy market (no clean setups, stocks reversing) | 25% or stand aside |
| After 2 consecutive losses today | 50% |
| After hitting 50% of daily max loss | 50% |
| 10:30–11:00 ET | 50% |
| After 11:00 ET | 25% (or stand aside) |
| After 3 consecutive red days | 50% until first green day |
| Stock on 2nd halt | 50% |
| Stock on 3rd halt | Stand aside |

---

## Section 8: Trade Management

### The Exit Plan (Set Before Entry)

1. **Partial exit**: Take 50% of shares off at 1R profit
2. **Stop move**: Move stop to break-even once 1R is hit
3. **Trail remaining**: Trail the stop behind each new consolidation
4. **Full exit trigger**: 2R hit and stock showing weakness, OR clear reversal signal (2+ red candles with volume, shooting star, or break below support)

### Early Exit Signals (Before Stop or Target)

Exit early if:
- Volume spikes against the direction (unusual selling pressure appearing)
- A large reversal candle forms (shooting star, bearish engulfing)
- Spread widens significantly (market makers backing away — liquidity drying)
- The stock is halted for news (exit immediately on resume if confused)
- I am anxious and second-guessing the trade — that is a reliable signal something is off

### Never Do

- Add to a losing position (averaging down)
- Hold through a trading halt on a small cap
- Let a 2R winner turn into a loser without taking any partial
- Hold past the point where I would re-enter if starting fresh

---

## Section 9: Risk and Loss Management

### Daily Max Loss

Once the daily max loss limit is hit, trading stops. No exceptions. No "one more trade to make it back."

**Protocol when daily max loss is hit**:
1. Close all open positions
2. Close all trading platforms
3. Write the daily journal entry — what happened, honestly
4. Do not open the platform again until the next trading day

### The 3-Red-Day Rule

After 3 consecutive losing days:
1. Do not trade on day 4
2. Run `/coach` on those 3 days — find the common thread
3. Identify the specific mistake driving the losses
4. Return on day 5 with 50% size until the first green day

### Psychological Recovery Protocol

After a significant single-trade loss:
1. Do not trade again for the rest of that session
2. Write a journal entry explaining what happened, without excuses
3. Run `/coach` for objective analysis
4. Return the next day with normal-but-cautious size

---

## Section 10: Personal Rules and Customization

> **This section is mine to update.** The rules above are the Ross Cameron foundation. These are my specific adjustments based on my circumstances, strengths, and weaknesses.

### My Risk Parameters
```
Max risk per trade:  $[USER TO FILL IN]
Daily max loss:      $[USER TO FILL IN]
Account size:        $[USER TO FILL IN]
Max shares:          [USER TO FILL IN]
```

### Setups I Will Not Trade
- [USER TO FILL IN — e.g., "No FDA binary event plays"]
- [USER TO FILL IN — e.g., "No pre-market entries, only confirmed open setups"]

### My Specific Time Rules
- [USER TO FILL IN — e.g., "I must be flat by 10:00 ET due to work schedule"]

### Scanners and Resources I Use
- [USER TO FILL IN — e.g., "Warrior Trading scanner, Stock.watch, Benzinga for news"]

### Tickers I Watch / Avoid
- **Prefer**: [USER TO FILL IN]
- **Avoid**: [USER TO FILL IN]

### My Current Biggest Weakness
- [USER TO FILL IN — e.g., "I tend to FOMO in after missing the first move — working on patience"]

---

## Section 10B: Time-of-Day Framework

### Current Approach
No hard time cutoff is enforced right now. The window is open across all sessions while building consistency and tracking what works. Pre-market is the primary focus — most setups and most volume are concentrated there.

### Target Framework (Ross Cameron Standard)
The goal is to progressively narrow toward this window as the data and discipline support it:

| Window | Activity | Size |
|---|---|---|
| 7:00–9:30 ET (pre-market) | **Primary window** — scan Day Trade Dash, watch gappers form setups, trade pre-market momentum | Full size |
| 9:30–10:00 ET (open) | Market open — continuation setups, new runners | Full size |
| 10:00–10:30 ET | Still active — clean setups only | Full if very strong |
| 10:30–11:00 ET | Winding down — half size only | 50% |
| 11:00 ET+ | Stand aside or exceptional only | 25% |
| After 4:00 PM ET | Post-market — avoid; flag and review if traded | Minimize |

### How to Use the Time Data
Run `/analyze` periodically with the time-of-day grouping. When the data shows a consistent pattern — pre-market win rate significantly higher than afternoon, or afternoon trades consistently draining P&L — use that as the evidence to tighten the window. Let the journal build the case, not just intuition.

---

## Section 11: Review Process

### Daily (after each session)
- Upload Webull data, run `/log-trade` to journal all trades
- Complete the Daily Recap section in the journal

### Weekly (Friday EOD or weekend)
- Run `/weekly` to generate the week's review
- Identify one specific behavior to improve next week

### Monthly
- Run `/analyze` with the month as argument
- Review this methodology — does any rule need updating based on evidence?
- Update the Personal Rules section with any refinements

### Quarterly
- Full review of this entire document
- Compare actual performance statistics to the targets embedded in the methodology
- Adjust any rule that data contradicts — let the journal inform the playbook
