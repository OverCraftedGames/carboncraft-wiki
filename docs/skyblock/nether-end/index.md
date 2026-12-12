---
icon: material/fire
---

<!-- Sources (OCG Skyblock repo): docs/design/dimensions.md (SKY-22, steps 1-7), economy.md
     "Nether and End generators" (rates, set 2026-12-09); OCGSkyblock dimensions.yml (gate stages),
     messages.yml dimensions.*; SS2 modules/upgrades/config.yml nether-gate / end-gate (100,000 and
     300,000), generator-rates nether / the_end, modules/generators match-generator-world false;
     prices.yml blue_ice buy 350; tools/islands/special nether_starter.py / end_starter.py (layout,
     chest kits); code: dimension/Dimensions, spirit/SpiritVisits, settler HomeListener + Picks,
     skyfront Collectors + FrontVisuals. Checked 2026-12-09. Checked against live 2026-12-12. -->

# Nether & End

Every island has its own private **Nether island** and **End island**, opened with two gates.
Nobody else's portal leads to yours, and what you build there stays yours.

## Opening the gates

Both gates are bought in the island upgrades menu (`/is upgrade`), but only once your
[Island Spirit](../spirit/index.md) has grown enough:

| Gate | Your spirit needs to be | Price | Also needs |
|---|---|---|---|
| **Nether Gate** | [Kindred](../spirit/warmth.md#stages) | 100,000 coins | |
| **End Gate** | [Guardian](../spirit/warmth.md#stages) | 300,000 coins | the Nether Gate |

When your spirit reaches a gate's stage, it tells you, and island members get a chat message
with a link to `/is upgrade`. Clicking a gate too early tells you what's missing and doesn't
take any coins.

Gates belong to the island, so every member (and anyone you let visit) can use them once
they're open.

## Getting there

- **The Nether:** build a Nether portal anywhere on your island (an obsidian frame, then light
  it) and step through.
- **The End:** your Nether island comes with a lit **End portal** on a blackstone dais.
- **Getting home:** each island has a portal home on its north edge, or use `/is home`.

Before a gate is open, a portal just tells you it doesn't lead anywhere yet.

## The starter islands

The first time your island goes through a portal, its Nether or End island appears.

**The Nether island** is half crimson and half warped nylium, with a fungus tree of each, a
soul sand patch with nether wart, a sunken lava pool and the broken corner of an old
nether-brick fort. Its chest has:

- 4 nether wart, 2 crimson fungus, 2 warped fungus, 8 bone meal
- 4 soul torches and 4 bread
- **1 blue ice and 4 soul soil**, for your first Nether generator (see below)

**The End island** is end stone with a small chorus grove and a little purpur shrine lit by
end rods. The chest is inside the shrine: 4 chorus fruit, 2 chorus flowers, 2 end rods, 2
popped chorus fruit and 4 bread.

## Generators

Water boils away in the Nether, so the Nether has its own kind of generator: a **basalt
generator**. Let lava flow over **soul soil** with **blue ice** next to it. The blocks it makes
are your Nether ores. The lava pool on the starter island is a good place for it.

In the End, an ordinary cobblestone generator (water and lava) works.

The **generator rates** upgrade covers all three: each level you buy upgrades your main island,
Nether and End generators together.

| Level | Nether generator | End generator |
|---|---|---|
| 1 | netherrack, quartz ore | end stone |
| 2 | + nether gold ore | + purpur |
| 3 | + glowstone | + amethyst blocks |
| 4 | + magma blocks | + obsidian |
| 5 | + gilded blackstone | (more of the same) |
| 6 | (more of the same) | + crying obsidian |
| 7 | blackstone instead of netherrack, more ores | end stone bricks instead of end stone |
| 8 | the most ores | the most |

A Nether generator earns a little more than your main island's at the same level, as a
reward for opening the gate. The End one earns about the same.

More blue ice is sold in `/shop` under Nether and End (350 coins), or craft it: 9 ice make
packed ice, and 9 packed ice make blue ice.

## Your spirit comes along

Your spirit visits the Nether or End **with the island owner**. When the owner arrives on the
island's Nether or End island, the spirit appears beside them and follows them around. When
the owner goes back (or logs off), it goes home to the main island. Other members don't take
it along.

Its favourite spot is always on the main island. Mining, building, fishing and fighting in
the Nether and End still warm it up.

## What stays on the main island

| | Nether & End |
|---|---|
| [Minions](../minions/index.md) | Yes, using the same minion slots |
| [Settlers](../settlers/index.md) | No: homes, workstations and the pantry only count on the main island (beds explode there anyway) |
| [Sky collector](../sky-fronts/collector.md) | No: it only works on the main island, under its sky. It still catches at full speed while you're in the Nether or End |
| [Sky Fronts](../sky-fronts/index.md) | You get the chat message and the bar, but the weather, particles and lightning stay in the overworld sky |

## Mobs

The Nether island gets the usual Nether mobs: ghasts, zombified piglins and magma cubes. Your
End island gets endermen. **Ghast fireballs can't break your blocks**, and endermen can't pick
them up. If you'd rather have no monsters, the island owner can turn monster spawning off in
the island settings (`/is settings`).

There's **no ender dragon** and there are **no End cities** yet, so elytra and shulker shells
can't be found at the moment.

## Deleting, resetting and prestige

- **Deleting your island** clears its Nether and End islands too.
- **Prestige** gives you a new island with both gates closed again, and fresh Nether and End
  islands the first time you go through.
- If something goes badly wrong on your Nether or End island, staff can reset just that
  island for you. The gate stays open and you get a fresh starter island.
