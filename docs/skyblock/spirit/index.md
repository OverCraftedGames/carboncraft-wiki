---
icon: material/star-four-points-outline
title: Island Spirit
---

<!-- Sources (OCG Skyblock repo): docs/design/island-spirit.md; spirit.yml (names,
     movement, dormancy, rename rules), spirit-voice.yml (voice settings, ranges),
     spirit-blessings.yml (effects setting), menus/spirit.yml, messages.yml spirit.*;
     code: spirit/SpiritCommand, SpiritCare, SpiritMenus. Checked 2026-12-03. Checked against live 2026-12-12. -->

# Island Spirit

Every island has a spirit. It starts as a **Wisp**, a small glowing orb, and grows as you and
your island members play: building, farming, mining, fishing, looking after minions and
settlers, and having visitors over all give it [**warmth**](warmth.md). With enough warmth it
grows through five stages, takes on [forms](forms.md) shaped by what your island does most,
and gives your island [blessings](forms.md#blessings).

Warmth never goes down, and nothing bad happens if you take a break.

## Meeting your spirit

Your spirit appears when your island is created, with a name like *Alex's Bramble*. It follows
the nearest island member within 16 blocks, hanging back a few blocks, and floats just above
the ground: it never blocks you and never falls off the island. Every now and then it wanders
over to look at something you've just built or planted.

When nobody from the island is home, it waits at its **favourite spot**: two blocks in front
of the island home unless you pick another. The favourite spot is always on the main island.

It also visits your [Nether and End islands](../nether-end/index.md#your-spirit-comes-along),
but only with the island owner: it appears beside the owner there and comes home when they
leave.

| You | It |
|---|---|
| Right-click | Says something, then opens its menu (visitors get a smaller one) |
| Shift + right-click | Pet it. Once a day, petting gives warmth |
| `/spirit` | Opens its menu from anywhere |

## The spirit menu

- **Info**: stage, form, warmth, how far to the next stage, and how much it has had from pets
  and offerings today
- **Offering slot**: give it something. See [Offerings](offerings.md)
- **Forms**, **Traits** and **Blessings**: see [Forms & blessings](forms.md) and [Traits](traits.md)
- **Name Style**: show its name in a colour, a gradient or a shimmer. Styles come with ranks
- **Rename**: type a new name in chat (up to 24 characters), `reset` for the default or
  `cancel`
- **Favourite spot**: left-click to set it where you're standing (and the way you're facing),
  right-click to go back to in front of the island home
- **Voice** and **Effects**: your own settings, below

Renaming, switching forms, wearing traits and the favourite spot need the island's
[Spirit permission](../getting-started/your-island.md#members-and-permissions).

## Your settings

These only change things for you.

**Voice** (Quiet, Occasional or Lively, default Occasional) sets how chatty spirits are:

- **Quiet**: only when you talk to it, and when it grows or gains a form
- **Occasional**: also at moments that matter (milestones, welcome-backs, visitors, Sky
  Fronts) and some idle chatter, at most every 10 minutes
- **Lively**: also reacts to what you're doing (building, farming, mining, fishing, fighting,
  minions), with idle chatter every 4 minutes

**Effects** (Full, Reduced or Off, default Full) sets how many of the spirit's particles and
ambient sounds you see and hear. Sky Fronts have their own
[effects setting](../sky-fronts/index.md#front-effects).

The Wisp doesn't talk yet: it chimes and hums. Once it takes a form it speaks in a speech
bubble, with different lines for each form and stage.

## If you delete your island

Your spirit isn't lost. It goes to sleep, keeping its warmth, stage, forms, traits and name,
and wakes up on the next island you create, in place of that island's new Wisp. Walk up to it
for a reunion.

You can only have one sleeping spirit. If you delete another island, the spirit with more
warmth is kept.

If you leave an island, or the owner changes, the spirit stays with the island.
