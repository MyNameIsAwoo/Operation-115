---
layout: default
title: Operation 115
description: "A community-built expansion and systems overhaul for Black Ops: Zombies on the native PS5 port."
permalink: /
---

<section class="hero">
  <p class="eyebrow">A FIELD GUIDE TO THE MOD</p>
  <h2>Classic Zombies.<br>New ways to survive.</h2>
  <p>HOWL’s Operation 115 mod overhauls Zombies on the native PS5 version of <em>Call of Duty: Black Ops</em> with solo and co-op Easter eggs, eight perk upgrades, and imported weapons with custom Pack-a-Punch variants. Each World at War map has its own Mystery Box pool. The mod requests 120 Hz output on compatible displays, uncaps the frame rate, and lets you adjust your field of view. Max Ammo now tops off loaded magazines, and split-screen returns to full screen when a player bleeds out.</p>
  <div class="tag-row"><span class="tag">PS5 native port</span><span class="tag">PPSA34501</span><span class="tag">Version 01.008.000</span><span class="tag">1.0 · Classified</span></div>
</section>

## Grand Scheme

Grand Scheme is a Zombies campaign in development. The idea is to take the same Ultimis crew from one map to the next. Solve a map’s Easter egg, gather at the exit, and escape together to continue the story. In the prototype, escaping the vault on Call of the Dead takes the crew to Shangri-La.

**Version 1.0 includes Classified as a standalone map.** Select Classified from the Zombies map list to play the Pentagon chapter. The full campaign and automatic transfer into Classified are still in development.

**[Download 1.0](https://github.com/MyNameIsAwoo/Operation-115/releases/download/v1.0/Operation-115-1.0.zip)** · [Install, restore and video settings]({{ "/notes/" | relative_url }})

## New in 1.0

**Classified** sends Dempsey, Nikolai, Takeo and Richtofen to a dark Pentagon. Restore power, survive Hellhounds in red fog, and build a teleporter amplifier to escape. Select **Five** for the original crew, intro and Pentagon Thief.

Solo players get a random character on Shi No Numa, Der Riese, Kino der Toten, Ascension and Shangri-La. Any character can finish those quests solo. On Moon, solo players start as Richtofen with the Golden Rod and Focusing Stone already combined. Moon’s co-op prerequisites are unchanged.

[Classified walkthrough]({{ "/maps/five/" | relative_url }}) · [Moon walkthrough]({{ "/maps/moon/" | relative_url }})

## What’s in the project

<div class="cards">
  <a class="card" href="{{ '/perks/' | relative_url }}"><h3>Perk Upgrades 2.0</h3><p>Rebuy owned perks for a tier-two effect. The documented effects vary by perk.</p></a>
  <a class="card" href="{{ '/weapons/' | relative_url }}"><h3>Weapons &amp; PaP</h3><p>WaW imports, map-specific pools, custom Pack-a-Punch names and effects.</p></a>
  <a class="card" href="{{ '/maps/ascension/' | relative_url }}"><h3>Ascension - Casimir Mechanism</h3><p>Solo and co-op walkthrough (contains spoilers).</p></a>
  <a class="card" href="{{ '/maps/kino-der-toten/' | relative_url }}"><h3>Kino der Toten - Lights, Camera, Liftoff!</h3><p>Full walkthrough (contains spoilers).</p></a>
  <a class="card" href="{{ '/maps/der-riese/' | relative_url }}"><h3>Der Riese - One Small Misstep</h3><p>Full walkthrough (contains spoilers).</p></a>
  <a class="card" href="{{ '/shi-no-numa-egg/' | relative_url }}"><h3>Shi No Numa - Dear Diary...</h3><p>Full walkthrough (contains spoilers).</p></a>
  <a class="card" href="{{ '/roadmap/' | relative_url }}"><h3>What’s next</h3><p>Current work, pending tests, and longer-term plans.</p></a>
</div>

## Screenshots

These are local in-game test captures supplied for the project. They are illustrative captures, not a claim that every visible item is part of the current release.

<div class="gallery">
  <figure><img src="{{ '/images/nacht-playtest.jpg' | relative_url }}" alt="Nacht in-game test capture"><figcaption>Nacht playtest capture.</figcaption></figure>
  <figure><img src="{{ '/images/five-lab-test.jpg' | relative_url }}" alt="Five laboratory in-game test capture"><figcaption>Five laboratory test capture.</figcaption></figure>
</div>

## Browse the maps

<div class="cards">
  <a class="card" href="{{ '/maps/nacht/' | relative_url }}"><h3>Nacht der Untoten</h3><p>WaW weapon pool work, perk additions, and PaP changes.</p></a>
  <a class="card" href="{{ '/maps/verruckt/' | relative_url }}"><h3>Verrückt</h3><p>Super Sprinters, Blackout rounds, weapons, and perk additions.</p></a>
  <a class="card" href="{{ '/maps/shi-no-numa/' | relative_url }}"><h3>Shi No Numa</h3><p>Custom quest and a map-specific weapon pool.</p></a>
  <a class="card" href="{{ '/maps/der-riese/' | relative_url }}"><h3>Der Riese</h3><p>Expanded Easter egg quest.</p></a>
</div>

<p><a href="{{ '/maps/' | relative_url }}">See all map pages →</a></p>

## Video and display

- **Options → Field of View** offers 65°, 90°, 100° and 110°. Gameplay uses the selected FOV with adjusted first-person hand and weapon projection. The front-end camera stays at 65°.
- **Safe Area** extends to 1.25 for displays that crop the HUD. Split-screen can return to a full-screen view after a player bleeds out.
- The build requests **120 Hz** output on compatible systems and uncaps frame rate. Actual frame rate varies by scene and display.
- Campaign and Zombies have motion blur, gameplay depth of field, scene distortion and spotlight entity shadows disabled. The build uses native PS5 saves.
- The included multiplayer executable uses 90° FOV, uncapped frame rate and reduced motion blur, distortion and spotlight shadows. These executable changes are built in. Only FOV and safe area are adjustable in the menu described above.
