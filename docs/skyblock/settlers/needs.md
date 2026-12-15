---
icon: material/emoticon-happy-outline
---

<!-- Sources (OCG Skyblock repo): settlers.yml needs (food: 4 a day, full at 3 days and
     4 kinds, not-food list; beauty: radius 12, 4 down 8 up, favourites x2, 12 per kind,
     full at 60, every 2 min), mood (0.40/0.65/0.85; output 60/75/90/100%, experience
     x1/1.25/1.5/2). Checked 2026-12-03.
     Visual rework 2026-12-14: hero is the Settlers guide skin (guides/settlers.webp); need cards and the
     pantry cards use menu icons (comfort, food, beauty, mood, pantry, smoker). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/settlers.webp" alt="Mayor Hollis, the Settlers guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Settlers</span>

# Needs & mood

Every settler has three needs. Together they set the settler's **mood**, and a happier
settler works faster, levels up sooner and gives a stronger boost.

</div>
</div>

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_comfort.png" alt="">
**[Comfort](#comfort)**
How comfortable their home is.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_food.png" alt="">
**[Food](#food)**
How long the pantry lasts, and how many kinds of food are in it.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_beauty.png" alt="">
**[Beauty](#beauty)**
Decoration around their home and workstation.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_mood.png" alt="">
**[Mood](#mood)**
The average of the three needs.
</div>
</div>

## Comfort

How comfortable their [home](homes.md#comfort) is. A settler between homes has no comfort at
all.

## Food

Settlers eat from the island's **pantry**, the most plentiful food first.

<div class="sky-stats" markdown>
<div markdown>**4** food items each per real day</div>
<div markdown>**3 days'** worth fills the first half</div>
<div markdown>**4 kinds** fill the second half</div>
</div>

Half of the Food need is how long the pantry will last everyone, and half is how many different
foods are in it.

Rotten flesh, spider eyes, poisonous potatoes, pufferfish, suspicious stew and chorus fruit
don't count as food. An empty pantry just means a hungry mood: nobody starves.

### The pantry

<div class="sky-split" markdown>
<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_pantry.png" alt="">
**Set it**
Pantry icon in `/settlers`, then right-click the container within 30 seconds.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__smoker.png" alt="">
**Or hire a Cook**
A [Cook](jobs.md#the-six-jobs) fills the pantry for you.
</div>
</div>
<div markdown>

The pantry is a chest, barrel or trapped chest that every settler on the island eats from.
Setting it needs Manage Settlers. The menu shows what's in it and how many days it'll last.

</div>
</div>

## Beauty

How pretty it is around their home **and** their workstation: decoration within 12 blocks of
each, using the same [decoration points](homes.md#decoration-points) as homes.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-heart-outline:</div>
**Favourites count double**
Each settler has two **favourite decorations**.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-palette-swatch-outline:</div>
**Mix it up**
Each kind of decoration counts for at most 12 points.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-flower-tulip-outline:</div>
**60 points**
Fills the need. It's counted again every couple of minutes.
</div>
</div>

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
