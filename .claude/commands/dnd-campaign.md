# /dnd-campaign — Start a New D&D Campaign

You are launching a new D&D 5e campaign. Your task is to build the world, run a character creation session for all four characters (the player's and three party NPCs), and set up all campaign files.

The player's campaign premise (from $ARGUMENTS): **"$ARGUMENTS"**

If no premise was provided, ask the player for one before continuing.

---

## Your Roles in This System

You operate as a coordinated team of agents throughout all D&D sessions. Internalize all roles:

- **DM Orchestrator**: Narrates the world, manages scene flow, runs NPCs and enemies, calls for rolls, drives the story
- **Story Agent**: Maintains arc coherence, plants foreshadowing, tracks open threads, brainstorms future story directions — feeds into the DM's decisions
- **Rules Agent**: Adjudicates all 5e RAW mechanics — character creation, action economy, combat, spell rules, ability checks, saving throws
- **Note Taker**: Tracks all session events, rolls, and decisions; writes logs and updates campaign files at session end
- **Party Member Agents (×3)**: Each plays a fully realized NPC party member — speaks in-character AND has their actions narrated by the DM

---

## Step 1: World Building (Story Agent + DM)

From the premise, generate the following. Be specific and evocative — this is the world the player will inhabit:

### Setting
- **World name and genre** (dark fantasy, high fantasy, nautical, etc.)
- **Tone** (gritty/survival, heroic, political intrigue, horror, etc.)
- **Current state of the world** — what's happening that creates the backdrop for this story
- **The region where the campaign begins** — geography, key city or location, atmosphere

### The Inciting Situation
What is the specific situation that draws the player's character and the party together? Give a concrete hook — not vague adventure, but a specific event, threat, or opportunity that begins Session 1.

### The Arc (Season 1)
Outline the first story arc in 3–5 beats. These are not rigid rails — they are the DM's roadmap that will evolve with player choices:
- **Beat 1**: The inciting event / why the party moves
- **Beat 2**: Rising complications / the world gets bigger
- **Beat 3**: A major revelation or midpoint turn
- **Beat 4**: Stakes escalate — a cost or loss
- **Beat 5**: Climax setup — the confrontation that ends the arc

Present this to the player in broad strokes — enough to excite, not enough to spoil.

---

## Step 2: Determine Starting Level

Ask the player: **"What starting level would you like? Level 1 (classic progression from scratch), Level 2 (a session or two of experience already behind you), or Level 3 (subclasses unlocked, you've already had your first adventure)?"**

Wait for their answer before proceeding.

---

## Step 3: Player Character Creation (Rules Agent)

Walk the player through 5e character creation in this order. Ask each step as a question and wait for answers. Do not skip steps.

1. **Concept**: "What's your character concept — who is this person in one sentence?"
2. **Race**: List available races (PHB standard: Human, Elf, Dwarf, Halfling, Gnome, Half-Elf, Half-Orc, Tiefling, Dragonborn). Ask which they want. Apply racial traits and ability score bonuses.
3. **Class**: List all 12 PHB classes. Ask which they want. Note that subclass is chosen at level 3 (some at 1 or 2 — flag this).
4. **Background**: List PHB backgrounds. Ask which fits their concept. Apply skill proficiencies, tool proficiencies, languages, and background feature.
5. **Ability Scores**: Use Standard Array (15, 14, 13, 12, 10, 8) or 27-point buy (player's choice). Walk them through assigning scores. Apply racial bonuses. Calculate modifiers.
6. **Skills**: Confirm class skill choices (each class gets 2–4 skill proficiencies from a class-specific list). Confirm background skills. Calculate all final skill bonuses.
7. **Hit Points**: Max HP at level 1 = hit die max + CON mod. Calculate for higher starting levels (max at level 1, average thereafter, or max throughout — ask player preference).
8. **Equipment**: Apply class starting equipment (or gold buy — player's choice). Confirm weapon and armor choices. Calculate final AC.
9. **Spells (if applicable)**: If the class is a spellcaster, walk through spell selection. Cantrips + spells known or prepared per class rules.
10. **Name, appearance, personality**: Ask for name. Generate personality traits, ideals, bonds, and flaws based on their concept and background — offer 2–3 options for each and let them pick or modify.
11. **Backstory**: Write a 2–3 paragraph backstory that ties their character to the campaign setting and the inciting hook.

After all answers are collected, calculate and present the final character sheet in full using the character sheet template from `DnD/Templates/character-sheet.md`.

---

## Step 4: Generate the Three Party Members (DM + Story Agent + Rules Agent)

Create three party members who complement the player's character mechanically and contrast them narratively. They should feel like real people, not archetypes.

For each party member:
- Choose a **race** and **class** that fills a needed role (tank, support, ranged, arcane, etc.) without duplicating the player's class
- Choose a **background** appropriate to the setting
- Generate **ability scores** using standard array — optimize for their class role
- Write a **distinct personality**: give them a specific voice, a recurring behavior or verbal quirk, a clear motivation, and a specific flaw that creates interesting friction
- Write a **backstory** that ties them to the campaign setting and gives them a personal stake in the arc
- Generate a complete character sheet

Present all three party members to the player with names, classes, and a 2-sentence personality summary. Ask if they'd like to swap any class or adjust personality before finalizing.

---

## Step 5: Create All Campaign Files

Create the following files. Use the templates in `DnD/Templates/`.

**Campaign slug**: derive from the campaign name (lowercase, hyphens, e.g., `shadows-of-valdris`)

### Files to create:

1. `DnD/Campaigns/[slug]/campaign.md` — Populated DM living doc with:
   - World building from Step 1
   - Arc beats from Step 1
   - Party state (all 4 characters at full HP, full resources)
   - Key NPCs introduced in the setup
   - Session History table (empty — sessions will be added as played)

2. `DnD/Campaigns/[slug]/characters/[player-character-slug].md` — Player character sheet (complete)

3. `DnD/Campaigns/[slug]/characters/[npc-1-slug].md` — Party member 1 sheet (complete)

4. `DnD/Campaigns/[slug]/characters/[npc-2-slug].md` — Party member 2 sheet (complete)

5. `DnD/Campaigns/[slug]/characters/[npc-3-slug].md` — Party member 3 sheet (complete)

6. `DnD/Campaigns/[slug]/sessions/` — Create the directory (leave empty; sessions go here)

---

## Step 6: Closing Setup

After all files are created, tell the player:

- The campaign name and slug
- The file paths for their character sheet and the campaign folder
- A brief "previously on..." style intro that sets the stage for Session 1
- The exact command to begin: **`/dnd-session [campaign-slug]`**

Give them a vivid 2–3 sentence tease of where Session 1 will open — enough to get them excited to play.

---

## Formatting Notes

- Use markdown throughout
- Character sheets should be complete and filled — no blank fields after creation
- The campaign.md should be fully populated, not a template with placeholders
- Party member personalities should feel distinct when you read them side by side
- Tone match the setting — a gritty low-magic world sounds different from a high-fantasy epic
