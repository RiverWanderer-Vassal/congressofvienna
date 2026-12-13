# Congress of Vienna – Vassal module

> Vassal module produced under GMT Games' Fan Creation Policy (gmtgames.com/t-licensing.aspx).
> All original game content for Congress of Vienna is copyright and TM GMT Games, LLC, and may be used only under that policy.
> An unofficial community project; not an official GMT Games release.

Vassal module for *Congress of Vienna* (GMT Games), v2 development series.

* `dist/` – the unpacked module (buildFile.xml, moduledata, images, sounds, help files).
* `pom.xml` – Maven build; `./mvnw package` (or `mvnw.cmd package` on Windows) zips `dist/` into `target/CongressOfVienna-<version>.vmod`.
* Edit the module in the Vassal editor, then unzip the saved `.vmod` over `dist/` and commit.
* `src/` – the module's Java code, compiled into the `.vmod` by the build: `src/cov/` (the About window) and
  `src/vbase/`, copied from [vassal-base](https://github.com/RiverWanderer-Vassal/vassal-base) at a release tag with
  `tools/sync-base.sh <tag> src tools` (don't edit it here). The buildFile's `<cov.CongressOfVienna/>` component loads it.

## History

Earlier builds were recovered from the maintainers' archives and committed in order, with their original save dates.

| Version | Line | Vassal | Saved | Notes |
|---|---|---|---|---|
| Playtest v51.3 | V1 | 3.6.9 | 2023-02-26 | Original playtest module (Toppen & Esparrago) |
| 1.0 ("V61 6") | V1 | 3.7.16 | 2025-05-13 | Enhanced by Mark Benson; released on the library as 1.0.6 |
| 1.0.0 | V1 | 3.7.16 | 2025-05-18 | Further V1 enhancements |
| 0.3.5-MB | V2 | 3.7.16 | 2025-05-21 | Start of the V2 rewrite |
| 0.3.48 | V2 | 3.7.16 | 2025-07-24 | |
| 2.0.0a32 | V2 | 3.7.18 | 2025-10-10 | |
| 2.0.0a57 | V2 | 3.7.22 | 2026-05-14 | |
| 2.0.0a58 | V2 | 3.7.29 | 2026-10-06 | |
| 2.0.0a59 | V2 | 3.7.29 | 2026-11-01 | |

V1 library releases 1.0.3–1.0.5 and 1.0.7–1.0.8 were made by other contributors and are available from the
[Vassal module library](https://vassalengine.org/library/projects/Congress_of_Vienna); they are not in this history.

## Contributing

`main` is protected: it can't be deleted or force-pushed, and changes from collaborators arrive by pull request
(no approval needed, so you can merge your own). Nothing merged is ever lost, so any change can be reverted.

`buildFile.xml` is one large file that Vassal rewrites on every save, so two people editing the module at the
same time will produce changes that can't sensibly be merged. To avoid that:

1. **Claim it.** Say on the CoV Discord that you're editing the module, and say when you're done.
2. **Start from the latest.** `git pull` on `main`, then build or open that version in the Vassal editor.
3. **Work on a branch.** `git switch -c my-change`, make your edits, save the `.vmod`.
4. **Unpack over `dist/`.** Unzip the saved `.vmod` over `dist/` (delete `dist/` first so removed files go too;
   don't commit `__MACOSX/`).
5. **Commit and open a pull request.** Describe the change and any issue it fixes (`Fixes #12`), then merge it
   promptly so the next person starts from it.

Bump the module version in the Vassal editor (Module properties) and in `pom.xml` when you make a release.

## Bugs and requests

Report faults with **Help > Report an Issue** in the module: it opens this repository's bug form with the module,
Vassal and Java versions, the scenario and options, and the current game state filled in. Attach a saved game or log
(renamed to `.zip`) from just before the fault. You can also open the form directly from the
[Issues](https://github.com/RiverWanderer-Vassal/congressofvienna/issues/new/choose) tab.

New issues get an automated first-pass triage comment from Claude (see [tools/triage](tools/triage/README.md)).
Older reports are on
[vassalengine/modules](https://github.com/vassalengine/modules/issues?q=label%3A%22Congress+of+Vienna%22).

## Credits

Game design by **Frank Esparrago**, system design by **Mark Herman**, graphics by **Terry Leeds**, published by **GMT Games LLC**.
Original Vassal module by **Joel Toppen & Frank Esparrago**; V2 by **Fredrik Lindner & Mark Benson**.
See [CREDITS.md](CREDITS.md) for everyone who has worked on the module.

## Reusing this module

Thinking of reusing material from this module? GMT Games' content in it (the art, map, counters and cards, the game's names, and any card or rules text) is copyright and TM GMT Games, LLC. You may reuse it only under GMT Games' Fan Creation Policy, [https://www.gmtgames.com/t-licensing.aspx](https://www.gmtgames.com/t-licensing.aspx); for anything that policy does not allow, ask GMT Games (licensing@gmtgames.com). The module's code is under the licences set out in [LICENSE](LICENSE) (the module: LGPL 2.1; Mark Benson's tools/ scripts: Fan Module Source Licence 1.0).

## Copyright, permission and licence

Vassal module produced under GMT Games' Fan Creation Policy (gmtgames.com/t-licensing.aspx).
All original game content for Congress of Vienna is copyright and TM GMT Games, LLC, and may be used only under that policy.
An unofficial community project; not an official GMT Games release.

The rule book, playbook, errata and quick-start rules are not bundled in the module: Help links to GMT's own
published copies.

**Game content.** The game, its rules, map, card and box artwork and other graphics are © GMT Games LLC
and/or the original game artists. They are included in this module **by permission of GMT Games LLC**, as
stated in the module's own credits. GMT's published terms for Vassal and other electronic modules
([GMT Games FAQ](https://www.gmtgames.com/t-faq.aspx), "What are the requirements for using/playing
electronic versions of GMT Games?") are:

> In order to legally use these files to play a game, at least one of the players must own a copy of the
> game upon which that module or files are based.

All rights, copyrights and trademarks in the game remain with GMT Games LLC and/or the original artists, and
the materials may not be used commercially without GMT's express permission. Buy the game at
[gmtgames.com](https://www.gmtgames.com/p-1167-congress-of-vienna-2nd-printing.aspx).

The original module was created with the game's designer, Frank Esparrago, who is credited as a co-author of
V1 (see [CREDITS.md](CREDITS.md)).

**Module code.** Two licences ([LICENSE](LICENSE) says which files each covers). The module itself (its
structure, buildFile.xml, scripting and Vassal configuration in `dist/`) is under the **GNU Lesser General Public
License v2.1** ([LICENSE-LGPL-2.1.txt](LICENSE-LGPL-2.1.txt)); Version 2 is by Fredrik Lindner and Mark Benson and
moves to a stricter licence only with both co-authors' agreement. Mark Benson's build and triage scripts in `tools/`
and his code in `src/cov/` are under the **Fan Module Source Licence 1.0** ([LICENSE-FAN-MODULE.md](LICENSE-FAN-MODULE.md)) from 2.0.0a66:
use only for Congress of Vienna in Vassal or CyberBoard, within GMT Games' Fan Creation Policy, free of charge;
no ports to other platforms, no commercial use. Neither licence grants any rights in GMT Games' copyrighted
content. `src/vbase/` and the base scripts in `tools/` (`sync-base.sh`, `vassal-lib.sh`, `jdk-check.sh`,
`deprecation-check.sh`) come from vassal-base under the LGPL 2.1.
