---
icon: material/cube-outline
title: Minions
---

<!-- Sources (OCG Skyblock repo): docs/design/minions.md; config.yml minions (tiers,
     island-slots 5/7/9/12/15, catch-up 12 h, notify 5 min); menus/minion.yml;
     messages.yml minion.*; settlers.yml (Smith boost). Checked 2026-12-03. Checked against live 2026-12-12.
     Visual rework 2026-12-14: hero is the minions guide skin (assets/guides/minions.webp); menu preview
     snippets/menus/minion.html; menu icons ocg_network__menu_{cat_ores,cat_crops,cat_mob,cat_wood,
     cat_fishing,minion_upgrade,cat_minion}.png. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/minions.webp" alt="The minions guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Minions</span>

# Minions

Little hopping cubes that work for your island. Each one is made of the block it produces,
with eyes and a name tag, and it gathers into its own storage: nothing in the world is broken
and no mobs spawn.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**61** kinds of minion</div>
<div markdown>**5** tiers each</div>
<div markdown>**15** minion slots at most</div>
<div markdown>**12 h** of catch-up</div>
</div>

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_ores.png" alt="">
**[Mining](types.md#mining)**
Stone, sand, ores and gems
<span class="sky-num">23 kinds</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_crops.png" alt="">
**[Farming](types.md#farming)**
Crops and farm animals
<span class="sky-num">16 kinds</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_mob.png" alt="">
**[Combat](types.md#combat)**
Mob drops, without the mobs
<span class="sky-num">11 kinds</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_wood.png" alt="">
**[Foraging](types.md#foraging)**
Logs and flowers
<span class="sky-num">10 kinds</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_fishing.png" alt="">
**[Fishing](types.md#fishing)**
Fish and a few treasures
<span class="sky-num">1 kind</span>
</div>
</div>

<p class="sky-caption">The five families. Click one to see every minion in it.</p>

Minions belong to the **island**, not to whoever placed them. If the owner changes or a member
leaves, they stay where they are.

## Placing a minion

Right-click the **top of a solid block** with the minion item. Sneak to place one on a chest,
door or anything else you can click.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-island:</div>
**Your island**
Inside the border, with room above the block (no water or lava).
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-account-key-outline:</div>
**Permission**
The island's **Minions** permission: moderators and up, unless the owner changes it.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-cube-outline:</div>
**A free slot**
The island needs a free [minion slot](#minion-slots).
</div>
</div>

The block a minion stands on can't be broken, blown up or pushed. Pick the minion up first.

## The minion menu

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/minion.html"

</div>
<div markdown>

Right-click a minion to open its menu. Hover or tap the icons to read them.

| Button | Does |
|---|---|
| **Info** (top) | Working, paused or full; how often it works; fuel; storage; island slots |
| **Storage** | Click a stack to take it |
| **Upgrade slots** | [Fuel, auto-smelter and compactor](upgrades.md) |
| **Collect all** | Moves everything that fits into your inventory |
| **Upgrade** | The next tier's speed, storage and cost. Click to upgrade |
| **Working / Paused** | A paused minion does nothing, and doesn't make up the time later |
| **Pick up** | Only when its storage is empty. Pause it first so it stops filling |

</div>
</div>

Holding a [sell wand](../getting-started/money.md#sell-wands)? Right-clicking the minion
sells its storage instead of opening the menu.

When every storage slot is full, the minion stops and says **I'm full!** Take something out
and it starts again.

## Tiers

Every minion has five tiers. Higher tiers work faster and hold more.

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_minion_upgrade.png" alt=""><strong>Tier I</strong>every 80 s<br>3 stacks<br><em>start</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_minion_upgrade.png" alt=""><strong>Tier II</strong>every 70 s<br>5 stacks<br><em>64</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_minion_upgrade.png" alt=""><strong>Tier III</strong>every 60 s<br>7 stacks<br><em>256</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_minion_upgrade.png" alt=""><strong>Tier IV</strong>every 48 s<br>9 stacks<br><em>512 + 1 Core</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_minion_upgrade.png" alt=""><strong>Tier V</strong>every 38 s<br>12 stacks<br><em>1,024 + 3 Cores</em></li>
</ol>

<p class="sky-caption">Base work times and storage. The pill is the cost to upgrade to that tier: that many of what the minion makes, plus Minion Cores.</p>

Each kind of minion speeds those times up or slows them down: a Cobblestone minion is about
twice as fast, a Diamond minion about two and a half times slower. See
[Minion types](types.md) for every one.

The upgrade cost comes out of the minion's own storage first, then your inventory. An island
with a [Smith settler](../settlers/jobs.md#the-six-jobs) pays 5% to 25% less.

## Minion slots

How many minions can work on an island depends on its **minion slots** upgrade, bought in
`/is upgrades`.

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Level 1</strong>5 slots<br><em>start</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Level 2</strong>7 slots<br><em>4,000</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Level 3</strong>9 slots<br><em>15,000</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Level 4</strong>12 slots<br><em>60,000</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Level 5</strong>15 slots<br><em>225,000</em></li>
</ol>

<p class="sky-caption">The pill is what each level costs in <code>/is upgrades</code>.</p>

## While you're away

Minions only work while their part of the island is loaded.

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-clock-fast:</div>
**They catch up**
When it loads again, even after a server restart, they make up the work they missed, with the same odds as if you'd been there.
<span class="sky-num">up to 12 hours</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-message-text-outline:</div>
**One line in chat**
If they missed at least 5 minutes, members online get one line saying how much they made.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-pause-circle-outline:</div>
**Paused or full**
Paused or full minions don't catch up on that time.
</div>
</div>

## Minions and the Island Spirit

Looking after minions warms your [Island Spirit](../spirit/warmth.md):

<div class="sky-stats" markdown>
<div markdown>**2** warmth per collect</div>
<div markdown>**2** warmth per refuel</div>
<div markdown>**10** warmth per tier upgrade</div>
</div>

What your minions do also feeds the spirit's forms: mining minions feed **Stone**, farming
feeds **Bloom**, foraging **Grove**, fishing **Tide** and combat **Ember**.
