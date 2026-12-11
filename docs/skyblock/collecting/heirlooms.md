---
icon: material/sword-cross
title: Heirlooms
---

<!-- Sources (OCG Skyblock repo): docs/design/heirlooms.md; live heirlooms.yml (costs.upgrade,
     costs.salvage, costs.pick, bound.blocked-commands), checked 2026-12-10. The live Stormcatcher
     Pickaxe is a sample that goes before launch; the launch list (heirloom-conversion.md, SKY-10)
     and the crate drops are still being set up, so neither is listed here. Codex milestone rewards are
     empty on live, so not covered. -->

# Heirlooms

**Heirlooms** are named gear with their own enchants and a signature perk that nothing else
has. Each one comes in **three tiers**, and every tier makes it stronger:

| Tier | Look |
|---|---|
| T1 | diamond |
| T2 | netherite |
| T3 | netherite with its own custom model |

Gear with no diamond or netherite version (bows, tridents, shields, elytra and so on) keeps its
material, and its T3 gets the custom model.

Heirlooms come from crates, along with **Heirloom Fragments**, which you spend on upgrades.
Fragments stack, and you can trade them or sell them on the Auction House.

## The Heirloom Bench

Type `/heirloom` to open the **Heirloom Bench**. It lists the heirlooms you're carrying.

- **Left-click** an heirloom to **upgrade** it to the next tier.
- **Right-click** it to **salvage** it for fragments.
- **Pick a T1** lets you spend **60 fragments** on a T1 heirloom of your choice.

Everything asks you to confirm first.

### Upgrading

| Upgrade | Fragments | Coins |
|---|---|---|
| T1 → T2 | 40 | 25,000 |
| T2 → T3 | 160 | 250,000 |

An upgrade also fully repairs the item. Upgrading is the only way to change an heirloom: it
can't go in an anvil, grindstone, smithing table or enchanting table, or be repaired in a
crafting grid. Tiers with Mending repair themselves as usual.

### Salvaging

| Salvage | Fragments back |
|---|---|
| T1 | 8 |
| T2 | 30 |
| T3 | 100 |

Salvaging always gives back less than the upgrades cost. Salvaging a T3 asks you to type
`salvage` to confirm.

## T3 heirlooms are bound

When you get a T3, by upgrading or from a crate, it's **bound to you** and the server hears
about it. A bound heirloom can't be sold on the Auction House or traded. If you end up with two
of the same T3, salvage the spare.

## The Codex

Heirlooms have their own page in the [Collector's Codex](codex.md): `/heirloom codex`, or the
button on the Bench. It shows every heirloom and the best tier you've reached on it, plus how
many you've taken to T3.

A tier is recorded when you upgrade an heirloom on the Bench, or when you register it with
`/codex register`. Like other Codex items, an heirloom counts for the first player who
registers it. Your record is **kept forever**, even if you salvage, trade or lose the item.

Taking heirlooms to T3 earns [join messages](join-messages.md#collection): **Heirloom Bearer**
at 1, then **Heirloom Keeper** (5), **Heirloom Warden** (10), **Legend Collector** (25),
**Living Legend** (50) and **Keeper of Every Heirloom** for all of them.

## At spawn

Heirlooms don't work at spawn: their enchants and perks switch off there and come back when you
leave.
