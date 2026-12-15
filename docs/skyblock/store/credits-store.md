---
icon: material/storefront-outline
---

<!-- Sources (OCG Skyblock repo): store.yml (categories, products, prices, weekly minion
     rotation), menus/store.yml (confirm screen), join-messages.yml (prices), sell-wands.yml;
     code: store/CreditStore, store/WeeklyPicks. Live store.yml matches the repo. Checked 2026-12-10.
     Visual rework 2026-12-14: the store menu is snippets/menus/store.html (scripts/render-menus.py);
     category cards use menu icons from assets/menus/icons/.
     Particle trails added 2026-12-15 (SKY-11): trails.yml (12 trails, prices), menus/trails.yml;
     the trails menu is snippets/menus/trails.html. Code: trail/TrailService, trail/TrailRenderer. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_credits.png" alt="Credits">
<div class="sky-hero__body" markdown>
<span class="sky-label">Ranks & store</span>

# Credits store

`/store` sells things for **Credits**, the network currency you also use on every other OCG
server. Credits are bought on the [OCG Network store](https://minecraft.ocgames.xyz/store.html).

</div>
</div>

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/store.html"

</div>
<div markdown>

The store menu shows your balance. Pick a category, then a product.

A confirm screen shows the price, your Credits and what you'll have left, and nothing is spent
until you click **Buy**. If you can't afford it, it tells you how many Credits you're short.

</div>
</div>

## What's for sale

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__beacon.png" alt="">
**[OCG+](#ocg)**
<span class="sky-num">500 to 2,000</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__blaze_rod.png" alt="">
**[Sell wands](#sell-wands)**
<span class="sky-num">150 to 600</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt="">
**[Minions](#minions)**
<span class="sky-num">250 to 500</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_voice.png" alt="">
**[Join messages](#join-messages)**
<span class="sky-num">500 to 1,000</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__blaze_powder.png" alt="">
**[Particle trails](#particle-trails)**
<span class="sky-num">500 to 1,000</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_kept.png" alt="">
**[Plushies](#plushies)**
<span class="sky-num">100 to 200</span>
</div>
</div>

### OCG+

Four weeks of OCG+ on Skyblock and across the network. Buying again adds another four weeks.

| Tier | Credits | Weekly sell wand |
|---|---|---|
| Charged | 500 | 5 uses |
| Overcharged | 1,000 | 10 uses |
| Supercharged | 2,000 | 20 uses |

Every tier gets island fly and double vote keys too. More on the
[Ranks & OCG+](ranks.md#ocg) page.

### Sell wands

| Wand | Credits | Uses |
|---|---|---|
| 1.25× | 150 | 15 |
| 1.5× | 300 | 15 |
| 2× | 600 | 10 |

How wands work is on [Coins & selling](../getting-started/money.md#sell-wands).

### Minions

Each week the store has **7 minions** picked at random, the same for everyone. The picks
change on Monday at 00:00 UTC, and the menu shows how long is left. They're all tier I.

| Minion | Credits |
|---|---|
| Farming, foraging, fishing | 250 |
| Mining | 300 |
| Combat | 350 |
| Iron, gold, diamond, emerald, redstone, lapis and quartz | 500 |

The **Mystery Minion** (350 Credits) is always there: a random tier I minion of any type,
not only this week's seven.

### Join messages

Every [join message](../collecting/join-messages.md) set with a price. It's switched on as
soon as you buy it.

| Credits | Sets |
|---|---|
| 500 | Sprout, Cloud Drift |
| 750 | Minion Crew, Starfall |
| 1,000 | Skyfall, Island Royalty |

### Particle trails

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/trails.html"

</div>
<div markdown>

Particles that follow you around. Every trail has three looks:

- **Walking:** while you walk.
- **Aura:** while you stand still.
- **Flight:** while you fly or glide with an elytra.

You can wear a different trail for each, so a walking trail, an aura and a flight trail can
all come from different sets. Open **`/trails`**, pick a tab, and click a trail you own to wear
it. A trail you buy is worn straight away.

</div>
</div>

| Credits | Trails |
|---|---|
| 500 | Petal Drift, Cloud Puffs, Fireflies, Melody |
| 750 | Embers, Frostbite, Lovestruck, Stardust |
| 1,000 | Aurora, Prism, Seraph, Thunderhead |

!!! tip "Try before you buy"
    Right-click any trail in `/trails` to try it on for 10 seconds. Only you see a preview.

The eye button in `/trails` sets whose trails you see: everyone's, only yours, or none.

### Plushies

All 111 plushies, in three sizes:

| Size | Credits | Plushies |
|---|---|---|
| Small | 100 | 46 |
| Medium | 150 | 38 |
| Large | 200 | 27 |

Plushies are also [Codex](../collecting/codex.md) collectibles.

## Good to know

!!! tip "Safe to buy"
    Your Credits are only taken once the purchase goes through. If anything fails, nothing is
    taken.

- If your inventory is full, whatever doesn't fit is sent to your
  [/rewards mailbox](../getting-started/rewards.md).
- Everything you buy here comes back to you when you [prestige](../prestige/index.md).
- Store purchases show in your Credits history as *Skyblock store*.
