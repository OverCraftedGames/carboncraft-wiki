---
icon: material/weather-lightning-rainy
title: Sky Fronts
---

<!-- Sources (OCG Skyblock repo): docs/design/sky-fronts.md; sky-fronts.yml (schedule:
     4-6 a day, 10-15 min, 90 min gap, 2 days planned, rare rules; phases 20/60/20;
     weights 4.75 x4 common, 0.5 x2 rare; warnings 10 and 1 min; effects 35% on Reduced; board);
     menus/forecast.yml; messages.yml fronts.*; settlers.yml fronts. Checked 2026-12-03;
     Frost, Mist and Meteor Shower added 2026-12-14.
     Visual rework 2026-12-14: hero is the Sky Fronts guide skin (guides/sky-fronts.webp); front cards use
     Material weather icons; menu snippets/menus/forecast.html; props/forecast_board.webp and
     props/sky_collector.webp; menu icons (alerts_on, front_effects); spirits/aurora_kindred.webp. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/sky-fronts.webp" alt="Skywatcher Iris, the Sky Fronts guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Sky Fronts</span>

# Sky Fronts

A few times a day, a front rolls across the whole server. While it lasts, your island's
[**sky collector**](collector.md) catches things from it that you can't get any other way.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**6** fronts, 2 of them rare</div>
<div markdown>**4–6** fronts a day</div>
<div markdown>**10–15 min** each</div>
<div markdown>**1 in 20** is rare</div>
</div>

Fronts are just for show otherwise: they don't change the real weather or time, and crops,
mobs and players are unaffected. (Your [settlers](../settlers/index.md) do notice them.)

## The fronts

<figure class="sky-shot" markdown>
<img src="/skyblock/assets/shots/fronts/petal-rain.webp" alt="Petal Rain falling over the spawn plaza">
<figcaption>Petal Rain over the spawn plaza.</figcaption>
</figure>

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/petal_rain_charm.webp" alt=""></div>
**Petal Rain**
Soft rain, falling cherry petals and gentle chimes
<span class="sky-num">Common</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/thunderstorm_charm.webp" alt=""></div>
**Thunderstorm**
Rain, sparks, distant thunder and harmless lightning far off
<span class="sky-num">Common</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/frost_charm.webp" alt=""></div>
**Frost**
A clear sky with snowflakes drifting down, soft wind and high chimes
<span class="sky-num">Common</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/mist_charm.webp" alt=""></div>
**Mist**
A low grey haze and fireflies all around you, and quiet, cave-like sounds
<span class="sky-num">Common</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/aurora_charm.webp" alt=""></div>
**Aurora**
Your sky turns to night and ribbons of green, purple and blue light wave in one spot near your island, the same spot for everyone on it
<span class="sky-num">Rare</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--flat" markdown><img src="/skyblock/assets/items/meteor_charm.webp" alt=""></div>
**Meteor Shower**
Your sky turns to night and bright streaks fall far off, each landing with a distant thud
<span class="sky-num">Rare</span>
</div>
</div>

!!! info "Rare fronts"
    About 1 front in 20 is a rare one, an Aurora or a Meteor Shower (each as likely as the
    other): never more than one rare front a day, never two days in a row, and always at least
    one a week. Rare fronts' catches are also one rarity higher than usual.

## When they come

- **4 to 6 fronts a day**, each lasting **10 to 15 minutes**, at least 90 minutes apart.
- The forecast day starts at 00:00 UTC, and fronts are planned two days ahead, so the
  forecast never changes once you've seen it.

Each front goes through three phases:

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
**Builds up**
The first fifth.
</div>
<div class="sky-card" markdown="1">
**Peak**
The middle three fifths. Collectors catch twice as fast.
<span class="sky-num">×2 catches</span>
</div>
<div class="sky-card" markdown="1">
**Fades**
The last fifth.
</div>
</div>

You get a chat warning **10 minutes** and **1 minute** before a front, a message when it
starts and ends, and a boss bar with the phase and time left.

## The forecast

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/forecast.html"

</div>
<div markdown>

`/forecast` shows the front on now (if any) and the ones coming next, with a countdown and the
time in UTC. `/forecast chat` puts the same thing in chat (Bedrock players get the chat
version).

The preview shows example fronts. Hover or tap any icon to read it.

</div>
</div>

<div class="sky-split" markdown>
<img class="sky-shot" src="/skyblock/assets/props/forecast_board.webp" alt="A wooden forecast board with a little weather vane on top">
<div markdown>

**Forecast boards** stand around spawn: wooden weather boards that show the front now and the
next four. Click one to open the forecast.

</div>
</div>

### Your settings

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_alerts_on.png" alt="">
**Front alerts**
On or off: warnings, messages and the boss bar. The **bell** in the menu, or `/forecast alerts`.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_front_effects.png" alt="">
**Front effects**
Full, Reduced or Off. The **spyglass** in the menu, or `/forecast effects [full|reduced|off]`.
</div>
</div>

### Front effects

**Full** shows everything. **Reduced** keeps the weather and sky but shows about a third of
the particles, with no ambient sounds or lightning. **Off** shows nothing. This is separate
from your [Island Spirit's](../spirit/index.md#your-settings) Effects setting.

## Fronts and the rest of your island

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/spirits/aurora_kindred.webp" alt=""></div>
**[Island Spirit](../spirit/index.md)**
Talks about the front, and witnesses every front that passes. 5 Auroras unlock its [Aurora form](../spirit/forms.md#special-forms) and 5 Meteor Showers its Comet form. 10 of a common front, or a single Aurora or Meteor Shower, earn a [trait](../spirit/traits.md#sky-fronts).
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/guides/settlers.webp" alt=""></div>
**[Settlers](../settlers/index.md)**
Chat about the front. During a **Thunderstorm** or a **Frost** they go home and wait it out inside, with their work paused. During a **Meteor Shower** they gather on their porch to watch: work pauses, and they come back to it a little happier.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--pixel" markdown><img src="/skyblock/assets/menus/icons/ocg_network__menu_voice.png" alt=""></div>
**[Join messages](../collecting/join-messages.md#your-island)**
Fronts your spirit witnesses earn join messages for everyone on your island.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/props/sky_collector.webp" alt=""></div>
**Sky materials**
The sky materials collectors catch are what settlers need for their best [recipes](../settlers/recipes.md#settler-materials).
</div>
</div>
