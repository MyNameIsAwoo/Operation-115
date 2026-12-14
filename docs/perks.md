---
layout: default
title: Perk Upgrades 2.0
description: Tier-two effects are earned by buying a perk you already own.
permalink: /perks/
---

Per the current `PERK_UPGRADES.md` design and implementation notes, tier two costs twice the base perk price. Effects below describe the project’s current documented behavior; individual edge cases and co-op parity are recorded in the build log.

| Perk | Base role | Tier-two effect |
|---|---|---|
| Juggernog | More health before going down | Faster health regeneration. The early “extra hit” approach was dropped after console tests showed no reliable hit-count difference. |
| Speed Cola | Faster reloads | Faster Mystery Box settle/spin and faster board repairs. Some scripted interactions are handled separately. |
| Double Tap | Faster rate of fire | Fires a real second bullet for eligible bullet weapons; shotguns use 1.5× damage per pellet instead. Wonder weapons and unsupported weapon classes are excluded. |
| Stamin-Up | Faster movement | Keeps sprint through reload and grenade-throw actions; also adjusts crouch/back/strafe movement as described in the implementation notes. |
| PhD Flopper | Explosive protection | 1.25× explosive damage to zombies for qualifying damage types. |
| Deadshot Daiquiri | Aim assistance | 1.25× headshot damage; 1.5× for sniper-class weapons. Wonder weapons are excluded. |
| Mule Kick | Carry a third weapon | Saves the third weapon when downed and restores it after Mule Kick is bought again. A HUD marker indicates the Mule Kick weapon. |
| Quick Revive | Faster self-revive in solo | In co-op, the documented tier-two upgrade revives teammates in 1 second from twice the normal reach. It is co-op only; solo Quick Revive remains the self-revive perk. |

## Status

The build log records the perk upgrades working across the maps in R16, and later records additional fixes and co-op parity work. Quick Revive 2.0 was first removed and later brought back as a co-op-only upgrade. Read the dated entries in the [changelog]({{ '/changelog/' | relative_url }}) before treating a specific behavior as tested on a particular build.

The source design document describes the gold-outline/glow indicator and its later colored glow revisions. It also documents technical caveats for shared movement scales and per-map vending scripts.
