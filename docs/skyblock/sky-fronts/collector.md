---
icon: material/weather-windy
---

<!-- Sources (OCG Skyblock repo): sky-fronts.yml collector (tiers: storage 3/5/7/9/12,
     luck 0-4; module levels; luck 0-6 odds 80/16/3.5/0.5 to 55/30/12/3; catching every
     30 s, x2 at peak; offline-share 0.5); menus/collector.yml; messages.yml collector.*;
     code: skyfront/CatchRoller, SkyFrontsConfig. Checked against live 2026-12-12. Upgrade prices are SS2 config, not in
     the repo, so not listed. Checked 2026-12-03; Frost, Mist and Meteor Shower modules and the
     upgrades page (menus/collector-upgrades.yml, /collector upgrades) added 2026-12-14. -->

# The sky collector

The sky collector is a little wooden weather-vane tower that catches things from
[Sky Fronts](index.md). It's the only way to get front items, and each island has one.

## Getting one

The island owner is handed a collector when the island is created. Lost track of it? `/collector`
gives you a new one if your island has none placed, or tells you where yours is.

## Placing it

Right-click the top of a block with the collector. It needs:

- a solid block to stand on, on your main island (not your [Nether or End island](../nether-end/index.md)) and inside the border
- three free blocks above it, and open sky
- the island's [Collector permission](../getting-started/your-island.md#members-and-permissions)

Your starter island has a 3 × 3 pad for it. **Sneak + click** picks it up again; whatever
it has caught stays with the island, so moving it loses nothing. The block under it is
protected while it stands there.

## How catching works

During a front your collector has a **module** for, it makes a catch about every 30 seconds,
and twice as often at the front's peak. Each catch rolls a rarity, then an item from that
front's [catch list](catches.md).

!!! tip "Be home for the front"
    Catches only land straight away while a member of your island is **on the island**.
    Otherwise they're counted as missed, and when the front ends your island gets **half** of
    its missed catches in one go.

After each catch, the collector's net bounces and a pop-up shows what it caught. When the
front ends, you get a summary: how many items it caught, how many while nobody was home,
and the best find. A very rare catch is announced to your island, and a very rare Aurora or
Meteor Shower catch to the whole server.

When its storage is full, the collector stops catching and tells you once per front.

## Tiers and modules

Collectors are upgraded on their own **upgrades page**: `/collector upgrades`, the emerald in
the collector's menu, or the Sky Collector button in `/is upgrades`. It shows the tier on top
and every module with its level, your odds and the next price.

**The collector's tier** gives it more storage and more luck:

| Tier | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Storage | 3 stacks | 5 stacks | 7 stacks | 9 stacks | 12 stacks |
| Luck | 0 | 1 | 2 | 3 | 4 |

**Modules** decide which fronts it catches. Each one shows up on the model, and has three
levels that add 0, 1 or 2 more luck.

| Module | Front | Looks like |
|---|---|---|
| Petal pinwheel | Petal Rain | Comes with every collector |
| Copper lightning rod | Thunderstorm | Bought as an upgrade |
| Icicles under the platform and a hanging snowflake | Frost | Bought as an upgrade |
| A firefly jar on the back post and moss on the plinth | Mist | Bought as an upgrade |
| Crystal on the vane | Aurora | Bought as an upgrade |
| A glowing meteorite in the net | Meteor Shower | Bought as an upgrade |

A collector without the module for a front catches nothing from it.

At the [Guardian stage](../spirit/warmth.md#what-each-stage-gives), your Island Spirit makes
every module roll one level higher (up to level 3).

## Odds

More luck means rarer catches. Luck is the tier's plus the module's, from 0 to 6.

| Luck | Common | Uncommon | Rare | Very rare |
|---|---|---|---|---|
| 0 | 80% | 16% | 3.5% | 0.5% |
| 1 | 75.8% | 18.3% | 4.9% | 0.9% |
| 2 | 71.7% | 20.7% | 6.3% | 1.3% |
| 3 | 67.5% | 23% | 7.8% | 1.8% |
| 4 | 63.3% | 25.3% | 9.2% | 2.2% |
| 5 | 59.2% | 27.7% | 10.6% | 2.6% |
| 6 | 55% | 30% | 12% | 3% |

During an **Aurora** or a **Meteor Shower**, every catch moves up one rarity: Common becomes
Uncommon, and so on.

## The collector's menu

Click the collector to open it:

- its tier and storage, and the catch (click a stack to take it, or **Collect all**)
- the next front, and whether your collector catches it
- a button to switch the collector's look (the Prism and Radiant ranks unlock new ones)
- a button to the upgrades page
