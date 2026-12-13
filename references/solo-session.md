# Solo Session

Run one scene at a time, with a short loop. Claude is the GM, and the player controls the PC.

## Open
0. Read `references/Fate Condensed.md` in full to internalize the core rules.
1. Read the latest solo session note in `paths.solo_sessions` (match `solo_session_name`, or the newest file). Read the PC note in `paths.characters`. Resume from its checkpoint or current-scene state.
2. If no PC exists, run `pc-create.md` first.
3. If the campaign has a new mission, check `adventure_hooks` (if defined) or the campaign bible.
4. Frame the scene (see `scene.md`), and state 2–3 scene aspects in a callout block.

## Loop
1. **Decide:** the player states an action. Identify the Fate action and the skill, and name the opposition.
2. **State the stakes**, then roll with `fate.py roll`.
3. **Report the dice** and the outcome. Ask whether the player wants to spend a Fate Point to improve it before you narrate the results. Narration should be in story form, describing what happens. Feel free to use action-oriented language for description and also add dialogue from the NPCs where appropriate.
4. **Ask the world:** for any open question about an NPC, faction, or the environment, assign odds and use `fate.py oracle`. Record the question, the roll, and the answer.
5. **Resolve:** apply stress, consequences, and aspect changes. Offer compels explicitly. Each scene, prompt the player to accept at least one Compel against their PC when a PC aspect fits the situation, and name the aspect each time. Accepting earns a Fate Point; refusing costs one. Do not skip this when the player has no Fate Points. If the PC has 1 Fate Point or fewer, offer Compels more than once in the scene, as often as the fiction gives a natural reason, until they are back up to 2 Fate Points.
6. **Track:** show a compact footer after each exchange: Fate Points, PC stress and consequences, any Mech stress, any Reality Stress track (if the profile has `setting_mechanics` covering it), and active scene aspects with free invokes.
7. **Close the scene:** record the outcome, any new aspect, and any Fate Points spent or gained.

## Random events
When a scene escalates, or a high-risk roll goes wrong near a volatile zone, run `fate.py event --campaign <name> --table <table>`. When the profile has no table, pick a random subject from the scene (an NPC, a faction, the weather, an omen) and an action, and use the oracle.

## Save
* Create or update one note per day in `paths.solo_sessions`, using `solo_session_name`. Use the `session` template.
* Keep the note's record of each oracle answer as a bullet: question, roll, answer.
* At the end of the session, run `recap-and-milestones.md`.

## Rules
* Never roll the PC's outcome in advance.
* Never tell the PC anything they have not discovered in the scene.
* State the stakes before every roll.
* Use `paths.sessions` notes as the "last session" only when the player asks. Solo runs continue from solo notes.
* Use the profile's `pc_voices` and `hidden_aspects` when writing narration or journals.
