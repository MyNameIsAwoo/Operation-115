---
layout: default
title: Installation and restore
description: 1.0 offline retail folder installer.
permalink: /notes/
---

## Install 1.0

[Download the 1.0 folder installer](https://github.com/MyNameIsAwoo/Operation-115/releases/download/v1.0/Operation-115-1.0.zip) · [All releases](https://github.com/MyNameIsAwoo/Operation-115/releases)

You need your own extracted **PPSA34501 version 01.008.000** retail folder, including all eight language directories. Use a clean copy of the standard build. Backports, older mod builds and package files fail the file checks. If you have an earlier mod build, restore it with its own installer first or start with a clean copy. Keep a separate copy of your original game and saves.

1. Extract the installer ZIP outside the game folder. Install 64-bit Python 3.12 if needed. No extra Python packages are required.
2. Run **Check.cmd**. At the prompt, drag in the folder containing `eboot.bin`, `ampr_emu.index`, `sce_sys` and `zone`, then press Enter.
3. Run **Install.cmd** with that same folder. Allow 3 GB of free space on the parent drive. The installer checks 36 original files and the location for the new Classified intro, backs up the originals beside the game folder, rebuilds the changed files locally and verifies them before replacing anything.
4. Wait for **Verified 37 files**. Transfer the patched game folder to your PS5 using your usual method with the game closed. Keep the backup on your computer.

To undo the changes, run **Restore.cmd** against the same local folder and transfer the restored files. Restore removes the added Classified intro. If your transfer tool only overwrites files, also remove `main/english/video/o115_classified_load.bik` from the console when reverting. Keep the sibling `.operation115-1.0-backup` folder with its original name. If a file check fails, use a fresh retail copy instead of mixing versions.

On Linux or macOS run `python3 installer.py check "/path/to/PPSA34501"` from the extracted installer, then substitute `install` or `restore` for `check`. The installer works offline. It contains binary differences and requires the original files. The GitHub source ZIP lacks the release data.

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

Offline tests verified installation and restoration of all 37 paths. The vault escape and shared Focusing Stone reward still need in-game testing. The Shi No Numa map archive uses different compression with identical unpacked contents and file length. The PhD fix passed 40 emulated radius checks. A console retest of the original crash is still pending.

Classified, Kino, Ascension and Shangri-La have no test shortcuts. Quest progression, weapons and points follow normal gameplay.
