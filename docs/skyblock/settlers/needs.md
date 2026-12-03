---
icon: material/emoticon-happy-outline
---

<!-- Sources (OCG Skyblock repo): settlers.yml needs (food: 4 a day, full at 3 days and
     4 kinds, not-food list; beauty: radius 12, 4 down 8 up, favourites x2, 12 per kind,
     full at 60, every 2 min), mood (0.40/0.65/0.85; output 60/75/90/100%, experience
     x1/1.25/1.5/2). Checked 2026-12-03. -->

# Needs & mood

Every settler has three needs. Together they set the settler's **mood**, and a happier
settler works faster, levels up sooner and gives a stronger boost.

## Comfort

How comfortable their [home](homes.md#comfort) is. A settler between homes has no comfort at
all.

## Food

Settlers eat from the island's **pantry**: **4 food items** each per real day, the most
plentiful food first. Half of the Food need is how long the pantry will last everyone (full
at **3 days'** worth), and half is how many different foods are in it (full at **4 kinds**).

Rotten flesh, spider eyes, poisonous potatoes, pufferfish, suspicious stew and chorus fruit
don't count as food. An empty pantry just means a hungry mood: nobody starves.

### The pantry

The pantry is a chest, barrel or trapped chest that every settler on the island eats from.
To set it, click the pantry icon in `/settlers`, then right-click the container within
30 seconds (needs Manage Settlers). The menu shows what's in it and how many days it'll last.

A [Cook](jobs.md#the-six-jobs) fills the pantry for you.

## Beauty

How pretty it is around their home **and** their workstation: decoration within 12 blocks of
each, using the same [decoration points](homes.md#decoration-points) as homes.

- Each settler has two **favourite decorations**, which count double.
- Each kind of decoration counts for at most 12 points, so mix it up.
- **60 points** fills the need. It's counted again every couple of minutes.

## Mood

Mood is the average of the three needs. It shows under the settler's name.

| Mood | Needs met | Work and boost | Job experience |
|---|---|---|---|
| Settling in | under 40% | 60% | ×1 |
| Content | 40–64% | 75% | ×1.25 |
| Happy | 65–84% | 90% | ×1.5 |
| Joyful | 85% or more | 100% | ×2 |

The settler menu shows each need, the mood and a hint about what would help most. A
[Harmony Votive](../spirit/forms.md#votives) lifts every settler's mood for an hour.
