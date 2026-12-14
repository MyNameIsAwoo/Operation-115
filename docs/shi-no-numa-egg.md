---
layout: default
title: Shi No Numa Quest
description: Quest guide based on the current source comments and R1–R211 test log.
permalink: /shi-no-numa-egg/
---

<div class="callout">Quest details are based on the current GSC source and build log. Some late steps have only been tested in stages; if an in-game prompt differs, follow the build-specific notes in the changelog.</div>

1. **Find and read Richtofen’s diary.** Start the custom quest by holding Use on the diary in its current hiding place. Carrying it begins the radio sequence.
2. **Tune the spawn-room radios in order.** Follow the cue for the active radio. The required order changes for a new sequence.
3. **Tune the four hidden hut radios.** Only one hut radio is active at a time. Shoot the active radio with Pack-a-Punched bullets; R194 expands the hit radius to 20 units.
4. **Activate the panel and console.** Continue when the radio sequence is complete and the console changes state.
5. **Strike the radio tower with the Wunderwaffe.** The tower’s electrical cue confirms the shot and advances the sequence.
6. **Fish for the cog.** Use the fishing pole at the active spot and reel in the cog.
7. **Use the Flogger to blood the cog.** Place the cog under the Flogger, activate it, then collect the bloodied cog when it is ready.
8. **Cleanse the cog with dog-round souls.** Lead hellhound kills to the cog location. When cleansing finishes, collect the silver cog. R195 prevents attaching it until the round in which it was cleansed has ended.
9. **Place the silver cog in Five’s locker, then retrieve the tube.** The locker stage and Moon tube are quest objects; their order and setup cues are handled by the script.
10. **Charge the tube at the meteor.** Use the Pack-a-Punched Wunderwaffe on the meteor. The meteor turns blue as the soul charge progresses; the tube then fills from the meteor.
11. **Put the tube and diary on the desk.** When both are ready, activate the desk to charge the diary. The charged diary pulses blue and is picked up by Richtofen; the quest script grants all perks at this stage.
12. **Survive the horde.** The final sequence spawns escalating waves, raises zombie health, adds super sprinters and hellhounds, and plays the `warning` alarm at each escalation. The horde time is displayed on the defeat screen.
13. **Finish at the teleporter pad.** Activate the powered pad to freeze players and exit as a win. R209 saves completion using a player-stat marker; the log notes that the marker is not written in System Link/splitscreen.

## Test notes

- R197 added a solo debug shortcut for testing the horde; R200 removed it and removed the alarm debug text.
- R199 selected the audible `warning` alarm. R200 records HOWL confirming it could be heard in the horde test.
- R209 records permanent completion tracking and a charged diary carried into Der Riese after Shi is complete.
- The R211 profile test is separate from this Shi completion marker and remains unresolved in the log.
