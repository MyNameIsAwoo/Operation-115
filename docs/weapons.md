---
layout: default
title: Weapons & Pack-a-Punch
description: WaW-inspired imports, per-map pools, PaP variants, and test status.
permalink: /weapons/
---

Weapon entries are constrained by the native port’s load limits. The log reports a freeze when Nacht exceeded roughly 128 weapon entries, so the project moved imports into map-specific patches and keeps box pools different by map. The project rule is solo/co-op parity: each map’s pool should match in both modes.

| Weapon or group | Documented custom work | Evidence/status |
|---|---|---|
| MG42 | WaW import with a PaP skin and map-specific inclusion | R47 reports the Shi pool without MG42; earlier and later builds test the import on Verrückt/Der Riese. Check the per-build log for revisions. |
| PTRS-41 | WaW import, scoped overlay, sprint animation fixes, PaP material | R32/R33 confirm the scope overlay and Shi load; R41/R42 record animation fixes and an accepted sprint pose. |
| Browning | WaW import, PaP engraving/skin, animation conversion | Early R18 builds crashed on pickup. R46/R47 later report the Browning working across classic WaW maps. A later user report says Browning-containing builds crashed again; this conflict is called out in Notes. |
| M2 flamethrower | Imported weapon, custom fuel/ammo HUD work, PaP variant and flame tuning | R46/R47 document map inclusion and test results. The later handoff history reports missing audio and several unresolved fire/self-damage details; do not treat those as finished. |
| Mosin-Nagant — **Kremlin Kiss** | Triple fire for the Pack-a-Punched version | R201 adds shared solo/co-op handling across maps; Nacht keeps its own handler. |
| Scoped Mosin-Nagant — **Kremlin Sentry** | Scoped variant ported into other maps | R56 documents map placement; status depends on build. |
| Panzerschreck | WaW weapon added to Der Riese’s pool | R56 documents the port and PaP work. |
| Molotov | Custom projectile, damage, and fire effect work | The log contains multiple revisions and reports of missing fire/self-damage. See the entries before treating its final behavior as confirmed. |
| Other PaP variants | Custom names, Der Riese-style camo, and weapon-specific effects | Examples in the source log include Winter’s Bite, Winter’s Watch, Longinus, and PaP Wunderwaffe recoloring. Exact pools vary by map/build. |

## Weapon-pool policy

Nacht, Verrückt, Shi No Numa, and Der Riese each have distinct WaW/WWII-focused pools. The Ray Gun remains in each classic map’s box. The test log’s R47 entry records a Japan-leaning Shi pool and says HOWL confirmed it in-game. Later weapon additions must respect each map’s weapon-entry budget.

The project includes no weapon models, textures, sound files, or fastfiles in this documentation repository.
