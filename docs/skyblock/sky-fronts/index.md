---
icon: material/weather-lightning-rainy
title: Sky Fronts
---

<!-- Sources (OCG Skyblock repo): docs/design/sky-fronts.md; sky-fronts.yml (schedule:
     4-6 a day, 10-15 min, 90 min gap, 2 days planned, rare rules; phases 20/60/20;
     weights 4.75 x4 common, 0.5 x2 rare; warnings 10 and 1 min; effects 35% on Reduced; board);
     menus/forecast.yml; messages.yml fronts.*; settlers.yml fronts. Checked 2026-12-03;
     Frost, Mist and Meteor Shower added 2026-12-14. -->

# Sky Fronts

A few times a day, a **Sky Front** rolls across the whole server: a shower of petals, a
crackling thunderstorm, a sparkling frost, a soft mist or, now and then, an aurora or a meteor
shower. While it lasts, your island's
[**sky collector**](collector.md) catches things from it that you can't get any other way.

Fronts are just for show otherwise: they don't change the real weather or time, and crops,
mobs and players are unaffected. (Your [settlers](../settlers/index.md) do notice them.)

## The fronts

| Front | How often | What you see |
|---|---|---|
| **Petal Rain** | Common | Soft rain, falling cherry petals and gentle chimes |
| **Thunderstorm** | Common | Rain, sparks, distant thunder and harmless lightning far off |
| **Frost** | Common | A clear sky with snowflakes drifting down, soft wind and high chimes |
| **Mist** | Common | A low grey haze and fireflies all around you, and quiet, cave-like sounds |
| **Aurora** | Rare | Your sky turns to night and ribbons of green, purple and blue light wave in one spot near your island, the same spot for everyone on it |
| **Meteor Shower** | Rare | Your sky turns to night and bright streaks fall far off, each landing with a distant thud |

About 1 front in 20 is a rare one, an Aurora or a Meteor Shower (each as likely as the other):
never more than one rare front a day, never two days in a row, and always at least one a
week. Rare fronts' catches are also one rarity higher than usual.

## When they come

- **4 to 6 fronts a day**, each lasting **10 to 15 minutes**, at least 90 minutes apart.
- The forecast day starts at 00:00 UTC, and fronts are planned two days ahead, so the
  forecast never changes once you've seen it.
- Each front **builds up** (the first fifth), reaches its **peak** (the middle three fifths)
  and **fades** (the last fifth). Collectors catch twice as fast at the peak.

You get a chat warning **10 minutes** and **1 minute** before a front, a message when it
starts and ends, and a boss bar with the phase and time left.

## The forecast

`/forecast` shows the front on now (if any) and the ones coming next, with a countdown and the
time in UTC. `/forecast chat` puts the same thing in chat (Bedrock players get the chat
version).

There are **forecast boards** around spawn too: wooden weather boards that show the front now
and the next four. Click one to open the forecast.

### Your settings

| Setting | Command | Menu button |
|---|---|---|
| Front alerts on/off (warnings, messages, boss bar) | `/forecast alerts` | Bell |
| Front effects: Full, Reduced or Off | `/forecast effects [full\|reduced\|off]` | Spyglass |

### Front effects

**Full** shows everything. **Reduced** keeps the weather and sky but shows about a third of
the particles, with no ambient sounds or lightning. **Off** shows nothing. This is separate
from your [Island Spirit's](../spirit/index.md#your-settings) Effects setting.

## Fronts and the rest of your island

- Your [Island Spirit](../spirit/index.md) talks about the front, and witnesses every front
  that passes. 5 Auroras unlock its [Aurora form](../spirit/forms.md#special-forms) and 5
  Meteor Showers its Comet form. 10 of a common front, or a single Aurora or Meteor Shower,
  earn a [trait](../spirit/traits.md#sky-fronts).
- [Settlers](../settlers/index.md) chat about the front. During a **Thunderstorm** or a
  **Frost** they go home and wait it out inside, with their work paused. During a **Meteor
  Shower** they gather on their porch to watch: work pauses, and they come back to it a little
  happier.
- Fronts your spirit witnesses earn [join messages](../collecting/join-messages.md#your-island)
  for everyone on your island.
- The **sky materials** collectors catch are what settlers need for their best
  [recipes](../settlers/recipes.md#settler-materials).
