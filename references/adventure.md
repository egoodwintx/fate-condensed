# Create a Fate Adventure

Write a Markdown adventure reference for a multiplayer or solo session. The GM or solo player reads it during play, so it must be scannable mid-scene: short lines, clear headings, and aspects and stakes at the top of each scene.

Structure follows public Fate guidance: the Fate Core SRD's adventure-creation advice ([fate-srd.com, War of Ashes: Adventure Creation](https://fate-srd.com/war-ashes/adventure-creation-expanded)), the [Fate Core Cheat Sheet and Vet Guide](https://evilhat.com/wp-content/uploads/2022/03/Fate-Core-Cheat-Sheet-and-Vet-Guide.pdf), and the Fate Condensed rules. Use them for shape and pacing. Do not copy their text, and do not borrow setting names from them.

## Step 1: Ask what to build

Ask only what you cannot infer. Ask in one message:

1. **Campaign.** Use the profile the user names, or pick it with step 1 of SKILL.md. Load the profile for `tone`, `setting_mechanics`, `tracked_factions`, `hidden_aspects`, and `pc_voices`.
2. **Adventure type.** Pick one:
   - **One-shot:** one session, 3–4 scenes, self-contained.
   - **Arc:** 2–3 sessions, a main threat with two or three escalating scenes per session.
   - **Mystery or investigation:** clues, a hidden truth, and scenes that reveal it.
   - **Dungeon or site crawl:** a location of connected rooms or zones, each a scene.
   - **Heist, chase, or caper:** a plan, a complication, and a payoff.
   - **Horror or survival:** a slow threat, a dwindling resource, and a reveal.
   - **Faction or political:** rival factions, a deal, and a betrayal.
   - **Other:** the user describes it.
3. **Length and party.** Number of sessions, number of PCs, and solo or group.
4. **Optional:** a PC or NPC to feature, a specific location, or a hook from the previous session.

If the user asks for a choice, make it from the profile's tone and mention it in the output.

## Step 2: Ground it in the campaign

* Read the campaign bible, the adventure hooks (when the profile has one), and the index notes. Use real places, factions, and NPCs from the vault. Do not invent a second copy of a note that already exists.
* Mark anything new with **(new)** so the GM knows what to create.
* Match `tone` in every name, aspect, and description. Do not import tone from another campaign.
* Apply `setting_mechanics` where they bear on a scene. Riftrunners, for example, uses Reality Stress near Rifts, and Lorathia uses magic rules and oaths.
* Use the PCs' aspects and `pc_voices` when a hook should land on a specific character, but never decide what a PC does.

## Step 3: Output, in this order

Use this section order exactly. Keep the title and a one-paragraph summary at the top.

### 1. Overview
* **Type, campaign, length, party size or solo.**
* **Premise:** 2–3 sentences. What is wrong, and why now?
* **Tone:** 3–5 words, taken from the profile.
* **Themes:** two or three.

### 2. Setup
* **Opening situation:** where the PCs begin and what they are already doing.
* **Hook:** the reason the PCs get involved. Give two options, one that fits a PC's aspect and one that fits the setting.
* **Stakes:** what the adventure costs if the PCs fail, and what they gain if they succeed.
* **Milestone targets:** Minor, Significant, or Major, from `references/recap-and-milestones.md`.
* **Secrets:** what the GM knows that the PCs do not. Mark the ones that reveal a hidden aspect from the profile.

### 3. NPCs and Factions
For each named character, use the encounter reference's calibration. Keep each entry short:
* **Name** (link as `[[Name]]`) and role, with faction if any.
* **Motivation:** what they want in this adventure.
* **Aspects:** two or three, at least one that a PC can compel.
* **Behavior:** how they act in the first exchange.
* **Secret or change:** what shifts if the PCs act early.

Add a **Motivations and Schemes** section for each faction, with what it does if the PCs do nothing.

### 4. Scenes
Give each scene its own heading, in running order. For each scene:
* **Setting:** two sentences, read aloud.
* **Scene aspects:** 2–3, with at least one invokable by players.
* **Opposition:** named NPCs or monsters with skills, or a minion group. Apply the encounter calibration.
* **Obstacles:** what the PCs must Overcome, and what each Create an Advantage might reveal.
* **Complication:** one thing that changes after the first beat.
* **Clues or outcomes:** what success reveals, what failure costs, and which PC aspect or stunt can change the approach.
* **Transition:** what leads to the next scene.

For a mystery or investigation, add a **Clue Map**: each clue, where it is, and which scene or roll reveals it.

For a dungeon or site crawl, add a **Map Key**: each room or zone with its Scene aspects and encounters.

### 5. Aspects
* **Adventure aspect:** one phrase that describes the whole adventure. It can be invoked or compelled by any scene.
* **Story aspects:** two or three, each with a short note on when it comes into play.
* **Pre-written PC hooks:** for each PC, one aspect-based hook that the GM can compel. Do not write the PC's choices.

### 6. Extras
* **Items and places:** one or two for each scene, as short Extras. Note any mechanical effect in a single line.
* **Random events:** a small table tied to the campaign's `event_tables` when the profile defines them, or a note that none exist.
* **Consequences:** two or three outcomes depending on how the PCs end the adventure.

### 7. Wrap-up and Recap Hooks
* **Ending variants:** good, mixed, and bad.
* **Next adventure hooks:** two threads that tie to other notes in the vault.
* **Milestone checklist:** what each outcome awards.

## Step 4: Length and pacing

* **One-shot:** 3–4 scenes, about one session.
* **Arc:** 2–3 sessions, with 3–4 scenes each.
* **Dungeon or site crawl:** a map key of 6–10 zones, with a scene per zone or a group of zones.
* **Solo:** keep scenes short, and add a note on the solo oracle's likely results for the open questions. Use the solo oracle script in `references/solo-session.md` for the oracle output, never for prose invented in advance.

## Step 5: Save

* Save to the profile's `paths.adventures` folder when the profile defines it. If not, ask the user for a folder before writing. Do not create a new path without asking.
* Name the file `Adventure - <Title>.md`, or follow the profile's naming style.
* Use the profile's `templates` for an adventure note only if the profile defines one. Otherwise use the section order above.
* Link every NPC, faction, place, and item with `[[Name]]`, using the exact note name. Link the adventure from the campaign's index note when one exists.
* Never overwrite the campaign bible, the house rules, the adventure hooks, or any existing note. Create a new file.
* Never put the player's real name or email in the file.
* Do not commit to git unless the user asks.

## Step 6: Check it

Before saying the adventure is ready:
* Run `scripts/wiki_check.py --campaign <name>` and fix any broken links it finds in the new file.
* Check that every PC has a hook, every scene has an invokable aspect, and every faction has a scheme.
* Check that every named NPC is either an existing note or marked **(new)**.
* Check that every scene's Opposition uses calibrated skills from the encounter table.

## Rules
* The GM or solo player may change anything. Write it as a reference, not a script.
* Give the GM options, not a single fixed path, and say what happens if the PCs ignore the hook.
* Keep the adventure readable in a few seconds during play. Cut prose that does not help the GM decide something.
