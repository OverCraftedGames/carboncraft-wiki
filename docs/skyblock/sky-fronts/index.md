---
icon: material/weather-lightning-rainy
title: Sky Fronts
---

<!-- Sources (OCG Skyblock repo): docs/design/sky-fronts.md; sky-fronts.yml (schedule:
     4-6 a day, 10-15 min, 90 min gap, 2 days planned, rare rules; phases 20/60/20;
     weights 9.5/9.5/1; warnings 10 and 1 min; effects 35% on Reduced; board);
     menus/forecast.yml; messages.yml fronts.*. Checked 2026-12-03. -->

# Sky Fronts

A few times a day, a **Sky Front** rolls across the whole server: a shower of petals, a
crackling thunderstorm or, now and then, an aurora. While it lasts, your island's
[**sky collector**](collector.md) catches things from it that you can't get any other way.

Fronts are just for show otherwise: they don't change the real weather or time, and crops,
mobs and players are unaffected. (Your [settlers](../settlers/index.md) do notice them.)

## The fronts

| Front | How often | What you see |
|---|---|---|
| **Petal Rain** | Common | Soft rain, falling cherry petals and gentle chimes |
| **Thunderstorm** | Common | Rain, sparks, distant thunder and harmless lightning far off |
| **Aurora** | Rare | Your sky turns to night and ribbons of green, purple and blue light wave in one spot near your island, the same spot for everyone on it |

About 1 front in 20 is an Aurora: never more than one a day, never two days in a row, and
always at least one a week. Aurora catches are also one rarity higher than usual.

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
  that passes. 5 Auroras unlock its [Aurora form](../spirit/forms.md#special-forms), and 10
  of a common front earn a [trait](../spirit/traits.md#sky-fronts).
- [Settlers](../settlers/index.md) chat about the front, and during a **Thunderstorm** they
  go home and wait it out inside, with their work paused.
- The **sky materials** collectors catch are what settlers need for their best
  [recipes](../settlers/recipes.md#settler-materials).
