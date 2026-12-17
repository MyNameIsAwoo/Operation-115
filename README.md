# Operation 115

A Zombies overhaul for the native PS5 port of **Call of Duty: Black Ops**. Upgrade eight perks, hunt for loose change with friends, explore four distinct classic weapon pools and escape Shi No Numa through a new quest.

## Install R277

[Download the R277 folder installer](https://github.com/MyNameIsAwoo/Operation-115/releases/download/r277/Operation-115-R277.zip) · [All releases](https://github.com/MyNameIsAwoo/Operation-115/releases)

You need your own extracted **PPSA34501 version 01.008.000** retail folder, including all eight language directories. Use a clean copy of the standard build. Backports, older mod builds and package files fail the file checks. Keep a separate copy of your original game and saves.

1. Extract the installer ZIP outside the game folder. Install 64-bit Python 3.12 if needed. No extra Python packages are required.
2. Run **Check.cmd**. At the prompt, drag in the folder containing `eboot.bin`, `ampr_emu.index`, `sce_sys` and `zone`, then press Enter.
3. Run **Install.cmd** with that same folder. Allow 2 GB of free space on the parent drive. The installer verifies all 27 inputs, backs up the originals beside the game folder, rebuilds the changed files locally and verifies them before replacing anything.
4. Wait for **Verified 27 files**. Transfer the patched game folder to your PS5 using your usual method with the game closed. Keep the backup on your computer.

To undo the changes, run **Restore.cmd** against the same local folder and transfer the restored files. Keep the sibling `.operation115-r277-backup` folder with its original name. If a file check fails, use a fresh retail copy instead of mixing versions.

On Linux or macOS run `python3 installer.py check "/path/to/PPSA34501"` from the extracted installer, then substitute `install` or `restore` for `check`. The installer works offline. It contains binary differences and requires the original files. The GitHub source ZIP lacks the release data.

## Maps and quests

- **Nacht der Untoten** adds perk stations, Pack-a-Punch support and a classic arsenal including the Bazooka.
- **Verrückt** has Blackout rounds, red-eyed super sprinters and a separate Mystery Box pool.
- **Shi No Numa** has a full custom quest. Follow Richtofen’s diary through the radio puzzle, tower strike, fishing, Flogger, hellhound souls, meteor and final horde to escape by teleporter. [Read the walkthrough](docs/shi-no-numa-egg.md).
- **Der Riese** recognizes custom Pack-a-Punched variants for the Fly Trap opening step. After the quest, bring all living players to teleporter C for the optional ending.
- **Kino der Toten, Five and Ascension** have additional perk stations. **Call of the Dead, Shangri-La and Moon** also use the shared perk upgrades. Dead Ops Arcade is outside this overhaul.

Map-select completion stars and cross-map completion tracking have been removed. The custom Shi No Numa quest can be played independently.

## Perks and upgrades

**Loose Change** is new in R277. Go prone at the front of a perk machine to collect **100 points** and hear the window-repair cash sound. Each machine pays the first eligible player once per match, even in co-op. Standing up, buying the perk or changing rounds won’t refill it. Pack-a-Punch is excluded.

Buy an owned perk again to upgrade it for twice its normal price, except for Quick Revive. The Pack-a-Punch hand animation plays first, then a colored glow appears around the perk icon.

| Perk | Base benefit | Upgrade |
| --- | --- | --- |
| Juggernog | More health | Regeneration starts after 1 second, or 3 seconds on a red screen. Each tick restores 15% of maximum health. |
| Speed Cola | Faster reloads | Faster weapon swaps, board repairs and Mystery Box spins. |
| Double Tap | Higher fire rate | Eligible bullet hits deal 2× damage. Shotgun pellets deal 1.5×. The upgrade adds no extra shot or firing sound. |
| Stamin-Up | Better sprint endurance | Faster walking and crouching. Aim-down-sights movement matches upgraded walking speed. Keep moving through reloads and grenade throws. Sprint remains limited. |
| PhD Flopper | Explosive protection and a dive blast | 1.5× qualifying explosive damage and a wider dive blast. The dive stuns affected regular zombies for 3 seconds with a 10-second stun cooldown. |
| Deadshot Daiquiri | Aim assistance | Eligible headshots deal 1.25× damage, or 1.5× with sniper rifles. |
| Mule Kick | Third weapon slot | Marks the extra weapon on the HUD and saves it after a down for recovery when you rebuy Mule Kick. |
| Quick Revive | Solo self-revive or faster teammate revives | Dying Wish costs 3,000 points in solo and co-op. Each player can buy three charges per match, one at a time. |

### Dying Wish

A lethal hit consumes the charge and leaves you standing at 1 HP. A blue vignette and electrical sound mark the start of five seconds of protection. Nearby regular zombies in sight are stunned for three seconds without taking damage from the pulse. Health returns at the end of the window.

Co-op players keep base Quick Revive. Solo players spend the base perk too. Solo Quick Revive still has three purchases, and the machine stays available for the third upgrade purchase. Each new purchase restores the upgrade glow after the animation.

## Classic Mystery Boxes

The four World at War maps use distinct pools in solo and co-op. Counts include equipment and Wonder Weapons. The box awards base versions. Take eligible weapons to Pack-a-Punch for their upgrades.

| Map | Rolls | Contents |
| --- | ---: | --- |
| Nacht der Untoten | 15 | Thompson, BAR, Sten, PPSh-41, Tokarev TT-30, sawed-off shotgun, scoped Kar98k, scoped Mosin-Nagant, Browning M1919, M2 Flamethrower, M1A1 Bazooka, Molotov, Ray Gun, MG42, MP40 |
| Verrückt | 15 | Walther P38, MP40, Gewehr 43, STG-44, SVT-40, Mosin-Nagant, double-barreled shotgun, Thompson, bipod BAR, MG42, Browning M1919, Molotov, Ray Gun, PPSh-41, M2 Flamethrower |
| Shi No Numa | 14 | Nambu Type 14, Type 100, Arisaka, Type 99 LMG, M1A1 Carbine, M1 Garand, Thompson, BAR, Trench Gun, PTRS-41, Browning M1919, M2 Flamethrower, Wunderwaffe DG-2, Ray Gun |
| Der Riese | 16 | MP40, STG-44, FG42, Gewehr 43, Thompson, Type 100, Trench Gun, double-barreled shotgun, MG42, Browning M1919, DP-28, PTRS-41, Panzerschreck, Monkey Bomb, Wunderwaffe DG-2, Ray Gun |

## Pack-a-Punch armory

The imported weapons have revised first-person poses, reloads, firing audio and engraved silver finishes. The M2 has a fuel display. The Snuff Box fires both barrels together without the Dragon’s Breath effect.

| Base | Upgrade | Base | Upgrade |
| --- | --- | --- | --- |
| Type 99 LMG | The 115th Ronin | DP-28 | Record Breaker |
| Walther P38 | Double Agent | Nambu Type 14 | Blood Moon |
| SVT-40 | SVT-LANA | M1A1 Bazooka | The Manhattan Project |
| Arisaka | The Eviscerator | Tokarev TT-30 | Red Star |
| Sten | Station X | PPSh-41 | The Reaper |
| Mosin-Nagant | Kremlin Kiss | Scoped Mosin-Nagant | Kremlin Sentry |
| Browning M1919 | B115 Accelerator | MG42 | Barracuda FU-A11 |
| M2 Flamethrower | F1W Nitrogen Cooled | PTRS-41 | The Penetrator |
| Sawed-off shotgun | The Snuff Box | Trench Gun | Gut Shot |
| Double-barreled shotgun | 24 Bore Long Range | Panzerschreck | Longinus |
| BAR | The Widow Maker | Bipod BAR | The Widow’s Nest |
| Kar98k | Armageddon | Scoped Kar98k | Eye of Armageddon |
| Thompson | Gibs-o-matic | M1A1 Carbine | Widdershins RC-1 |
| Type 100 | 1001 Samurais | M1 Garand | M1000 |
| FG42 | 420 Impeller | Gewehr 43 | G115 Compressor |
| STG-44 | Spatz-447 + | | |

## Video and display

- **Options → Field of View** offers 65°, 90°, 100° and 110°. Gameplay uses the selected FOV with adjusted first-person hand and weapon projection. The front-end camera stays at 65°.
- **Safe Area** extends to 1.25 for displays that crop the HUD. Split-screen can return to a full-screen view after a player bleeds out.
- The build requests **120 Hz** output on compatible systems and uncaps frame rate. Actual frame rate varies by scene and display.
- Campaign and Zombies have motion blur, gameplay depth of field, scene distortion and spotlight entity shadows disabled. The build uses native PS5 saves.
- The included multiplayer executable uses 90° FOV, uncapped frame rate and reduced motion blur, distortion and spotlight shadows. These executable changes are built in. Only FOV and safe area are adjustable in the menu described above.

## Release status

The previous perk balance was playtested through R276. R277 adds Loose Change. Its payout, co-op timing and cash sound still need a console playtest. Some development shortcuts remain in this build, including solo test points on Nacht and Shi No Numa when holding aim and melee together.

[Development history](docs/changelog.md) · [Installation and testing notes](docs/notes.md)

Operation 115 is an unofficial fan mod by HOWL. The original game is required. The repository contains the installer source and guide. Download the matching patch data from Releases.
