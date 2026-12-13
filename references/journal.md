# PC Journal

Write a first-person journal entry as the PC, looking back on a session. It is a recap and a diary: it records what the character saw, heard, feared, and decided. It must sound like that character, not a generic narrator.

## 1. Identify the PC and sessions
* Use the PC the user names. If none is named, use the PC in the session note's header. If still unclear, ask.
* Find the PC note in `paths.characters`. If there is none, stop and say so.
* The journal folder is `<paths.journal>/<PC Name>/`. Create it if needed. Never mix one PC's entries into another's folder. If the profile has no `journal` path, ask where to save.
* For "the latest", use the newest session note for that PC. For "all", write one entry per session, in order.
* Read the PC note first (voice, goals, relationships, stunts, and items). Then read each session note's Scenes and Recap sections. Skip GM-only sections such as plans, GM rulings, and notes for next session.

## 2. Learn the voice
Use the profile's `pc_voices` entry for the PC, and confirm it against the PC note and what the PC says in the session notes. Work out background, temperament, speech habits, relationships, and what they notice first. A different PC should produce a clearly different journal. If there is no voice information, ask the user one short question rather than inventing one.

## 3. Keep to the PC's point of view
* Write only what the PC saw, heard, was told, or worked out.
* Do not reveal hidden NPC motives the PC never learned, or any roll or oracle mechanics.
* Show learned facts as discoveries, with the doubt and cost the PC feels.
* Where the PC is wrong or unsure, write the doubt.
* Do not use game terms. Fate Points, aspects, and stress appear only as bodily or mental feelings.
* **Hidden aspects:** the profile's `hidden_aspects` must never be named. Show the same ability through the PC's tells and deductions.
* Aspects of items and extras may be named when the PC has learned or handled them in the session.
* Do not name stunts or the rule text of magic items. Show the ability as what the PC notices and does.

## 4. Deduction by tells
When the PC reads a person or a room, show it as deduction from small physical tells: mud on boots, a twitch at the mouth, a thumb rubbing a seal, a dry boot where there should be a wet one. Each tell leads to an inference the PC states, with the reasoning shown. Tie each tell to the session note. Let the PC be wrong sometimes. Keep the deduction urgent, not curt.

## 5. Companions
If the PC has a companion or confidant in the PC note, mention once per entry that the PC means to tell them the details later, using the `[[wikilink]]`. Let their known traits shape the PC's expectations. Keep the telling as intention, not as a scene that did not happen. If there is no companion, skip this section.

## 6. Write
* Length: about 700–1,300 words for one session.
* Give each scene a heading in the PC's words: place and time, then the moment that mattered, then the cost, then what the PC took away.
* Quote only what was said in the session. Paraphrase the rest.
* Keep names as `[[wikilinks]]` exactly as the vault uses them.

Frontmatter (adapt to the profile's style):

```markdown
---
tags: [<campaign>, <campaign>/journal]
type: journal
pc: "[[<PC Name>]]"
session: <session name or number>
date: <date from the source note>
source: "[[<source session note>]]"
created: <today, YYYY-MM-DD>
---

# <Entry title in the PC's voice>

_A journal of <PC Name> · <date>_

## <Scene heading>
<Prose.>

## <Closing heading>
<What they learned, what they fear, what they mean to do next.>
```

## 7. Save and report
* Save as `<paths.journal>/<PC Name>/<session name>.md`. If the file exists, update it.
* Do not change session notes, PC notes, or indexes.
* Do not put the player's real name or email in the note.
* Report each file's full path and one line on what the entry covers. If a session note is thin, say so and write only what it supports.
