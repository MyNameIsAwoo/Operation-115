# Operation 115 R398

Operation 115 overhauls Zombies on the native PS5 version of **Call of Duty: Black Ops** with five independent Easter egg quests, eight perk upgrades, and imported weapons with custom Pack-a-Punch variants. Each World at War map has its own Mystery Box pool. The mod requests 120 Hz output on compatible displays, uncaps the frame rate, and lets you adjust your field of view. Max Ammo now tops off loaded magazines, and split-screen returns to full screen when a player bleeds out.

Play the quests on Shangri-La, Ascension, Kino der Toten, Der Riese, and Shi No Numa in any order. R398 makes Shangri-La’s Easter egg playable solo and adds an optional teleporter ending for solo and co-op. Ascension and Shangri-La now use the game’s interaction prompts. On Ascension, solo players always play as Richtofen. In split-screen and online co-op, one random player gets Richtofen and the others each get a different character. Everyone keeps their character through respawns.

## Install R398

[Download the R398 folder installer](https://github.com/MyNameIsAwoo/Operation-115/releases/download/r398/Operation-115-R398.zip) · [All releases](https://github.com/MyNameIsAwoo/Operation-115/releases)

You need your own extracted **PPSA34501 version 01.008.000** retail folder, including all eight language directories. Use a clean copy of the standard build. Backports, older mod builds and package files fail the file checks. If you have an earlier mod build, restore it with its own installer first or start with a clean copy. Keep a separate copy of your original game and saves.

1. Extract the installer ZIP outside the game folder. Install 64-bit Python 3.12 if needed. No extra Python packages are required.
2. Run **Check.cmd**. At the prompt, drag in the folder containing `eboot.bin`, `ampr_emu.index`, `sce_sys` and `zone`, then press Enter.
3. Run **Install.cmd** with that same folder. Allow 3 GB of free space on the parent drive. The installer verifies all 30 inputs, backs up the originals beside the game folder, rebuilds the changed files locally and verifies them before replacing anything.
4. Wait for **Verified 30 files**. Transfer the patched game folder to your PS5 using your usual method with the game closed. Keep the backup on your computer.

To undo the changes, run **Restore.cmd** against the same local folder and transfer the restored files. Keep the sibling `.operation115-r398-backup` folder with its original name. If a file check fails, use a fresh retail copy instead of mixing versions.

On Linux or macOS run `python3 installer.py check "/path/to/PPSA34501"` from the extracted installer, then substitute `install` or `restore` for `check`. The installer works offline. It contains binary differences and requires the original files. The GitHub source ZIP lacks the release data.

## Quest walkthroughs

<details>
<summary><strong>Shangri-La (spoilers)</strong></summary>

Each player presses a different eclipse button. In solo, press one button, clear the tiles on the first side you step on, and use the waterfall lever without waiting on the grate. The dropped dynamite stays at the landing spot until you collect it or the step resets. In co-op, match both sides of the tiles and have everyone except the lever operator stand on the grate.

After collecting the Focusing Stone, you can keep playing or end the match at the spawn pad. Gather everyone on the pad. Hold Use for half a second, then fire the Baby Gun within one second of the sparks. Either version works. The first bolt hits the center, then pairs of bolts strike around the rim until Game Over.

</details>

Expand a quest to see the full walkthrough, including spoilers.

<details>
<summary><strong>Ascension - Casimir Mechanism</strong></summary>

1. **Move the generator.** Throw a Gersh Device next to the sparking generator outside the base entrance. When it disappears, head to the storage lander and follow the red power line to the computer.
2. **Reroute the power.** Press Use at the monitor showing static. The screen changes to a logo.
3. **Press the switches during a monkey round.** Look near Juggernog, Speed Cola, PhD Flopper and Stamin-Up. In solo, press any one switch. In co-op, each player must press a different switch within the same half second. If you hear the denial sound, regroup and try again.
4. **Hold the pressure plate.** Get everyone onto the rocket launch pad and stay there for two minutes. Watch the wall clock. Leaving the area resets the timer.
5. **Spell LUNA.** Start with the lander at the centrifuge. Call it to **Storage → Centrifuge → Catwalk → Storage** in that order. In solo, each letter counts when the lander touches down. In co-op, one player rides through the letters while another calls the lander from each destination. Buying a ride resets the sequence.
6. **Free Gersh.** Throw a Gersh Device at the glowing spot near the storage lander. Before the black hole closes, fire the Pack-a-Punched Ray Gun and Pack-a-Punched Thundergun into it. In co-op, also detonate Matryoshka Dolls at the spot. Solo players can keep the Gersh Device in their tactical slot.
7. **Collect all eight base perks.** Everyone receives missing perks in place of the 90-second Death Machine. Existing 2.0 upgrades stay active. Downed players receive their reward when they return to play.
8. **Choose when to leave.** After Samantha screams, look for the lowered purple portal where Gersh rose. Approach it to see the travel prompt. You can keep playing as long as you like. To end the match, gather all living players nearby and have one player hold Use for two seconds. The Siberia escape ends the match without loading Call of the Dead.

</details>

<details>
<summary><strong>Kino der Toten - Lights, Camera, Liftoff!</strong></summary>

1. **Power and link.** Turn on the power and link the stage teleporter to the lobby pad. You can start on any round. Re-link when needed.
2. **Search the side rooms.** After 30 seconds in Pack-a-Punch, you get 10 seconds to search. Look directly at the item up close and press Use. Each pickup has four possible locations. Its location stays the same if you miss it.

   | Side room | Objective |
   | --- | --- |
   | Samantha’s clean bedroom | Pick up the fuse. |
   | Samantha’s ruined bedroom | Pick up the lander control module. |
   | Interrogation room | Pick up the helmet. |
   | Pentagon | Use the model rocket and listen for the launch. No jumping is required. |

3. **Complete one objective per round.** The order is random. Unfinished rooms get priority. Co-op riders land separately, so call out what you find. The first success counts for everyone. A miss lets you retry after cooldown in the same round. A pickup sound confirms the item. A switch sound marks the next unlock. You can still use Pack-a-Punch between objectives. If there are more riders than unfinished rooms, some riders will visit completed rooms.
4. **Collect the reward.** When the group returns to the lobby after the fourth objective, every living, standing player gets all eight base perks once, including teammates who stayed behind. Existing upgrades stay active. Other 2.0 upgrades still cost points. The reward does not prevent perk loss on a down.
5. **Choose when to leave.** From the next round onward, have Richtofen activate the teleporter with the team on the pad. Bring a loaded Thundergun or Zeus Cannon. After Pack-a-Punch, shoot the white boarded door at the end of the hallway before the return trip. Watch the barricade behind you.
6. **Prepare the lander.** Insert the fuse into the cabinet beside the fallen projector. The hatch opens and the screen rises. Place the helmet at the suit station, release Use, then have Richtofen hold Use for three seconds to suit up. Hold Use for three seconds at the center of the lander to install the module. Damage interrupts timed actions.
7. **Launch.** Gather all living riders on the pad. The suited Richtofen presses Use to launch and end the match.

</details>

<details>
<summary><strong>Der Riese - One Small Misstep</strong></summary>

1. **Complete the Fly Trap.** Shoot the control panel beyond the fence with a Pack-a-Punched weapon. Find and shoot both teddy bears and the monkey to finish hide-and-seek.
2. **Shoot the clock.** Use the Wunderwaffe DG-2 or its upgraded version on the clock above the starting area. The lights go out and perk machines and Pack-a-Punch lock. Buy what you need before taking the shot.
3. **Read the four breaker lamps.** Count the red flashes in each repeating cycle. Hold Use at the switches in order from one flash through four. A correct switch turns green. A wrong switch resets the sequence, so start again at one flash. The order changes between matches.
4. **Place Richtofen’s diary.** Follow the blue glow to the diary spot near the teleporter. Face it and hold Use for one second. Power returns, the sky changes and the team receives the base perks. You can keep playing before triggering the ending.
5. **Overload the teleporter.** Gather every living player on the pad with the “teleport to the Moon” prompt. Hold Use for half a second. When the sparks appear, the same player must fire the Wunderwaffe within one second. Stay on the pad. If you miss, wait for the reset, release Use and try again. Success ends the match with a teleport sequence. It does not load the Moon map.

</details>

<details>
<summary><strong>Shi No Numa - Dear Diary...</strong></summary>

1. Find Richtofen’s diary and hold Use to pick it up.
2. Tune the spawn-room radios in the order indicated by the cues.
3. Shoot the four hidden hut radios with Pack-a-Punched bullets. Only one radio is active at a time.
4. Activate the panel and console.
5. Shoot the radio tower with the Wunderwaffe. Watch for an electrical flash to confirm the hit.
6. Use the fishing pole at the active fishing spot to reel in the cog.
7. Place the cog under the Flogger, activate the trap, then collect the bloodied cog.
8. Kill hellhounds near the cog to cleanse it. Collect the silver cog and wait for the round to end.
9. Fit the silver cog to the locker and retrieve the tube.
10. Shoot the meteor with the Pack-a-Punched Wunderwaffe and collect souls there to charge the tube.
11. Place the tube and diary on the desk. Activate the desk, then have Richtofen pick up the charged diary to grant everyone all perks.
12. Survive the escalating waves of zombies and hellhounds.
13. Activate the powered teleporter pad to escape.

</details>

## Perks and upgrades

**Loose Change** Go prone at the front of a perk machine to collect **100 points** and hear the window-repair cash sound. Each machine pays the first eligible player once per match, even in co-op. Standing up, buying the perk or changing rounds won’t refill it. Pack-a-Punch is excluded.

Buy an owned perk again to upgrade it for twice its normal price, except for Quick Revive. A colored glow indicates an upgraded perk.

| Perk | Base benefit | Upgrade |
| --- | --- | --- |
| Juggernog | More health | Regeneration starts after 1 second, or 3 seconds on a red screen. Each tick restores 15% of maximum health. (similar to OG Juggernog from WaW)|
| Speed Cola | Faster reloads | Faster weapon swaps, board repairs and Mystery Box spins. |
| Double Tap | Higher fire rate | Eligible bullet hits deal 2× damage. Shotgun pellets deal 1.5×. The upgrade adds no extra shot or firing sound. |
| Stamin-Up | Better sprint endurance | Faster walking and crouching. Aim-down-sights movement matches upgraded walking speed. Keep moving through reloads and grenade throws. Aiming suppresses movement bob. Sprint remains limited. |
| PhD Flopper | Explosive protection and a dive blast | 1.5× qualifying explosive damage and 25% more radius on qualifying projectile explosions. The dive stuns affected regular zombies for 3 seconds with a 10-second stun cooldown. |
| Deadshot Daiquiri | Aim assistance | Eligible headshots deal 1.25× damage, or 1.5× with sniper rifles. |
| Mule Kick | Third weapon slot | Marks the extra weapon on the HUD and saves it after a down for recovery when you rebuy Mule Kick. |
| Quick Revive | Self-revive in solo or faster teammate revives in co-op | **Dying Wish** prevents a lethal hit from downing you. Stay standing at 1 HP with 5 seconds of invulnerability and stun nearby zombies for 3 seconds. In co-op, you keep Quick Revive and its faster revives. |

### Dying Wish

With Quick Revive equipped, buy Dying Wish for **3,000 points**. Each player can buy up to **three charges per match**, one at a time. The glow around the Quick Revive icon shows when a charge is ready.

A lethal hit automatically spends your charge. A blue vignette and sound cue signal the start of your 5 seconds of protection. You can keep moving and shooting at 1 HP, then return to full health. An electrical pulse stuns nearby regular zombies in your line of sight for 3 seconds without dealing damage.

- **Solo** — You use up both Dying Wish and Quick Revive. Buy Quick Revive again before buying another charge. After your third Quick Revive purchase, the machine leaves when you upgrade that last use or lose it, even if you bought fewer than three Dying Wish charges.
- **Co-op** — Only your Dying Wish charge is spent. You keep Quick Revive, so you can still revive teammates faster and buy another charge directly. The protection applies only to you. Each teammate has a separate three-purchase limit.

## Classic Mystery Boxes

The four World at War maps use distinct pools in solo and co-op. Counts include equipment and Wonder Weapons. The box awards base versions. Take eligible weapons to Pack-a-Punch for their upgrades.

| Map | Rolls | Contents |
| --- | ---: | --- |
| Nacht der Untoten | 15 | Thompson, BAR, Sten, PPSh-41, Tokarev TT-30, sawed-off shotgun, scoped Kar98k, scoped Mosin-Nagant, Browning M1919, M2 Flamethrower, M1A1 Bazooka, Molotov, Ray Gun, MG42, MP40 |
| Verrückt | 15 | Walther P38, MP40, Gewehr 43, STG-44, SVT-40, Mosin-Nagant, double-barreled shotgun, Thompson, bipod BAR, MG42, Browning M1919, Molotov, Ray Gun, PPSh-41, M2 Flamethrower |
| Shi No Numa | 14 | Nambu Type 14, Type 100, Arisaka, Type 99 LMG, M1A1 Carbine, M1 Garand, Thompson, BAR, Trench Gun, PTRS-41, Browning M1919, M2 Flamethrower, Wunderwaffe DG-2, Ray Gun |
| Der Riese | 16 | MP40, STG-44, FG42, Gewehr 43, Thompson, Type 100, Trench Gun, double-barreled shotgun, MG42, Browning M1919, DP-28, PTRS-41, Panzerschreck, Monkey Bomb, Wunderwaffe DG-2, Ray Gun |

## Pack-a-Punch armory

The imported weapons have revised first-person poses, reloads, firing audio and engraved silver finishes. The M2 has a fuel display.

| Base | Upgrade | Upgrade Effect |
| --- | --- | --- |
| Type 99 LMG | The 115th Ronin | Increased damage and magazine capacity. |
| DP-28 | Record Breaker | Increased damage and magazine capacity. |
| Walther P38 | Double Agent | Two-round bursts and a 38-round magazine. |
| Nambu Type 14 | Blood Moon | 14-round magazine and a higher headshot multiplier. |
| SVT-40 | SVT-LANA | Switches to full auto with a 40-round magazine. |
| M1A1 Bazooka | The Manhattan Project | Holds 3 rockets and increases the blast radius by 20%. |
| Arisaka | The Eviscerator | Increased damage. |
| Tokarev TT-30 | Red Star | Increased damage and magazine capacity. |
| Sten | Station X | Increased damage and magazine capacity. |
| PPSh-41 | The Reaper | Increased damage and magazine capacity. |
| Mosin-Nagant | Kremlin Kiss | Fires three-round bursts from a 9-round magazine. |
| Scoped Mosin-Nagant | Kremlin Sentry | Keeps bolt-action fire with greater penetration and a 10-round magazine. |
| Browning M1919 | B115 Accelerator | Increased damage and belt capacity. |
| MG42 | Barracuda FU-A11 | Increased damage and reserve ammo. |
| M2 Flamethrower | F1W Nitrogen Cooled | Shoots blue flames that linger on the ground. Increased damage and fuel capacity. |
| PTRS-41 | The Penetrator | Increased damage and magazine capacity. |
| Sawed-off shotgun | The Snuff Box | Fires both barrels at once for much higher damage at close range. |
| Trench Gun | Gut Shot | Deals 3× damage to the lower torso. Increased pellet damage and shell capacity. |
| Double-barreled shotgun | 24 Bore Long Range | Increased pellet damage. |
| Panzerschreck | Longinus | Increased direct-hit damage and reserve ammo. |
| BAR | The Widow Maker | Increased damage and magazine capacity. Heavier recoil when crouched. |
| Bipod BAR | The Widow’s Nest | Increased damage and heavier standing recoil. Stay still while crouched or prone for 1 second to deal an extra 25% damage until you move or stand up. |
| Kar98k | Armageddon | Increased damage and magazine capacity. |
| Scoped Kar98k | Eye of Armageddon | Increased damage and magazine capacity. |
| Thompson | Gibs-o-matic | Increased damage and magazine capacity. |
| M1A1 Carbine | Widdershins RC-1 | Switches to full auto with higher damage. |
| Type 100 | 1001 Samurais | Increased damage and magazine capacity. |
| M1 Garand | M1000 | Increased damage. |
| FG42 | 420 Impeller | Increased damage and magazine capacity. |
| Gewehr 43 | G115 Compressor | Increased damage and magazine capacity. |
| STG-44 | Spatz-447 + | Increased damage and magazine capacity. |
| MP40 | The Afterburner | Increased damage and magazine capacity. |
| M1911 | Mustang & Sally | Dual pistols that fire explosive rounds. |
| Ray Gun | Porter’s X2 Ray Gun | Increased magazine capacity and reserve ammo. |
| Wunderwaffe DG-2 | Wunderwaffe DG-3 JZ | Increased magazine capacity and reserve ammo. |

## Video and display

- **Options → Field of View** offers 65°, 90°, 100° and 110°. Gameplay uses the selected FOV with adjusted first-person hand and weapon projection. The front-end camera stays at 65°.
- **Safe Area** extends to 1.25 for displays that crop the HUD. Split-screen can return to a full-screen view after a player bleeds out.
- The build requests **120 Hz** output on compatible systems and uncaps frame rate. Actual frame rate varies by scene and display.
- Campaign and Zombies have motion blur, gameplay depth of field, scene distortion and spotlight entity shadows disabled. The build uses native PS5 saves.
- The included multiplayer executable uses 90° FOV, uncapped frame rate and reduced motion blur, distortion and spotlight shadows. These executable changes are built in. Only FOV and safe area are adjustable in the menu described above.

<details>
<summary><strong>Call of the Dead reward (spoilers)</strong></summary>

Complete the Call of the Dead Easter egg in solo or co-op to give every player all eight base perks. You keep your 2.0 upgrades, and the Wunderwaffe still drops. Downed players receive missing perks when they return to play. The free Quick Revive doesn’t use up a solo purchase.

</details>

## Build notes

Offline tests verified installation and restoration of all 30 files. The Call of the Dead reward still needs solo and co-op console testing. The Shi No Numa map archive uses different compression with identical unpacked contents and file length. The PhD fix passed 40 emulated radius checks. A console retest of the original crash is still pending.

Kino, Ascension and Shangri-La have no test shortcuts. Quest progression, weapons and points follow normal gameplay.
