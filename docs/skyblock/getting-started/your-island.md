---
icon: material/island
---

<!-- Sources (OCG Skyblock repo): docs/design/islands.md (starter islands, layout, sizes),
     economy.md (upgrade prices, set 2026-12-01), README.md (island privileges);
     config.yml minions.island-slots; code: hook/SuperiorHook (privileges), minion return
     on island delete. Island level/tops are on hold, so not covered. Checked 2026-12-03;
     generator row, generator levels and the Nether/End lines updated 2026-12-09 (SKY-22);
     PvP from islands.md "PvP" and the live SS2 settings menu, 2026-12-10. Checked against live 2026-12-12. -->

# Your island

OCG Skyblock runs on **SuperiorSkyblock2**, so `/is` (or `/island`) is your home base for
creating an island, inviting members, upgrades and the bank. Everything else on top of that
(minions, the spirit, settlers, Sky Fronts) is built by us.

## Starter islands

When you create an island you pick a biome. Three are open from the start, and every one is
**15 blocks** wide:

| Island | Tree |
|---|---|
| Plains | Oak |
| Forest | Birch |
| Taiga | Spruce |

Every island has the same layout, so you always know where things are:

- a little **hut** with a bed, a crafting table and a **starter chest** (north-west)
- the biome's **tree** (north-east)
- a 2 × 2 **pond** with sugar cane, and a small **wheat farm** (south-west)
- a 3 × 3 **pad** for your [sky collector](../sky-fronts/collector.md) (south-east)
- paths between them, with your spawn point on the path facing the hut

The rock underneath has a few ores showing. The pond's water is infinite.

Every new island also comes with its own [Island Spirit](../spirit/index.md), and the owner
is handed a free [sky collector](../sky-fronts/collector.md).

## Island border

Your island border starts at **51 × 51** blocks, far bigger than the starter island. Build
out into it, and buy the **border size** upgrade when you need more room.

## Members and permissions

Invite friends to build with you through `/is`. SuperiorSkyblock2's roles and permissions
menu lets the owner choose what each role may do. On top of the usual permissions, there are
four for our own features:

| Permission | Lets that role |
|---|---|
| **Minions** | Place, pick up and manage [minions](../minions/index.md) (open their menus, collect, upgrade) |
| **Spirit** | Rename the [Island Spirit](../spirit/index.md), switch its form, put on traits, set its favourite spot |
| **Collector** | Place, move and empty the [sky collector](../sky-fronts/collector.md) |
| **Manage Settlers** | Invite and send off [settlers](../settlers/index.md), pick their workstation, pantry, materials chest and recipe |

Moderators and higher have all four to begin with. The owner can change that in the
permissions menu.

Anyone can pet the spirit or leave it a gift, and any member can chat with settlers and give
them gifts.

## PvP

There's **no PvP on islands**. Nobody can hurt another player anywhere in the island worlds,
Nether and End included. That counts hitting, arrows and thrown items, potion clouds, TNT,
tamed pets and setting someone on fire.

If your island wants to spar, the **owner** can switch on **Member PvP** in `/is settings`.
While it's on, your island's own members can fight each other while they're on your island.
Visitors and co-ops still can't hit anyone or be hit. Only the owner can switch it, and every
member online is told when it changes.

## Island upgrades

Upgrades are bought with coins in the island upgrades menu (`/is upgrades`).

| Upgrade | Level 2 | Level 3 | Level 4 | Level 5 |
|---|---|---|---|---|
| [Ore generator rates](#generator-levels) | 1,500 | 7,500 | 25,000 | 65,000 |
| Border size | 2,500 | 11,000 | 45,000 | |
| Members limit | 4,000 | 15,000 | 60,000 | |
| [Minion slots](../minions/index.md#minion-slots) | 4,000 | 15,000 | 60,000 | 225,000 |
| Crop growth | 7,500 | 30,000 | 110,000 | |
| Hoppers limit | 7,500 | 37,500 | 150,000 | |
| Minecarts limit | 15,000 | 60,000 | 225,000 | |
| Spawner rates | 37,500 | 150,000 | 450,000 | |
| Mob drops | 37,500 | 150,000 | 450,000 | |

The [sky collector](../sky-fronts/collector.md#tiers-and-modules) has its own upgrades in
the same menu, and so do the [Nether and End gates](../nether-end/index.md#opening-the-gates).

### Generator levels

The ore generator has **8 levels**. Levels 6, 7 and 8 cost 140,000, 280,000 and 480,000. Each
level adds an ore: coal, copper, redstone, lapis, iron, gold, then diamond (with deepslate from
level 7) and emerald. The same upgrade also covers your
[Nether and End generators](../nether-end/index.md#generators).

## The island bank

Every island has a shared bank for coins. Which roles can deposit and withdraw is set in the
permissions menu, and the bank keeps a log of every transaction. There is no limit on how
much it can hold.

## Deleting or resetting your island

- **Minions** go back to whoever placed them, as Tier I items. Their upgrades and storage are
  lost. If you're offline or your inventory is full, collect them with `/minions claim`.
- **Your Island Spirit** isn't lost. It goes to sleep and wakes on your next island, with
  everything it had. More on [the spirit page](../spirit/index.md#if-you-delete-your-island).
- **Settlers** leave, and their friendship and job levels go with them.
- **The sky collector**: a reset picks it up and owes the owner a new one; deleting the island
  removes it.
- **Your Nether and End islands** are cleared too, and a new island starts with both gates
  closed.
