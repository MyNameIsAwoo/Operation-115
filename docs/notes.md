---
layout: default
title: Notes & status conflicts
description: Differences between source documents, later reports, and unresolved tests.
permalink: /notes/
---

This page records places where the supplied documents do not support a single confident status. No undocumented feature is presented as confirmed.

## Perk design revisions

- The current perk design describes Juggernog 2.0 as faster health regeneration. An earlier proposal added an extra hit; R7/R8 testing found normal Juggernog and the early upgrade took the same number of hits, so that design was dropped.
- Quick Revive 2.0 was removed in R8, then reintroduced in R36 as a co-op-only upgrade. The current source comments and later design notes use the co-op-only version; solo Quick Revive remains stock self-revive.

## Weapon status discrepancy

The R18 log records Browning pickup crashes, while R46/R47 later report that the Browning import worked on the four classic WaW maps. The recent handoff conversation reports another crash when using Browning-containing builds. The R211 log does not include a newer Browning diagnosis, so this site marks the weapon as needing fresh confirmation.

## Completion persistence

Shi’s quest completion is separately recorded as saved in R209 using a large `zombie_gibs` stat marker; the log notes that this path is unavailable in System Link/splitscreen. The map-select completion checks are a different feature. R210’s candidate profile setting read 0 after a full restart, and R211 is a diagnostic whose outcome has not yet been written to the log. Therefore the site does not claim that map-select check marks or the Moon quest gate work.

## Source date and scope

The supplied `TEST-LOG.md` has entries through R211. Some entries include dates and others do not. The generated changelog preserves dates stated in the source and does not infer missing dates. `KNOWN_ISSUES.md` contains earlier snapshots; later log entries can supersede them, while a later user report can reopen an issue.
