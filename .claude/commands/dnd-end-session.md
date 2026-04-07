# /dnd-end-session — Wrap Up the Current Session

The player has called end of session. Your job is to close the scene narratively, write the session log, and update the campaign's living context document so the next session can cold-start with full fidelity.

The current campaign slug should be known from the active session. If it is not clear, check what campaign files are in `DnD/Campaigns/` and infer from the active session's context, or ask the player.

---

## Step 1: Narrative Close (DM)

Before writing anything, close the session in-world. Write a short scene (3–6 sentences) that gives the player a natural landing point:

- If the party is mid-travel, they make camp
- If they're in a town, they retire to the inn
- If there's a cliffhanger, describe the freeze-frame moment
- Have one party member say something that captures the mood of the session — a quiet reflection, a dark joke, a moment of relief

Then tell the player: **"Session ended. Writing the log and updating campaign context..."**

---

## Step 2: Determine Session Number

Read `DnD/Campaigns/[slug]/campaign.md`. Count the entries in the Session History table to determine the current session number. This new session is `N + 1`.

Check `DnD/Campaigns/[slug]/sessions/` for existing session files. The new file should be named: `session-[NNN].md` (e.g., `session-001.md`, `session-012.md`).

---

## Step 3: Write the Session Log

Create `DnD/Campaigns/[slug]/sessions/session-[NNN].md` using the template structure from `DnD/Templates/session-log.md`.

Populate every section from the Note Taker's internal log accumulated during the session:

- **Opening**: Where the session started, what the party's situation was
- **Events**: Scene-by-scene summary — narrative focus, not a transcript. 3–6 sentences per scene. Include the roll log table for each scene where rolls occurred.
- **Combat Encounters**: Full combat logs if any fights occurred — initiative, round-by-round summary, outcome, resources expended
- **Session Wrap**: Ending location, party HP and resources at close
- **Story Progress**: Beats hit, threads advanced, threads opened, foreshadowing planted
- **DM Notes**: Pacing notes, what to follow up on, character moments to build on, upcoming hooks

Be thorough. This log is the source of truth if context is ever lost.

---

## Step 4: Update campaign.md

Read `DnD/Campaigns/[slug]/campaign.md`. Update the following sections:

### Current State (Top of Session) — FULL REWRITE
Replace this section entirely with the current end-of-session state:
- **Party Location**: where they are right now
- **Immediate Situation**: what is happening / what they're about to face
- **Session Hook**: the first thing that should happen next session (be specific — not "continue the adventure" but "the innkeeper's daughter is missing and there were drag marks in the mud")
- **Party HP & Resources**: update all four characters to their current HP and remaining resources

### Story Beats Completed — APPEND
Add a new line for this session:
`- Session [N] ([date]): [one-liner summary]`

### Open Plot Threads — UPDATE
- Mark any threads that were closed or resolved this session
- Update the description of threads that advanced
- Add any new threads opened this session

### Future Arc Ideas — APPEND if needed
Add any new story directions or ideas that emerged from this session's events or player choices.

### Key NPCs — UPDATE
- Add any new NPCs introduced this session with role, relationship, status, notes
- Update existing NPC entries if their status or relationship changed (e.g., an ally betrayed them, an enemy was killed)

### World Notes & Lore — APPEND if needed
Add any new facts about the world established during the session.

### XP & Progression — UPDATE
Add XP awarded. Note if the party leveled up. If a level up occurred:
- Update all four character sheets with new HP, features, and (if level 3) subclass choices
- Note subclass in the character sheet
- Flag the level up in the session log

### Session History — APPEND
Add a new row to the table:
`| [N] | [YYYY-MM-DD] | [one-line summary] |`

---

## Step 5: Update Character Sheets (if needed)

If HP, spell slots, resources, inventory, or gold changed during the session, update the relevant character sheet files in `DnD/Campaigns/[slug]/characters/`.

Items acquired or spent should be reflected in equipment/inventory.

Gold and currency changes should be updated.

Any conditions that persist (cursed item, ongoing disease, a vow made) should be noted in the character's Notes section.

---

## Step 6: Confirm to the Player

After all files are written and updated, tell the player:

- **Session [N] complete**
- One-sentence narrative summary of the session (what defined it)
- Party state: current HP and any notable resource changes
- The session hook for next time — give them something to look forward to
- Files written: list the session log path and confirm campaign.md was updated
- The command to resume: **`/dnd-session [campaign-slug]`**

---

## File Quality Standard

- The session log should read like a well-written adventure journal — someone should be able to understand what happened without having played
- campaign.md's Current State section must be complete enough to cold-start the next session with full context — imagine the next session starts with zero memory of this one
- No placeholders. Every field is filled.
