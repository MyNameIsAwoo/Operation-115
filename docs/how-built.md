---
layout: default
title: How it’s built
description: A high-level view of the local BO1 PS5 mod workflow.
permalink: /how-built/
---

Operation 115 is built as a set of local changes to the native PS5 game’s script and zone data. The repository includes the offline installer source. The release ZIP carries the differences needed to rebuild the files from a clean copy.

## Build pipeline

1. **Inspect the target files.** The workflow compares the installed/extracted zone records, script content, weapon registrations, materials, and references needed by each change.
2. **Patch scripts and records.** GSC edits implement gameplay logic; Python tooling updates zone records, links, string tables, or asset metadata. Map-specific changes are kept in the corresponding map patch when shared changes would hit an entry or memory limit.
3. **Port or adapt assets when needed.** The local tools inspect model, animation, material, image, and effect records. PaP finishes and UI elements are assembled from game-compatible techniques and references.
4. **Repack and index zones.** The build script assembles the changed fastfiles and keeps `ampr_emu.index` sizes consistent. The Shi No Numa loading fix in R33 came from correcting a zone-size mismatch.
5. **Patch executable options where required.** Separate work changes the native executable for options such as FOV and native 120 Hz output. The R48/R49 and native-120-Hz entries document the implementation; Patch Manager is not required for the tested native path described there.
6. **Test on console and log every revision.** The build-by-build log records load results, gameplay tests, crashes, regressions, and pending checks.

## Local tools mentioned by the source

The project sources include Python builders such as `build_m2_test.py`, `o115_perk_upgrades.py`, asset helpers for the Shi cog and soul effects, and map-specific builders for Kino, Five, and Der Riese. Their names and roles are documented here at a high level; the scripts themselves are not included in the release.

## Reproducibility and limits

The workflow depends on the exact BO1 PS5 version, extracted game data, local toolchain, and console testing. This site does not provide those materials. The current log identifies the target as PPSA34501 version 01.008.000. Results should be read as build-specific rather than assumed to apply to other versions.
