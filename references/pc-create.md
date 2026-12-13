# Create a PC

Build one PC through conversation, then save it as a note. Ask only what you cannot infer. Propose defaults, and let the player change them.

## 1. Read first
* The profile's `house_rules` file: archetypes or skill list, stunts, stress, and magic rules.
* The profile's `templates.character` file: the note layout to fill.
* Two or three existing PC notes in `paths.characters`, for flavor only. Do not copy them.
* The profile's `setting_mechanics`, and `campaign_bible` for names and factions.

## 2. Gather the concept
Ask the player for these in one short batch:
* **Concept:** profession, kind, and background in a sentence.
* **Origin:** settlement, faction, or oath.
* **Magic or mech:** none, or which kind. Check `setting_mechanics` for the rules.
* **Play style:** combat, social, investigation, exploration, or a mix.
* **Goal:** short term and long term.

Offer two or three concept options drawn from the setting if the player has no idea.

## 3. Build (Fate Condensed)
* **Aspects (5):** High Concept, Trouble, Relationship (linked `[[NPC]]` or PC), and two Free Aspects. A Free Aspect may be an oath or a mech.
* **Skills:** pyramid of 1 Great (+4), 2 Good (+3), 3 Fair (+2), 4 Average (+1). Use the house rules' skill list.
* **Stunts:** three free. Extra stunts cost 1 Refresh each.
* **Extras:** only if the concept needs one. An Extra can replace a stunt or an aspect.
* **Stress:** 3 Physical and 3 Mental, adjusted by the house rules.
* **Refresh:** 3, minus extra stunts. **Fate Points:** start at Refresh.

Check before saving: one +4, two +3, three +2, four +1; five aspects; the magic or mech aspect present if the PC uses one.

## 4. Round out
* Short-term and long-term goals, and one milestone tied to a campaign thread.
* Starting gear that matches the concept.
* One hook connecting the PC to an existing NPC or faction.

## 5. Save
* Create `<characters>/<Name>.md` from the character template. Fill the frontmatter (or tag line, per the profile's style) and use `[[links]]`.
* Leave the session log empty for the first session.
* If the PC is for solo play, say so in the session-log header so the solo session can find it.
* Add the PC to the campaign index if the profile lists one.

## 6. Report
Show the player the name, concept, aspects, skills, stunts, stress, and goals. Give the file path, and list any open choices, such as a Relationship NPC that does not exist yet.

Rules: do not invent a faction, god, or place that is not in the vault without marking it as new. Fate Condensed uses point-buy, not dice.
