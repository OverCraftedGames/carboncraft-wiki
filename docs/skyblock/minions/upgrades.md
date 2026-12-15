---
icon: material/fire
---

<!-- Sources (OCG Skyblock repo): minion-upgrades.yml (fuels, auto-smelter, compactor),
     config.yml minions.upgrade-slots (2), prices.yml minion-supplies (900 / 6,000 / 6,000).
     Checked 2026-12-03. Checked against live 2026-12-12.
     Visual rework 2026-12-14: hero is the minions guide skin (assets/guides/minions.webp); menu preview
     snippets/menus/minion.html; menu icon minecraft__coal.png; Material icons
     for the auto-smelter and compactor (no item art for them). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/minions.webp" alt="The minions guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Minions</span>

# Fuel & upgrades

Every minion has **two upgrade slots**. Fill them to make it faster, cook what it makes or
pack its storage into blocks.

</div>
</div>

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__coal.png" alt="">
**[Fuel](#fuel)**
Makes the minion work faster. Burns one item at a time.
<span class="sky-num">up to 25% faster</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/blocks/blast_furnace.webp" alt="">
**[Auto-smelter](#auto-smelter)**
Smelts what the minion makes as it makes it.
<span class="sky-num">6,000 coins, never used up</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/blocks/piston.webp" alt="">
**[Compactor](#compactor)**
Packs the minion's storage into blocks.
<span class="sky-num">6,000 coins, never used up</span>
</div>
</div>

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/minion.html"

</div>
<div markdown>

Put in **at most one of each**: fuel, an auto-smelter or a compactor. Upgrades stay in the
minion when you pick it up.

In the [minion menu](index.md#the-minion-menu), click an upgrade slot while holding the item
(++right-button++ puts in just one), or shift-click it from your inventory. Click a filled slot
with an empty hand to take it out.

All three are sold in `/shop minion-supplies`.

</div>
</div>

## Fuel

Fuel makes a minion work faster. A stack burns one item at a time, like a furnace.

| Fuel | Faster by | Each item lasts |
|---|---|---|
| Coal | 5% | 30 minutes |
| Charcoal | 5% | 30 minutes |
| Block of coal | 5% | 5 hours |
| Blaze rod | 10% | 1 hour |
| **Minion Fuel** (900 coins) | 25% | 24 hours |

!!! info "Fuel burns in real time"
    It keeps burning while the island is unloaded, while the minion is paused or full, and while
    the server is off. To switch fuels, take the old one out first.

A [Smith settler](../settlers/recipes.md#smith) can make Minion Fuel from coal.

## Auto-smelter

6,000 coins, never used up. Smelts what the minion makes as it makes it:

| In | Out |
|---|---|
| Raw iron, raw copper, raw gold | Ingots |
| Cobblestone, cobbled deepslate | Stone, deepslate |
| Sand, red sand | Glass, red stained glass |
| Clay ball | Brick |
| Netherrack | Nether brick |
| Cactus | Green dye |
| Potato | Baked potato |
| Beef, porkchop, chicken, mutton, rabbit, cod, salmon | Cooked |

Anything else is kept as it is.

## Compactor

6,000 coins, never used up. Packs the minion's storage into blocks after each round of work,
over and over, so nuggets become ingots and ingots become blocks. If there's no room for the
result, the items stay as they are.

| In | Out |
|---|---|
| 9 ingots or raw iron, gold, copper | Their blocks |
| 9 coal, diamonds, emeralds, lapis, redstone | Their blocks |
| 9 iron or gold nuggets | An ingot |
| 4 quartz, amethyst shards, glowstone dust, clay balls, snowballs | Their blocks |
| 9 wheat | Hay bale |
| 9 slime balls | Slime block |
| 9 melon slices | Melon |
| 9 nether wart | Nether wart block |
| 9 dried kelp | Dried kelp block |
| 9 bone meal | Bone block |

A [Smith settler](../settlers/recipes.md#smith) at level 9 can make compactors too.
