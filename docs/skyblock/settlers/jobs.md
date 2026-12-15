---
icon: material/hammer-wrench
---

<!-- Sources (OCG Skyblock repo): settlers.yml jobs (workstations, boosts, radius 12),
     leveling (experience per minute, level thresholds, output 40-100%), production
     (storage 27, catch-up ~44% up to 12 h), routine; docs/design/settlers.md steps 5-7.
     Checked 2026-12-03.
     Visual rework 2026-12-14: hero is the Settlers guide skin (guides/settlers.webp); job cards use
     Material icons; menu snippets/menus/settler.html; menu icons (working, materials, goods, timer). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/settlers.webp" alt="Mayor Hollis, the Settlers guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Settlers</span>

# Jobs & work

Every settler has one job for life. By day they work at their workstation, make goods and
give your island a boost.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**6** jobs</div>
<div markdown>**10** job levels</div>
<div markdown>**27** slots of goods</div>
<div markdown>**12 h** of catch-up while you're away</div>
</div>

## The six jobs

Each job gives your island a **boost** while the settler has a workstation, and the boost
grows with their level and mood. Boosts are shown from level 1 to level 10.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/composter.webp" alt=""></div>
**Gardener**
10% → 50% chance of an extra drop when you harvest grown crops, flowers or leaves on trees, within 12 blocks
<span class="sky-num">Composter</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/smoker.webp" alt=""></div>
**Cook**
Their food goes straight into the [pantry](needs.md#the-pantry)
<span class="sky-num">Smoker</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/smithing_table.webp" alt=""></div>
**Smith**
[Minion](../minions/index.md#tiers) tier upgrades on the whole island cost 5% → 25% less
<span class="sky-num">Smithing table</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/blocks/brewing_stand.webp" alt=""></div>
**Alchemist**
Brewing stands and furnaces within 12 blocks work 10% → 40% faster
<span class="sky-num">Brewing stand</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/fletching_table.webp" alt=""></div>
**Carpenter**
Every settler home on the island gets 5 → 20 more [comfort](homes.md#comfort)
<span class="sky-num">Fletching table</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/loom.webp" alt=""></div>
**Tailor**
10% → 40% chance of an extra drop when you shear or kill animals or a chicken lays, within 12 blocks
<span class="sky-num">Loom</span>
</div>
</div>

<p class="sky-caption">Each job's boost from level 1 to 10. The pill is its workstation.</p>

Extra drops only come from what players do, not minions, and blocks you placed yourself don't
count.

### Workstations

Click the workstation icon in the settler's menu, then right-click their job's block on your
island within 30 seconds (needs Manage Settlers). Without one they wait by their door and
don't work. If it's broken, members are told and you can pick another.

## Making goods

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/settler.html"

</div>
<div markdown>

By day, at their workstation, a settler makes goods from their job's
[recipes](recipes.md). Pick what they make from the recipe icon in their menu (needs Manage
Settlers). Until you do, they make their first recipe, which needs no materials.

The preview shows an example settler. Hover or tap any icon to read it.

</div>
</div>

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_materials.png" alt="">
**Materials**
Recipes that need ingredients take them from the settler's **materials chest**: a chest, barrel, trapped chest or hopper you pick the same way as the workstation. Hoppers and minions can feed it.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_goods.png" alt="">
**Goods**
Go into the settler's own storage. Open **Goods** in their menu and click a stack, or **Take everything**.
<span class="sky-num">27 slots</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_working.png" alt="">
**When work stops**
While their storage is full or materials run out, with no experience either. The menu says why.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_timer.png" alt="">
**While you're away**
They catch up on the share of the day they'd have spent working (a little under half).
<span class="sky-num">up to 12 hours</span>
</div>
</div>

## Job levels

Settlers earn 1 experience per minute of work, times their [mood](needs.md#mood)'s
experience bonus. Levels never go down.

| Level | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| Experience | 200 | 550 | 1,050 | 1,700 | 2,500 | 3,450 | 4,550 | 5,800 | 7,200 |
| Work speed | 47% | 53% | 60% | 67% | 73% | 80% | 87% | 93% | 100% |

<div class="sky-stats" markdown>
<div markdown>**40%** work speed at level 1</div>
<div markdown>**100%** at level 10</div>
<div markdown>**~60 h** of work to level 10, Joyful</div>
</div>

Each level can unlock new recipes, and members online hear about it.
