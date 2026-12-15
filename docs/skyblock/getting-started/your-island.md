---
icon: material/island
---

<!-- Sources (OCG Skyblock repo): docs/design/islands.md (starter islands, layout, sizes),
     economy.md (upgrade prices, set 2026-12-01), README.md (island privileges);
     config.yml minions.island-slots; code: hook/SuperiorHook (privileges), minion return
     on island delete. Island level/tops are on hold, so not covered. Checked 2026-12-03;
     generator row, generator levels and the Nether/End lines updated 2026-12-09 (SKY-22);
     PvP from islands.md "PvP" and the live SS2 settings menu, 2026-12-10. Checked against live 2026-12-12.
     Visual rework 2026-12-14: hero assets/shots/islands/island-life.webp (in-game, Complementary
     shaders, a real island: collector, settler, Wisp); starter islands are renders in assets/islands/;
     menu icons from assets/menus/icons/. -->

<div class="sky-hero sky-hero--photo" markdown>
<img src="/skyblock/assets/shots/islands/island-life.webp" alt="An island with its hut, a sky collector, a settler at her window and a Wisp spirit on the grass">
<div class="sky-hero__body" markdown>
<span class="sky-label">Getting started</span>

# Your island

`/is` (or `/island`) is your home base: create an island, invite members, buy upgrades and use
the bank. It runs on **SuperiorSkyblock2**. Everything on top (minions, the spirit, settlers,
Sky Fronts) is built by us.

</div>
</div>

## Starter islands

When you create an island you pick a biome. Three are open from the start, and every one is
**15 blocks** wide.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-shot" src="/skyblock/assets/islands/plains.webp" alt="Plains starter island">
**Plains**
Oak tree
</div>
<div class="sky-card" markdown="1">
<img class="sky-shot" src="/skyblock/assets/islands/forest.webp" alt="Forest starter island">
**Forest**
Birch tree
</div>
<div class="sky-card" markdown="1">
<img class="sky-shot" src="/skyblock/assets/islands/taiga.webp" alt="Taiga starter island">
**Taiga**
Spruce tree
</div>
</div>

More island types open up with [prestige](../prestige/index.md).

<div class="sky-split" markdown>
<div markdown>

<img class="sky-shot" src="/skyblock/assets/shots/getting-started/starter-island.webp" alt="A starter island seen from the side">

</div>
<div markdown>

Every island has the same layout, so you always know where things are:

- a little **hut** with a bed, a crafting table and a **starter chest** (north-west)
- the biome's **tree** (north-east)
- a 2 × 2 **pond** with sugar cane, and a small **wheat farm** (south-west)
- a 3 × 3 **pad** for your [sky collector](../sky-fronts/collector.md) (south-east)
- paths between them, with your spawn point on the path facing the hut

The rock underneath has a few ores showing. The pond's water is infinite.

</div>
</div>

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/wisp.webp" alt="">
**An Island Spirit**
Every new island comes with its own [Island Spirit](../spirit/index.md).
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_collector.webp" alt="">
**A sky collector**
The owner is handed a free [sky collector](../sky-fronts/collector.md).
</div>
</div>

## Island border

<div class="sky-stats" markdown>
<div markdown>**15 × 15** starter island</div>
<div markdown>**51 × 51** starting border</div>
</div>

Your border starts far bigger than the starter island. Build out into it, and buy the
**border size** upgrade when you need more room.

## Members and permissions

Invite friends to build with you through `/is`. SuperiorSkyblock2's roles and permissions menu
lets the owner choose what each role may do. On top of the usual permissions, there are four for
our own features:

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt="">
**Minions**
Place, pick up and manage [minions](../minions/index.md): open their menus, collect, upgrade.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_forms.png" alt="">
**Spirit**
Rename the [Island Spirit](../spirit/index.md), switch its form, put on traits, set its favourite spot.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_sky_collector.png" alt="">
**Collector**
Place, move and empty the [sky collector](../sky-fronts/collector.md).
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_colony.png" alt="">
**Manage Settlers**
Invite and send off [settlers](../settlers/index.md), pick their workstation, pantry, materials
chest and recipe.
</div>
</div>

Moderators and higher have all four to begin with. The owner can change that in the permissions
menu. Anyone can pet the spirit or leave it a gift, and any member can chat with settlers and
give them gifts.

## PvP

!!! info "No PvP on islands"
    Nobody can hurt another player anywhere in the island worlds, Nether and End included. That
    counts hitting, arrows and thrown items, potion clouds, TNT, tamed pets and setting someone
    on fire.

If your island wants to spar, the **owner** can switch on **Member PvP** in `/is settings`. While
it's on, your island's own members can fight each other while they're on your island. Visitors
and co-ops still can't hit anyone or be hit. Only the owner can switch it, and every member
online is told when it changes.

## Island upgrades

Upgrades are bought with coins in the island upgrades menu (`/is upgrades`). Prices are in coins.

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

The [sky collector](../sky-fronts/collector.md#tiers-and-modules) has its own upgrades in the same
menu, and so do the [Nether and End gates](../nether-end/index.md#opening-the-gates).

### Generator levels

The ore generator has **8 levels**, and each level adds an ore:

| Level | Adds | Cost |
|---|---|---|
| 1 | Coal | start |
| 2 | Copper | 1,500 |
| 3 | Redstone | 7,500 |
| 4 | Lapis | 25,000 |
| 5 | Iron | 65,000 |
| 6 | Gold | 140,000 |
| 7 | Diamond, and deepslate | 280,000 |
| 8 | Emerald | 480,000 |

The same upgrade also covers your [Nether and End generators](../nether-end/index.md#generators).

## The island bank

Every island has a shared bank for coins, with no limit on how much it holds. Which roles can
deposit and withdraw is set in the permissions menu, and the bank keeps a log of every
transaction.

## Deleting or resetting your island

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt="">
**Minions**
Go back to whoever placed them, as Tier I items. Their upgrades and storage are lost. Offline or
inventory full? Collect them with `/minions claim`.
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/wisp.webp" alt="">
**Your Island Spirit**
Isn't lost. It goes to sleep and wakes on your next island, with everything it had. More on
[the spirit page](../spirit/index.md#if-you-delete-your-island).
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_colony.png" alt="">
**Settlers**
Leave, and their friendship and job levels go with them.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_sky_collector.png" alt="">
**The sky collector**
A reset picks it up and owes the owner a new one; deleting the island removes it.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_nether_end.png" alt="">
**Your Nether and End islands**
Are cleared too, and a new island starts with both gates closed.
</div>
</div>
