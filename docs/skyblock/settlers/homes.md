---
icon: material/bed
---

<!-- Sources (OCG Skyblock repo): settlers.yml housing (max 512 air, light 7 from lamps,
     leak drop 8, recheck 5 s / 10 min, move after 2 min), comfort (0.5/floor max 25,
     3/kind max 30, 2/light max 10, decoration max 35; tiers), decoration points;
     docs/design/settlers.md steps 2 and 5. Checked 2026-12-03. -->

# Homes

A settler's home is an **enclosed room with a bed**. You don't mark it: any bed in a room
that passes the checks below counts. Homes, workstations and the pantry only count on your main island,
not on your [Nether or End island](../nether-end/index.md).

## What makes a home

- **A bed**, with room to stand above it
- **A door**: doors, trapdoors and fence gates all count as walls
- **Closed in**: no gaps to the sky or outside
- **Lamp light**: the brightest spot needs light level **7** or more from torches, lanterns,
  glowstone and the like. Daylight through windows doesn't count
- **Not too big**: at most **512** blocks of open space

One room is one home. Extra beds in the same room are just furniture.

### Checking a home

Place a bed, or right-click one as an island member, and you'll be told whether it's a home,
and if not, why: no space above the bed, open to the outside (sparks show where the gap is),
too big, no door, too dark (with the current light level), or another settler's bed is in the
room.

Homes are checked again a few seconds after nearby blocks change. If a settler's home stops
counting, they aren't thrown out, but they're "between homes" and less comfortable. After two
minutes they move into the best free home, if there is one.

## Comfort

Every home has a **comfort score** out of 100. It sets the settler's
[Comfort need](needs.md), and it's shown when you invite a candidate.

| Points from | How | Up to |
|---|---|---|
| Floor space | 0.5 per floor block | 25 |
| Variety | 3 per different kind of decoration | 30 |
| Light | 2 per light level above 7 | 10 |
| Decoration | Points per decoration (below) | 35 |

| Comfort | Score |
|---|---|
| Bare | 0–19 |
| Plain | 20–39 |
| Snug | 40–59 |
| Cozy | 60–79 |
| Lovely | 80–100 |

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
