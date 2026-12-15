---
icon: material/shape-outline
---

<!-- Sources (OCG Skyblock repo): spirit.yml affinities (1,500 points, sources),
     special-forms (Aurora: 5 Auroras witnessed; Starlit: Fallen Star offering; Comet: 5 Meteor
     Showers witnessed, added 2026-12-14);
     spirit-blessings.yml form-perks, special form perks, offering-blessings (votives,
     60 min). Checked 2026-12-03.
     Visual rework 2026-12-14: renders in docs/skyblock/assets/spirits/, menus from scripts/render-menus.py. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/spirits/ember_guardian.webp" alt="An Ember spirit at the Guardian stage">
<div class="sky-hero__body" markdown>
<span class="sky-label">Island Spirit</span>

# Forms & blessings

What your island does most decides what your spirit becomes. Every form you unlock keeps
blessing the island, whichever one is showing.

</div>
</div>

## Forms

As your island plays, its warmth also builds up **affinity** toward six forms, depending on
what you do. A form unlocks at **1,500 affinity points**, once your spirit is at least a
**Sprite**. Points earned while it's still a Wisp wait for it: when it reaches Sprite, every
form with enough points unlocks at once and the one with the most points shows.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/stone_kindred.webp" alt="Stone spirit">
**Stone**
Mining stone, ores, gravel, amethyst and the like; mining minions
<span class="sky-num">3% bonus ore from generators</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/bloom_kindred.webp" alt="Bloom spirit">
**Bloom**
Crops, melons, pumpkins, cane, berries, flowers; farming minions
<span class="sky-num">Crops grow 10% faster</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/grove_kindred.webp" alt="Grove spirit">
**Grove**
Logs, leaves, saplings, bamboo, moss, mushrooms; foraging minions
<span class="sky-num">Saplings grow 10% faster</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/tide_kindred.webp" alt="Tide spirit">
**Tide**
Fishing, kelp, coral, prismarine, sand, clay; the fishing minion
<span class="sky-num">Fish bite 10% faster</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/ember_kindred.webp" alt="Ember spirit">
**Ember**
Smelting, mob kills, Nether blocks; combat minions
<span class="sky-num">Furnaces smelt 10% faster</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/hearth_kindred.webp" alt="Hearth spirit">
**Hearth**
Building and hosting visitors
<span class="sky-num">+25% warmth from visitors</span>
</div>
</div>

<p class="sky-caption">Each form at the Kindred stage. The pill is the perk it gives once unlocked.</p>

[Offerings](offerings.md) and [settlers](../settlers/index.md) feed forms too.

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/spirit-forms.html"

</div>
<div markdown>

Once a form is unlocked it's yours for good, and **every unlocked form's perk stays on**,
whichever one is showing. Switch forms for free in the menu's **Forms** page: it only changes
how the spirit looks and what it says.

The page shows each form's progress, and a hint for the ones you haven't got yet. Hover the
icons to see.

</div>
</div>

### Special forms

Three forms don't come from points. Each gives **a little of everything**: +0.5% bonus ore,
+2% crop growth, +2% sapling growth, +2% fish bite speed, +2% smelting speed and +5% visitor
warmth.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/aurora_kindred.webp" alt="Aurora spirit">
**Aurora**
Your spirit witnesses 5 [Aurora](../sky-fronts/index.md#the-fronts) fronts.
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/starlit_kindred.webp" alt="Starlit spirit">
**Starlit**
Offer it a [Fallen Star](../sky-fronts/catches.md#the-fallen-star), a very rare Aurora or Meteor Shower catch.
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/comet_kindred.webp" alt="Comet spirit">
**Comet**
Your spirit witnesses 5 [Meteor Showers](../sky-fronts/index.md#the-fronts).
</div>
</div>

The Comet is a floating, icy comet head with a warm trail. Its tail grows longer at each stage
and splits in two at Guardian and three at Elder, where little meteorites circle it.

<ol class="sky-path sky-path--spirits">
<li><img src="/skyblock/assets/spirits/wisp_scaled_comet.webp" alt="Wisp"><strong>Wisp</strong></li>
<li><img src="/skyblock/assets/spirits/comet_sprite_scaled.webp" alt="Comet Sprite"><strong>Sprite</strong></li>
<li><img src="/skyblock/assets/spirits/comet_kindred_scaled.webp" alt="Comet Kindred"><strong>Kindred</strong></li>
<li><img src="/skyblock/assets/spirits/comet_guardian_scaled.webp" alt="Comet Guardian"><strong>Guardian</strong></li>
<li><img src="/skyblock/assets/spirits/comet_elder_scaled.webp" alt="Comet Elder"><strong>Elder</strong></li>
</ol>

Spirits witness every front, whether you're online or not.

## Blessings

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/spirit-blessings.html"

</div>
<div markdown>

The **Blessings** page in the spirit menu lists everything your island gets right now from
its [stage](warmth.md#what-each-stage-gives) and its forms. Lit icons are active; the rest
show what's still to come.

</div>
</div>

### Votives

An island with an [Alchemist settler](../settlers/recipes.md#alchemist) can make **votives**.
Put one in the spirit's offering slot and its blessing lasts **60 minutes**. The same kind
can't be offered again until it ends.

| Votive | For an hour |
|---|---|
| Bloom, Stone, Grove, Tide, Ember or Hearth Votive | Doubles that form's perk (crops grow 20% faster instead of 10%, for example). Only once your island has that form |
| Harmony Votive | Your settlers work 50% faster and are in a better mood |

Votives work for the whole island, whoever offers them. They don't give warmth.
