# CodeW4VE

Mods, plugins and tools for technical Minecraft servers. They add to the game without changing vanilla mechanics.

[Documentation](https://docs.w4ve.xyz/) · [Catalog](https://docs.w4ve.xyz/pieces/) · [Discord](https://discord.gg/keyy8As) · [MineWave live map](https://mapmine.w4ve.xyz/)

| [WaveChat](https://github.com/CodeW4VE/WaveChat) | [MinimapSync](https://github.com/CodeW4VE/minimap-sync) |
| --- | --- |
| [![WaveChat](https://raw.githubusercontent.com/CodeW4VE/WaveChat/main/docs/chat.gif)](https://github.com/CodeW4VE/WaveChat) | [![MinimapSync](https://raw.githubusercontent.com/CodeW4VE/minimap-sync/1.21/docs/img/minimapsync.gif)](https://github.com/CodeW4VE/minimap-sync) |
| [Beaconator](https://github.com/CodeW4VE/Beaconator) | [RegionCast](https://github.com/CodeW4VE/RegionCast) |
| [![Beaconator](https://raw.githubusercontent.com/CodeW4VE/Beaconator/main/docs/img/beaconator.gif)](https://github.com/CodeW4VE/Beaconator) | [![RegionCast](https://raw.githubusercontent.com/CodeW4VE/RegionCast/master/docs/regioncast.gif)](https://github.com/CodeW4VE/RegionCast) |
| [WaveMatica](https://github.com/CodeW4VE/WaveMatica) | [BotInventory](https://github.com/CodeW4VE/BotInventory-Carpet) |
| [![WaveMatica](https://raw.githubusercontent.com/CodeW4VE/WaveMatica/wavematica-1.21/docs/img/wavematica-materials.jpg)](https://github.com/CodeW4VE/WaveMatica) | [![BotInventory](https://raw.githubusercontent.com/CodeW4VE/BotInventory-Carpet/main/docs/img/botinventory.gif)](https://github.com/CodeW4VE/BotInventory-Carpet) |

## w4ve

[w4ve](https://github.com/CodeW4VE/w4ve) installs, runs and maintains a Fabric server from the command line. It can install every project listed here that is in the [catalog](https://github.com/CodeW4VE/registry).

```sh
curl -fsSL https://github.com/CodeW4VE/w4ve/releases/latest/download/get.sh | sh
```

![w4ve installing a mod, showing the status and finding a missing jar](https://raw.githubusercontent.com/CodeW4VE/w4ve/main/docs/img/w4ve.gif)

## Server mods

Players install nothing.

| Project | Description | Version |
| --- | --- | --- |
| [BotInventory](https://github.com/CodeW4VE/BotInventory-Carpet) | View and manage fake player inventories and ender chests by right-click or command. Carpet addon. | 1.0.1 |
| [MankeDoMath](https://github.com/CodeW4VE/MankeDoMath) | A calculator inside the game: quick maths in chat, with Minecraft units like stacks, shulkers and ticks. | 1.2.1 |
| [ShapeBoard](https://github.com/CodeW4VE/ShapeBoard) | Scoreboards for areas of any shape: outline it with blocks in the sky, count digs and placements inside, per-player sidebar. | 1.7.4 |
| [W4VE Companion](https://github.com/CodeW4VE/w4ve-companion) | Slash commands for chat commands: /stats does what typing !!stats does, with Tab completion and no chat spam. For MCDR or W4VE. | 1.1.0 |
| [WorldEaterNotifier](https://github.com/CodeW4VE/WorldEaterNotifier) | Watches world eaters, trenchers and bedrock breakers, and pings Discord when one stops or gets stuck. | 1.3.1 |

## Client mods

| Project | Description | Version |
| --- | --- | --- |
| [Beaconator](https://github.com/CodeW4VE/Beaconator) | Plan beacon perimeters: ring grid from one point, real coverage volumes, and beams where beacons are still missing. | 2.3.3 |
| [WaveChat](https://github.com/CodeW4VE/WaveChat) | The chat your server deserves: pictures, emotes, replies, private messages and music, next to the chat you already have. | 5.1.1 |

## Client and server mods

| Project | Description | Version |
| --- | --- | --- |
| [MankeList](https://github.com/CodeW4VE/MankeList) | Material list for a build: /ml plus a HUD overlay, and an optional Discord board that tracks progress. | 1.0.1 |
| [MinimapSync](https://github.com/CodeW4VE/minimap-sync) | Server-side waypoint sync for Xaero's Minimap, kept compatible with current Xaero releases. Fork of [Earthcomputer/minimap-sync](https://github.com/Earthcomputer/minimap-sync). | 1.2.3-w4ve.3 |
| [RegionCast](https://github.com/CodeW4VE/RegionCast) | Pull region files from another server's world into this one, picked off a map. Single chunks too, and recent updates stay undoable. | 1.0.2 |
| [RipDeepslate](https://github.com/CodeW4VE/RipDeepslate) | Deepslate mines exactly like stone with a netherite pickaxe. Single jar, no dependencies. | 1.0.1 |
| [WaveMatica](https://github.com/CodeW4VE/WaveMatica) | Shared Litematica placements with material lists, item checks and Easy Place for water. Fork of [sakura-ryoko/syncmatica](https://github.com/sakura-ryoko/syncmatica). | 1.4.1 |

## Server plugins

For MCDReforged and W4VE.

| Project | Description | Version |
| --- | --- | --- |
| [ChatBridge](https://github.com/CodeW4VE/ChatBridge) | Chat bridge between Minecraft servers and Discord, with full-body avatars, per-player mute and cross-server emotes. Fork of [TISUnion/ChatBridge](https://github.com/TISUnion/ChatBridge). | 1.0 |
| [DigAll](https://github.com/CodeW4VE/DigAll) | Real grand total of blocks mined for DiggyScoreboard, including offline and historical players, bots excluded. | 4.2.1 |
| [joinboard](https://github.com/CodeW4VE/joinboard) | A welcome in your members' languages when somebody joins, and who is on every server of your community, people and bots apart. | 1.1.0 |
| [PrimeBackup](https://github.com/CodeW4VE/PrimeBackup) | Backup plugin with deduplication. This fork restores the clickable command buttons that 1.20.5+ clients silently ignore. Fork of [TISUnion/PrimeBackup](https://github.com/TISUnion/PrimeBackup). | 1.13.1-w4ve.1 |
| [StatsHelper](https://github.com/CodeW4VE/StatsHelper) | Query and rank Minecraft statistics from chat. This fork counts renamed players once. Fork of [TISUnion/StatsHelper](https://github.com/TISUnion/StatsHelper). | 7.5.1-w4ve.1 |
| [WaveChat server](https://github.com/CodeW4VE/WaveChat-Server) | Server half of WaveChat: images in chat, uploads from the game, private messages, emotes and optional music, with Discord as a guest rather than the centre. | 1.1.1 |

## Bots and services

| Project | Description | Version |
| --- | --- | --- |
| [Discord To-Do Board](https://github.com/CodeW4VE/discord-todo-board) | Self-hosted Discord bot: a live project board in a channel, all buttons. One or many boards, optional HTTP webhook. | 1.0.0 |
| [Schem Converter](https://github.com/CodeW4VE/Schem-Converter) | Discord bot that converts .litematic files between Minecraft versions, from 1.12.2 to 1.21.8. | 1.1.0 |

## Support

Report bugs in the issues of each repository. For questions, use the [Discord](https://discord.gg/keyy8As).
