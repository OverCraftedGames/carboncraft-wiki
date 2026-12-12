---
icon: material/cube-outline
title: Minions
---

<!-- Sources (OCG Skyblock repo): docs/design/minions.md; config.yml minions (tiers,
     island-slots 5/7/9/12/15, catch-up 12 h, notify 5 min); menus/minion.yml;
     messages.yml minion.*; settlers.yml (Smith boost). Checked 2026-12-03. Checked against live 2026-12-12. -->

# Minions

Minions are little hopping cubes that work for your island. Each one is made of the block it
produces, with eyes and a name tag, and it gathers into its own storage: nothing in the world
is broken and no mobs spawn. There are [61 kinds](types.md) across mining, farming, combat,
foraging and fishing.

Minions belong to the **island**, not to whoever placed them. If the owner changes or a member
leaves, they stay where they are.

## Placing a minion

Right-click the **top of a solid block** with the minion item. Sneak to place one on a chest,
door or anything else you can click.

- It has to be on your own island, inside the border, with room above the block (no water or
  lava).
- You need the island's **Minions** permission (moderators and up, unless the owner changes it).
- The island needs a free [minion slot](#minion-slots).

The block a minion stands on can't be broken, blown up or pushed. Pick the minion up first.

## The minion menu

Right-click a minion to open its menu.

| Button | Does |
|---|---|
| **Info** (top) | Working, paused or full; how often it works; fuel; storage; island slots |
| **Storage** | Click a stack to take it |
| **Upgrade slots** | [Fuel, auto-smelter and compactor](upgrades.md) |
| **Collect all** | Moves everything that fits into your inventory |
| **Upgrade** | The next tier's speed, storage and cost. Click to upgrade |
| **Working / Paused** | A paused minion does nothing, and doesn't make up the time later |
| **Pick up** | Only when its storage is empty. Pause it first so it stops filling |

Holding a [sell wand](../getting-started/money.md#sell-wands)? Right-clicking the minion
sells its storage instead of opening the menu.

When every storage slot is full, the minion stops and says **I'm full!** Take something out
and it starts again.

## Tiers

Every minion has five tiers. Higher tiers work faster and hold more.

| Tier | Works every (base) | Storage | Cost to upgrade to it |
|---|---|---|---|
| I | 80 s | 3 stacks | |
| II | 70 s | 5 stacks | 64 of what it makes |
| III | 60 s | 7 stacks | 256 of what it makes |
| IV | 48 s | 9 stacks | 512 of what it makes + 1 Minion Core |
| V | 38 s | 12 stacks | 1,024 of what it makes + 3 Minion Cores |

Each kind of minion speeds those times up or slows them down: a Cobblestone minion is about
twice as fast, a Diamond minion about two and a half times slower. See
[Minion types](types.md) for every one.

The upgrade cost comes out of the minion's own storage first, then your inventory. An island
with a [Smith settler](../settlers/jobs.md#the-six-jobs) pays 5% to 25% less.

## Minion slots

How many minions can work on an island depends on its **minion slots** upgrade, bought in
`/is upgrades`:

| Upgrade level | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Minion slots | 5 | 7 | 9 | 12 | 15 |
| Cost | | 4,000 | 15,000 | 60,000 | 225,000 |

## While you're away

Minions only work while their part of the island is loaded. When it loads again, even after
a server restart, they **catch up** on the work they missed, up to **12 hours**, with the
same odds as if you'd been there. If they missed at least 5 minutes, members online get one
line saying how much they made.

Paused or full minions don't catch up on that time.

## Minions and the Island Spirit

Looking after minions warms your [Island Spirit](../spirit/warmth.md): collecting and
refuelling give 2 warmth each, and a tier upgrade gives 10. What your minions do also feeds
the spirit's forms: mining minions feed Stone, farming feeds Bloom, foraging Grove, fishing
Tide and combat Ember.
