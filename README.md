# Operation 115 R410

Operation 115 overhauls Zombies on the native PS5 version of **Call of Duty: Black Ops** with solo and co-op Easter eggs, eight perk upgrades, and imported weapons with custom Pack-a-Punch variants. Each World at War map has its own Mystery Box pool. The mod requests 120 Hz output on compatible displays, uncaps the frame rate, and lets you adjust your field of view. Max Ammo now tops off loaded magazines, and split-screen returns to full screen when a player bleeds out.

Solo players get a random character on Shi No Numa, Der Riese, Kino der Toten, Ascension and Shangri-La. Any character can finish those quests solo. On Moon, solo players start as Richtofen with the Golden Rod and Focusing Stone already combined. Moon’s co-op prerequisites are unchanged.

[Jump to the six Easter egg walkthroughs](#easter-egg-walkthroughs)

## Install R410

[Download the R410 folder installer](https://github.com/MyNameIsAwoo/Operation-115/releases/download/r410/Operation-115-R410.zip) · [All releases](https://github.com/MyNameIsAwoo/Operation-115/releases)

You need your own extracted **PPSA34501 version 01.008.000** retail folder, including all eight language directories. Use a clean copy of the standard build. Backports, older mod builds and package files fail the file checks. If you have an earlier mod build, restore it with its own installer first or start with a clean copy. Keep a separate copy of your original game and saves.

1. Extract the installer ZIP outside the game folder. Install 64-bit Python 3.12 if needed. No extra Python packages are required.
2. Run **Check.cmd**. At the prompt, drag in the folder containing `eboot.bin`, `ampr_emu.index`, `sce_sys` and `zone`, then press Enter.
3. Run **Install.cmd** with that same folder. Allow 3 GB of free space on the parent drive. The installer verifies all 31 inputs, backs up the originals beside the game folder, rebuilds the changed files locally and verifies them before replacing anything.
4. Wait for **Verified 31 files**. Transfer the patched game folder to your PS5 using your usual method with the game closed. Keep the backup on your computer.

To undo the changes, run **Restore.cmd** against the same local folder and transfer the restored files. Keep the sibling `.operation115-r410-backup` folder with its original name. If a file check fails, use a fresh retail copy instead of mixing versions.

On Linux or macOS run `python3 installer.py check "/path/to/PPSA34501"` from the extracted installer, then substitute `install` or `restore` for `check`. The installer works offline. It contains binary differences and requires the original files. The GitHub source ZIP lacks the release data.

## Easter egg walkthroughs

Choose any map to start. Expand a guide for spoilers, including the reward and how the match ends. **Use** means the interact button (□ on PlayStation).

<details>
<summary><strong>Shi No Numa — Dear Diary…</strong></summary>

**Bring** a Pack-a-Punched bullet weapon and a Wunderwaffe DG-2. Upgrade the Wunderwaffe before the meteor step.

**Solo** · Any character can collect the charged diary.

**Co-op** · Richtofen must collect it.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Find the diary** | Hold Use to pick up Richtofen’s diary and start the radio sequence. |
| 2 | **Tune the spawn radios** | Follow the cues for the active radio. The order changes between attempts. |
| 3 | **Shoot the hut radios** | Hit all four hidden radios with Pack-a-Punched bullets. Only one is active at a time. |
| 4 | **Activate the controls** | Use the panel and then the console. |
| 5 | **Strike the radio tower** | Shoot it with the Wunderwaffe. An electrical flash confirms the hit. |
| 6 | **Fish for the cog** | Use the fishing pole at the active fishing spot and reel in the cog. |
| 7 | **Run the Flogger** | Place the cog under the trap, activate it and retrieve the bloodied cog. |
| 8 | **Cleanse the cog** | Kill hellhounds beside it until it turns silver. Pick it up and finish the round. |
| 9 | **Open the locker** | Fit the silver cog to the locker and take the tube. |
| 10 | **Charge the tube** | Shoot the meteor with the upgraded Wunderwaffe. Kill zombies nearby until the meteor turns blue and fills the tube. |
| 11 | **Charge the diary** | Put the tube and diary on the desk. Activate the desk, then collect the diary when it pulses blue. |

#### Reward and ending

**Reward** · Picking up the charged diary grants everyone all eight base perks.

**Escape** · Survive the escalating waves of zombies and hellhounds. Activate the powered teleporter pad to end the match.

</details>

<details>
<summary><strong>Der Riese — One Small Misstep</strong></summary>

**Bring** a Pack-a-Punched weapon and a Wunderwaffe DG-2. Either version of the Wunderwaffe works.

**Solo** · Any character can complete the quest.

**Co-op** · All living players must be on the pad for the escape.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Complete the Fly Trap** | Shoot the control panel beyond the fence with a Pack-a-Punched weapon. Find and shoot both teddy bears and the monkey. |
| 2 | **Shoot the clock** | Finish shopping first. Hitting the clock above spawn with the Wunderwaffe cuts power and locks the perk machines and Pack-a-Punch. |
| 3 | **Reset the breakers** | Count the red flashes on each lamp. Hold Use at the switches in order from **one flash to four**. Green confirms a correct switch. A mistake sends you back to one. The order changes each match. |
| 4 | **Place the diary** | Follow the blue glow near the teleporter. Face the spot and hold Use for **one second**. Power returns and the sky changes. |

#### Reward and ending

**Reward** · Placing Richtofen’s diary grants the team the base perks. You can keep playing.

**Optional escape** · Gather on the pad with the Moon travel prompt. Hold Use for **half a second**. The same player must fire the Wunderwaffe within **one second** of the sparks. Stay on the pad. If you miss, release Use and wait for the reset. The teleport ends the match without loading Moon.

</details>

<details>
<summary><strong>Kino der Toten — Lights, Camera, Liftoff!</strong></summary>

**Bring** a loaded Thundergun or Zeus Cannon for the escape.

**Solo** · Any character can pilot the lander.

**Co-op** · Riders search separate rooms. Richtofen activates the escape trip, wears the suit and launches the lander.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Link the teleporter** | Turn on power and link the stage teleporter to the lobby pad. Start on any round and re-link as needed. |
| 2 | **Search the side rooms** | After **30 seconds** in Pack-a-Punch, you have **10 seconds** to search. Get close, look directly at the object and press Use. Each pickup has four possible spots and stays put if missed.<br><br>**Samantha’s clean bedroom** — Collect the fuse.<br>**Samantha’s ruined bedroom** — Collect the lander control module.<br>**Interrogation room** — Collect the helmet.<br>**Pentagon** — Use the model rocket and listen for the launch. |
| 3 | **Complete one objective per round** | Rooms appear in random order, with unfinished rooms first. The first success counts for the whole team. A pickup sound confirms an item and a switch sound marks the next unlock. If nobody succeeds, retry after cooldown in the same round. Pack-a-Punch stays available between objectives. |
| 4 | **Return to the lobby** | After the fourth objective, wait for the team to return. The escape route opens next round. |

#### Reward and ending

**Reward** · All standing players receive all eight base perks once, including teammates who stayed behind. Existing 2.0 upgrades stay active. You can still lose perks on a down.

#### Optional escape

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Break through** | Gather on the pad and activate the teleporter. After Pack-a-Punch, shoot the white boarded door at the end of the hallway with the Thundergun or Zeus Cannon before the return trip. Watch the barricade behind you. |
| 2 | **Open the hatch** | Insert the fuse in the cabinet beside the fallen projector. The screen rises. |
| 3 | **Suit up** | Place the helmet at the suit station, release Use, then hold Use for **three seconds** to put the suit on. |
| 4 | **Launch** | Hold Use for **three seconds** at the lander’s center to install the module. Damage interrupts timed actions. Gather all living riders on the pad and have the suited player press Use to end the match. |

</details>

<details>
<summary><strong>Ascension — Casimir Mechanism</strong></summary>

**Bring** a Gersh Device, Porter’s X2 Ray Gun and Zeus Cannon. In co-op, have a teammate bring Matryoshka Dolls.

**Solo** · Press one switch and call the lander without a rider.

**Co-op** · Assign one switch per player. For the lander, split into a rider and a caller.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Move the generator** | Throw a Gersh Device beside the sparking generator outside the base entrance. Once it disappears, go to the Storage lander. |
| 2 | **Reroute power** | Follow the red cable to the computer. Press Use on the static-filled screen and check for a logo. |
| 3 | **Press the switches** | During a monkey round, look near Juggernog, Speed Cola, PhD Flopper and Stamin-Up. In solo, use any one. In co-op, press different switches within **half a second** of each other. Retry if you hear the denial sound. |
| 4 | **Hold the pressure plate** | Stand together on the rocket launch pad for **two minutes**. Watch the wall clock. Leaving resets the timer. |
| 5 | **Spell LUNA** | Start with the lander at the **Centrifuge**. Call it from each destination below. Buying a ride resets the sequence. Solo letters register on landing. In co-op, keep one player aboard while another calls.<br><br>**L** — Storage<br>**U** — Centrifuge<br>**N** — Catwalk<br>**A** — Storage |
| 6 | **Free Gersh** | Throw a Gersh Device at the glowing spot beside the Storage lander. Fire both upgraded weapons into the black hole before it closes. In co-op, detonate Matryoshka Dolls at the same spot. |

#### Reward and ending

**Reward** · Everyone receives all eight base perks instead of the 90-second Death Machine. Existing upgrades stay active. Downed players receive missing perks when they return.

**Optional escape** · After Samantha screams, find the purple portal where Gersh rose. Gather all living players nearby and have one player hold Use for **two seconds**. The Siberia escape ends the match without loading Call of the Dead.

</details>

<details>
<summary><strong>Call of the Dead — Stand-in / Ensemble Cast</strong></summary>

**Bring** explosives for the generators, a V-R11 for the lighthouse and a high-damage weapon for the final shot.

**Solo** · Follow steps **1 → 2 → 5 → 8 → 9** for Stand-in.

**Co-op** · Complete all nine steps for Ensemble Cast. Have one player catch the vodka and split the foghorns between two players.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Restore the fuse** | Turn on power aboard the ship. Knife the metal door below PhD Flopper and listen to the trapped crew. Search the room upstairs for the fuse, then fit it into the box beside the door. |
| 2 | **Disable the four generators** | Use explosive splash to put out each red light. Check opposite the metal door, in the water behind the ship near the MPL, in the water by the ship shortcut to spawn and outside the Stamin-Up window. Return to the door and knife it. **Solo players go to step 5.** |
| 3 | Co-op only<br>**Deliver the vodka** | Check the railings around PhD Flopper, the nearby Mystery Box, the MPL and the walkway between the ship halves. Stand below the frozen bottle while a teammate knives it loose. Send it through the tube left of the door, knife the door and listen. |
| 4 | Co-op only<br>**Activate the radios** | Use the small radios in order. Start on the cabinet below the power room, then the barrel by Stamin-Up, the shipping container by the lighthouse zipline landing and finally the cabinet under the stairs by the metal door. |
| 5 | **Set the ship controls** | In the power room, turn the wheel so the brown handle points down and right, around **5 o’clock**. From their starting positions, pull the levers **left once, middle zero, right three times**. Watch for the submarine. **Solo players go to step 8.** |
| 6 | Co-op only<br>**Answer the foghorns** | Alternate between the lighthouse and the Speed Cola slide in this order.<br><br>**1** — At the water’s edge outside the lighthouse<br>**2** — Around the right corner at the bottom of the ice slide<br>**3** — Against the lighthouse wall, left of the doorway<br>**4** — On the rock straight ahead beyond the slide exit |
| 7 | Co-op only<br>**Set the lighthouse dials** | From top to bottom, aim for **yellow 2, orange 7, blue 4, purple 6**. The dials move their neighbors. Set yellow to 2, turn blue until orange reads 7, set purple to 6, turn orange until blue reads 4, then restore yellow to 2. |
| 8 | **Send a human up the beam** | At the base of the lighthouse, turn a zombie into a human with the V-R11. Once the human enters the green beam, deal enough damage to down them before they reach the top. |
| 9 | **Deliver the Golden Rod** | Collect it at the bottom of the stairs and send it through the tube beside the metal door. Let the crew finish speaking, then knife the sparking fuse box. |

#### Reward and ending

**Reward** · Everyone gets all eight base perks and keeps existing 2.0 upgrades. Downed teammates receive missing perks when they return. The free solo Quick Revive doesn’t count against your purchases.

**Keep playing** · Collect the Wunderwaffe drop outside the door. Freeing the crew completes the quest and leaves the match running.

[Generator, radio and foghorn photos](https://codzmwiki.com/guides/bo1-call-of-the-dead) · [Co-op puzzle reference](https://steamcommunity.com/sharedfiles/filedetails/?id=2910967826)

</details>

<details>
<summary><strong>Shangri-La — Time Travel Will Tell</strong></summary>

**Bring** explosives, Spike-mores and the 31-79 JGb215 (Baby Gun). Upgrade it to the Fractalizer before the gong step.

**Solo** · Press one eclipse button, clear one side of the tiles and use the slide lever without waiting on the grate.

**Co-op** · Have each player press a different button, match both sets of tiles and leave one player free to operate the slide lever.

| Step | Objective | What to do |
| :---: | --- | --- |
| 1 | **Start the eclipse** | Turn on both power switches. Press the skull buttons around Quick Revive together, one per player. Restart the eclipse whenever daylight returns. If time runs out, retry the current step. |
| 2 | **Match the tiles** | Follow the digging sound to the tunnel on the left side of spawn. Press the wall button to start the tiles. In solo, step on all 12 tiles on the first side you enter. In co-op, reveal a symbol, step off and have a teammate find its match across the map. Clear all 12 pairs. |
| 3 | **Ride the water slide** | In co-op, everyone except the last rider waits on the grate at the bottom. The last rider presses Use at the lever on the right while sliding down. In solo, go straight for the lever. |
| 4 | **Move the crystal** | Knock the crystal above the slide down with an explosion. Shrink it with the Baby Gun, knife it down the slide and follow it onto the geyser to launch it. |
| 5 | **Ignite the gas** | Have a Napalm Zombie ready before starting the eclipse. Turn the red valve in the tunnel four times. Lead the Napalm Zombie past all four leaks, then pull the lever beside the valve in the same eclipse. |
| 6 | **Plug the tunnel holes** | Place Spike-mores facing the four holes in the tunnel beyond the bridge. Lead zombies over the traps until bamboo plugs each hole. Press the protruding brick on the rock in the pool at the tunnel exit. |
| 7 | **Reveal the symbols** | Knife all 12 stone tablets around the map. From the minecart, blow up the wooden teepee beyond the hut on the left. |
| 8 | **Set the mud maze dials** | Enter from spawn. Set the near left to **4**, far left to **3**, near right to **1** and far right to **16**. Each dot counts as one. The symbol for 16 combines a bracket, a line and a dot. |
| 9 | **Recover the dynamite** | Knife the four gongs that resonate together. A red crystal marks a wrong gong. Shoot the crystal holding the dynamite with the Fractalizer. Catch the bag or pick it up where it lands before the step resets. |
| 10 | **Shrink the meteor** | Shoot the crystal above the mud maze with the Fractalizer. The shot bounces toward the meteor above Pack-a-Punch. |
| 11 | **Collect the Focusing Stone** | Climb the Pack-a-Punch stairs and use the wall to give Brock and Gary the dynamite. Once the blast clears, reopen the stairs and take the stone from the altar. |

#### Reward and ending

**Reward** · The player who takes the Focusing Stone gains permanent perks. The spawn teleporter unlocks for the team.

**Optional escape** · Gather everyone on the spawn pad. Hold Use for **half a second**, then fire either Baby Gun within **one second** of the sparks. Lightning strikes the center, then continues around the rim until Game Over.

[Tablet and gong locations](https://steamcommunity.com/sharedfiles/filedetails/?id=2461194923) · Use the R410 player counts above.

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

## Build notes

Offline tests verified installation and restoration of all 31 files. The Call of the Dead reward still needs solo and co-op console testing. The Shi No Numa map archive uses different compression with identical unpacked contents and file length. The PhD fix passed 40 emulated radius checks. A console retest of the original crash is still pending.

Kino, Ascension and Shangri-La have no test shortcuts. Quest progression, weapons and points follow normal gameplay.
