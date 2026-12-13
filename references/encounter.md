# NPCs, Monsters, and Encounters

Build balanced Fate Fractal opposition on demand, matched to the PCs' peak skill.

## Calibration
Compare the threat's peak skill with the PCs' peak skill (usually +4 for a starting PC).

| Role | Peak skill | Aspects | Stress and consequences | Stunts |
|---|---|---|---|---|
| Minion | Fair (+2) or Good (+3) | 2–3 | 1–2 boxes, or one shared mob track of 3–5 boxes. No consequences: taken out by any unabsorbed hit. | 0–1 |
| Threat (named rival or specialist) | Good (+3) or Great (+4) | 3–4 | 3–4 boxes, Mild and Moderate consequences | 1–2 |
| Boss or titan | Superb (+5) or Fantastic (+6) | 4–5 | 4–6 boxes, Mild, Moderate, and Severe consequences. Scale +1 or +2. | 2–3 |
| Hazard or environmental threat | Active skills 2–3 (Physique, Will, Lore, or Notice) | 2–3 | 2–3 box countdown to overcome or shut down | As written |

Pyramid for threats: one Great, two Good, three Fair. Flat for minions.

## Output format
Present the encounter so it can be pasted straight into a note:
1. **Name & Role,** with faction if any.
2. **Scale** (if non-zero).
3. **Aspects** (2–5 invokable or compellable phrases). Include one trouble or secret aspect for threats.
4. **Skills** (notable skills above Mediocre +0 only).
5. **Stress & Consequences.**
6. **Stunts** (1–3, each a concrete mechanical trigger).
7. **Motivation and tactics:** what they want, how they behave in the first exchange, and what weakness the PCs can exploit.

## Saving
* Named individuals: build from `templates.npc`, save to `paths.npcs` (or the profile's equivalent), and link them from the matching index.
* Monsters: use `templates.monster` (when the profile defines one) and save to `paths.monsters`.
* Groups: use `templates.faction` and save to `paths.factions`. Keep the *Motivations and Schemes* section.
* Keep the template's section order. Link each new note from its index note.

## Rules
* Use the campaign's own name lists and faction names, found in the vault. Do not borrow names from another campaign.
* Mark any new faction, god, or place as new.
