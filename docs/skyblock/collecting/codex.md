---
icon: material/book-open-page-variant
---

<!-- Sources (OCG Skyblock repo): codex.yml (categories, sets, rewards), messages.yml
     codex.*; code: codex/CodexCommand. Items and Tags categories are empty for now and
     set trophies aren't made yet, so neither is covered. Checked 2026-12-03. Collection milestone join
     messages (join-messages.yml group: collection) replaced per-set ones on 2026-12-10. Sky Fronts
     category (codex.yml fronts; sets from sky-fronts.yml very-rare ItemsAdder catches) added 2026-12-13.
     Visual rework 2026-12-14: hero is the codex guide skin (assets/guides/codex.webp); milestone paths use
     menu icons ocg_network__menu_cat_minion.png and ocg_network__menu_friendship.png; other cards use
     Material icons (no plushie or set art yet). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/codex.webp" alt="The codex guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Collecting</span>

# Collector's Codex

Your record of every collectible you've gathered. Register them, finish sets and earn a
grander join message as it fills up.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**3** categories with sets</div>
<div markdown>**5** minion sets</div>
<div markdown>**6** Sky Fronts sets</div>
<div markdown>**5** sets for Curator</div>
</div>

| You type | It does |
|---|---|
| `/codex` (or `/collection`) | Opens the Codex |
| `/codex register` | Registers every new collectible in your inventory (also a button in the Codex) |
| `/codex check` | Tells you what the item in your hand is, which set it belongs to and whose Codex it's in. Handy before a trade |

## Registering

Registering a collectible **doesn't take it**: you keep the item.

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/hay_block.webp" alt=""></div>
**Minions**
Registered by the minion itself: each minion can only be in one player's Codex. Placing and picking it up again doesn't matter.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--pixel" markdown><img src="/skyblock/assets/menus/icons/ocg_network__menu_kept.png" alt=""></div>
**Plushies**
Get a line on the item, *In your name's Codex*, so nobody else can register that copy. Registering one from a stack needs a free inventory slot.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/items/night_sky_orrery.webp" alt=""></div>
**Sky Fronts collectibles**
Work just like plushies: the item gets your name, and a stack needs a free slot.
</div>
</div>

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

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--pixel" markdown><img src="/skyblock/assets/menus/icons/ocg_network__menu_alerts_on.png" alt=""></div>
**The server hears**
The whole server is told.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/spirits/trait_collectors_glint.webp" alt=""></div>
**Collector's glint**
Your [Island Spirit](../spirit/traits.md) earns the **Collector's glint** trait.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--pixel" markdown><img src="/skyblock/assets/menus/icons/ocg_network__menu_name_style.png" alt=""></div>
**Curator**
Finish five sets and you also earn the **Curator** [join message](join-messages.md).
</div>
</div>

## Collection milestones

The more you register, the grander your [join message](join-messages.md) gets. Each one unlocks
the moment you reach it.

**Minions registered**

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Foreman</strong><em>15</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Overseer</strong><em>30</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Workshop Master</strong><em>45</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt=""><strong>Minion Mogul</strong><em>every minion</em></li>
</ol>

**Plushies registered**

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt=""><strong>Cuddle Keeper</strong><em>25</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt=""><strong>Plush Collector</strong><em>50</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt=""><strong>Shelf Curator</strong><em>75</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt=""><strong>Plushie Patron</strong><em>100</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt=""><strong>Keeper of Every Plushie</strong><em>every plushie</em></li>
</ol>

<p class="sky-caption">Each join message, with how many you need registered.</p>

"Every" means every one in the Codex at the time, so if new minions or plushies arrive, there's
more to collect for that last one. [Heirlooms](heirlooms.md) have their own ladder.
