---
icon: material/book-open-page-variant
---

<!-- Sources (OCG Skyblock repo): codex.yml (categories, sets, rewards), messages.yml
     codex.*; code: codex/CodexCommand. Items and Tags categories are empty for now and
     set trophies aren't made yet, so neither is covered. Checked 2026-12-03. Collection milestone join
     messages (join-messages.yml group: collection) replaced per-set ones on 2026-12-10. Sky Fronts
     category (codex.yml fronts; sets from sky-fronts.yml very-rare ItemsAdder catches) added 2026-12-13. -->

# Collector's Codex

The Codex is your record of every collectible you've gathered. `/codex` (or `/collection`)
opens it.

## Registering

`/codex register` (or the button in the Codex) registers every new collectible in your
inventory. **You keep the item.**

- **Minions** are registered by the minion itself: each minion can only be in one player's
  Codex. Placing and picking it up again doesn't matter.
- **Plushies** and **Sky Fronts collectibles** get a line on the item, *In your name's Codex*,
  so nobody else can register that copy. Registering one from a stack needs a free inventory slot.

`/codex check` tells you what the item in your hand is, which set it belongs to and whose
Codex it's in, handy before a trade.

## Sets

| Category | Sets |
|---|---|
| **Minions** | Mining, Farming, Combat, Foraging and Fishing |
| **Plushies** | One for each plushie collection |
| **Sky Fronts** | Petal Rain, Thunderstorm, Frost, Mist, Aurora and Meteor Shower: each front's six [collectibles](../sky-fronts/catches.md#collectibles) |

Different poses of the same plushie count as one. Plushies turn up as rare
[Sky Front catches](../sky-fronts/catches.md), among other places. The charms and the Fallen Star
aren't part of the Sky Fronts sets.

## Finishing a set

The first time you finish a set:

- the whole server is told
- your [Island Spirit](../spirit/traits.md) earns the **Collector's glint** trait

Finish five sets and you also earn the **Curator** [join message](join-messages.md).

## Collection milestones

The more you register, the grander your [join message](join-messages.md) gets. Each one unlocks
the moment you reach it:

| Minions registered | Join message |
|---|---|
| 15 | Foreman |
| 30 | Overseer |
| 45 | Workshop Master |
| Every minion | Minion Mogul |

| Plushies registered | Join message |
|---|---|
| 25 | Cuddle Keeper |
| 50 | Plush Collector |
| 75 | Shelf Curator |
| 100 | Plushie Patron |
| Every plushie | Keeper of Every Plushie |

"Every" means every one in the Codex at the time, so if new minions or plushies arrive, there's
more to collect for that last one. [Heirlooms](heirlooms.md) have their own ladder.
