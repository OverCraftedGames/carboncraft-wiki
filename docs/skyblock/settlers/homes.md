---
icon: material/bed
---

<!-- Sources (OCG Skyblock repo): settlers.yml housing (max 512 air, light 7 from lamps,
     leak drop 8, recheck 5 s / 10 min, move after 2 min), comfort (0.5/floor max 25,
     3/kind max 30, 2/light max 10, decoration max 35; tiers), decoration points;
     docs/design/settlers.md steps 2 and 5. Checked 2026-12-03.
     Visual rework 2026-12-14: hero is the Settlers guide skin (guides/settlers.webp); cards use menu icons
     (red_bed, oak_door) and Material icons; comfort levels as a sky-path with the comfort menu icon. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/settlers.webp" alt="Mayor Hollis, the Settlers guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Settlers</span>

# Homes

A settler's home is an **enclosed room with a bed**. You don't mark it: any bed in a room
that passes the checks below counts.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**7+** lamp light</div>
<div markdown>**512** blocks of space, at most</div>
<div markdown>**100** comfort, at best</div>
<div markdown>**1** home per room</div>
</div>

Homes, workstations and the pantry only count on your main island, not on your
[Nether or End island](../nether-end/index.md).

## What makes a home

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__red_bed.png" alt="">
**A bed**
With room to stand above it.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__oak_door.png" alt="">
**A door**
Doors, trapdoors and fence gates all count as walls.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-home-roof:</div>
**Closed in**
No gaps to the sky or outside.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-lightbulb-on-outline:</div>
**Lamp light**
The brightest spot needs light level **7** or more from torches, lanterns, glowstone and the like. Daylight through windows doesn't count.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-floor-plan:</div>
**Not too big**
At most **512** blocks of open space.
</div>
</div>

One room is one home. Extra beds in the same room are just furniture.

### Checking a home

Place a bed, or right-click one as an island member, and you'll be told whether it's a home,
and if not, why:

- no space above the bed
- open to the outside (sparks show where the gap is)
- too big
- no door
- too dark (with the current light level)
- another settler's bed is in the room

Homes are checked again a few seconds after nearby blocks change. If a settler's home stops
counting, they aren't thrown out, but they're "between homes" and less comfortable. After two
minutes they move into the best free home, if there is one.

## Comfort

Every home has a **comfort score** out of 100. It sets the settler's
[Comfort need](needs.md), and it's shown when you invite a candidate.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-floor-plan:</div>
**Floor space**
0.5 per floor block
<span class="sky-num">up to 25</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-palette-swatch-outline:</div>
**Variety**
3 per different kind of decoration
<span class="sky-num">up to 30</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-lightbulb-on-outline:</div>
**Light**
2 per light level above 7
<span class="sky-num">up to 10</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-sofa:</div>
**Decoration**
Points per decoration ([below](#decoration-points))
<span class="sky-num">up to 35</span>
</div>
</div>

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt=""><strong>Bare</strong><em>0–19</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt=""><strong>Plain</strong><em>20–39</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt=""><strong>Snug</strong><em>40–59</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt=""><strong>Cozy</strong><em>60–79</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt=""><strong>Lovely</strong><em>80–100</em></li>
</ol>

<p class="sky-caption">The five comfort levels and the score each needs.</p>

!!! tip "Hire a Carpenter"
    A [Carpenter](jobs.md#the-six-jobs) adds 5 to 20 more points to every home on the island.

### Decoration points

| Points | Decoration |
|---|---|
| 5–12 | The [Carpenter's furniture](recipes.md#carpenter) |
| 4 | Other placed furniture, like [Sky Front collectibles](../sky-fronts/catches.md#collectibles) |
| 3 | Paintings, chiseled bookshelves, decorated pots, jukeboxes, spore blossoms |
| 2 | Banners, flower pots and potted plants, bookshelves, lanterns, glow item frames, hanging signs, brewing stands, flowering azaleas, torchflowers, pitcher plants, amethyst clusters, campfires |
| 1 | Carpets, candles, item frames, armour stands, beds, barrels, chests, note blocks, signs, trapdoors, stairs, slabs, fences, walls, pressure plates, cauldrons, looms, glass and glass panes, leaves, small flowers, pink petals, sea pickles, coral, end rods, anvils, chains |

Mixing different kinds scores better than lots of one thing.
