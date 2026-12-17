# ZQuest: OpenXP 2 Guides — attribution and changes

This addon holds **OpenXP**'s guides for WoW Forever, converted to ZQuest's guide format so ZQuest can run them.
It is a separate work from ZQuest and keeps OpenXP's license.

- OpenXP: https://github.com/mjared123/OpenXP (guides from OpenXP 2.1.1; see `## X-OpenXP-Version` in the .toc)
- OpenXP's 1-20 guides are adapted from PoleStar: https://github.com/fitzforge/polestar
- OpenXP's own notice, with its sources, is kept as `NOTICE-OpenXP.md`.
- License: GNU General Public License, version 3 (see `LICENSE`).

## Changes from OpenXP's guides

- Converted from OpenXP 2's guide tables (`OXP.AddGuides`) to ZQuest's text format (`RXPGuides.RegisterGuide`)
  by `tools/convert_openxp2.py`, which is included. Each guide file keeps OpenXP's original header.
- Each OpenXP step that visits several places is split into one ZQuest step per place.
- Optional quest pickups became optional steps; quests OpenXP marks as optional or as alternatives are skipped
  when missing (`-` quest ids).
- Step conditions are mapped to ZQuest's (on quest, turned in, level, money, skill, item count, known spell,
  zone, group quest). Two conditions have no ZQuest equivalent and are left out: where the Hearthstone is set
  (6 steps) and whether the Ironforge flight path is known (2 steps).
- "Finish this quest" goals track the quest's first objective.
- OpenXP's new-zone guides (Riverglades, Shen'dralas, Mount Hyjal) are linked into the 1-60 leveling routes; its separate Zephra's Isle zone guide is left out because the leveling route already covers it.
- Guide groups are renamed "OpenXP 2 ..." so they don't clash with ZQuest's names.
- OpenXP's walking-path data (OpenXP_Nav) and its guide engine are not included; ZQuest uses its own arrow and travel paths.

Not affiliated with OpenXP, PoleStar, RestedXP or Blizzard Entertainment.
