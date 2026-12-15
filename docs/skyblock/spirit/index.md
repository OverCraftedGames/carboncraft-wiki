---
icon: material/star-four-points-outline
title: Island Spirit
---

<!-- Sources (OCG Skyblock repo): docs/design/island-spirit.md; spirit.yml (names,
     movement, dormancy, rename rules), spirit-voice.yml (voice settings, ranges),
     spirit-blessings.yml (effects setting), menus/spirit.yml, messages.yml spirit.*;
     code: spirit/SpiritCommand, SpiritCare, SpiritMenus. Checked 2026-12-03. Checked against live 2026-12-12.
     Visual rework 2026-12-14: menus are drawn by scripts/render-menus.py (snippets/menus/spirit-*.html);
     spirit pictures are renders of the BetterModel .bbmodel files with trait bones hidden
     (docs/skyblock/assets/spirits/<form>_<stage>.webp; *_scaled = same scale across a form's stages). Raw HTML uses /skyblock/... paths (MkDocs doesn't
     rewrite them). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/spirits/bloom_kindred_idle.webp" alt="A Bloom spirit at the Kindred stage, floating">
<div class="sky-hero__body" markdown>
<span class="sky-label">Island Spirit</span>

# A friend that grows with your island

Every island has a spirit. Play on your island and it warms up, grows, changes form and
blesses everything you do.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**5** stages, Wisp to Elder</div>
<div markdown>**9** forms to unlock</div>
<div markdown>**30** traits to wear</div>
<div markdown>**0** ways to lose warmth</div>
</div>

## How it grows

<ol class="sky-path sky-path--spirits">
<li><img src="/skyblock/assets/spirits/wisp_scaled_bloom.webp" alt="Wisp"><strong>Wisp</strong>a small glowing orb<br><em>start</em></li>
<li><img src="/skyblock/assets/spirits/bloom_sprite_scaled.webp" alt="Sprite"><strong>Sprite</strong>its first form<br><em>700</em></li>
<li><img src="/skyblock/assets/spirits/bloom_kindred_scaled.webp" alt="Kindred"><strong>Kindred</strong>flowers where it rests<br><em>2,500</em></li>
<li><img src="/skyblock/assets/spirits/bloom_guardian_scaled.webp" alt="Guardian"><strong>Guardian</strong>a ring of light<br><em>5,500</em></li>
<li><img src="/skyblock/assets/spirits/bloom_elder_scaled.webp" alt="Elder"><strong>Elder</strong>fireflies at night<br><em>10,000</em></li>
</ol>

<p class="sky-caption">A Bloom spirit at each stage. Warmth needed is shown under each one.</p>

Building, farming, mining, fishing, looking after minions and settlers, and having visitors over
all give it [**warmth**](warmth.md). Warmth never goes down, and nothing bad happens if you take a
break. What your island does most decides which [**forms**](forms.md) it takes.

## Meeting your spirit

<div class="sky-split" markdown>
<div class="sky-gallery sky-gallery--pair">
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/wisp.webp" alt=""><strong>Day one</strong><p>Every island starts with a Wisp.</p></div>
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/tide_sprite.webp" alt=""><strong>A few days in</strong><p>Its first form, here Tide.</p></div>
</div>
<div markdown>

It appears when your island is created, with a name like *Alex's Bramble*. It follows the
nearest island member within 16 blocks, floats just above the ground and never falls off the
island. When nobody is home it rests at its **favourite spot**.

| You | It |
|---|---|
| ++right-button++ | Says something, then opens its menu |
| ++shift++ + ++right-button++ | Pet it: warmth once a day |
| `/spirit` | Opens its menu from anywhere |

</div>
</div>

It comes along to your [Nether and End islands](../nether-end/index.md#your-spirit-comes-along)
with the island owner.

## The spirit menu

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/spirit-main.html"

</div>
<div markdown>

Everything about your spirit in one place. Hover or tap any icon to read it, just like in game.

- **Offering slot** (the blue pane): give it a gift. See [Offerings](offerings.md)
- **Forms**, **Traits**, **Blessings**: see [Forms & blessings](forms.md) and [Traits](traits.md)
- **Name Style**: a colour, gradient or shimmer, with ranks
- **Rename**: type a name in chat, up to 24 characters
- **Favourite spot**: where it rests when nobody's home

Renaming, switching forms, traits and the favourite spot need the island's
[Spirit permission](../getting-started/your-island.md#members-and-permissions).

</div>
</div>

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/spirit-visitor.html"

</div>
<div markdown>

**Visiting someone?** Right-click their spirit for a smaller menu. You can pet it and leave up to
three gifts a day, which helps your neighbour's spirit grow.

</div>
</div>

## Your settings

These only change things for you, from the **Voice** and **Effects** buttons in the menu.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown>
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_voice.png" alt="">
**Voice: Quiet**
Only when you talk to it, and when it grows or gains a form.
</div>
<div class="sky-card" markdown>
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_voice.png" alt="">
**Voice: Occasional**
The default. Also at moments that matter, and idle chatter at most every 10 minutes.
</div>
<div class="sky-card" markdown>
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_voice.png" alt="">
**Voice: Lively**
Also reacts to what you're doing, with idle chatter every 4 minutes.
</div>
<div class="sky-card" markdown>
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_effects.png" alt="">
**Effects**
Full, Reduced or Off: how many of its particles and sounds you see and hear.
</div>
</div>

The Wisp doesn't talk yet: it chimes and hums. Once it takes a form it speaks in a speech bubble,
with different lines for each form and stage. Sky Fronts have their own
[effects setting](../sky-fronts/index.md#front-effects).

## If you delete your island

Your spirit isn't lost. It goes to sleep, keeping its warmth, stage, forms, traits and name, and
wakes up on the next island you create in place of the new Wisp. Walk up to it for a reunion.

You can only have one sleeping spirit: if you delete another island, the one with more warmth is
kept. If you leave an island, or the owner changes, the spirit stays with the island.
