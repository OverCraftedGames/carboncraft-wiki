---
icon: material/weather-windy
---

<!-- Sources (OCG Skyblock repo): sky-fronts.yml collector (tiers: storage 3/5/7/9/12,
     luck 0-4; module levels; luck 0-6 odds 80/16/3.5/0.5 to 55/30/12/3; catching every
     30 s, x2 at peak; offline-share 0.5); menus/collector.yml; messages.yml collector.*;
     code: skyfront/CatchRoller, SkyFrontsConfig. Checked against live 2026-12-12. Upgrade prices are SS2 config, not in
     the repo, so not listed. Checked 2026-12-03; Frost, Mist and Meteor Shower modules and the
     upgrades page (menus/collector-upgrades.yml, /collector upgrades) added 2026-12-14.
     Visual rework 2026-12-14: hero and tier path use props/sky_collector.webp; shots/islands/collector-ingame.webp;
     menu snippets/menus/collector.html and collector-upgrades.html; the Prism and Radiant looks are the rank
     skins props/sky_collector_prism.webp and sky_collector_radiant.webp (only in "The collector's menu");
     module and catch cards use Material icons. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/props/sky_collector.webp" alt="A sky collector: a little wooden weather-vane tower">
<div class="sky-hero__body" markdown>
<span class="sky-label">Sky Fronts</span>

# The sky collector

A little wooden weather-vane tower that catches things from [Sky Fronts](index.md). It's the
only way to get front items, and each island has one.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**~30 s** per catch, twice as often at the peak</div>
<div markdown>**5** tiers</div>
<div markdown>**6** modules, one per front</div>
<div markdown>**0–6** luck</div>
</div>

## Getting one

The island owner is handed a collector when the island is created. Lost track of it? `/collector`
gives you a new one if your island has none placed, or tells you where yours is.

## Placing it

<div class="sky-split" markdown>
<img class="sky-shot" src="/skyblock/assets/shots/islands/collector-ingame.webp" alt="A sky collector with its petal pinwheel, standing on an island">
<div markdown>

Right-click the top of a block with the collector. It needs:

- a solid block to stand on, on your main island (not your [Nether or End island](../nether-end/index.md)) and inside the border
- three free blocks above it, and open sky
- the island's [Collector permission](../getting-started/your-island.md#members-and-permissions)

Your starter island has a 3 × 3 pad for it.

</div>
</div>

**Sneak + click** picks it up again. Whatever it has caught stays with the island, so moving it
loses nothing. The block under it is protected while it stands there.

## How catching works

During a front your collector has a **module** for, it makes a catch about every 30 seconds,
and twice as often at the front's peak. Each catch rolls a rarity, then an item from that
front's [catch list](catches.md).

!!! tip "Be home for the front"
    Catches only land straight away while a member of your island is **on the island**.
    Otherwise they're counted as missed, and when the front ends your island gets **half** of
    its missed catches in one go.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
**Every catch**
The collector's net bounces and a pop-up shows what it caught.
</div>
<div class="sky-card" markdown="1">
**When the front ends**
A summary: how many items it caught, how many while nobody was home, and the best find.
</div>
<div class="sky-card" markdown="1">
**Very rare catches**
Announced to your island. A very rare Aurora or Meteor Shower catch goes to the whole server.
</div>
<div class="sky-card" markdown="1">
**Storage full**
The collector stops catching and tells you once per front.
</div>
</div>

## Tiers and modules

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/collector-upgrades.html"

</div>
<div markdown>

Collectors are upgraded on their own **upgrades page**:

- `/collector upgrades`
- the emerald in the collector's menu
- the Sky Collector button in `/is upgrades`

It shows the tier on top and every module with its level, your odds and the next price. The
preview shows a tier 3 collector with Petal Rain, Thunderstorm and Frost modules. Prices can still
change before launch.

</div>
</div>

**The collector's tier** gives it more storage and more luck:

<ol class="sky-path">
<li><img src="/skyblock/assets/props/sky_collector.webp" alt=""><strong>Tier 1</strong>3 stacks<br><em>luck 0</em></li>
<li><img src="/skyblock/assets/props/sky_collector.webp" alt=""><strong>Tier 2</strong>5 stacks<br><em>luck 1</em></li>
<li><img src="/skyblock/assets/props/sky_collector.webp" alt=""><strong>Tier 3</strong>7 stacks<br><em>luck 2</em></li>
<li><img src="/skyblock/assets/props/sky_collector.webp" alt=""><strong>Tier 4</strong>9 stacks<br><em>luck 3</em></li>
<li><img src="/skyblock/assets/props/sky_collector.webp" alt=""><strong>Tier 5</strong>12 stacks<br><em>luck 4</em></li>
</ol>

<p class="sky-caption">Storage and luck at each tier.</p>

**Modules** decide which fronts it catches. Each one shows up on the model, and has three
levels that add 0, 1 or 2 more luck.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/petal_rain_charm.webp" alt=""></div>
**Petal Rain**
A petal pinwheel
<span class="sky-num">comes with every collector</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/thunderstorm_charm.webp" alt=""></div>
**Thunderstorm**
A copper lightning rod
<span class="sky-num">upgrade</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/frost_charm.webp" alt=""></div>
**Frost**
Icicles under the platform and a hanging snowflake
<span class="sky-num">upgrade</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/mist_charm.webp" alt=""></div>
**Mist**
A firefly jar on the back post and moss on the plinth
<span class="sky-num">upgrade</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/aurora_charm.webp" alt=""></div>
**Aurora**
A crystal on the vane
<span class="sky-num">upgrade</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/meteor_charm.webp" alt=""></div>
**Meteor Shower**
A glowing meteorite in the net
<span class="sky-num">upgrade</span>
</div>
</div>

<p class="sky-caption">Each module, what it looks like on the model, and how you get it.</p>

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

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/collector.html"

</div>
<div markdown>

Click the collector to open it:

- its tier and storage, and the catch (click a stack to take it, or **Collect all**)
- the next front, and whether your collector catches it
- a button to switch the collector's look
- a button to the upgrades page

The preview shows an example catch. Hover or tap any icon to read it.

</div>
</div>

### Collector looks

The Prism and Radiant ranks unlock new looks for your collector. Switch them with the look
button in its menu.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_collector.webp" alt="The Classic sky collector">
**Classic**
The look every collector starts with
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_collector_prism.webp" alt="The Prism look for the sky collector">
**Prism**
<span class="sky-num">Prism rank</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_collector_radiant.webp" alt="The Radiant look for the sky collector">
**Radiant**
<span class="sky-num">Radiant rank</span>
</div>
</div>
