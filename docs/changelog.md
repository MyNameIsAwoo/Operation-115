---
layout: default
title: Changelog
description: Current release highlights and the original R1–R211 test history.
permalink: /changelog/
---

## New in 1.0

**Classified** sends Dempsey, Nikolai, Takeo and Richtofen to a dark Pentagon. Restore power, survive Hellhounds in red fog, and build a teleporter amplifier to escape. Select **Five** for the original crew, intro and Pentagon Thief.

The installer adds a separate Classified intro and removes it during restore. The release omits developer controls for flight, invulnerability, points, weapons, doors, coordinates and quest parts.

## R414 · Vault escape and shared perks

- **Call of the Dead** — Rescue Ultimis to grant all eight base perks to the team in solo, co-op and System Link. Keep playing with your perks or gather all living players at the sparking vault door. Face the door and hold **Use for 2 seconds** to end the match. Release early to cancel.
- **Shangri-La** — When one player takes the Focusing Stone, everyone gets all eight base perks and keeps them after going down. Only the player who picks it up carries the stone.

## R410 · Crew selection and Moon

Solo players get a random character on Shi No Numa, Der Riese, Kino der Toten, Ascension and Shangri-La. Any character can finish those quests solo. On Moon, solo players start as Richtofen with the Golden Rod and Focusing Stone already combined. Moon’s co-op prerequisites are unchanged.

In co-op, Kino der Toten, Shi No Numa and Moon assign Richtofen to one random player. On Kino, that player handles the teleporter, suit and launch. On Shi No Numa, that player collects the charged diary.

## R398 · Shangri-La

R398 makes Shangri-La’s Easter egg playable solo and adds an optional teleporter ending for solo and co-op. Ascension and Shangri-La now use the game’s interaction prompts.

Each player presses a different eclipse button. In solo, press one button, clear the tiles on the first side you step on, and use the waterfall lever without waiting on the grate. The dropped dynamite stays at the landing spot until you collect it or the step resets. In co-op, match both sides of the tiles and have everyone except the lever operator stand on the grate.

After collecting the Focusing Stone, you can keep playing or end the match at the spawn pad. Gather everyone on the pad. Hold Use for half a second, then fire the Baby Gun within one second of the sparks. Either version works. The first bolt hits the center, then pairs of bolts strike around the rim until Game Over.

The solo quest and teleporter were playtested on PS5. Co-op and the final paired lightning pattern still need console testing. This release excludes development shortcuts and the experimental Grand Scheme menu.

## R382 · Call of the Dead

Complete the Call of the Dead Easter egg in solo or co-op to give every player all eight base perks. You keep your 2.0 upgrades, and the Wunderwaffe still drops. Downed players receive missing perks when they return to play. The free Quick Revive doesn’t use up a solo purchase.

## R381 · Ascension crew

Solo players always get Richtofen on Ascension. Split-screen and online teams get one random Richtofen and distinct characters for everyone else. The portal sits lower and displays a travel prompt. Kino and Ascension test shortcuts have been removed.

## R374 · Ascension

R374 adds solo support to Ascension’s Easter egg, scales the co-op switch puzzle to your team size, and gives the crew a new reward and an optional ending. [Read the walkthrough (spoilers)]({{ "/maps/ascension/" | relative_url }}).

## R372 · Kino fixes

R372 restores Kino’s progress bars, adds a sound when you pick up quest items, and gives grenades and loose objects a solid floor in the hallway zombie spawn room. The launch signal text has been removed.

## R367 · Lights, Camera, Liftoff!

R367 adds a new quest to Kino der Toten and expands the Der Riese quest. Stamin-Up 2.0 suppresses bob while aiming. PhD 2.0 retains its projectile radius boost and fixes the invalid memory read on explosive impacts.

## R277 · Loose Change

Each perk machine pays 100 points once per match to the first player who goes prone in front of it. The collector hears the window-repair cash cue. The offline installer now patches a clean retail folder and keeps a verified backup.

## Changes since R211

The classic maps have separate Mystery Box pools and additional Pack-a-Punch variants. Perk upgrades now include Dying Wish in solo and co-op, revised Juggernog regeneration and three-second stuns for PhD and Dying Wish. The map-select completion markers have been removed.

## Historical console test log · R1–R211

Older settings and plans below may have changed. See the current [perk guide]({{ "/perks/" | relative_url }}) and [weapon pools]({{ "/weapons/" | relative_url }}).

One line per console test: date, package, map, result.

| Date | Package | Map | Result |
|---|---|---|---|
| 2026-12-07 | O115-Nacht-Audio-Check | Nacht | Loads (111 weapon defs loaded) |
| 2026-12-07 | O115-Nacht-SW357-R2 | Nacht | Crash during loading (113 weapon defs) |
| 2026-12-09 | O115-Verruckt-Browning | Verruckt | Crash |
| 2026-12-09 | O115-Verruckt-Browning-M2 | Verruckt | Crash |
| 2026-12-09 | O115-Verruckt-Browning-HK21-Isolation | Verruckt | Crash on loading screen -> WaW model/anim import is NOT the cause |
| 2026-12-09 | O115-Verruckt-Control-No-Browning | Verruckt | Loads, round 1 OK -> cause is in the Browning entry, its registration, or the new test-points script |
| 2026-12-09 | O115-Verruckt-Test-A-Points-Only | Verruckt | Loads -> test-points script is NOT the cause |
| 2026-12-09 | O115-Verruckt-Test-B-Browning-Not-Registered | Verruckt | Loads -> Browning files load; crash happens when the Browning is registered/precached |
| 2026-12-09 | O115-Verruckt-Test-C-M2-Registered-No-Browning + Super-Sprinters-R2 | Verruckt | Loads; M2 from box fires; no toggle; sprinters from round 5 OK -> NOT a weapon limit; Browning weapon entry itself is bad at registration (S&W likely same flaw) |
| 2026-12-09 | O115-Verruckt-R2 | Verruckt | Red sprinter eyes look good |
| 2026-12-09 | O115-Perk-Upgrades-R1 | Der Riese | Loads; no upgrade prompts at perk machines -> stock-machine prompt radius too small (40). R2 raises it to 72 and adds a debug print |
| 2026-12-09 | O115-Perk-Upgrades-R2 | Der Riese | "upgrade station ready" debug lines appear, but no buy prompt -> plain-text hint strings do not display on console. R3 uses localized strings |
| 2026-12-09 | O115-Perk-Upgrades-R3 | Der Riese | Still no upgrade prompt; pressing Use at the machine does nothing -> script-spawned trigger_radius_use triggers do not work here. R4 uses the machines' own triggers |
| | O115-Perk-Upgrades-R4 | Der Riese | superseded by R5 (prompt wording only) |
| 2026-12-09 | O115-Perk-Upgrades-R5 | Der Riese | 2.0 upgrade prompts work, except Quick Revive 2.0 never shows (solo QR trigger is switched off after purchase). R6 keeps it on |
| | O115-Perk-Upgrades-R6 | Der Riese | pending: Quick Revive 2.0 |
| 2026-12-09 | O115-Perk-Upgrades-R6 | Der Riese | Jugg 2.0: went down on the 5th hit (predicted 4 back-to-back; invulnerability window/regen can add a hit). Normal Jugg count to compare: pending. Gold square disliked -> R7 light-blue glow |
| | O115-Perk-Upgrades-R7 | Der Riese | pending: glow look, Quick Revive 2.0 |
| 2026-12-09 | O115-Perk-Upgrades-R7 | Der Riese | Normal Jugg also 5 hits -> extra-hit design dropped |
| | O115-Perk-Upgrades-R8 | Der Riese | pending: Jugg 2.0 regen, glow, no QR 2.0 |
| 2026-12-09 | O115-Perk-Upgrades-R8 | Der Riese | Jugg 2.0 faster regen works great. Glow reads as two squares, needs a real soft glow |
| 2026-12-09 | O115-Perk-Upgrades-R9 | Der Riese | Loads; glow material works but shows as a big coloured square (sprite texture ignored alpha) |
| | O115-Perk-Upgrades-R11 | Der Riese | superseded by R12 (thinner glow) |
| 2026-12-09 | O115-Perk-Upgrades-R12 | Der Riese | Thin icon-shaped glow looks good; Deadshot a little too blue |
| 2026-12-09 | O115-Perk-Upgrades-R13 | Der Riese | Glow colours approved (Deadshot slate) |
| 2026-12-09 | O115-Perk-Upgrades-R13 | Der Riese | Mule Kick 2.0 icon sits in the point counter -> R14 moves it up |
| | O115-Perk-Upgrades-R14 | Der Riese | pending: Mule Kick icon position |
| 2026-12-09 | O115-Perk-Upgrades-R15 | Kino, Five, Ascension | superseded by R16 |
| 2026-12-09 | O115-Perk-Upgrades-R16 | All maps | Perk 2.0 upgrades work on the maps (HOWL) |
| 2026-12-09 | O115-Eboot-Test-FOV90 | Zombies | Boots with the modified eboot.bin (90 FOV built in) -> console accepts patched executables |
| 2026-12-09 | O115-Baked-Executables-R1 | Zombies | Game runs with the 15 built-in options (eboot.bin + codmp.elf). Campaign/MP/save-relaunch checks pending |
| 2026-12-09 | O115-Native-120Hz-Test1 | Zombies | TV reports 120 Hz with the native eboot + param.json (global VideoOut patch off) -> native 120 Hz works |
| | O115-Perk-Upgrades-R17 | Any | superseded by R18 (2x judged too strong) |
| | O115-Perk-Upgrades-R18 | Any | pending: Double Tap 2.0 shotguns at 1.5x per pellet |
| 2026-12-09 | O115-Perk-Upgrades-R18-Browning | Verruckt | Loads to round 1, Browning appears in box (registration fixed). Crash CE-108255-1 on pickup |
| 2026-12-09 | O115-Perk-Upgrades-R18-Browning2 | Verruckt | Still crashes on pickup |
| 2026-12-09 | O115-Perk-Upgrades-R18-Browning2-HK21-Isolation | Verruckt | Pickup works with HK21 visuals -> pickup crash is in the converted WaW Browning viewmodel/animations; weapon entry OK |
| 2026-12-09 | O115-Perk-Upgrades-R19-Molotov-Fire | Any (Molotov) | Flight fire works (lit until impact, field 2136). Lighter flame and rag fire still missing even with a resident fire effect -> fields 2640/2648 (grenade prep effects) are not played in Zombies. Next: client script with PlayViewmodelFx on tag_fx/tag_flash |
| 2026-12-09 | O115-Perk-Upgrades-R20-Molotov-Fire | Any (Molotov) | Lighter and rag fire now show, but too big, and they linger after the throw (end of the raised gun burns for a bit) |
| 2026-12-09 | O115-Perk-Upgrades-R20-Browning3-WaW-Model-HK21-Anims | Verruckt | Pickup works -> converted WaW model is fine; the WaW animation conversion is the crash. HK21 motions look wrong and the belt bullets stick straight out left (belt joints unanimated) -> needs a real WaW->BO1 animation converter |
| | O115-Perk-Upgrades-R21-Molotov-Fire / -R21-Browning3-WaW-Model-HK21-Anims | Any (Molotov) | pending: own viewmodel flames (lighter at 0.5x, rag = lighter flame at 0.8x instead of the dog fire trail); both go out the moment the Molotov leaves the hand |
| 2026-12-09 | O115-Perk-Upgrades-R21-Browning4-WaW-Anims | Verruckt | Real WaW animations play, belt feed moves. Belt lies on the left wrist instead of hanging off the left side. Empty reload missing at first (was in slot 10; BO1 reload_empty is slot 11). Sprint wonky (sprint in/loop/out slots 25-27 were putaway/idle/pullout) |
| | O115-Perk-Upgrades-R22-Browning5 | Verruckt | pending: Browning slot fixes (empty reload -> 11, lastshot -> 5, sprint slots empty, no putaway/pullout on sprint). Belt-on-wrist still open: converted belt pose matches the WaW anim (belt drapes across the left forearm in the gun frame), BO1 sleeves are bulkier |
| | O115-Perk-Upgrades-R23-Browning6-PaP-Camo | Verruckt | pending: B115 Accelerator uses the HK21 metal so the PaP machine's BO1 camo (index 15) shows instead of the silver engraving. Belt on clothed arms accepted (HOWL) |
| 2026-12-09 | O115-Perk-Upgrades-R24-Box-Parity / -R24-Browning6-Box-Parity | Nacht, Verruckt | Ray Gun comes out of the Nacht box (HOWL). Still to check: Verruckt Ray Gun, Nacht co-op box |
| 2026-12-09 | O115-Perk-Upgrades-R24-Browning6-Box-Parity | Nacht, Verruckt | Pack-a-Punch takes the Ray Gun and gives nothing back on both maps: ray_gun_upgraded_zm was never included/precached there |
| | O115-Perk-Upgrades-R25-Ray-Gun-PaP / -R25-Browning6-Ray-Gun-PaP | Nacht, Verruckt | pending: ray_gun_upgraded_zm included (precached) on Nacht and Verruckt so PaP returns the Porter's X2 |
| | (static check) | Shi No Numa, Der Riese | Upgrade audit: every included weapon's PaP version is loaded on Shi (PrecacheItem) and Der Riese (include_weapon), Ray Gun included. Only gap on any classic map: Nacht MP40 upgrade, but the MP40 isn't obtainable on Nacht |
| 2026-12-09 | O115-Perk-Upgrades-R25-Browning6-Ray-Gun-PaP | Verruckt | B115 Accelerator shows no Der Riese camo. Cause: the engraving lives in the map patch, which loads after the shared patch that holds the Browning, so the PaP models never found it (R21-R25) |
| | O115-Perk-Upgrades-R26-Browning7-DR-Camo | Verruckt | pending: renamed fully-inline engraving (mc/o115_browning_etching) built into the shared patch ahead of the Browning PaP models |
| | O115-Perk-Upgrades-R27-WaW-Imports(-Browning) | Der Riese, Verruckt | pending: WaW MG42 (Barracuda FU-A11) and PTRS-41 (The Penetrator) imported with the animation converter, in the box on Der Riese and Verruckt (solo and co-op). Check pickup, fire, both reloads, ADS, PaP engraving. Watch for a load crash on Verruckt (6 extra weapon entries) |
| | O115-Perk-Upgrades-R28-WaW-Imports-All-Maps(-Browning) | All four classic maps | pending: MG42 and PTRS-41 in the box on Nacht, Verruckt, Shi No Numa and Der Riese (solo and co-op); Nacht's own PaP mapped for both. Watch for load crashes on Nacht/Shi (extra weapon entries) |
| | O115-Perk-Upgrades-R28-WaW-Imports-All-Maps-Browning-Give-Test | Nacht (any classic map) | pending: R28 + test hooks. 3 s after spawn prints whether MG42/PTRS-41 are registered and in the box; hold aim + Square 1 s to be given the MG42, again for the PTRS-41 |
| 2026-12-09 | O115-Perk-Upgrades-R28-WaW-Imports-All-Maps-Browning | Nacht | Loads; Ray Gun comes out of the box, but no MG42 or PTRS-41 after many pulls |
| 2026-12-09 | O115-Perk-Upgrades-R28-WaW-Imports-All-Maps-Browning-Give-Test | Nacht | Crash on loading screen -> the test script (only difference from R28) |
| | O115-Perk-Upgrades-R29-WaW-Imports-Browning-Give-Test | Nacht | pending: rewritten test script (safer GSC: no one-line blocks, local weapon_give, is_true). Banner 'O115 WaW import test build (R29)' ~3 s after spawn, then registration lines; aim + Square 1 s gives MG42 then PTRS-41. The test thread starts before the guns are registered |
| 2026-12-10 | O115-Perk-Upgrades-R29-WaW-Imports-Browning-Give-Test | Nacht | Crash on loading screen again -> suspect GSC '%' (modulo) parsed as an animation reference; R30 removes it |
| | O115-Perk-Upgrades-R30-WaW-Imports-Browning-Give-Test | Nacht | pending: give-test without the modulo operator; banner says R30 |
| 2026-12-10 | O115-Perk-Upgrades-R28-WaW-Imports-All-Maps-Browning | Nacht | Freezes on the loading screen (the earlier R28 Nacht session was likely a pre-final R28 copy) |
| 2026-12-10 | O115-Perk-Upgrades-R30-WaW-Imports-Browning-Give-Test | Nacht | Freezes on loading screen |
| | O115-Perk-Upgrades-R31-No-Nacht-Imports-Browning | Nacht | pending: R28 with the MG42/PTRS-41 removed from Nacht only (still on Verruckt, Shi, Der Riese). Loads -> Nacht hits a weapon/asset limit with the imports |
| 2026-12-10 | O115-Perk-Upgrades-R26-Browning7-DR-Camo / R27-WaW-Imports-Browning | Nacht | R26 loads, R27 freezes. Weapon assets loaded on Nacht: R26 126, R27 130 -> BO1 freezes past ~128 weapon entries (Verruckt 122, Der Riese 121, Shi 120 load) |
| 2026-12-10 | O115-Perk-Upgrades-R27-WaW-Imports-Browning | Der Riese | Loads. PTRS-41 works; textures look wrong (BO1 L96 texture on WaW UVs); can't see through the scope (normal and PaP) |
| 2026-12-10 | (R27/R28 era) | Shi No Numa | Crash on loading screen (build not confirmed) |
| | O115-Perk-Upgrades-R32-Per-Map-Imports(-Browning) | All four | pending: MG42/PTRS-41 moved out of the shared patch into the Verruckt, Shi and Der Riese patches (map_link.py); Nacht back to 126 weapons. PTRS-41 now uses a Dragunov-style scope overlay when aiming |

## R32 results / R33 (2026-12-10)
- R32: Nacht, Verrückt, Der Riese load. Shi No Numa freezes on the loading screen (also R26, R19, R18).
- PTRS-41 scope overlay works (normal and PaP). WaW textures still look wrong (BO1 textures on WaW UVs) — texture importer in progress.
- Root cause for Shi: `bo1 backup/ampr_emu.index` lists `zombie_cod5_sumpf.ff` at 62,604,256 bytes, but the installed modded base is 62,605,184. Every build inherited the wrong entry.
- R33 (O115-Perk-Upgrades-R33-Shi-Index-Fix-Browning): ships the backup's `zombie_cod5_sumpf.ff` and indexes it at its real size. All 11 shipped zones verified against the index. Otherwise identical to R32.
- R33 console result: Shi No Numa loads. (Index fix confirmed.)
- R33: Shi works; MG42/PTRS and PaP variants confirmed on Shi.

## R34 — WaW textures on the imported guns (2026-12-10)
- New tool `waw_textures.py`: finds WaW PS3 texture pixel data (RSX block, load order, 128-byte aligned, phase 39 in the Der Riese zone), decodes DXT to PNG, and converts to BO1 PS5 embedded images (256B_S swizzle, tile-padded mips, smallest first). Self-test rebuilds all 264 native BO1 BC1/BC3 images byte-exactly.
- `waw_skins.py`: inline BO1 weapon materials (L96A1 technique) with WaW colour + spec/gloss, flat normal, neutral env, camo-off.
  - PTRS: gun/wood, scope, ammo belt. MG42: gun/wood, drum. Browning: gun, cloth wrap, belt rounds.
  - PaP keeps the Der Riese engraving (Browning belt rounds keep WaW brass).
- Map patches grow ~0.9 MB each; common patch ~0.5 MB. Weapon counts unchanged. Nacht unchanged.
- To test: PTRS, MG42 (Verrückt/Shi/Der Riese) and Browning (Verrückt) should look like their WaW versions; check PaP still engraved; check maps still load.

## R35 — co-op parity, sprint animations, baked PaP skins (2026-12-10)
- Co-op parity (`coop_parity.py`): removed solo/offline-only gates.
  - Nacht: extra perks (Deadshot/PhD/Stamin-Up), the PaP cabinet, the upstairs box room and debris, the Mule Kick clip and custom weapon registrations (PPSh, Sten, Tokarev, Panzerschreck, MP40, BAR bipod, upgrades), Jugg/Revive precaches and the client box display.
  - Verrückt: perk stations and the spawn-side perk swap.
  - Kino/Five/Ascension: added perks.
  - Shared: M2 fuel tank now per player, including late joiners.
  - Developer aids stay solo-only (test points, Shi station placement).
- Sprint (`waw_sprint.py`): WaW has no sprint clips. PTRS-41, MG42 and Browning get sprint_in/loop/out (slots 25-27), built from each gun's idle pose with a lowered, canted carry and a footstep bob.
- PaP skins (`waw_pap.py`, `bc_encode.py`): each gun's own WaW texture baked into polished silver with the Der Riese ornament engraved at a steady scale, plus the ornament normal map for relief. Replaces the tiled engraving material on WaW imports; belt rounds stay brass.
- To test: Nacht, Verrückt, Shi, Der Riese, Kino, Five load in solo and co-op. Perks and PaP work in co-op. Sprinting with PTRS/MG42/Browning looks right. PaP look on all three.

## R36 — Quick Revive 2.0 for co-op (2026-12-10)
- R35 + Quick Revive 2.0, co-op only: rebuy for 3000 after power; revive reach 40 -> 80 units, revive time 1.5 s -> 1 s; lost on down. Solo unchanged.
- To test (co-op): rebuy Quick Revive, glow appears; revive from ~2 m; revive takes 1 s; after going down the 2.0 is gone. In solo the rebuy isn't offered.

## R36 results / R37-R38 (2026-12-10)
- R36: Verrückt and Shi load. Der Riese crashes on the loading screen (R34 loaded it). Nacht co-op: Quick Revive asked for power (Nacht has no power).
- Nacht fix (in R37+): Nacht's spawned machines send their own power-on event, but Quick Revive always took the solo self-revive branch. That branch is now solo only (coop_parity.py).
- Der Riese: R34 -> R35 added only the baked PaP skins (+1.06 MB compressed, ~3.5 MB raw) and sprint clips to its patch. Zone block sizes, linker room and pool counts check out; the suspect is memory, with Der Riese having the least headroom.
- R38 (O115-Perk-Upgrades-R38-Smaller-PaP-Browning): PaP spec/normal at half size; Der Riese patch 4.35 -> 3.82 MB. Includes the Nacht QR fix and QR 2.0.
- R38 test variant (-DerRiese-R34-PaP-Test): identical, except Der Riese's PTRS/MG42 PaP use R34's engraving material (patch 3.30 MB, ~R34). Bisect only.

## R38 results / R39 (2026-12-10)
- R38 (half-size PaP spec/normal) crashed Der Riese on load. The R38 test variant (Der Riese with R34's engraving PaP) loaded. So the baked PaP skins break Der Riese, but not by total memory: Der Riese's totals are below Shi's, which loads.
- Suspected cause: encode_archive grows each patch's memory blocks by the added bytes rounded to 64 KB, with nothing for per-image GPU alignment. The PaP skins add ~20 embedded images per map. Der Riese's original patch had the least spare room.
- R39 (O115-Perk-Upgrades-R39-Image-Block-Reserve-Browning): R38 + 64 KB extra block reserve per added embedded image, in every grown patch (build_m2_test.image_slack). Der Riese block 8: 0x6a7500 -> 0xdf7500.
- If R39 Der Riese still crashes: fall back to the engraving PaP on Der Riese only (the R38 test variant) and keep looking.
- R39 console result: Der Riese loads (image block reserve fix confirmed for Der Riese). Other maps and PaP skins pending.
- R39: Der Riese crashed mid-match (early rounds) while sprinting and aiming with a normal PTRS.

## R40 — lean sprint clips (2026-12-10)
- Suspect: R35's synthesized sprint clips (the only new animation data since R34). They wrote a full 25-key channel for every bone (65 quats, 66 translations; 11-28 KB per clip). WaW's own partial clips, which work (ADS-up animates 1 bone), list only the bones that move.
- R40 (O115-Perk-Upgrades-R40-Lean-Sprint-Browning): sprint_in/loop/out list and animate only tag_weapon and both shoulders (0.7-1.5 KB each). Otherwise R39.
- If it still crashes while sprinting: next step is empty sprint slots (pre-R35 behaviour) to confirm.
- R40 fallback (O115-Perk-Upgrades-R40-Lean-Sprint-Browning-No-Sprint): R40 with empty sprint slots for PTRS/MG42/Browning (pre-R35 behaviour). HOWL confirmed sprinting crashed R39.
- R40 (lean sprint) still crashed on sprint with the MG42. R40 No-Sprint crashed on the loading screen (unexplained: same as R40 minus 6 sprint clips; Der Riese header reserves slightly less than R40, still ~7 MB slack).

## R41 — sprint clips get their "end" notetrack (2026-12-10)
- Cause found: every animation (native BO1 and converted WaW) carries at least one notetrack, the "end" note at time 1.0. The synthesized sprint clips (R35-R40) had zero, and the game crashed as soon as a sprint clip played.
- R41 (O115-Perk-Upgrades-R41-Sprint-End-Notes-Browning): sprint clips carry the idle clip's "end" note. Otherwise R40 (lean, 3-bone sprint clips).
- Note: build_m2_test.image_slack over-counts slightly (a few xanim records match the image pattern); harmless, it only adds reserve.
- R41: sprint no longer crashes (end notetrack fix confirmed). PTRS sprint pose looked wrong: gun pushed forward, left hand off the gun.

## R42 — sprint grip (2026-12-10)
- With only 3 bones in the sprint clips (R40/R41), the forearms and hands fell back to the default pose. R42 writes every bone the idle animates (idle values) plus the moved shoulders/tag_weapon, keeping the end notetrack. Carry pose pulled back 2 in (offset -3, 1.5, 0).
- R42: sprint grip/pose good (HOWL: "that's all good"). PaP skins: "much too bright and flat"; PTRS PaP silvered the scope glass.

## R43 — PaP depth (2026-12-10)
- waw_pap: silver 0.58 -> 0.40, shading gamma 0.8 -> 1.35 (gun's own shading reads through), engraving 0.18 -> 0.30 with darker grooves (x1.6), spec follows shading (0.55) instead of flat 0.7, gloss 0.78 -> 0.65, env 150 -> 90.
- PTRS scope keeps its normal material in PaP (its texture has the lens painted in). Rounds stay brass.

## R44 — purple Pack-a-Punched Wunderwaffe (2026-12-10)
- wunderwaffe_purple.py + fxwalk.py: the upgraded DG-2's red comes from 7 "_ug" effects in Der Riese's base map (tube/rail viewmodel glows, upgraded lightning bolt, muzzle flashes). The FX walker matches every effect's recorded length exactly; 489 colour keys hue-shifted to violet (280°), keeping brightness, saturation and alpha (white cores stay white).
- Der Riese base map (zombie_cod5_factory.ff, 62,147,776 bytes, matches the index) now ships in the build, edited in place at the same size.

## R45 — co-op upgrade prompts (2026-12-10)
- Parity audit of every shipped script (R44): only stock logic (Quick Revive solo lives, box rules, Shi solo perks) and developer aids (test points, Shi station placement) remain solo-only.
- Gap fixed: the 2.0 upgrade prompt was solo-only (a trigger shows one hint to everyone). Co-op owners who can upgrade now get a private on-screen prompt ("Hold [Use] to upgrade to X 2.0 [Cost: N]") at the machine. Quick Revive 2.0 got its own prompt text (O115_UP_QUICK).

## R46 — WaW map parity (2026-12-10)
- M2 and Browning (both in the shared patch, so no extra weapon slots) now register on all four WaW maps; both added to Nacht's custom box pool (since R24 the M2 hadn't been in it); the Browning works with Nacht's PaP list.
- Shi No Numa's upgraded Wunderwaffe also purple (same 7 effects in its base map).
- base_cache.py: the recoloured Shi/Der Riese base maps are cached (~12 s each), so the build fits one VM command. Background jobs on the VM are stopped when the launching command ends.

## R47 — Shi No Numa box leans Japanese (2026-12-10)
- HOWL: no weighting; take a couple of guns out so the Japanese guns (Type 100, Type 99 Arisaka) make up more of Shi's box and the four boxes differ more.
- Removed from Shi's box: M1 Garand (also in Verrückt's box; cleared from the shared patch via is_in_box at spawn, because Shi's own script has no spare compressed room) and MG42 (no longer imported to Shi; frees 2 weapon slots there).
- Shi box now: Type 100, Type 99, M1 Carbine, shotgun, BAR, PTRS, M2, Browning, Wunderwaffe, Ray Gun. Same in solo and co-op.
- Includes R46 (M2/Browning on all four WaW maps, purple Wunderwaffe on Shi and Der Riese).
- R47 console result (HOWL): all of it worked (Shi box, M2/Browning on all four WaW maps, purple Wunderwaffe on Shi).

## R48 — per-mode FOV, wider safe area, co-op Quick Revive prompts (2026-12-10)
- New eboot.bin (exe_options_r2.py, on Native-120Hz-Test1). Baked 90-degree preset routine flipped: gameplay reads cg_fov_default, menus get a fixed 65. cg_fov_default re-registered: default 100, max 160 (was 80), not archived. Script (o115_mode_fov) sets 100 solo / 90 co-op, decided once all players connect; late joiners included. Fallback if ignored: 100.
- Safe Area: safeAreaTweakable_horizontal/vertical max 0.9 -> 1.0. The menu arrows (+/-0.005, no menu limit) now reach the screen edge. Default and min stay 0.85.
- Co-op Quick Revive prompt said "Revive" (stock BO1 text). Now uses its own string, O115_PERK_QUICKREVIVE ("...to buy Quick Revive...").
- Co-op upgrade prompt overlapped the stock buy prompt. For a co-op player who can upgrade, the machine is now hidden from them, only the private 2.0 prompt shows, and their Use press does the upgrade. The machine is un-hidden for them once they no longer own the perk.

## R49 — FOV in Options, safe area to 1.25, darker WaW maps (2026-12-10)
- Options menu: "Team Indicator" (options_7, multiplayer-only) becomes FIELD OF VIEW, a selector over cg_fov_default with values 80/90/100/110 (fov_menu.py, same-size edit of patch_ui.ff, which overrides the front-end options menu). Replaces R48's automatic 100/90 script.
- eboot: gameplay reads cg_fov_default (menus fixed at 65); cg_fov_default default 100, max 160, saved with the profile (archive kept).
- Safe area: safeAreaTweakable_* and safeArea_* maxima -> 1.25 (R48: 1.0).
- Darker WaW maps (waw_vision.py): vision film dark tint x0.85 and mid tint x0.92; highlight tint unchanged, so lights, perk machines and PaP stand out. All four base maps (Nacht in the build; Verrückt, Shi, Der Riese via base_cache, now content-keyed).
- R49 (HOWL): looks good. Requested FOV options 65/90/100/110.
- R49 console: FOV always 65 in game, whatever is selected. New eboot active (old one = 90), so cg_fov_default stayed at its saved 65; the menu entry wasn't writing it.

## R51 — FOV menu fix (2026-12-10)
- Diff of options_6 (Look Sensitivity, float dvar, works) vs options_7: apart from text, position and name, one byte at three sites is 1 vs 8 (likely the selector's value type: float vs int). options_7 now uses 1 like options_6 (fov_menu.py).
- FOV values 65/90/100/110 (HOWL).
- If FOV is still stuck after selecting: next step is to check whether the menu writes the dvar at all (e.g. the Look Sensitivity mechanism).
- R51 console: menu only offers 100 and 110; in game the FOV is 65 whatever is picked.

## R52 — FOV fix, executable only (2026-12-10/11)
- cg_fov_default's registration never loaded its minimum (xmm1 left over from the previous call, apparently ~100): 65/90 were clamped away. The 8-byte max load becomes vxorps xmm1 (min 0) + vaddss xmm2,xmm0,xmm0 (max 200 = 2x default).
- A profile-settings setter (0xaeae0, via a function table) restores the profile's stored cg_fov_default (65) when a match loads, overriding the menu. It now returns immediately.
- Zones identical to R51; only eboot.bin changes.

## R53 — O115-Perk-Upgrades-R53-FOV-Debug-Browning (diagnostic)
- R52 eboot plus zones rebuilt from R51 sources, with a temporary on-screen readout: every 5 s for the first 30 s of a match the host sees `cg_fov_default <value>   cg_fov <value>`.
- Purpose: tell apart (a) the menu not writing cg_fov_default, (b) something resetting it at map load, (c) the projection not using it.
- Remove o115_fov_debug after the test.

## R54 — O115-Perk-Upgrades-R54-FOV-Fix-Browning
- Root cause of FOV always 65: pointer slot 0x2787ba0 is cg_fov, not cg_fov_default (the compiler stores each Dvar_Register result one call late; cg_fov_default's slot is 0x2787ba8). The gameplay branch at 0x75281 now reads 0x2787ba8.
- Root cause of the menu showing only 100/110: `vmovaps xmm1, xmm0` at 0x4329d6 sets min = default (100). Replaced with vxorps (min 0); max = 2 x default = 200.
- R52's ret at 0xaeae0 reverted (it was cg_fov's setter).
- R53 readout removed.
- R54 console test: FOV menu and in-game FOV work.

## R55 — O115-Perk-Upgrades-R55-Split-Focus-Browning
- R54 + split-screen focus: with two players on one console, while one has bled out (sessionstate spectator) the survivor gets the full screen; split returns when the other respawns. Uses the engine's server builtin splitViewAllowed(clientNum, state) (0x232630): state 0 pushes the client on the full-screen stack (0x400280), state 1 removes it. Guarded by IsSplitScreen() + IsPlayerOnSameMachine(); online co-op and solo unaffected. Script: o115_split_focus in o115_perk_upgrades.gsc.
- Same eboot as R54.
- R55 console test: split-screen full-screen on bleed-out works.
- R55 console test (2026-12-11): confirmed working — PaP camo on PTRS/MG42/Browning (incl. PTRS scope glass), co-op Quick Revive prompts/label + QR 2.0 reach and 1 s revives, Nacht co-op Quick Revive without power, purple PaP Wunderwaffe on Der Riese.

## R56 — O115-Perk-Upgrades-R56-Nacht-Guns-Browning (not console-tested)
- Nacht's Full Ahead guns ported to other maps (nacht_port.py): Mosin-Nagant on Verrückt; Panzerschreck and Scoped Mosin-Nagant on Der Riese. Box guns, $1000, with PaP upgrades (Winter's Bite, Longinus, Winter's Watch), solo and co-op.
- Built with Nacht's own pipeline from fullahead.ff, made portable: inline viewhands_usmc and empty strings (WaW-import style) instead of Nacht fixture pointers; clips go into the map patch; engraving by name (resident in common_zombie_patch). Rumble lookup fixed to use gun class in the portable copy.
- Cache: `python3 nacht_port.py prepare` (10 s) -> ~/work/base_cache/nacht_port.pkl; needs /tmp/common_zombie.raw and /tmp/factory.raw.
- Weapon totals: Verrückt 122 -> 124, Der Riese 121 -> 125 (limit 128).
- Same eboot as R54/R55.

## R57 — O115-Perk-Upgrades-R57-Perk-Lock-Fix-Browning (not console-tested)
- User report on R56: bought Jug while holding the M2 with 3 guns (Mule Kick): drink animation played, no Jug, then no buys and no weapon swapping (M2 still fired). Going down cleared it.
- Cause: perk_give_bottle_end waits for "weapon_change_complete" after switching back to the gun; it never arrived, so give_perk never ran and is_drinking stayed raised (laststand resets it).
- Fix (o115_perk_upgrades.py perks()): waittill_notify_or_timeout("weapon_change_complete", 2). Covers every perk machine and custom station (all call perk_give_bottle_end).
- Includes R56's Nacht gun ports (still untested).

## R58 — O115-Perk-Upgrades-R58-Red-Eyes-Browning (not console-tested)
- R57 + brighter super-sprinter eyes on Verrückt: o115_red_eye_fx colour (255,36,12) at 1.6x level, alpha x1.8 (glow 0x81->0xe8, flare 0x31->0x58), sprite sizes x1.4.
- Right eye now glows too (o115_sprinter_right_eyes in the shared perk script, finds zombies flagged no_eye_glow by the base sprinter script; tag J_EyeBall_RI). Base map unchanged.
- R58 console test: a stray red glow appeared on the right side of the head (right-eye joint), and the eyes were too bright.

## R59 — O115-Perk-Upgrades-R59-Red-Eyes-Toned-Browning (not console-tested)
- Right-eye glow removed (back to the base script's left eye only).
- Eye FX toned down: level x1.3, alpha x1.4, size x1.2 (R58: 1.6/1.8/1.4; R57 and earlier: 1/1/1).

## R60 — O115-Perk-Upgrades-R60-Blackout-Round-Browning (not console-tested)
- R59 + Verrückt Blackout round (o115_blackout.py, o115_blackout_* in o115_perk_upgrades.gsc). First on round 5-7, then every 4-5 rounds. Solo and co-op.
- During it: vision zombie_asylum_blackout (new rawfile in Verrückt's patch: shadows x0.35, mids x0.55, highlights x0.9, saturation x0.85, primary light dimmed), r_lightGridIntensity 0.6, thick near-black fog (setVolFog start 40, half 300), every zombie a red-eyed super sprinter, 60% of the normal zombie count, dog-round start/end music, "Blackout" text, Max Ammo at the last kill.
- After it: zombie_asylum vision, light grid 1.25 and Verrückt's own fog restored over 4 s.

## R61 — O115-Perk-Upgrades-R61-Blackout-Round-Browning (not console-tested; supersedes R60)
- R60 + HOWL: no super sprinters in regular rounds until the first Blackout round is over (level.o115_runners false until then; re-asserted after all_players_connected). Afterwards the map's own roll uses that round's chance (5% at round 5, +4%/round, max 35%).
- R61 console test: Blackout round works. HOWL: looks like a filter over the screen rather than the map's lighting turned down; could be a little darker.

## R62 — O115-Perk-Upgrades-R62-Blackout-Dark-Browning (not console-tested)
- Baked lightmaps can't be scaled at runtime (r_lightMap is a cheat-flagged debug enum; no lightmap intensity dvar), so the round now behaves more like real darkness:
  - Fog no longer an overlay: start 150 (was 40), half 650 (was 300), max opacity 0.85 (was 0.97), colour 0.02/0.02/0.026.
  - Vision: shadows x0.18, mids x0.40 of stock-darkened, highlights unchanged, S-curve toe x2.2 (crushes darks), bloom x3 so light sources glow, primary lights x0.8.
  - r_lightGridIntensity 0.35 (was 0.6): zombies, guns and machines lit mostly by nearby lights.

## R63 — O115-Perk-Upgrades-R63-Blackout-No-Text-Browning (not console-tested)
- R62 without the "Blackout" on-screen text (HOWL). Music, darkness, fog and sprinters unchanged.
- R63 console test: too dark; lights and eyes hard to make out.

## R64 — O115-Perk-Upgrades-R64-Blackout-Lighter-Browning (not console-tested)
- Blackout vision: shadows x0.28, mids x0.5, highlights unchanged, no S-curve toe change, bloom x2.5, primary lights x0.9. Light grid 0.5. Fog start 250, half 1000, max opacity 0.6.

## R65 — O115-Perk-Upgrades-R65-Jugg-Collision-Browning (not console-tested)
- R64 + Verrückt Jugg collision after the spawn-side perk swap (HOWL: "jugg has no collision when in the other room"). Jugg's collision is world geometry and stays put; Quick Revive's clip brush moves with Quick Revive. The swap now spawns a hidden collision_geo_64x64x256 at the moved Jugg (same pattern as BO1's Mule Kick clip). Edit in coop_parity.py (asylum map script).

## R66 — O115-Perk-Upgrades-R66-Blackout-Colour-Browning (not console-tested)
- R65 + HOWL: "filter crushing the colors of the lights". Blackout vision now: shadows x0.3, mids x0.65, highlights, saturation and primary lights unchanged, bloom x1.8. Light grid 0.5 and R64 fog kept.
- Super sprinters (regular and Blackout) spawn with 110% of the round's zombie health (o115_sprinter_health, Verrückt only).
- Housekeeping: VM disk filled during the zip step; removed R52-R65 build copies from the VM (all remain in BO1 115\Downloads). Executable notes now at ~/work/exe/EXECUTABLE.txt.

## R67 — O115-Perk-Upgrades-R67-Kremlin-Names-Browning (not console-tested)
- R66 + new PaP names (HOWL: too close to Winter's Howl): Mosin-Nagant -> "Kremlin Kiss", Scoped Mosin-Nagant -> "Kremlin Sentry". Nacht's patch edited in place (same length, padded); Verrückt/Der Riese ports use nacht_port.PAP_NAMES.

## R68 — O115-Perk-Upgrades-R68-DT2-MaxAmmo-BAR-Browning (not console-tested)
- Double Tap 2.0: the second bullet is now counted in the hit (2x damage per bullet, same frame) for every bullet weapon, instead of a scripted MagicBullet fired after the shot. Shotguns stay 1.5x per pellet. Wonder weapons excluded.
- Max Ammo also fills the loaded magazine of every primary (and dual-wield left guns); M2 fuel unchanged (own refill).
- PaP BAR recoil (all maps): zombie_bar_bipod_upgraded kicks hard (2.5-4 deg up, +/-2 deg side per shot) when standing; zombie_bar_upgraded kicks hard when crouched.
- Blackout round start also plays zmb_turn_on (Verrückt's power-on zombie scream).
- Super sprinters: 120% of the round's zombie health (was 110%).

## R69 — O115-Perk-Upgrades-R69-DT2-Two-Tracers-Browning (not console-tested)
- R68 + Double Tap 2.0 back to a real second bullet (HOWL: wants two tracers and two holes): MagicBullet on the same server frame as the shot, from tag_weapon_right + 24 forward (visible tracer), aimed up to +/-0.35 deg off the first. The R68 2x damage is removed; shotguns 1.5x per pellet.
- R69 console test (HOWL 'thats done'): Double Tap 2.0 second bullet OK.

## R70 — O115-Perk-Upgrades-R70-Stamin-Knuckle-Browning (not console-tested)
- PaP BAR kick ~35% lower: 1.6-2.6 deg up, +/-1.3 deg side per shot (was 2.5-4 / 2).
- Stamin-Up 2.0 reworked (HOWL): no infinite sprint. Crouch-walking 1.35x; a reload or throw/equipment use started within 0.4 s of sprinting keeps 1.5x (sprint) speed until it finishes (engine ends the sprint itself; no native sprint-reload). Backpedal/strafe boost kept. SetMoveSpeedScale reset to 1 when the perk ends.
- 2.0 perk upgrades play the Pack-a-Punch knuckle-crack (own begin/end; the stock one takes the gun), then grant the perk and switch back to the gun that was out. Going down during it cancels.

## R71 — O115-Perk-Upgrades-R71-Blackout-Nacht-Light-Browning (not console-tested)
- Night sky textures generated (BO1 115\sky_preview\night: cube map faces, cloud layer, noise) but NOT in game: every BO1 sky material holds a single cube map and the engine loads no second sky, so the textures can't be swapped only for Blackout. r_skyTransition is just a shader constant inside the one material.
- Blackout lighting now matches Nacht (HOWL), no dark filter: vision = Nacht's zombie_prototype.vision as darkened in the mod (dark x0.85, mid x0.92), light grid 1.45 / contrast 0.15, Nacht's fog (start 220, half 948.75, grey 0.5, scale 3.03). Sky cooled with r_skyColorTemp 11000 K and r_skyTransition 1 (experiment). All restored after the round (6500 K, transition 0, grid 1.25/0.2, Verrückt fog).

## R72 — O115-Perk-Upgrades-R72-Blackout-Night-Sky-Browning (not console-tested)
- Night sky in game for Blackout, Moon's way (HOWL pointed at Moon's sky change): Moon's single sky cube map holds the space sky in the upper half of each face and Earth's sky mirrored in the lower half; r_skyTransition 0/1 picks the half (zombie_moon.csc / _wasteland). Verrückt's lower half was flat grey, so blackout_sky.py writes the generated night sky there (mirrored; bottom face oriented by matching Moon's continuous lower sky, edge error ~1/255). Same image size; the base still fits its original file size.
- Blackout fades r_skyTransition 0 -> 1 over 3 s and back over 4 s at round end. r_skyColorTemp change from R71 removed. Nacht lighting from R71 kept (no dark filter).
- base_cache keys now include blackout_sky.py + the face strip (Shi/Der Riese caches rebuilt).

## R73 — O115-Perk-Upgrades-R73-Blackout-Eclipse-Moon-Browning (not console-tested)
- Blackout = Shangri-La eclipse + Moon (HOWL):
  - Eclipse: SetSunLight(0.30, 0.37, 0.50) and r_lightTweakSunLight x0.45 (real sun lighting; ResetSunLight + original strength restored after), sky strobes 8x with growing gaps then fades over 2 s into the R72 night sky (cube map lower half), eclipse fog (start 151.6, half 136.1, grey 0.17, opacity 0.59).
  - Moon: zombie_moon.vision as the Blackout vision (Verrückt's own saturation kept, 0.7157/0.6035/0.5123, so light colours aren't crushed), light grid 1.2 / contrast 0.2.
- Solo test trigger: prone + hold Use 2 s -> next round is a Blackout round.
- R73 console test: sky looked wrong (lower half solid grey, night looked squished), night sky pixelated, not much darker than a regular round. HOWL: no flicker, just a fade.

## R74 — O115-Perk-Upgrades-R74-Blackout-Darker-Sky-Browning (not console-tested)
- Cube-map split re-measured: both skies meet at row 256 (Verrückt grey starts at 256, Moon's halves meet at 258-260), so the mirror was right; the grey lower sky was the eclipse fog (grey, volumetric, low base). Fog now near-black blue (0.03/0.035/0.05), opacity 0.45.
- Pixelation = BC1 banding of very dark gradients: night sky regenerated stored 2.5x brighter with a +/-3 dither and softer, larger stars (sky_preview/night/zombie_asylum_ft_daynight_v2_all_faces.png); dimmed in the renderer during Blackout with r_sky_intensity_useDebugValues 1 + factor0/1 0.4 (Moon uses these), restored 4.1 s after the round ends.
- Sky: plain 3 s fade (no strobe).
- Darker: SetSunLight(0.20, 0.25, 0.36), sun strength x0.2 (was x0.45), light grid 0.9 (was 1.2). Moon vision kept.
- R74 console test: "looked way better". Wants it darker on the map; a hard line above the moon (its halo ran into the next cube face). Keep the moon, move it.

## R75 — O115-Perk-Upgrades-R75-Blackout-Moon-Moved-Browning (not console-tested)
- Moon moved lower (~22 deg up, was ~15 px from the face edge) with a tighter halo that fades out inside its own face: no seam (sky_preview/night/zombie_asylum_ft_daynight_v3_all_faces.png).
- Darker: sun strength x0.05 (was x0.2), light grid 0.6 (was 0.9), fog opacity 0.55 (was 0.45).
- Slight blue tone (HOWL): Blackout vision shadows and mid-tones x(0.92, 0.97, 1.08); highlights unchanged.

## R76 — O115-Perk-Upgrades-R76-Blackout-Seamless-Browning (not console-tested)
- Blackout round: no power-up drops except the end-of-round Max Ammo (every zombie spawned during it gets no_powerups; the Max Ammo is a specific drop). Regular rounds unchanged.
- Moon removed from the night sky (too pixelated) — sky_preview/night/zombie_asylum_ft_daynight_v4_nomoon_all_faces.png.
- Seamless transition: o115_blackout_light blends sun colour (1 0.76 0.36 -> 0.20 0.25 0.36), sun strength (-> 5%), sky brightness (-> 40%) and r_skyTransition together over 3 s (4 s back), alongside the vision and fog fades; ResetSunLight at the end.
- Machine brightness reverted: the light grid is no longer changed during Blackout.
- Fog blue: colour 0.035/0.065/0.14, sun-side 0.08/0.14/0.28, opacity 0.55.
- R76 console test: "looks insane now".

## R77 — O115-Perk-Upgrades-R77-Blackout-Blue-Lamps-Browning (not console-tested)
- Verrückt's 23 real-time primary lights (all script-named): during Blackout the non-flame ones blend to moonlight blue (0.35, 0.5, 0.9) over 3 s and back over 4 s (SetLightColor; originals from GetLightColor). Turned blue: fire_flicker pl 4, 5, 17, 20 (no fire effect within 200+ units), all elect_light, lamp_light. Kept orange (flames, matched to placed fire effects): pl 10, 14, 15 (fire_detail/fire_static_small 22-126 units away) and pl 13 (dlight_fire_glow 76 / god_ray_fire_ribbon 42). pl 26 already blue: unchanged.
- Baked lightmaps (bounce light) are unchanged; only the lamps' direct light is recoloured.

## R78 — O115-Perk-Upgrades-R78-Blackout-Laugh-Browning (not console-tested)
- R77 + the maniacal laugh at Blackout start: zmb_ann_vox_laugh_l 2 s after zmb_turn_on, as in Verrückt's power-on (clientscripts/zombie_cod5_asylum_amb.csc). Both aliases are in common_zombie.

## R79 — O115-Perk-Upgrades-R79-Blackout-Floor-Fog-Browning (not console-tested)
- Thicker Blackout fog: start 100 (was 151.6), opacity 0.72 (was 0.55), same blue.
- Floor fog: Verrückt's own fog_low_floor / fog_low_thick effects on up to 30 path nodes >= 220 units apart (GetAllNodes), started over ~3 s (SpawnFx/TriggerFx), deleted at round end.
- Round start sound: only the maniacal laugh (zmb_ann_vox_laugh_l), immediately; scream and dog-round start music removed (HOWL). End-of-round dog-round sting kept.

## R80 — O115-Perk-Upgrades-R80-Blackout-Music-Laugh-Browning (not console-tested)
- R79 with the dog-round start music back (HOWL): round start = mus_zombie_dog_start + the maniacal laugh; no scream. End sting unchanged.

## Status — 2026-12-11 (HOWL: mark everything complete for now)
Current build: O115-Perk-Upgrades-R80-Blackout-Music-Laugh-Browning (eboot from R54: FOV menu + safe area 1.25).
Complete:
- FOV Options entry (65/90/100/110), safe area to 1.25, split-screen full screen on bleed-out.
- Nacht guns ported: Mosin-Nagant (Verrückt), Panzerschreck + Scoped Mosin-Nagant (Der Riese); PaP names Kremlin Kiss / Kremlin Sentry.
- Perk-drink lock fix (2 s timeout), Max Ammo fills the loaded magazine, Double Tap 2.0 real second bullet, PaP BAR stance recoil, Stamin-Up 2.0 rework, knuckle-crack on 2.0 upgrades.
- Super sprinters: 120% health, off in regular rounds until the first Blackout, red eyes (left eye).
- Verrückt Blackout round: every 4-5 rounds (first 5-7), red-eyed sprinters, 60% count, no drops but the end Max Ammo, Moon/eclipse lighting (sun to moonlight, Moon vision with blue tone), night sky via r_skyTransition (Moon's cube-map trick, no moon), blue lamps except flame lights, thick blue fog + floor fog, dog-round music + laugh, seamless 3 s / 4 s transitions. Solo test trigger: prone + hold Use 2 s.
- Jugg collision after the Verrückt spawn-side perk swap.
Open / paused:
- M1 Garand with grenade launcher (Shi): research done, launcher template found (GARAND_GL_NOTES.md); not built.
- Nacht special round: ideas listed (Air Raid, Crawler Swarm, Burning, Siege, Gas, Phantom, Headhunter, Brute, Radio, Blood Moon); not started.

## R81 — Character casting (O115-Perk-Upgrades-R81-Characters-Browning)
- Verrückt: solo always Dempsey; co-op/split-screen: one random player is Dempsey, others get distinct random characters.
- Shi No Numa / Der Riese: solo always Richtofen; co-op/split-screen: one random player is Richtofen, others distinct random.
- Nacht and BO1 maps unchanged (solo stays random).
- Character persists across bleed-out respawns (stored per player). VO, viewmodel arms and favourite-weapon lines follow the character.
- Code: o115_cast_init / o115_cast_model / o115_cast_assign in o115_perk_upgrades.gsc (wraps the map's give_player_model_override).

## Shi No Numa easter egg — design (not built yet)
0. Diary locked in a German footlocker (ported from Rebirth) in Doctor's Quarters; lock glows once all 4 huts are open; shoot with any PaP bullet weapon to open.
1. Open the diary (hold Use; maniac laughs).
2. Comm Room: 3 story radios in order (wrong order resets).
3. Comm Room transmitter: 3 hidden radios → secret broadcast.
4. Fishing Hut: reel in the rusted cog at the dock (hold Use 20 s, interrupted by damage).
5. Flogger: 15 kills in one activation → bloody cog.
6. Zipline: ride carrying the cog (walking/downed → returns to flogger).
7. Zipline: insert cog in lever, 10 platform kills → pulleys spin, meteor hums.
8. Storage Hut: cog opens crate → empty 115 jar.
9. Meteor: shoot with PaP Wunderwaffe, then 30 PaP Wunderwaffe souls near it → meteor turns blue and glows blue.
10. Fill the jar, carry to diary within 90 s (no zipline; down/timeout → back to meteor) → diary powered, all players get all perks, completion saved (getdstat/setdstat) for the Moon gate. Game continues.
11. Optional: powered diary activates a teleporter (Der Riese pad model) → Beauty of Annihilation game-over riff → game ends. Location: TBD (user has a screenshot idea).
- DIFFICULTY NOTE (provisional, revisit if steps/items change): 15 flogger kills, 10 zipline kills, 30 souls, 20 s reel, 90 s jar carry.
- No safe model exists in any BO1 zone; footlocker chosen (check for a lid joint; else burst FX to open).
- Teleporter finale (decided): pad in the starting building upstairs, in front of the hay wall under the lantern (next to the Storage door). Kino spawn-room pad model + FX ported.
  Prompts: "Link not active." -> with powered diary "Hold [Use] to link pad with core" -> 10 s charge -> "Hold [Use] to use teleporter" -> Beauty of Annihilation game-over riff -> game ends.
  From the link onward: endless horde until the game ends. All zombies sprint, near-zero spawn delay, round never runs out (zombie_total kept topped up), max zombies alive at once (24), no powerup drops. Ends only by using the teleporter or everyone going down.
- Correction: Beauty of Annihilation riff plays ONLY on the game-over screen after the teleporter is used to end the game. Linking/charging uses Kino's teleporter sounds only; normal game-over (everyone down) keeps the stock music.

## R82 — Shi egg step 0/1: diary in the footlocker (O115-Perk-Upgrades-R82-Shi-Diary-Safe)
- No safe exists in any BO1 zone; Rebirth's German footlocker (p_ger_footlocker) is ported into Shi's patch, split by shi_safe.py into o115_footlocker_body + o115_footlocker_lid (lid hinged at the back edge; inner liners so the open box isn't see-through).
- Placed in the hut with Richtofen's book shelf (northeast_building, by book_trig): origin (11320, 3590, -628.3), yaw 228. FIRST-GUESS placement — needs screenshots.
- All 4 huts open (northeast/northwest/southeast/southwest_building_unlocked) -> clank + green light on the lock.
- Shoot it with any Pack-a-Punched bullet weapon (MOD_PISTOL/RIFLE_BULLET, weapon name contains _upgraded) -> sparks + dust, lid swings open, maniac laughs, diary (clutter_berlin_books_single) inside.
- Step 1: hold Use ~1 s looking at the diary within 80 units -> diary lifts, sparks, laughs again; level.o115_egg_step = 2.
- Needs /tmp/rebirth_full.raw (unpack rebirth.ff) before building.
- Unknowns to check: footlocker position/height/facing, lid opening direction (RotateRoll +105), lid/liner look, whether bullets register on the footlocker.

## R83 — Shi footlocker fixes (O115-Perk-Upgrades-R83-Shi-Safe-Desk)
- R82 result: inside rendered wrong (liners lit from outside), footlocker in the middle of the room.
- Liners now use the lid top's upward normal/tangent, so the inside is lit like an open box.
- Moved onto the metal desk by the hut door (static_berlin_metal_desk at 11389.7 3233.3 -626, top -592), yaw 90, front facing the drawer side.
- Teleporter not built yet (planned after the quest steps).

## R84 — Shi footlocker lining (O115-Perk-Upgrades-R84-Shi-Safe-Lining)
- Inside was transparent: the model's 2nd surface is only its far LOD, never drawn up close.
- Lining now built from surface-0 triangles/vertices each half doesn't use: body gets floor + 4 inner walls, lid gets underside + inner rim; lid-top wood UVs, proper inward normals. Far LOD box squashed to each half.
- Still on the desk (11390.7 3233.3 -592, yaw 90).

## R85 — Shi footlocker moved to the inside desk (O115-Perk-Upgrades-R85-Shi-Safe-Desk2)
- R84: footlocker missing at the desk. The R83/R84 desk (11389.7 3233.3) sits at the NE hut door — wrong desk.
- Now on the desk inside the hut: static_berlin_metal_desk at (11760.8 3529.2 -585) yaw -132 -> footlocker origin (11760.1 3529.9 -551), yaw 48 (front away from the corrugated wall).
- BUILD FOLDER RULE (from now on): only game files — eboot.bin, ampr_emu.index, zone/common/*.ff. No EXECUTABLE.txt, INSTALL.txt, Update Options, XML preview, fov script.
- BUILD FOLDER RULE (updated): only files altered since the previous delivered build. pack_changed.py compares against ~/work/installed (full set as of R85) and strips unchanged files.

## R86 — Shi unlock-all test aid (O115-Perk-Upgrades-R86-Shi-Unlock-All)
- Solo only, Shi No Numa: go prone + hold Use 2 s -> every zombie_door and zombie_debris opens (forced trigger, free), so all 4 huts unlock.
- Delivery folder now holds only changed files (pack_changed.py).

## R87 — Shi footlocker back on the screenshot desk (O115-Perk-Upgrades-R87-Shi-Safe-Desk)
- HOWL's desk screenshots (desk + side table with ammo box, lantern-table room beyond, seen from the hut door) = static_berlin_metal_desk at 11389.7 3233.3 -626 (the R83/R84 desk). R85's desk was wrong.
- Footlocker origin (11390.7 3233.3 -592), yaw 90.
- Stock book_trig at the shelf (maniac laughs) turned off; the diary in the footlocker is the only trigger now.
- If the footlocker is still invisible: use the unlock-all aid (prone + hold Use 2 s) and look for the green lock light at the desk. Light but no box = model problem.

## R88 — Shi footlocker placement tool (O115-Perk-Upgrades-R88-Shi-Safe-Place-Tool)
- HOWL's right/wrong screenshots: two desks seen through two doorways; position can't be read from photos.
- Solo Shi aid: crouch, look at the spot, hold Use 2 s -> footlocker (lid + diary) moves to the look point, front facing the player; IPrintLnBold "SAFE x y z YAW n". Works until the safe is opened.
- Next: bake HOWL's printed coordinates in as the default spot.

## R89 — Shi footlocker at HOWL's spot (O115-Perk-Upgrades-R89-Shi-Safe-Placed)
- R88 tool worked (footlocker renders, IPrintLnBold shows on console). HOWL's spot: SAFE 11476 3165 -655.8 YAW -47 -> now the default.
- Diary trigger follows the diary; the stock shelf book trigger stays off; maniac_l / maniac_r laugh speakers are moved to the footlocker (40 units either side, 40 up) when they play.
- Diary vanished on Use in R88: removed the diary lift (MoveZ) — the diary now stays put in the footlocker.
- Placement tool kept (solo, crouch + hold Use 2 s) until the quest is done.

## NOTE (bug, not fixed yet): unscoped Mosin (Kremlin Kiss line, nacht_port MOSIN) doesn't do the triple fire on other maps (Verrückt), unlike on Nacht.

## R90 — carry the diary (O115-Perk-Upgrades-R90-Shi-Carry-Diary)
- Hold Use on the diary -> sparks + laughs, diary is picked up ("You picked up Richtofen's diary"); carried until placed on the charging table with the 115 jar (later step; table TBD).
- Carrier goes down / disconnects -> diary returns to the footlocker with a dust puff ("Richtofen's diary returned to the footlocker"), anyone can pick it up again.
- Next quest step: step 2, the three story radios in order.

## Shi egg — charging desk spots (from HOWL, placed with the R88 tool)
- Diary spot: 11611 3031 -622, yaw -44.  115 jar spot: 11634 3009 -621.7, yaw -44 (same desk, side by side).
- Final step (revised): only once the 115 jar is FULL can the diary and the jar be set down here (Use with each). Then Use -> the jar drains into the diary, the diary glows/pulses blue and can be picked up again; the empty jar stays on the desk. Charged diary then = reward (all perks) + key for the teleporter link.
- Only Richtofen (character 3; always present on Shi since R81 casting) can pick up the CHARGED diary. Other players holding Use get nothing (maybe a laugh / "only Richtofen" line).

## R91 — diary on the belt (O115-Perk-Upgrades-R91-Shi-Diary-Belt)
- Carried (uncharged) diary = clutter_berlin_books_single linked to the carrier's j_spinelower, offset (-3,-7,0) angles (0,90,90) — FIRST GUESS, needs a co-op/3rd-person look. Removed when the diary returns to the footlocker.
- Planned: charged diary on the same spot, pulsing blue, Richtofen only.

## R92 — Shi egg step 2: story radios (O115-Perk-Upgrades-R92-Shi-Radios)
- Story radios (upstairs main building): radio_one (9683 605 -453), radio_two (10447 543 -472), radio_three_trigger (9991 554 -445). Starts once the diary has been picked up (step 2).
- Random order each attempt. Next correct radio: faint amb_sparks + switch_sparks FX every 3-5 s. Anyone can use any radio; no waiting between radios.
- Correct: that radio loops static_loop; player says ("general","yes"). Wrong: zmb_ann_vox_laugh_l (2D), all radios silenced, step locked until the next round (between_round_over), then a new order.
- All three: static bursts -> attic PA "secret_message" -> static -> maniac laughs; last player says ("eggs","achievement"); step 3.
- Stock radio counter set to -1000 so Shi's own broadcast never fires separately.
- Voice lines: diary pickup -> ("eggs","music_activate") (Shi's own secret line, known to exist). "general/yes" and "eggs/achievement" may not be in Shi's sound bank — report if silent.
- R93: Richtofen's laugh removed from the radio completion (wrong-radio zombie laugh stays).

## R94 (O115-Perk-Upgrades-R94-Shi-Diary-Hidden)
- Carried diary no longer shown on the player's belt (decision: not visible, charged or uncharged).
- Richtofen's maniac laugh removed from the footlocker opening and the diary pickup; it is saved for when Richtofen picks up the CHARGED diary.

## R95 (O115-Perk-Upgrades-R95-Shi-Radio-Round-Reset)
- Radios part-way done when a new round starts -> zombie laugh, radios silenced, new order; can restart immediately that round.
- Radio cue is audio only (amb_sparks); the spark FX was removed.

## R96 — Shi egg step 3: hidden radios (O115-Perk-Upgrades-R96-Shi-Hidden-Radios)
- superegg_radio_trigger_1 (12383 -1519 -608, southeast), _2 (7508 -1367 -649, southwest), _3 (11484 3089 -625, Doctor's Quarters). Any order, progress kept across rounds.
- Before step 3: Use -> one static burst (stock static loop is cancelled). In step 3: found radio keeps a static loop; player says general/yes.
- All three: static bursts -> attic PA "superegg_secret_message" -> static; last player says eggs/achievement; step 4 (Fishing Hut cog).
- Sound comes from the radio set nearest each trigger (stock radio 3's sound origin is misplaced at 11151 3311).
- Stock superegg counter set to -1000 so the stock broadcast never fires on its own.
- R97 (O115-Perk-Upgrades-R97-Shi-Hidden-Radio-Crackle): during step 3 each unfound hidden radio gives a faint amb_sparks crackle every 3-5 s.

## R98 — Shi egg step 3 reworked: 4 random hut radios (O115-Perk-Upgrades-R98-Shi-Hidden-Radios-Random)
- Each game one radio set is picked at random from each hut: SW radio station (12 sets), NW (3), Doctor's Quarters NE (5), SE (3). Headsets excluded.
- Step 3: each picked radio crackles (amb_sparks) and sparks (switch_sparks, inside the set) every 3-5 s.
- Activated by a Pack-a-Punched BULLET shot: aim trace hit within 14 units of the set. Excluded: Wunderwaffe (tesla), Ray Gun, Thundergun, Winter's Howl, Mustang & Sally, launchers, grenades.
- Tuned-in radio: spark + steady static loop, player says general/yes. All four: static -> attic "superegg_secret_message" -> static; eggs/achievement; step 4.
- Stock hidden-radio triggers now only give a static burst.

## R99 — aim tool (O115-Perk-Upgrades-R99-Shi-Aim-Tool)
- Solo Shi: after the footlocker is open, crouch + hold Use 2 s prints "AIM x y z" of the aimed-at point (before it's open, the same combo still moves the footlocker).
- Step 4 plan (HOWL): grab the fishing pole in the Fishing Hut first; only the pole holder can reel in the bubbling cog. Fishing Hut = northwest hut (fish floats zombie_sumpf_fish_float around 8000-8800, 3000-3700). No "fishing pole" xmodel by name in Shi -> need the pole's AIM point to identify it (static model can be swapped for a script copy; brush can't be removed).
- R99 re-packed with ampr_emu.index (index now always ships: a zone file whose size changed with an older index installed fails at the loading screen).

## R100 — Shi egg step 4: fishing (O115-Perk-Upgrades-R100-Shi-Fishing)
- The fishing pole (rod in the rope coil by the sandbags, AIM 8010 3518 -647) is part of the map geometry (no xmodel near it) -> it can't vanish; grabbing it (look + hold Use 0.75 s within 80) makes you the pole holder ("You picked up the fishing pole").
- Cog spot: random each game from 6 fish-float spots on the Fishing Hut water; splash FX (rise_burst_water_swmp) every ~2 s.
- Pole holder within 110 units of the spot: hold Use 20 s ("Reeling..."); letting go or taking damage -> "The line went slack", start over.
- Caught: "You fished out a rusted cog", eggs/music_activate line, step 5. Down with the pole -> pole back; down with the cog -> cog sinks, pole must be grabbed again.
- Cog model (Shangri-La p_ztem_pap_gear, scaled down, rusty) not ported yet — not needed until the Flogger step.
- R101 (O115-Perk-Upgrades-R101-Shi-Reel-Bar): reeling shows Moon's hacker progress bar (maps\_hud_util createPrimaryProgressBar/updateBar, 20 s) with the zmb_progress_bar loop sound; removed when done or interrupted.

## R102 — radio step debugging (O115-Perk-Upgrades-R102-Shi-Radio-Debug)
- HOWL (R101): all three story radios used, no laugh and no broadcast; stock buzzing kept going.
- Debug printouts (level.o115_egg_debug = true, remove before release): "RADIO ORDER a b c" when an order is drawn; "RADIO n STEP s NEXT k LOCKED b" on every story-radio use (0 = radio_one at the west end, 1 = radio_two at the east end near spawn, 2 = radio_three in the middle under the attic speaker).
- Fixes: re-using an already-tuned radio is ignored (was counted as wrong); our loop stop/start waits 0.1 s so the stock one-shot static loop can't override it.
- Richtofen picking up the diary uses his Pack-a-Punch pickup line (weapon_pickup/upgrade = "stay away, this is mine"); others keep eggs/music_activate.

## R103 (O115-Perk-Upgrades-R103-Shi-Radio-Fail-Sound)
- R102 result: step 2 works (lock on purpose, then next round correct order -> secret transmission). But no failure sound: the 2D announcer laugh is silent on Shi.
- Wrong radio now also plays zmb_ann_vox_laugh_l and zmb_laugh_child at the radio itself, and the player says general/no. Need HOWL to report which of these are audible.
- Debug printouts switched off (level.o115_egg_debug = false; flip to true to bring them back).

## R104 — step 3 finale radio (O115-Perk-Upgrades-R104-Shi-Broadcast-Radio)
- After the 4 random radios are shot: they go quiet; the radio set in the upstairs room behind the spawn door (sumpf_kzmb, 10420 1130 -467; HOWL's AIM 10418 1137 -463) hisses until someone looks at it and holds Use 0.5 s -> static, "yes" line, attic "superegg_secret_message" (second secret transmission), step 4.
- Wanted (not done): Der Riese flytrap hit sound "object_hit" on each radio hit. It is a loaded mp3 inside Der Riese's single sound-bank asset (kind 13); Shi has its own bank. Needs an alias appended to Shi's bank — research task.

## R105 — Der Riese flytrap sound on Shi (O115-Perk-Upgrades-R105-Shi-Flytrap-Sound)
- Sound banks decoded (sndwalk.py): header 72 B (name*, aliasCount, alias*, index*, 5172, radverbCount, radverbs*, 0, ptr*), list array 32 B each, per-list inline data (SndAlias 104 B + strings + SoundFile 16 + LoadedSound 80 + file name + seek table + mp3), index (u16 value,u16 next; slot = id % count), radverbs 96 B. Walks all 1924 Der Riese / 1875 Shi aliases cleanly.
- shi_sound.py builds a new 1-alias bank "o115_sumpf.all" (asset kind 9) in Shi's patch with Der Riese's "object_hit" (inline mp3, 13 KB). Played when a step-3 radio is shot.
- Step 2 cue: "static" burst instead of amb_sparks (lost under Quick Revive's hum).
- Untested risk: whether the game accepts a second sound bank from a patch zone. If Shi fails to load, this is the first suspect.

## R106 — step 3 radios rebuilt on real radio entities (O115-Perk-Upgrades-R106-Shi-Radio-Entities)
- R105: sparks appeared in non-radio objects and off-centre; shots never registered. Cause: the static-model positions from my map scan are unreliable (same problem as the desk heights).
- Now the picks come from the radio script models (targetname kzmb) by hut: SW 1 (7508.6 -1369.7), Doctor's Quarters 3, SE 2. Spark at the set's centre; hits detected by SetCanDamage on the model itself (exact).
- Fishing Hut (NW) has no radio entity: uses the static radio set at (8164 3031 -635) with aim detection — position needs HOWL's AIM confirmation.
- Debug prints on again: "HIDDEN RADIO h HIT n/4" per hit (h: 0 SW, 1 NW Fishing Hut, 2 Doctor's Quarters, 3 SE).

## R107 (O115-Perk-Upgrades-R107-Shi-Fishing-Radios)
- Fishing Hut step-3 radio picked at random from HOWL's 4 AIM points: (8170 3026 -633.9) cart top, (8168 3024 -642.7) cart lower, (8123 3237 -596.7) wall shelf, (8384 3612 -630.5) on the crate. Aim-detected within 12 units; spark at the aimed front face.

## R108 (O115-Perk-Upgrades-R108-Shi-SW-Radios)
- Southwest hut pool = its radio entity (7508.6 -1369.7) + 8 static sets from HOWL's AIM shots: 7666 -1213 -642.4 (desk), 7539 -1402 -619 (shelf), 8060 -1177 -651.6 / -658.7 (cart top/lower), 7509 -1432 -609.2 / -617.7 (shelf stack), 7480 -1461 -619.3, 7497 -1450 -638.5.
- Static radios (SW + Fishing Hut) hit by aim within 8 units of the spark (tighter, since some sets are stacked 8 units apart). Entity radios still use real damage.

## R109 (O115-Perk-Upgrades-R109-Shi-Flytrap-Revoice)
- R108: flytrap sound silent (no zone in the game carries a sound bank in a patch — the R105 patch bank was ignored), and the 5th radio only played a Shi radio song.
- Flytrap sound now voiced INTO Shi's own bank (base zone zombie_cod5_sumpf.ff): unused alias "comp_loop" (Verrückt computer loop, never played on Shi) takes Der Riese object_hit's playback parameters, format and mp3 data in place (same raw size, rest zero-padded). Step-3 hits play "comp_loop". Patch bank removed. base_cache rebuilt (key includes shi_sound.py, sndwalk.py).
- The 5th radio (sumpf_kzmb) is Shi's song radio: during step 3 level.music_override = true (no songs from shooting radios), and the 5th radio starts the broadcast when SHOT (any weapon) or held Use on. music_override back to false after the broadcast.
- Delivery includes Shi's base zone again (zombie_cod5_sumpf.ff).

## R110 (O115-Perk-Upgrades-R110-Shi-Revoice-Off)
- R109 crashed Shi right after spawning (character drops in, game closes). Suspect: the re-voiced comp_loop alias in Shi's base bank (sound system touches it at spawn, e.g. an ambient package).
- Re-voice disabled (base_cache sound=False), Shi base rebuilt without it; step-3 hits play "static" for now. 5th-radio shot activation + no radio songs during step 3 kept.
- R111 (O115-Perk-Upgrades-R111-Shi-Radio-Confirm): step-3 radio hit plays zmb_spawn_powerup (power-up drop sparkle, shared bank) — HOWL's pick. Flytrap sound shelved.

## R112 — step 3 finish on the SW control panel (O115-Perk-Upgrades-R112-Shi-Radio-Panel)
- Control panel in the southwest hut (HOWL AIM 7702 -1123 -638.2): red light (zapper_light_notready) from the start of step 3. After all 4 radios are shot, hold Use on it -> green light (zapper_light_ready, same as the footlocker lock), power-up sparkle, "yes" line, attic "superegg_secret_message", step 4. The song radio upstairs is no longer part of the step.

## R113 — step 4 bubbles in the walkways (O115-Perk-Upgrades-R113-Shi-Walkway-Bubbles)
- Bubbles only appear once the fishing pole is grabbed. Spot = random walkway (main hut -> each of the 4 huts), random one of 6 water pathnodes per walkway (24 spots, from map pathnodes below z -655).
- Letting go / taking damage while reeling: "The line went slack - the bubbles moved"; bubbles jump to a different random spot (any walkway).
- Pole holder goes down: pole back, bubbles stop until it's grabbed again. Down with the cog: cog sinks, pole must be grabbed again.
- R114 (O115-Perk-Upgrades-R114-Shi-Bubbles-Fix): R113 'uninitialized variable spot' compile error fixed (spot set before the retry loop). Note: GSC rejects variables first assigned inside a loop and used after it.

## Cog = Shangri-La valve wheel (HOWL's pick) — skins made, not in game yet
- Model: p_ztem_valve_wheel (temple), 1 bone / 1 surface, ~15 units. Original texture: p_ztem_container_wheel_lock_c (256x256 BC1) + spec (BC3, gloss in alpha) + normal, pulled from images.pak.
- cog_textures.py makes rusty / bloody / gold colour + spec PNGs (cog_tex/); render_cog.py previews them on the model (sky_preview/cog_skins.png).
- Plan: port the wheel 3x (o115_cog_rusty / _bloody / _gold) with embedded BC1/BC3 images (waw_textures.bo1_image), when the Flogger step is built. Gold use TBD.
- HOWL: the gold cog must be a SHINY material like the Pack-a-Punched Wunderwaffe/PaP guns, not just a yellow texture. Plan: give o115_cog_gold a weapon "hero" technique as PaP weapons use (mc_l_sm_r0c0d0n0s0_wpn_clrdtl_hero / mc_l_sm_r0c0n0s0_wpn_clrdtl_hero, resident in Shi and common_zombie), material laid out like a PaP weapon material (colour + normal + gold-tinted spec + detail/camo slot), so it gets the same environment reflections and sheen. Rusty/bloody keep the wheel's own mc_l_sm_r0c0n0s0.

## R115 (built, folded into R116): steps 2/3/4 on separate rounds (each waits for a round after the previous step finished); step 3 finish = 3 white sun flashes + zmb_lightning_l thunder + light shake. Splash sound tried (zmb_zombie_spawn_water) then dropped (HOWL: hears it already).
## R116 — cog model to collect (O115-Perk-Upgrades-R116-Shi-Cog-Model)
- shi_cog.py ports Shangri-La's valve wheel twice into Shi's patch: o115_cog_rusty / o115_cog_bloody, own inline materials (wheel technique), embedded BC1 colour + BC3 spec from cog_tex/ and the original normal map (images cached in base_cache/cog_images.pkl).
- Bubble spots now only on pathnodes that are under water (z <= -674): SW 4, Fishing Hut 3, Doctor's Quarters 6, SE 6; effect at the water surface (z -667) and the smaller rise_billow_water_swmp.
- After the 20 s reel: big splash, "A rusted cog surfaced"; the rusty valve wheel rises out of the water and bobs/turns; hold Use on it to collect ("You collected the rusted cog") -> step 5.
- Build time is at ~2m50s of the 3-minute limit (shi_safe/shi_cog emit memoised).
- Next (HOWL): Flogger: place cog under the flogger (AIM 9542 1275 -680.7) -> bloody after N flogger kills; bloody wheel onto the Fishing Hut table (AIM 8505 3323 -623.1); a dog round is needed: wheel = soul box, 4-5 dog kills (red souls fly to it) -> wheel turns GOLD.

## Steps 7-8 plan (HOWL, storage screenshots)
- Locker (from screenshot at AIM 10102 1448 -480.5, upstairs balcony by the zipline) to be COPIED into the Storage Hut (SE) at AIM 12174 -1426 -646.8. Place gold wheel on it, hold Use 10 s to turn it -> it opens -> empty Moon pyramid tube inside, grab it.
- Tube goes down at AIM 11631 -1463 -709.4 (by the meteor). PaP Wunderwaffe kills near the red meteor -> blue souls to the meteor; enough souls -> meteor turns blue + glows blue. Use on the tube -> meteor sends souls to the tube -> tube full (like Moon's). Pick up the full tube for the charging desk.
- Moon models found: p_zom_moon_py_collector (empty tube on stand, 61 tall, 4 surfaces) + p_zom_moon_py_collector_fill (the glowing fill, 1 surface) — both used by zombie_moon_sq.gsc.
- Locker problem: there is no locker xmodel in Shi's zone (only an electrical panel with switches) -> the screenshot locker is most likely map geometry and cannot be copied. Closest portable: Five's p_rus_locker_military + _open (real open version, but only ~39 units tall).
- Meteor soul box: 40 PaP-Wunderwaffe kills near the meteor, ZOMBIES ONLY (dogs don't count). Dogs only matter for the bloody-wheel step (4-5 dog souls on the Fishing Hut table).

## R117 - Floor-Bubbles
- Step 4 bubbles: placed on the walkway floor under the water (downward trace per spot, -678 fallback); spots filtered to those inside player zones (walkable water). Debug prints "COG SPOTS walkable n/19".
- Cog after reeling: floats at the water surface, marked with splashes + sparks, "Hold [Use] to collect the rusted cog" hint near it, pickup range 110. Debug prints "COG at x y z".
- Diary, fishing pole and cog are only dropped on bleed-out (not on going down). Reeling pauses while downed.
- Build speed: technique_table disk cache, zone compression cache, no internal zip (2m51s -> ~1m07s).

## R118 - Cog-Visible
- Cog models scaled 2x (~30 units across; vertices, bounds and collision tree scaled). The stock valve wheel was only ~15 units and easy to miss at water level.
- Surfaced cog floats with its centre 10-14 units above the water.
- Debug: 6 s after spawning, both cog skins (rusty left, bloody right) spin in front of player 1 for 45 s ("COG TEST" message) to confirm they render.

## R119 - Cog-Surface-Fix
- Fix: no cog after reeling. The reel thread ends on "o115_cog_caught" and was notifying it before spawning the cog, killing itself. Now the cog is spawned first, then the notify.
- R118 cog debug display turned off (models confirmed).

## R120 - Flogger-Dog-Table
- Shi quest script moved to shi_egg.gsc, appended to maps/_zombiemode_spawner.gsc (_zombiemode.gsc had no room left; build failed "Cannot fit script into 40280 compressed bytes").
- Step 5: carrying the rusty cog, hold Use at the spot under the Flogger (9542,1275,-680.7) to lay it down. 15 Flogger kills (zombies marked "flung" by the trap, dying within 900 units) -> blood splash each kill, then it turns bloody. Hold Use to collect. Bleed out -> back under the Flogger. Debug "FLOGGER KILLS n/15".
- Step 6: carrying the bloody cog, hold Use at the Fishing Hut table (8505,3323,-623.1). Dog round: 5 dogs killed within 700 units send red souls into it -> turns gold. Hold Use to collect. Bleed out -> back on the table. Debug "DOG SOULS n/5".
- Gold cog model added (o115_cog_gold): gold texture with strong specular on the wheel's own material (not yet the PaP weapon technique).
- Steps: 6 = under Flogger, 7 = bloody ready, 8 = carrying bloody, 9 = on table, 10 = gold ready, 11 = carrying gold.

## R121 - Locker-Tube
- New five_moon.py: Five's p_rus_locker_military(_open) as o115_locker / o115_locker_open (full size) and Moon's p_zom_moon_py_collector(_fill) as o115_tube / o115_tube_fill at 0.5 scale (same factor for both, fill origin = its top). Materials copied with resident techniques; collector surfaces 1/2 (zone-alias materials) use mtl_p_zom_moon_pyramid_plain / py_glyph (best guess).
- Step 7: locker stands closed in the Storage Hut at 12174,-1426,-646.8, yaw 90 from game start. Carrying the gold cog: hold Use at the door -> wheel mounts on the door; hold Use 10 s (progress bar, wheel turns, release = start over) -> locker opens, empty tube inside. Hold Use to take it. Bleed out -> back in the locker.
- Tube placed with hold Use at 11631,-1463,-709.4 (step 14); fill spawned hidden below it for the meteor step.
- Debug: crouch + tap Use (0.25-1.5 s) near the closed locker turns it 45 degrees and prints LOCKER YAW.

## R122 - Solo-Reel-10s
- Step 4 reel: 10 s in solo, 20 s with 2+ players.

## R123 - Coop-Locker-20s
- Step 7 locker wheel: 10 s in solo, 20 s with 2+ players (wheel spins two turns either way).

## R124 - Shi-Load-Fix
- Shi froze on the loading screen (R121+). Cause: Moon tube model header has an inline physics pointer at +304 whose data was not copied, so the zone read past the model. Pointer now cleared.

## R125 - Table-Nudge
- Debug: crouch + tap Use near the cog on the Fishing Hut table slides it 3 units to the player's left and prints TABLE x y z (to clear the axe).

## R126 - Dog-Souls-Fix
- Dog souls never counted: dogs were searched as species "dog"; their species is "zombie_dog". Kill position now tracked while alive (dogs gib on death). Radius 900.
- Red soul now uses the hellhound eye glow + fire trail.

## R127 - Red-Glow-Soul
- Dog soul = hellhound red eye glow only (fire trail removed).
- Debug preview: 6 s after spawn, 10 red souls fly across in front of player 1 ("SOUL TEST").

## R128 - No-Sparks
- Red soul: no spark when it reaches the cog. Gold turn: no spark/poltergeist burst (sound only).

## R129 - Bigger-Souls
- Red soul = 7 hellhound eye glows (centre + 6 at 3.5 units) moving together.

## R130 - Drifting-Souls
- Red soul flies a curved arc (rises, swings to a random side, small wander) at ~170 u/s, min 1.5 s, in 10 legs.

## R131 - Blue-Souls
- New FX maps/o115/soul_blue (common patch): Moon blue eye glow recoloured light blue (120,205,255), x1.6 size. o115_blue_soul() flies like the red one. Preview alternates red/blue souls.

## R132 - Model-Test
- Crash when the locker opened (R131 report) + wheel not seen on the locker. Debug: at spawn, gold cog / locker_open / tube / tube_fill spawn one by one (8 s apart, "MODEL TEST n/4") to find the bad model; then the soul preview. "WHEEL at x y z yaw" printed when the wheel mounts.

## R133 - Tube-Test
- R132: crashed at MODEL TEST 3/4 (o115_tube). Gold cog + open locker drew.
- Test variants spawned at start: t1 no collision, t2 metal-panel material on all surfaces, t3 full size, t4 glass+metal only; then tube_fill.

## R134 - Tube-Test-2
- R133: crashed at t1 (no collision). Order now t5 (metal material only, full size, no collision), t2, t4, t3, fill.

## R135 - Tube-Fix
- R134: even t5 (plain copy) crashed -> header. Collector header +296 is the count for the +304 list we cleared; count now 0 too.
- Scaled tube: bone bounds and per-surface spheres in the tail scaled as well.
- Test variants removed. Model test: o115_tube, o115_tube_fill, then souls.

## R136 - Bluer-Soul
- R135: tube + fill draw (HOWL). Blue soul colour (120,205,255) -> (30,110,255), brightness x1.35.

## R137 - Meteor-Step
- Souls get a white core (new FX maps/o115/soul_white).
- Cog skin gold -> silver (o115_cog_silver; texts say "silver cog").
- Locker: quest init now runs once (guard); when the wheel is placed the locker turns to face that player (nearest 90 deg); on open the closed locker is replaced by a new open one. Debug "LOCKER OPEN yaw n".
- Step 8 meteor: with the empty tube placed (step 14), PaP Wunderwaffe zombie kills (tesla-hit, attacker holding tesla_gun_upgraded_zm) within 1100 of the meteor core or 700 of the tube send blue souls to the meteor; debug "METEOR SOULS n/40". At 40: lightning + thunder, meteor glows/pulses blue (new FX maps/o115/meteor_blue, 4 glows + pulse). Firing the PaP Wunderwaffe at the meteor (aim cone or the map's meteor trigger) streams 14 souls into the tube while the fill rises over 5 s. Hold Use on the full tube to take it (step 18); bleed out returns it.
- Model test preview removed; soul preview kept (debug).

## R138 - Locker-Press
- Silver cog attaches with a press of Use while looking at the locker (within 110 units); turning starts on the next hold.

## R139 - No-Perk-Mover
- Shi: removed the solo aim + hold Use perk-machine mover (o115_shi_place_stations no longer started).

## R140 - Blue-Meteor
- Shi base map: the 7 meteor createfx placements removed from the server and client createfx scripts (base_cache meteor=True); the quest script plays them on entities at game start.
- New FX maps/o115/meteor_hotspot_blue (Shi patch): the meteor hotspot copied and tinted blue.
- Meteor charged: red effects deleted, blue hotspot + big blue glows + pulse. After the souls go to the tube the meteor goes back to red.
- Debug: after the soul preview, "METEOR TEST" turns the meteor blue for 30 s, then red.

## R141 - Meteor-Fade
- Meteor surface = world material wc/jun_ter_wood_burning (map geometry; exact copy not possible yet - its triangles could not be found).
- New meteor_dome.py: dome models o115_meteor_{s,m,l}_{f0,f1,f2,f3,dim} built in the valve wheel's surface, unlit (Moon fill material) with the meteor's own layers recoloured: f0 orange -> f3 blue, dim = pulse.
- Charged: red effects off, dome covers the meteor and fades orange -> blue (0.45 s steps), then pulses f3/dim; one blue glow. Drained: fades back to orange, red effects return, dome removed. Blue hotspot clone and the 4 big sprites no longer used.
- Debug METEOR TEST: sizes S, M, L for 15 s each at (11250,-1990,-712); crouch + tap Use slides it 10 units the way you face ("DOME x y z size").

## R142 - Meteor-Copy
- Found the meteor's real geometry in Shi's base map (GfxWorld): vertices at 0x31388db (44 B each, 445,630), u16 indices at 0x442efe3, surface table at 0x52cd189 (0x70-byte records). Meteor = 9 surfaces (material ptr 0x844cafc5 = wc/jun_ter_wood_burning), first vertex 432907, 429 vertices, 300 triangles, closed mesh.
- meteor_copy.py: exact copy in Five's open-locker surface (900 corners, per-triangle UV offset, 3x3-tile 1024 texture, pushed 0.6 out), unlit. Textures = the meteor's layers with only the glow layer recoloured (RGB->BGR); crust unchanged. o115_meteor_copy_{f0..f3,dim}, origin (11249.82,-2152.85,-804.87).
- Charged: red fx off, copy fades orange -> blue, pulses. Drained: back to orange, red fx return. Dome models dropped.
- Debug METEOR TEST: copy blue for 25 s.

## R143 - Light-Blue-Meteor
- Meteor copy glow recoloured to a light sky-blue ramp (deep blue -> light blue -> near white by the glow layer brightness). Meteor glow sprite (meteor_blue FX) lightened to (120,200,255).

## R144 - BO3-Blue-Meteor
- Based on HOWL BO3/Origins references: dark grey stone, electric cyan only in the cracks (glow where the glow layer is brightest + mask specks).
- Charged: cyan copy of the meteor hotspot (blue light + haze) and the meteor flash crackling every 2.5-5.5 s, plus the soft glow and pulse.

## R145 - Smooth-Glow
- Meteor copy: 12 fade steps orange->blue (0.27 s each, ~3 s both ways) and a 5-level breathing pulse (full -> 60% in 10% steps, 0.16 s each).
- Soul white core x2.0 size (was 0.9).

## R146 - Centered-Souls
- Souls: one entity carries the coloured glow (x2) and the white core, so they share a centre. New FX maps/o115/soul_red (Moon eye glow, red); soul_blue and soul_red size x6, white core x4 (double R145); the eye's light-ray elements dropped from the soul FX (glow + flare only).
- Souls wander to their target: random cubic curve (two random bends), 14 legs with fading jitter, random speed.
- Meteor copy: 24 fade steps (~5 s each way, 0.2 s per step) and 7 dimmer blues (5% apart) for a 0.09 s-step breathing pulse. Texture 768.
- R146 folder also carries zombie_cod5_sumpf.ff (Shi base from R140) so the folder is complete to copy.

- Soul orbs approved (HOWL) - recipe saved in BO1-Solo-Eggs/SOULS.md for future maps.

## R147 - Natural-Meteor
- Meteor copy fade now starts from the in-game look (orange composite at the real meteor brightness from HOWL screenshot) and blends pixel by pixel to the blue, eased (slow start/finish). Folder carries all 4 files.

## R148 - Meteor-Aura
- Blue form only: Quick Revive machine light (revive_light) at 5 spots around the meteor; a second layer switches on for the bright half of the pulse so the aura breathes with the texture. Removed as the fade back starts.
- Meteor souls needed: 40 solo + 10 per extra player (set when the tube is placed).

## R149 - Meteor-Start
- Fade start (f0) still looked like bright lava: now 45% less saturated and scaled to the real meteor luminance (~55/255) -> mean about (85,43,32) vs screenshot (76,47,38).
- Removed the crouch + hold Use footlocker mover / AIM tool. Souls faster: 280-380 u/s, min 0.9 s.

## R150 - Fast-Fade
- Meteor fade: same 24 steps, 0.06 s each (~1.4 s each way, was ~5 s).

## R151 - Soul-Lands
- Meteor charges (lightning + fade to blue) the moment the last needed soul reaches it, counted on arrival, not at the kill.
- Locker yaw fixed at -60 (HOWL); auto-face-the-player turn removed.
- Locker yaw button (crouch + tap Use) removed.
- Locker open plays a door creak too.

## R152 - Charge-Desk
- Step 9: with the tube full, hold Use at the desk spots (diary 11611,3031,-622; tube 11634,3009,-621.7; yaw -44) to set each down (any order). Press Use on the desk: the fill sinks while 8 blue souls stream into the diary, lightning, the diary glows/pulses blue. Only Richtofen (entity_num 3) can take it (maniac laugh); others get "Only Richtofen can hold the charged diary". Everyone gets every perk (zombie_vending perks + Deadshot, PhD, Stamin-Up, Mule Kick). level.o115_shi_complete = true (stat save still to do).
- Kino's spawn teleport effect (SetTransported 2) on first spawn on Shi and Der Riese.
- Temporary debug: ADS + hold Use 1.5 s prints "AIM x y z yaw n" (for the teleporter pad spot).
- Teleporter pad (Kino zombie_teleporter_b/c/d) not ported yet: its materials are shared from earlier Kino models (zone pointers) and need mapping.

## R153 - No-Tests
- Soul preview and METEOR TEST removed.

## R154 - Spawn-Warp
- Spawn teleport effect did not show (R152). Now as Kino: wait 0.25 s after all_players_spawned, SetTransported(4) (longer, past the fade-in), plus evt_beam_fx_2d / evt_pad_cooldown_2d. The overlay materials (fullscreen_transporter, zombie_transporter_overlay) exist in Shi and Der Riese.
- Kino lobby pad: not one of the zombie_teleporter_b/c/d models (b = cage, c = tower with arms, d = small base); likely Kino map geometry.
- Teleporter pad spot (HOWL AIM): 10203 640 -528.8, facing yaw 114 (spawn building upstairs, hay wall, lantern).

## R155 - Spawn-Sound
- Spawn warp confirmed working (HOWL). Kino beam sounds missing on Shi/DR: Der Riese now plays its teleporter sound teleport_2d_fnt; Shi plays zmb_hellhound_spawn + evt_electrical_surge.

## R156 - Blue-Box-Beam
- Shi mystery box light beam recoloured in place to Der Riese blue (box_beam.py, in the Shi base map via base_cache meteor2): yellow/green samples of fx_zombie_lght_marker, _hut1, _flare take (89,154,202) at their own brightness; white/blue kept.

## R157 - Locker-Fix
- Locker yaw -90 (HOWL: 30 deg to the viewer left of -60). Collision: two hidden static_peleliu_crate01_short (collision models) side by side inside it.
- _zombiemode_spawner.gsc (quest host) ran out of room: removed dead debug code (cog/model/soul previews, locker yaw tool, dome nudge, footlocker mover, belt attach, unused final radio).

## R158 - Locker-Top
- Locker collision lid: two hidden static_berlin_wood_ammobox_04 on top (z 31-41.4, 51 x 34) so it cannot be stood on.
- Flogger step done: Richtofen (entity_num 3) says his Flogger line (level/trap_log).

## R159 - Table-Spot
- Bloody cog / dog-soul table spot moved to HOWL AIM 8506 3303 -621.8 (clear of the axe). Table nudge debug removed.

## R160 - Shiny-Silver
- Silver cog: brighter chrome-like base (0.55-1.0), spec map full white with full gloss.

## R161 - Hero-Silver
- Silver cog material uses mc_l_sm_r0c0n0s0_hero (weapon hero lighting, same samplers, resident in Shi) for a shiny metal look; envMapParms already full (1,1,1,1).

## R162 - Tube-Glow
- Full soul tube glows blue (soul_blue + Quick Revive light) on the ground and on the desk; off while carried and once drained into the diary.

## R163 - Kino-Pad
- kino_pad.py: Kino lobby teleporter pad copied from Kino's map geometry (GfxWorld: vertices 0x47b964e, 471,280; indices after +479,708 layer bytes; surface table 0x6afbedc; world material array 0x636ea58, 812 x 16 B, index = (ptr - 0x8527c0cd)/16). Pad = surfaces within 200 of (2,-1265) using mainframe_body (1764 tris), teleporter_glow2 (270), lightning_chamber_main (104), lightning_chamber_glass (180), mainframe_shaft (24). Rebuilt as 7 models o115_pad_* with Kino's mc/ materials (glow2 on mc_l_sm_r0c0n0s0_sls; alias normals stood in), one vertex per corner (UVs shifted per triangle), donors valve / open locker / tank (collision dropped).
- Spawned at HOWL's spot 10203 640 -528.8, yaw 114 (Kino floor z 80 = Shi floor).
- Step 2 radios: ignored (no count, no print) until the diary is picked up; debug shows CORRECT n.

## R165 - Radio-Tower
- Step 3 end: panel turns green (no lightning yet); a crackling spark (white glow + switch_sparks + zmb_elec_loop) appears on the radio tower top behind the SW hut (7298,-1657,-84, from Shi world geometry; antenna tip 7297,-1653,-22). Shooting it with the Wunderwaffe (normal or PaP, aim within ~8 deg) calls lightning: hellhound lightning strike at the tower + sky flashes/thunder, spark removed, step complete, then the attic broadcast.

## R166 - No-Pad
- HOWL: Shi crashed with the pad build (R163/R165). Kino pad models removed from the build (and not spawned) to confirm; everything else as R165.

## Teleporter ending - design (HOWL, 2026-12-12 23:07)
- Pad (Kino lobby pad) at 10203 640 -528.8 yaw 114. Before step 3 is done it reads "Teleporter power lost".
- Step 3: lightning hits the radio tower; ~5 s later a second bolt strikes the teleporter pad -> powered; now reads "Teleporter signal lost".
- Holding the charged diary (Richtofen) at the pad: activate the teleporter -> Kino teleport sequence (beam, warp) -> game ends, Beauty of Annihilation plays through the game-over screen.
- (Earlier idea of an endless horde after linking is superseded by this unless HOWL says otherwise.)

## R167 - Finale-Pad-Test
- R166 (no pad) loads (HOWL) -> pad models are the crash.
- New shi_egg2.gsc appended to maps/_zombiemode_blockers.gsc (9.5 KB room): finale.
- Charged diary pickup -> endless horde (zombie_total kept >= 50, spawn delay 0.1, all sprint, no power-ups, no dog rounds), gondola offline (zipline triggers off), "Get to the teleporter!". If the diary holder bleeds out the diary drops where they fell, glowing blue, any survivor can take it.
- Tower strike -> 5 s later a second bolt on the pad (powered). Pad messages: "Teleporter power lost" / "Teleporter signal lost". Diary holder at the pad: hold Use 1.5 s -> strike + warp on everyone, 3 s, end_game (stock game-over music for now).
- Pad crash hunt: pad models back in the zone, NOT spawned at load; 8 s after spawn they appear one by one ("PAD TEST n/7").
- Locker moved 8 units forward (front faces +x at yaw -90): 12182 -1426 -646.8.
- Locker yaw -80 (10 deg to the viewer right).

## R168 Pad-Console
- PAD TEST R167: crashed at o115_pad_0_0 near spawn; a second run walking away drew all pieces. Tank donor dropped anyway: body is 4 locker-donor pieces (0_0..0_3).
- Pad spawns normally (piece test removed); hidden pallet collision disc (9 pallets, top ~+12).
- Pad status now uses Kino-style use-hint triggers: "Teleporter power lost" / "Teleporter signal lost"; diary carrier sees "Hold [Use] to teleport".
- Step 3: second red light on the radio console after the panel; hold Use -> green -> tower spark. Console position is a PLACEHOLDER (same as panel) until AIM.

- R168 confirmed: pad visible near it, no crash (tank donor was the cause).
- Queued for R169: removed COG SPOTS / COG at debug prints.

## R169 Console-Light
- Console light at HOWL AIM (7614,-1679,-635). COG debug prints removed.

- BoA game-over music: DROPPED (stock Shi game-over music is the song HOWL wants).
- Siren search: Shi zone only has alias "warning" (asylum traps/warning/warning_00.mp3, electric trap alarm). No siren/klaxon/air-raid in Shi.

## R170 Spawn-Sounds
- Shi spawn warp: zmb_hellhound_prespawn, 3 s, zmb_hellhound_bolt.
- Finale = Moon NML pacing: AI cap 20; trickle (delay .45), wave at 25 s (2.1 s rumble), 35 s wave (delay .1), 16 s pause, 26 s trickle; every 20 s comp_start alarm + health of next round (from pickup round); dogs 2/player, NML dog HP table. No supersprint/sidestep (Shi lacks anims).

## R171 NML-Super-Sprint
- First alarm + health ramp + first wave (after 2.1 s rumble) at diary pickup; then every 20 s.
- Super sprint (Verruckt: sprint cycle x1.35 until legs lost, no red eyes) for all zombies from the 6th alarm (100 s after pickup), as Moon.

## R172 No-Egg-Texts
- Removed all 43 egg notification/prompt texts (shi_egg 40, shi_egg2 3). Kept: debug-only counters (o115_egg_debug), AIM tool, Kino-style pad hints.

## R173 No-Radio-Hint
- Removed the RADIO ORDER debug hint.

## R174 Chrome-Cog
- Removed WHEEL at debug text.
- Silver cog: near-black base (0.03-0.14) + full white spec/gloss (metal workflow) instead of pale grey base (looked like cement).

## R175 Siren-Desk
- Desk tube spot moved 14 units left (player facing yaw -44): (11644,3019,-621.7).
- Horde alarm: per-player script_origin linked to each player, PlaySoundToPlayer("comp_start") (play_sound_2D put the positional sound at map origin).

## R176 No-Radio-Text
- Removed step-2 RADIO/CORRECT debug text.
- Also removed step-3 HIDDEN RADIO count (build renamed R176-No-Radio-Texts).

## R177 Thunder
- Lightning/thunder (tower, pad, meteor, teleport): zmb_hellhound_bolt via per-player o115_siren (zmb_lightning_l was unverified / 2D-at-origin). Spawn warp sounds also via o115_siren. o115_siren holds 11 s.
- Fishing pole: weapon_show on grab; zmb_zombie_spawn_water splash at each bubble spot.

## R178 Cog-Surface
- Removed repeating water billow under the floating cog (sparkle kept; one-time surfacing burst kept).
- Cog collectable 1.5 s after surfacing.
- Also removed FLOGGER KILLS / DOG SOULS / METEOR SOULS counters and LOCKER OPEN text (only the AIM tool prints now).

## R179 Teleport-Wipe
- Final teleport kills every AI (DoDamage health+666, no nuke fx/sound) at the warp; waves/ramp/dogs end; spawning frozen with zombie_total kept >0 so no round change before end_game.

## R180 Radio-Sparks
- Hidden radio hit no longer plays a spark burst; periodic sparks already skip found radios.

## R181 Panel-Sounds
- Step-3 panel + console: zmb_elec_loop hum while red; zmb_elec_start when turned green (Shi electric trap sounds).
- Removed the attic secret-message broadcast after step 3.

## R182 Molotov-Water (includes R181 panel sounds + no attic broadcast)
- Shi: Molotov deleted just before reaching swamp water (z<-661 predicted) with a rise_burst splash; HOWL crash when a Molotov hit the water.

## R183 Attic-Radio
- Attic secret message restored after step 3.

## R184 Sounds-Red-Flash (includes R183 attic radio)
- play_sound_at_pos only plays registered zombie_sounds refs: zmb_elec_start, water splash now via PlaySoundAtPosition; pole grab = zmb_weap_wall.
- Red light flash (zapper_light_notready, 0.6 s) on the bloody cog as each dog soul lands.

## R185 Locker-Finish-Cog (includes R184)
- Silver cog: locker technique (mc_l_sm_t0c0n0s0) + locker spec map; steel grey base.
- Meteor tube fill: starts empty, rises evenly over 6 s from ~1 s after the shot (drain reversed).

## R186
- Tube fill change reverted (HOWL: filling looked fine).
- Horde alarm now "warning" (comp_start never played); o115_siren uses PlaySound on an ent linked to each player.
- Teleport: FreezeControls on all players at activation; level.onlineGame=true before end_game so it ExitLevels instead of MissionFailed retry.

## R187 Comp-Start-Alarm
- Horde alarm back to comp_start, now via PlaySound on ent linked to each player (earlier attempts: 2D at origin, then PlaySoundToPlayer). Fallback if silent: "warning".
- Alias table check: comp_start.mp3 record = alias "comp_start" (+ "sweeper" chain); sweeper.mp3 = "sweeper_no_d"; warning_00 = "warning"; vox_backtracing = "superegg_secret_message". o115_siren holds 13 s.

## R188 Radio-Confirm
- Hidden radio hit: shooter also gets PlayLocalSound zmb_spawn_powerup.

## R189 Cog-Electric-Ball
- Each dog soul landing on the bloody cog: red flash + lightning_dog_spawn (hellhound build-up ball).
- Bigger red flash: + o115_soul_red x2 on the flash tag.

## R190 Meteor-Strike (includes R189)
- Shooting the blue meteor: lightning_dog_spawn on the meteor + o115_sky_lightning (flashes, thunder, shake), like the tower.

## R191 Desk-Tube-Spot
- Desk tube spot = HOWL AIM (11644,2996,-622).

## R192 Alarm-Fix (includes R191)
- o115_siren: spawn+link ents, wait 0.1, then PlaySound (same-frame sound on new ent dropped). Tower spark: wait 0.1 before FX/loop.

## R193 Horde-Timer (includes R192)
- Game-over screen: "Survived the horde for hh:mm:ss" (O115_SURVIVED_HORDE, to_mins), timer from diary pickup to teleport activation (or end_game).

## R194 Radio-Hitbox
- Step-3 hidden radios: PaP bullet trace counts within 20 units (was 8), for all four radios incl. entity ones.

## R195 One-Radio-At-A-Time
- Step 3: huts activate one at a time in random order (random radio per hut); only active one sparks/counts.
- Step 7: silver cog cannot be attached to the locker until the round it was cleansed in ends.

## R196 Sound-Test
- Horde time text moved above GAME OVER (y -170).
- Debug sound test at Shi match start (12 s in, 8 tests 8 s apart): comp_start via linked ent / on player / PlayLocalSound / PlaySoundAtPosition / play_sound_2D; warning, zmb_hellhound_bolt, sweeper_no_d via linked ent.

## R197 Horde-Test
- (New session: /tmp raw dumps regenerated from bo1 backup/common + make_waw_factory_raw.py.)
- Sound test replaced by HORDE TEST (debug, solo): crouch + hold Use 3 s -> charged diary, pad powered, finale starts.
- o115_siren: linked-ent PlaySound + PlayLocalSound per player (layered, full volume). Debug "HORDE ALARM n" print each alarm.
- HOWL R196 sound test: 1,2,3,5,6,7 heard; 4 (PlaySoundAtPosition) very quiet; 8 unclear.

## R198 Sweeper-Alarm
- Alias table re-read (record name precedes its file path): comp_start.mp3 is played by alias "sweeper" (comp_loop_l -> comp_loop, sweeper.mp3 -> sweeper_no_d). "comp_start" was a different, quieter entry. Horde alarm now o115_siren("sweeper").
- Candidate loud alarms: veh_helicopter_alarm (hind_alarm_high_l), zmb_dog_round_start, mus_zombie_dog_start, zmb_meteor_activate.

## R199 Warning-Alarm
- Horde alarm = "warning" (HOWL pick), layered linked-ent + PlayLocalSound.

## R200 Horde-Final
- HOWL confirmed horde test shortcut worked (alarm audible with warning). Removed horde test shortcut, sound test and HORDE ALARM debug text.

- Nacht and Verruckt quests: not needed for now (HOWL, 2026-12-14).

## R201 Mosin-Triple
- Kremlin Kiss (zombie_mosin_upgraded) triple fire on every map, solo + co-op (shared patch, o115_mosin_triple via o115_perk_player). Nacht solo keeps its own nacht_paired_shots handler (shared one skips there).

## R202 Der-Riese-Ending (includes R201)
- Der Riese: after fly trap egg (flags ee_exp_monkey/ee_bowie_bear/ee_perk_bear), Use at mainframe (trigger_teleport_core, 150 u) + Wunderwaffe shot within 1 s -> freeze, 5 lightning strikes around mainframe + sky lightning, teleport_2d_fnt + SetTransported(4), kill all, 3 s, win exit (onlineGame).
- TEST ONLY: Der Riese solo crouch + hold Use 3 s marks the fly trap egg done.

## R203 Teleporter-C
- Der Riese ending moved from the mainframe to teleporter C (pad index level.o115_dr_c_index, guessed 2 = trigger_teleport_pad_2 at -1771 -1105 288; pad0 1268 1251, pad1 294 -3184). Overload: 3 strikes on the pad, then 5 around the mainframe/spawn room, teleport, win exit.
- TEST ONLY: prints "PAD n" when standing on a pad (to confirm which index is C).

## R204 Teleporter-C-Pad0
- HOWL: teleporter C = PAD 0 (trigger_teleport_pad_0, 1268 1251 226). Ending now at pad 0.

## R205 DR-Wunderwaffe-Fix
- HOWL: Use + Wunderwaffe at teleporter C did nothing. Cause: Der Riese Wunderwaffe is tesla_gun_zm / tesla_gun_upgraded_zm, check matched tesla_gun only. Now IsSubStr "tesla_gun".

## R206 DR-Test-Wunderwaffe
- TEST ONLY: the Der Riese crouch+Use 3 s skip also gives tesla_gun_zm (max ammo) and switches to it.

## R207 DR-Leave-Via-C
- HOWL: R206 ending worked. Now: all living players must stand on teleporter C (2D 110 u); pad C stock trigger switched off once the fly trap egg is done (no stock teleport back to mainframe); game ends 1 s into the warp.

## R208 DR-Aim-Tool
- TEST ONLY: Der Riese AIM tool (ADS + hold Use 1.5 s -> "AIM x y z yaw n"). Pending HOWL: new step(s) before teleporter C gets switched off.

## Der Riese egg plan (HOWL, 2026-12-14, not built yet)
- Fly trap -> diary appears (Shi book model clutter_berlin_books_single, to port into factory patch), sparks only, NO Richtofen laugh -> pick up (drops on bleed-out) -> Wunderwaffe the 3 meteor rocks (blue souls, diary charges/glows) -> eclipse -> dial the Moon at the mainframe (link-light code, 3 pad panels) -> teleporter C blue -> all on C, Use + Wunderwaffe -> win.
- Needs: AIM for diary spot; order confirmation.

## R209 Shi-Save-Diary
- HOWL: Shi completion saved permanently; Der Riese diary starts charged if Shi done.
- Shi teleport win adds 1,000,000,000 marker to each player zombie_gibs stat (zombieStatSet; not in System Link/splitscreen). Der Riese: players with the marker spawn with o115_has_charged_diary (TEST print "You carry Richtofen's charged diary"). Diary not yet required by the DR ending; uncharged route still needs a diary spot AIM.
- HOWL idea: check mark next to map names in map select when EE done (needs UI menu investigation).

## R210 Profile-Test (includes R209)
- Map-select check marks plan: menus (patch_ui/frontend) cannot read stats (no PlayerStatsList refs); need a profile-saved dvar the menu can test. Candidate: team_indicator (MP-only profile option, freed by the FOV repurpose; likely range 0-3 = 2 bits: Shi, Der Riese).
- TEST: every map prints "PROFILE TEST: team_indicator = n" 8 s in, then sets 3. Load map, quit, fully close game, relaunch, load map: 3 = persists.
- HOWL: check marks wanted for Shi, Der Riese, Kino, Ascension, Call of the Dead, Shangri-La, Moon (7 maps -> 7 bits; team_indicator 0-3 too small; stock EE stats: ZOMBIE_COAST_EGG_SOLO/COOP, ZOMBIE_TEMPLE_SIDEQUEST, ZOMBIE_MOON_SIDEQUEST_TOTAL; Ascension/Kino TBD).
- HOWL: Kino egg to be built later. Moon egg must require Shi, Der Riese, Kino, Ascension, Call of the Dead, Shangri-La eggs done first (gate checked in-game from saved stats/markers).

## R211 Profile-Test2
- R210: team_indicator read 0 after full restart (not saved, or never set). R211 prints start value and value right after SetDvar 3, to tell apart "script cannot set it" vs "set but not saved".
- R211 result (HOWL, Kino/Shi/Der Riese): "start 0 after set 0" every time -> script SetDvar cannot change team_indicator at all (protected profile dvar). Other dvars (player_backSpeedScale) are settable from script.

## Map-select check marks: menu reverse-engineering notes (stage 1, in progress)
- Edit target: installed patch_ui.ff (already has the FOV option + map reorder). Map rows after reorder: y = -125 + 19*index (Nacht -125, Verruckt -106, Shi -87, Der Riese -68, Kino -49, Five -30, Ascension -11, CotD 8, Shangri-La 27, Moon 46, Dead Ops 65); two modes (settings, level).
- Classic rows: 8 stock variants x 4 items (types 0,0,3,1); DLC rows: variants by DLC combos. Each variant's visibility = expression at item+264 (RPN tokens, 24 B each: type 0 operand [+8=2 string, +16 ptr] / type 1 operator [+8 = op id]; last token type 3). Example: !f31(dlc2) && !f31(dlc3) && !f31(dlc4) && f31(dlc5): op 31 = dvar test (dvarBool-like), 8 = NOT, 15 = AND, 13 likely EQUALS, 5 = ADD (string concat).
- Strings dlc2..dlc5 are the DLC dvars; on PS5 all owned -> only the all-DLC variant shows, other variants are dead and can be repurposed for the check-mark rows.
- No check-mark material in patch_ui/frontend; check must be text (font glyph TBD).
- Plan: repurpose a dead variant per map as "Name + check" row, visible when our dvar is set; live variant gets "&& !dvar" by rewriting its (always-true) DLC test in the same token count. Dvar name string: needs a resident string at a known address (inline string in a dead item, overwritten same length).
