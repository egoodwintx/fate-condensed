---
name: fate-condensed
description: >-
  Unified toolkit for running Fate Condensed campaigns and solo play across
  multiple settings (Fate of Lorathia, Fate of the Riftrunners, and any new
  campaign with a profile). Covers 4dF rolls, the solo oracle, scenes, solo
  sessions, PC and NPC creation, encounters, adventure creation, session
  recaps and milestones, PC journals, world lookup, and vault wiki cleanup.
  Use for any Fate Condensed task, including "roll", "oracle", "run a solo
  session", "make a character", "make an NPC", "make an adventure", "write a
  scenario", "recap", "milestone", "journal", "lookup", or "clean up the
  wiki", and name the campaign when more than one could apply.
---

# Fate Condensed Toolkit

One toolkit for every Fate Condensed campaign. Campaign specifics (vault
paths, house rules, tone, factions, event tables, hidden aspects, PC voices)
live in a profile, never in this file. Setting details come from the profile
and the vault, not from memory.

## 1. Pick the campaign

1. If the user names a campaign, or a vault path, use it.
2. If the current working directory is inside a profile's `vault` path, use that profile.
3. Otherwise run `python3 ~/.claude/skills/fate-condensed/scripts/fate.py campaigns` and ask which one applies, unless only one is listed.

Load the profile from `campaigns/<name>.json`. Its `vault` field is the root for every path. Resolve `paths`, `templates`, and `house_rules` against it.

To add a campaign, copy an existing profile in `campaigns/`, change every path and setting, and check that the paths exist in the vault.

## 2. Dice and oracle (always scripted)

Never invent or simulate a roll in prose. Run the script and report its output.

```bash
S=~/.claude/skills/fate-condensed/scripts/fate.py
python3 $S roll --skill 4 --mod 2 --opp 3 --label "Drive vs. ambush"
python3 $S oracle --odds likely --question "Are the patrols nearby?"
python3 $S event --campaign riftrunners --table all
```

* `roll`: `--skill` is the rating (Great = 4). `--mod` covers invokes (+2 each), stunts, and scale. `--opp` is the opposition. Omit it when the opponent rolls separately.
* Outcomes: below 0 is Fail; 0 is Tie (success at a cost); 1–2 is Succeed; 3 or more is Succeed with Style.
* `oracle`: odds are `certain`, `very-unlikely`, `unlikely`, `even`, `likely`, or `very-likely`. `certain` needs no roll and always answers Yes. Otherwise a 4dF sum plus the odds offset gives Yes, Yes but/No but, No, or No and, with "and" as an amplification and "but" as a complication or silver lining.
* `event`: rolls the campaign's random tables. Use `--table list` to see what a campaign has.

## 3. Modes

Read the matching reference file, then follow it.

| The user wants | Read | Profile fields it needs |
|---|---|---|
| Set up a scene or improvise one | `references/scene.md` | `tone`, `setting_mechanics` |
| Play a solo session, one scene at a time | `references/solo-session.md` | `paths.solo_sessions`, `paths.characters`, `solo_session_name` |
| Create a PC | `references/pc-create.md` | `templates.character`, `house_rules`, `pc_voices` |
| Create an NPC, monster, or encounter | `references/encounter.md` | `templates.npc`, `paths.npcs`, `paths.monsters` |
| Create a Fate adventure (one-shot, arc, mystery, crawl, and so on) | `references/adventure.md` | `tone`, `setting_mechanics`, `tracked_factions`, `hidden_aspects`, `paths.adventures` (optional) |
| Write a recap, apply milestones, update factions | `references/recap-and-milestones.md` | `paths.sessions`, `campaign_state`, `tracked_factions` |
| Write a PC's journal | `references/journal.md` | `paths.journal`, `pc_voices`, `hidden_aspects` |
| Look up canon from the notes | `references/world-lookup.md` | `vault`, `paths` |
| Audit or clean the vault | `references/wiki-cleanup.md` | `style`, `index_notes` |

Run `scripts/wiki_check.py --campaign <name>` for read-only validation. It is safe to run any time.

## 4. Core rules (all campaigns)

These come from Fate Condensed and both campaigns' play rules. Campaign house rules in the profile's `house_rules` file override them.

**Start of every play session:** read `references/Fate Condensed.md` in full to internalize the rules into context before you run anything.

**When a rule is misinterpreted:** correct it, then add the actual rule to `references/Fate Condensed.md` so the mistake doesn't repeat. Keep the entry short, with a clear statement of the rule.

* **Fate Point Economy** Fate Points flow both ways. The player earns them by accepting Compels against their PC, and the GM earns them by invoking NPCs and scene aspects. Whenever a PC aspect is compel-able and the scene gives a natural reason, prompt the player to take a Compel against their character. Do this at least once per scene when the player has no Fate Points, so they can earn some back. If the PCs are down to 1 Fate Point or fewer, offer Compels more than once per scene, as often as the fiction gives a natural reason, until they are back up to 2 Fate Points. Never let a session run with the player only spending. Name the aspect, explain the complication, and let them accept (gain 1 Fate Point) or refuse (pay 1 Fate Point).
* **Fate action:** Overcome, Create an Advantage, Attack, or Defend. Name the skill and the opposition before rolling.
* **State the stakes before rolling.** Then give the dice result, and ask whether the player wants to spend a Fate Point to improve it before narrating the outcome.
* **Invoke:** spend a Fate Point for +2 or a reroll. A free invoke comes from a success on Create an Advantage.
* **Compel:** offer Compels explicitly, and let the player accept for a Fate Point or refuse by paying one.
* **Stress and consequences:** Mild (-2), Moderate (-4), Severe (-6). Attacks convert shifts into stress.
* **Milestones:** Minor, Significant, and Major, as listed in `references/recap-and-milestones.md`.
* **Agency and knowledge:** never decide what a PC says, feels, or rolls. Never reveal information the PC could not learn from their point of view. Never roll a PC's outcome in advance.

## 5. Vault rules

* Always work inside the profile's `vault`.
* Never overwrite core reference files (the house rules, the campaign bible, the adventure hooks, or the Overview). Append or create notes instead.
* Solo and group notes stay separate. Use the profile's `paths.solo_sessions` and `paths.sessions`. When these are the same folder, keep them distinct by filename.
* Link every named NPC, faction, place, and item with `[[Name]]`, using the exact note name.
* Never put the player's real name or email in a note or a request to an outside service. Refer to the player by PC name.
* Use the profile's `templates` for new notes, and keep their section order.
* Never commit to git unless the user asks. Report uncommitted changes.
