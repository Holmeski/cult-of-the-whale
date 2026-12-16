# Cult of the Whale

Addons for World of Warcraft: Forever.

| Addon | What it does | Open with | License |
|---|---|---|---|
| [ZQuest](ZQuest) | Step-by-step leveling guides from 1 to 60 with an arrow, map pins, dungeon walkthroughs and a Find button that targets and marks the quest giver or mob for your step and says where it is. A fork of OpenXP, which is based on RestedXP Guides. | `/zq` | CC BY-NC-SA 4.0 |
| [ZQuest_OpenXP2](ZQuest_OpenXP2) | The guides ZQuest runs: OpenXP's leveling routes from 1 to 60 for both factions, dungeon quest guides, a full run guide for every dungeon and the new Forever zones, converted to ZQuest's format. | ZQuest's guide menu | GPL v3 |

Status: early releases. In-game testing is in progress.

## Install

**[Follow Raistlin's picture guide](INSTALL.md)**: six steps, no fire required.

[![Raistlin, a skeleton mage with a burning hat, introduces the two addons](docs/install/0-hello.svg)](INSTALL.md)

The short version: download the zip from the green **Code** button, unzip it, and copy the `ZQuest` and `ZQuest_OpenXP2` folders into `World of Warcraft\_forever_\Interface\AddOns`. Restart the game and tick them on the AddOns screen.

Install both: ZQuest_OpenXP2 needs ZQuest, and ZQuest has no leveling guides without it. ZDungeon was retired in December 2026; its last version is in this repository's history.

## Licenses and credit

Each folder is a separate work with its own license.

- **ZQuest** is a modified version of [OpenXP](https://github.com/mjared123/OpenXP), itself a modified version of [RestedXP Guides](https://github.com/RestedXP/RXPGuides). It is free, non-commercial, and shared under the same Creative Commons license. See `ZQuest/NOTICE.md` and `ZQuest/LICENSE`.
- **ZQuest_OpenXP2** holds [OpenXP](https://github.com/mjared123/OpenXP)'s guides (GPL v3; its 1-20 routes are adapted from [PoleStar](https://github.com/fitzforge/polestar)), converted to ZQuest's format by its `tools/convert_openxp2.py`. It keeps OpenXP's license, GPL v3. See `ZQuest_OpenXP2/NOTICE.md`.

Not affiliated with RestedXP, OpenXP, PoleStar, Questie or Blizzard Entertainment.
