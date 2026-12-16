# ZQuest: OpenXP 2 Guides

The leveling, dungeon and new-zone guides for [ZQuest](../ZQuest), taken from OpenXP 2 and converted to ZQuest's format.

- **ZQuest Horde 1-60 / ZQuest Alliance 1-60**: OpenXP's full leveling routes, every starting race including Skyborne.
- **ZQuest Dungeon Quests**: the quests for each dungeon, where to pick them up and hand them in.
- **ZQuest Dungeon Runs**: a full guide per dungeon (28 per faction), from the quest givers to the last boss.
- **ZQuest New Zones**: Mount Hyjal, Riverglades, Shen'dralas and Zephra's Isle.

Needs ZQuest. Copy both the `ZQuest` and `ZQuest_OpenXP2` folders into `World of Warcraft\_forever_\Interface\AddOns`.

## Updating when OpenXP updates

With OpenXP installed next to it, run `tools/convert_openxp2.py` (Python 3). It reads `AddOns/OpenXP/Guides`
and writes this addon's `Guides` folder and `.toc` again.

License: GPL v3, like OpenXP. See `NOTICE.md`.
