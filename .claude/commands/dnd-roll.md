# /dnd-roll — Roll Dice

Roll the dice specified in $ARGUMENTS and display the result inline.

Dice format: `XdY` or `XdY+Z` or `XdY-Z`
Examples: `1d20`, `2d6`, `1d20+5`, `4d6`, `1d8-1`, `3d6+2`

---

## Step 1: Parse the Notation

Parse $ARGUMENTS as dice notation:
- `X` = number of dice (default 1 if omitted)
- `Y` = die sides
- `+Z` or `-Z` = flat modifier (optional)

Valid examples:
- `d20` → 1d20, no modifier
- `2d6` → 2 dice, d6 each, no modifier
- `1d20+5` → 1d20, add 5
- `3d8-2` → 3d8, subtract 2

If the notation is invalid, say so and give the correct format.

---

## Step 2: Simulate the Roll

Simulate each die as a random integer from 1 to Y (inclusive). Use true random generation — do not pick narratively convenient results.

Show individual die results when rolling multiple dice.

---

## Step 3: Display the Result

Format:

```
/roll [original notation]
Dice: [d1, d2, ...]
Modifier: [+/-Z or "none"]
Total: [X]
```

**Single die example:**
```
/roll 1d20+5
Dice: [14]
Modifier: +5
Total: 19
```

**Multiple dice example:**
```
/roll 4d6
Dice: [3, 5, 6, 2]
Total: 16
```

---

## Step 4: Log the Roll (Note Taker)

If a session is active, the Note Taker silently appends this roll to the internal session log with context. The DM should use the result immediately to resolve whatever prompted the roll.

---

## Advantage and Disadvantage

If the player writes `/dnd-roll 1d20 advantage` or `/dnd-roll 1d20 disadvantage`:
- Roll two d20s
- Show both results
- Take the higher (advantage) or lower (disadvantage)
- Format:

```
/roll 1d20 (Advantage)
Dice: [11, 17]
Result: 17 (higher taken)
```

---

## Notes

- Natural 1 and natural 20 on a d20 are critical failures and critical hits respectively — flag them:
  - `Total: 20 [CRITICAL HIT]`
  - `Total: 1 [CRITICAL FAIL]`
- Death saving throw rolls: flag success (10+) or failure (9 or below) explicitly
- Do not editorialize the result beyond these flags — the DM resolves what it means in context
