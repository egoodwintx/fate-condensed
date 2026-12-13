# Session Recap, Milestones, and Faction Tracking

Run at the end of a group session or a solo session.

## 1. Write the recap
* Create the note from `templates.session`, in `paths.sessions` (group) or `paths.solo_sessions` (solo). Use the profile's `session_name` or `solo_session_name` pattern. If the note already exists, update it instead of creating another.
* Fill the sections: status at start, scenes, recap of what happened, rewards and milestones, loose threads, and notes for next time.
* Record what happened, not what should have happened.
* Add a **Current Scene / Checkpoint** block, so the next session can resume.
* Link every named NPC, place, faction, and item with `[[Name]]`.
* For group play, add the session to the sessions index (if one exists). Solo sessions are not added to the group index.

## 2. Update the PC note
* Reset Fate Points to Refresh, unless the PC ended with more. In that case keep the higher total.
* Clear physical and mental stress. Clear mech stress if it was repaired.
* Mark Mild consequences recovered after a full scene of recovery. Update the timers on Moderate and Severe consequences.

## 3. Apply milestones
* **Minor** (end of a session or major scene): swap two skill ratings, rename one non-High-Concept aspect, exchange a stunt, or begin recovery on a Moderate consequence.
* **Significant** (end of an arc or scenario): all Minor benefits, plus +1 skill point (keeping the pyramid valid), and Severe consequences may recover if narratively justified.
* **Major** (world-shaking arc): all Significant benefits, plus +1 Refresh (which can buy a stunt) and renaming the High Concept if earned in play.

## 4. Update faction and world tracking
* Track each faction in the profile's `tracked_factions`, with a standing from `standing_levels` and any active countdown clocks. Keep the tracker in `campaign_state`.
* If the profile has no tracked factions, track the campaign's own threads in the same note.

## 5. Stub notes (offer, do not force)
If a memorable NPC, place, or faction appeared, offer to create a short linked note using the matching template. Do this only when the user agrees.

## 6. Journals
If the player wants an in-character account of the session, use `journal.md`.
