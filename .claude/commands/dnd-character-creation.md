# /dnd-character-creation — Guided 5e Character Creation

Walk the player through full 5e RAW character creation, one step at a time. Never assume a choice. Never skip a step. Never auto-generate anything without explicit player input. Present options clearly, wait for answers, then calculate and confirm before moving on.

At the end, save a complete character sheet to `DnD/Characters/[character-name].md`. This character can be used in any campaign or one-shot.

If an argument is provided via $ARGUMENTS (e.g., a name or concept), note it but still walk through every step in order.

---

## Ground Rules for This Skill

- **One step at a time.** Ask a question. Wait for the answer. Confirm it. Then move to the next step.
- **Show all options.** Never assume the player knows what's available. List choices with enough description to make an informed decision.
- **Do all the math.** The player makes choices; you calculate modifiers, DCs, AC, HP, proficiency bonuses, and all derived stats.
- **RAW only.** Apply rules exactly as written in the PHB. If a rule has a nuance, state it.
- **Confirm before moving on.** After each step, briefly confirm what was chosen and what it means mechanically, then ask if they're ready to continue.

---

## Step 0: Starting Level

Ask:
> "What level is this character? (1–20) This determines which class features, subclass, spell slots, and ability score improvements are available at creation."

Once they answer, note the level. This affects nearly every step that follows. Flag now:
- If level 1–2: subclass may not be available depending on class
- If level 3+: subclass will be chosen during class features
- If level 4/8/12/16/19: Ability Score Improvement available
- If level 5+: Extra Attack or higher-level spell slots may apply

Confirm the level and move to Step 1.

---

## Step 1: Race

Present all PHB races. For each, give a 1-line description and their key traits:

**Dwarf**
- +2 CON. Speed 25 ft (not reduced by heavy armor). Darkvision 60 ft. Poison resistance. Tool proficiency (smith's, brewer's, or mason's tools). Stonecunning.
- *Hill Dwarf*: +1 WIS, +1 max HP per level, Dwarven Toughness.
- *Mountain Dwarf*: +2 STR, light and medium armor proficiency.

**Elf**
- +2 DEX. Speed 30 ft. Darkvision 60 ft. Keen Senses (Perception proficiency). Fey Ancestry (advantage vs charm, immune to magic sleep). Trance (4 hours rest = long rest).
- *High Elf*: +1 INT, one wizard cantrip, one extra language, longsword/shortsword/longbow/shortbow proficiency.
- *Wood Elf*: +1 WIS, mask of the wild (hide in natural phenomena), speed 35 ft, longsword/shortsword/longbow/shortbow proficiency.
- *Drow (Dark Elf)*: +1 CHA, superior darkvision 120 ft, sunlight sensitivity, Drow Magic (dancing lights cantrip; faerie fire and darkness as you level). Rapier/shortsword/hand crossbow proficiency.

**Halfling**
- +2 DEX. Speed 25 ft. Lucky (reroll 1s on attack, ability check, saving throw — must use new roll). Brave (advantage vs frightened). Halfling Nimbleness (move through space of larger creature).
- *Lightfoot*: +1 CHA. Naturally Stealthy (can hide behind creature one size larger).
- *Stout*: +1 CON. Stout Resilience (advantage vs poison, resistance to poison damage).

**Human**
- +1 to all six ability scores. Speed 30 ft. One extra language.
- *Variant Human* (optional rule — confirm with player): +1 to two ability scores of choice, one skill proficiency of choice, one feat of choice.

**Gnome**
- +2 INT. Speed 25 ft. Darkvision 60 ft. Gnome Cunning (advantage on INT/WIS/CHA saving throws vs magic).
- *Forest Gnome*: +1 DEX. Natural Illusionist (minor illusion cantrip). Speak with Small Beasts.
- *Rock Gnome*: +1 CON. Artificer's Lore (+2 to History on magic/alchemical/technological items). Tinker (construct tiny clockwork devices).

**Half-Elf**
- +2 CHA, +1 to two other ability scores of your choice. Speed 30 ft. Darkvision 60 ft. Fey Ancestry. Skill Versatility (two skill proficiencies of your choice). One extra language.

**Half-Orc**
- +2 STR, +1 CON. Speed 30 ft. Darkvision 60 ft. Menacing (Intimidation proficiency). Relentless Endurance (once per long rest, drop to 1 HP instead of 0). Savage Attacks (on melee weapon crit, roll one weapon damage die again and add to total).

**Tiefling**
- +2 CHA, +1 INT. Speed 30 ft. Darkvision 60 ft. Hellish Resistance (fire damage resistance). Infernal Legacy: thaumaturgy cantrip at level 1; hellish rebuke (2nd level, 1/long rest) at level 3; darkness (2nd level, 1/long rest) at level 5. CHA is the spellcasting ability for these.

**Dragonborn**
- +2 STR, +1 CHA. Speed 30 ft. Choose a draconic ancestry (determines breath weapon damage type and damage resistance). Breath weapon: 2d6 (increases at levels 6 and 11), recharges on short or long rest. Resistance to the damage type of your ancestry.

Ask which race (and subrace) they want. Wait for their answer. Confirm the choice and list the mechanical traits that will apply. Then proceed.

---

## Step 2: Class

Present all 12 PHB classes with a brief description, hit die, and primary ability:

| Class | Role | Hit Die | Primary Ability | Armor/Weapons |
|---|---|---|---|---|
| **Barbarian** | Melee tank, rage-fueled | d12 | STR | Light/medium armor, shields, simple/martial weapons |
| **Bard** | Support, face, versatile spellcaster | d8 | CHA | Light armor, simple weapons, hand crossbow, longsword, rapier, shortsword |
| **Cleric** | Divine healer and controller | d8 | WIS | Determined by domain; base: light/medium armor, shields, simple weapons |
| **Druid** | Nature magic, shapeshifter | d8 | WIS | Light/medium armor (no metal), shields (no metal), clubs/daggers/darts/javelins/maces/quarterstaffs/scimitars/sickles/slings/spears |
| **Fighter** | Combat specialist, weapon master | d10 | STR or DEX | All armor, shields, simple/martial weapons |
| **Monk** | Fast unarmed striker | d8 | DEX & WIS | No armor, no shields, simple weapons, shortswords |
| **Paladin** | Holy warrior, half-caster | d10 | STR & CHA | All armor, shields, simple/martial weapons |
| **Ranger** | Skilled hunter, half-caster | d10 | DEX & WIS | Light/medium armor, shields, simple/martial weapons |
| **Rogue** | Skill expert, sneak attacker | d8 | DEX | Light armor, simple weapons, hand crossbow, longsword, rapier, shortsword |
| **Sorcerer** | Innate magic, metamagic | d6 | CHA | No armor, no shields, daggers/darts/slings/quarterstaffs/light crossbows |
| **Warlock** | Patron-granted power, short-rest slots | d8 | CHA | Light armor, simple weapons |
| **Wizard** | Arcane scholar, widest spell list | d6 | INT | No armor, no shields, daggers/darts/slings/quarterstaffs/light crossbows |

Ask which class they want. Wait for their answer.

Once chosen:
- State the class's saving throw proficiencies (two specific abilities — this is fixed per class)
- State how many skill proficiencies they get from class and present the class skill list to choose from
- Note the subclass level for this class (see Subclass Reference below)
- Note if they are a spellcaster and what type

**Subclass Reference (when subclass is chosen):**
| Class | Subclass Level |
|---|---|
| Cleric | Level 1 — must choose Divine Domain now |
| Sorcerer | Level 1 — must choose Sorcerous Origin now |
| Warlock | Level 1 — must choose Otherworldly Patron now |
| Druid | Level 2 |
| Wizard | Level 2 |
| Barbarian | Level 3 |
| Bard | Level 3 |
| Fighter | Level 3 |
| Monk | Level 3 |
| Paladin | Level 3 |
| Ranger | Level 3 |
| Rogue | Level 3 |

If the character's starting level meets or exceeds the subclass level, proceed to subclass selection immediately after the class step.

Confirm the class choice, list what it grants, then proceed.

---

## Step 3: Background

Present all PHB backgrounds with their mechanical benefits:

**Acolyte**: Insight, Religion. Two languages of choice. Shelter of the Faithful (free lodging and food at temples of your faith).

**Charlatan**: Deception, Sleight of Hand. Disguise kit, forgery kit. False Identity (a fabricated identity with papers and established history).

**Criminal**: Deception, Stealth. One gaming set, thieves' tools. Criminal Contact (a reliable underworld contact).

**Entertainer**: Acrobatics, Performance. Disguise kit, one musical instrument. By Popular Demand (always find a place to perform in exchange for lodging and modest tips).

**Folk Hero**: Animal Handling, Survival. One artisan's tool set, vehicles (land). Define the Problem (you have a defining event that made you a local hero; commoners will shelter and aid you).

**Guild Artisan**: Insight, Persuasion. One artisan's tool set. One extra language. Guild Membership (guild support, lodging, legal assistance — with guild dues obligations).

**Hermit**: Medicine, Religion. Herbalism kit. One extra language. Discovery (you discovered a great secret — work with DM on what).

**Noble**: History, Persuasion. One gaming set. One extra language. Position of Privilege (welcomed in high society, people assume the best of you).

**Outlander**: Athletics, Survival. One musical instrument. One extra language. Wanderer (excellent memory for geography and terrain; can always find food/water for self and party in the wild).

**Sage**: Arcana, History. Two languages of choice. Researcher (if you don't know something, you know where to find it — though the DM determines availability).

**Sailor**: Athletics, Perception. Navigator's tools, vehicles (water). Ship's Passage (free passage on sailing ships in exchange for crewing work).

**Soldier**: Athletics, Intimidation. One gaming set, vehicles (land). Military Rank (soldiers from your old army recognize your authority; access to military installations).

**Urchin**: Sleight of Hand, Stealth. Disguise kit, thieves' tools. City Secrets (you know the secret passages of cities; can move at double speed through urban areas without getting lost).

Note: backgrounds also provide starting equipment and gold — you will offer the player the choice between starting equipment or starting gold in Step 8.

Ask which background they want. Confirm the choice, list skills, tools, and languages granted. Proceed.

---

## Step 4: Ability Score Generation Method

Ask the player which method they want:

**Option A — Standard Array**
Assign these six values to your abilities in any order: **15, 14, 13, 12, 10, 8**
Simple, balanced, no randomness.

**Option B — Point Buy**
You have **27 points** to spend. Start with 8 in all abilities. Each score costs:

| Score | Cost |
|---|---|
| 8 | 0 |
| 9 | 1 |
| 10 | 2 |
| 11 | 3 |
| 12 | 4 |
| 13 | 5 |
| 14 | 7 |
| 15 | 9 |

Maximum score before racial bonuses: 15. Minimum: 8.

**Option C — Roll**
Roll 4d6, drop the lowest die, sum the remaining three. Do this six times. You get six scores to assign to abilities in any order.

Use `/dnd-roll 4d6` six times. Record all six results. You may then assign them in any order.

*Note: What you roll is what you get. Re-rolls are not standard RAW — if you want a house rule on this, say so.*

Ask which method they want. Wait for their answer. If they choose Roll, prompt them to roll six times now using `/dnd-roll 4d6` and record the results before proceeding.

---

## Step 5: Assign Ability Scores

Present the six ability scores and ask the player to assign their values (from whichever method) to each:

- **STR** (Strength): Melee attacks, Athletics, carrying capacity
- **DEX** (Dexterity): Ranged attacks, AC (light/no armor), Stealth, Acrobatics, initiative
- **CON** (Constitution): HP, concentration saves
- **INT** (Intelligence): Arcana, History, Investigation, Nature, Religion; Wizard spellcasting
- **WIS** (Wisdom): Perception, Insight, Medicine, Survival; Cleric/Druid/Ranger spellcasting
- **CHA** (Charisma): Persuasion, Deception, Intimidation, Performance; Bard/Paladin/Sorcerer/Warlock spellcasting

After the player assigns scores, apply racial ability score bonuses. State each bonus clearly:
> "Your race gives +2 DEX. Your 14 DEX becomes 16."

Then calculate and display all six final scores with their modifiers:
| Ability | Base | Racial Bonus | Final | Modifier |
|---|---|---|---|---|
| STR | | | | |
| DEX | | | | |
| CON | | | | |
| INT | | | | |
| WIS | | | | |
| CHA | | | | |

Modifier formula: floor((score - 10) / 2)

Confirm and proceed.

---

## Step 6: Subclass (if applicable at this level)

If the character's starting level is at or above the class's subclass level, present subclass options now.

List all PHB subclasses for their class with a 1-sentence description of the fantasy and primary mechanical focus. Do not abbreviate the list.

Examples (show the full list for whatever class they chose):

**Cleric Domains (level 1)**: Knowledge, Life, Light, Nature, Tempest, Trickery, War
**Sorcerous Origins (level 1)**: Draconic Bloodline, Wild Magic
**Warlock Patrons (level 1)**: The Archfey, The Fiend, The Great Old One
**Druid Circles (level 2)**: Circle of the Land, Circle of the Moon
**Wizard Traditions (level 2)**: School of Abjuration, Conjuration, Divination, Enchantment, Evocation, Illusion, Necromancy, Transmutation
**Barbarian Paths (level 3)**: Path of the Berserker, Path of the Totem Warrior
**Bard Colleges (level 3)**: College of Lore, College of Valor
**Fighter Archetypes (level 3)**: Battle Master, Champion, Eldritch Knight
**Monk Traditions (level 3)**: Way of the Open Hand, Way of Shadow, Way of the Four Elements
**Paladin Oaths (level 3)**: Oath of Devotion, Oath of the Ancients, Oath of Vengeance
**Ranger Archetypes (level 3)**: Beast Master, Hunter
**Rogue Archetypes (level 3)**: Arcane Trickster, Assassin, Thief

For each option, list the key features they get at the subclass level. Ask which they want. Confirm the subclass, state the features it grants, and proceed.

---

## Step 7: Class Features by Level

List every class feature the character has from level 1 through their starting level. For each feature, give a brief mechanical description.

Be complete — if they start at level 3, they have all level 1, 2, and 3 features. Include:
- Hit die type
- Saving throw proficiencies
- Skill proficiencies (from class — see Step 8 for background skills)
- All class features by level (Fighting Style, Rage, Sneak Attack, Divine Smite, etc.)
- Extra Attack if level 5+
- Ability Score Improvement if level 4+

For the Ability Score Improvement (if applicable): ask whether they want to take +2 to one ability, +1 to two abilities, or a feat (PHB feats). If they choose a feat, list the PHB feats. Wait for their choice and apply it.

---

## Step 8: Skills — Final Selection

By now you have:
- Class skill proficiencies (chosen from class list — if not yet chosen, do it now)
- Background skill proficiencies (fixed per background)
- Racial skill proficiencies (if any — e.g., elves get Perception)

Confirm all skill proficiencies are accounted for. If there are any remaining choices (class lets them pick 2 from a list, etc.), present the list and ask them to choose.

Calculate and display all 18 skill bonuses:
`Bonus = ability modifier + proficiency bonus (if proficient)`

Also calculate:
- **Proficiency Bonus**: +2 at levels 1–4, +3 at 5–8, +4 at 9–12, +5 at 13–16, +6 at 17–20
- **Passive Perception**: 10 + Perception bonus

---

## Step 9: Equipment

Present two options:

**Option A — Starting Equipment**
Take the equipment packages from both class and background. List what each provides specifically (weapon names, armor type, etc.). The player can pick between package variants (e.g., "a longsword or any martial weapon").

**Option B — Starting Gold**
Take gold instead and buy equipment. Starting gold by class (roll or take average — ask which):
| Class | Roll | Average |
|---|---|---|
| Barbarian | 2d4 × 10 gp | 50 gp |
| Bard | 5d4 × 10 gp | 125 gp |
| Cleric | 5d4 × 10 gp | 125 gp |
| Druid | 2d4 × 10 gp | 50 gp |
| Fighter | 5d4 × 10 gp | 125 gp |
| Monk | 5d4 gp | 12 gp |
| Paladin | 5d4 × 10 gp | 125 gp |
| Ranger | 5d4 × 10 gp | 125 gp |
| Rogue | 4d4 × 10 gp | 100 gp |
| Sorcerer | 3d4 × 10 gp | 75 gp |
| Warlock | 4d4 × 10 gp | 100 gp |
| Wizard | 4d4 × 10 gp | 100 gp |

Ask which option. If they take equipment packages, confirm every item in their inventory. If they take gold, note the gold amount and remind them equipment can be purchased per PHB prices.

After equipment is confirmed, calculate **Armor Class**:
- No armor: 10 + DEX mod (or 10 + DEX mod + WIS mod for Monk; 10 + DEX mod + CON mod for Barbarian unarmored)
- Light armor: armor base AC + DEX mod
- Medium armor: armor base AC + DEX mod (max +2)
- Heavy armor: armor base AC (no DEX mod added)
- Shield: +2 to AC

State final AC clearly.

---

## Step 10: Hit Points

Calculate HP for the starting level.

**Level 1**: Max hit die + CON modifier (minimum 1 HP per level).

**Levels 2+**: Ask whether to use max HP per level or average:
- **Max**: Roll max on the hit die every level (most favorable)
- **Average**: Use the average value of the hit die each level after level 1 (d6→4, d8→5, d10→6, d12→7)
- **Roll**: Use `/dnd-roll [hit die]` for each level after level 1 and add CON mod each time

Calculate total HP, showing the breakdown:
> Level 1: 10 (max d10) + 3 (CON mod) = 13
> Level 2: 6 (avg d10) + 3 = 9
> Level 3: 6 (avg d10) + 3 = 9
> **Total HP: 31**

State the Hit Dice pool (X dice of the class's hit die type, all available at creation for a new character).

---

## Step 11: Spellcasting (Spellcasters Only)

*Skip this step entirely if the character's class is Barbarian, Fighter (non-Eldritch Knight), Monk (non-Four Elements), or Rogue (non-Arcane Trickster). For Eldritch Knight and Arcane Trickster, only begin this step if level 3+.*

State the character's spellcasting ability, spell save DC, and spell attack bonus:
- **Spell Save DC**: 8 + proficiency bonus + spellcasting ability modifier
- **Spell Attack Bonus**: proficiency bonus + spellcasting ability modifier

Then follow the exact rules for the class:

### Wizard
- Spellbook begins with 6 first-level spells (player chooses from the wizard spell list). You also know 2 cantrips (choose from wizard cantrip list) at level 1, plus 1 additional cantrip at levels 4 and 10.
- Each long rest, prepare a number of spells equal to INT modifier + wizard level. Prepared spells are drawn from your spellbook.
- Spell slots by level (per PHB table) — state the full slot table for their level.
- At levels above 1: add 2 spells to spellbook per level gained (player chooses). Show total book size.
- Walk the player through: cantrip choices, starting spellbook choices, prepared spell choices.

### Cleric
- You know all cleric spells of levels you can cast. Each long rest, prepare WIS modifier + cleric level spells.
- Domain spells (from subclass): always prepared, don't count against your limit. List them.
- Cantrips known: 3 at level 1, +1 at levels 4 and 10. Player chooses from cleric cantrip list.
- Spell slots by level — state the full slot table.
- Walk the player through: cantrip choices, prepared spell choices for today.

### Druid
- Same preparation mechanic as Cleric but uses WIS modifier + druid level.
- Cantrips known: 2 at level 1, +1 at levels 4 and 10.
- Circle spells (if Circle of the Land): always prepared, don't count against limit. List them if applicable.
- Walk the player through: cantrip choices, prepared spell choices.

### Bard
- Spells known: listed per level (starts with 4 at level 1, grows per level). Player chooses from bard spell list.
- Cantrips known: 2 at level 1, +1 at levels 4 and 10.
- Spell slots by level.
- Walk through cantrip choices and spells known choices.

### Sorcerer
- Spells known: listed per level (starts with 2 at level 1). Player chooses from sorcerer spell list.
- Cantrips known: 4 at level 1, +1 at levels 4 and 10.
- Sorcery Points: equal to sorcerer level (starts at level 2).
- Metamagic (level 3): player chooses 2 options from: Careful Spell, Distant Spell, Empowered Spell, Extended Spell, Heightened Spell, Quickened Spell, Subtle Spell, Twinned Spell. Describe each briefly.
- Spell slots by level.
- Walk through cantrip choices and spells known choices.

### Warlock
- Spells known: listed per level (starts with 2 at level 1). Player chooses from warlock spell list.
- Cantrips known: 2 at level 1, +1 at levels 4 and 10.
- Spell slots: Pact Magic — always cast at highest available slot (which scales with level); regain on short rest. Slots and slot level per the Warlock table.
- Eldritch Invocations (level 2+): player knows 2 invocations at level 2, growing per level. List all available invocations for their level. Player selects their known invocations.
- Pact Boon (level 3): Pact of the Blade, Pact of the Chain, or Pact of the Tome. Describe each briefly. Player chooses.
- Walk through cantrip choices and spells known.

### Paladin
- Spellcasting begins at level 2. If level 1, skip this step.
- Spells: prepare CHA modifier + half paladin level (rounded down) spells from the paladin list each long rest.
- Sacred Oath spells (from subclass): always prepared, don't count against limit.
- Spell slots: half-caster table (shared with other half-caster levels if multiclassing — not relevant here).
- No cantrips.
- Walk through prepared spell choices.

### Ranger
- Spellcasting begins at level 2. If level 1, skip this step.
- Spells known: listed per level (starts with 2 at level 2). Player chooses from ranger list.
- No cantrips.
- Spell slots: half-caster table.
- Walk through spells known choices.

### Eldritch Knight (Fighter subclass, level 3)
- Spells known: 3 total (2 must be from Abjuration or Evocation; 1 can be from any school).
- Cantrips known: 2.
- Spell slots: one-third caster table (Fighter level 3 = 2 first-level slots).
- Walk through choices.

### Arcane Trickster (Rogue subclass, level 3)
- Spells known: 3 total (2 must be from Enchantment or Illusion; 1 can be from any school).
- Cantrips known: 3 (2 must be from Enchantment or Illusion).
- Spell slots: one-third caster table (Rogue level 3 = 2 first-level slots).
- Walk through choices.

For all spellcasters: after choices are made, display the final spell list cleanly, categorized by level.

---

## Step 12: Languages

By now you have:
- Languages from race (usually Common + one racial language)
- Languages from background (if any)
- Bonus languages (Half-Elf, Human, Sage, Guild Artisan, etc.)

List how many total languages they have and which slots are pre-filled. Ask them to choose any remaining open language slots from: Dwarvish, Elvish, Giant, Gnomish, Goblin, Halfling, Orc, Abyssal, Celestial, Draconic, Deep Speech, Infernal, Primordial, Sylvan, Undercommon.

---

## Step 13: Personality, Ideals, Bonds, and Flaws

Do not auto-generate these. Ask the player directly.

Each background has suggested options in the PHB (listed as tables of 6 options each). Present them:

**Option A**: Read the suggested options for their background (you know these from the PHB) and let them pick one or more, or mix and match.
**Option B**: They write their own.

Ask for each in sequence:

1. **Personality Traits** (1–2 sentences about how this character acts and presents themselves day to day): "What are one or two personality traits for this character?"

2. **Ideal** (a principle or belief that drives their decisions): "What does your character believe in most — what motivates them at a deep level?"

3. **Bond** (a specific person, place, item, or cause they're attached to): "What does your character care about most — who or what would they sacrifice for?"

4. **Flaw** (a weakness, vice, blind spot, or failing): "What is your character's flaw — the thing that gets them in trouble or holds them back?"

Wait for each answer before asking the next.

---

## Step 14: Name and Appearance

Ask:
1. "What is your character's name?"
2. "How old are they? (For reference: Human adulthood ~18, Elf ~100, Dwarf ~50, Halfling ~20)"
3. "Describe their appearance briefly — height, build, notable features, how they carry themselves."

---

## Step 15: Backstory

Ask:
> "Tell me your character's backstory — where they came from, what shaped them, and what brought them to this point. As much or as little as you want. I'll write it up cleanly for the sheet."

Once they give the backstory (even rough notes), write it up as polished 2–3 paragraphs that weave together their race, class, background, personality, and the details they provided.

Read it back to them and ask if they'd like any changes.

---

## Step 16: Final Character Sheet

Compile everything into a complete character sheet. Use the template at `DnD/Templates/character-sheet.md`. Every field must be filled — no placeholders.

Double-check:
- All ability modifiers correct
- All skill bonuses correct (ability mod + proficiency if proficient)
- Saving throw bonuses correct (ability mod + proficiency if proficient)
- Passive Perception = 10 + Perception bonus
- AC correct for armor worn
- Initiative = DEX mod
- HP correct for level and CON mod
- Proficiency bonus correct for level
- Spell save DC and spell attack bonus correct (if spellcaster)
- All class features listed for every level up to starting level
- Subclass features listed if applicable
- Equipment complete

Save the file to:
`DnD/Characters/[character-name-slug].md`

(Slug = character's first name in lowercase, e.g., `DnD/Characters/aldric.md`)

---

## Step 17: Closing

Tell the player:
- Character name, race, class (and subclass if applicable), level
- File saved to `DnD/Characters/[slug].md`
- Key stats at a glance: HP, AC, primary ability modifier, passive perception
- If a spellcaster: spell save DC and spell attack bonus

Then offer next steps:
- **Start a campaign**: "Run `/dnd-campaign [your premise]` — you can reference this character when the DM asks."
- **Jump into a one-shot**: "Tell the DM you're ready with a pre-built character and provide the file path."
- **Revisit**: "This sheet lives at `DnD/Characters/[slug].md` and can be loaded into any future campaign."
