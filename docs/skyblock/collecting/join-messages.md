---
icon: material/message-badge-outline
---

<!-- Sources (OCG Skyblock repo): join-messages.yml (sets, prices, earned conditions, rank sets,
     collection milestones, rejoin guard 5 s); store.yml (join-messages page); code: join/JoinCommand.
     Checked 2026-12-03; rank sets, the Credits store, collection and island milestones added 2026-12-10.
     Visual rework 2026-12-14: hero is assets/shots/getting-started/aetheria-aerial.webp; cards use Material
     icons and menu icons ocg_network__menu_{cat_minion,friendship,keepsakes}.png (no join message art). -->

<div class="sky-hero sky-hero--photo" markdown>
<img src="/skyblock/assets/shots/getting-started/aetheria-aerial.webp" alt="Aetheria, the Skyblock spawn, from the air">
<div class="sky-hero__body" markdown>
<span class="sky-label">Collecting</span>

# Join messages

Pick a join message and everyone sees your own line when you join or leave Skyblock, instead
of the usual "joined the game". Most sets also play a sound.

</div>
</div>

| You type | It does |
|---|---|
| `/joinmessage` | Opens the menu: preview, buy and equip sets. The **Collection** button shows the ones you earn by collecting |
| `/joinmessage off` | Goes back to the normal messages |

## Free and Credits

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
**Classic**
[+] *you*
<span class="sky-num">Free</span>
</div>
<div class="sky-card" markdown="1">
**Sprout**
Sprouting up on their island
<span class="sky-num">500 Credits</span>
</div>
<div class="sky-card" markdown="1">
**Cloud Drift**
Drifting in on a cloud
<span class="sky-num">500 Credits</span>
</div>
<div class="sky-card" markdown="1">
**Minion Crew**
Clocking in while the minions cheer
<span class="sky-num">750 Credits</span>
</div>
<div class="sky-card" markdown="1">
**Starfall**
Falling in with the stars
<span class="sky-num">750 Credits</span>
</div>
<div class="sky-card" markdown="1">
**Skyfall**
Dropping from the sky and sticking the landing
<span class="sky-num">1,000 Credits</span>
</div>
<div class="sky-card" markdown="1">
**Island Royalty**
*All hail you, ruler of the skies*
<span class="sky-num">1,000 Credits</span>
</div>
</div>

<p class="sky-caption">What each set says when you join, and what it costs.</p>

You can buy them in `/joinmessage` or on the Join Messages page of the
[Credits store](../store/credits-store.md). Credits are only taken once the set is yours, and
it's equipped straight away.

## Ranks

Every [rank](../store/ranks.md) has its own set, and you keep the sets of the ranks below yours.

<div class="sky-stats" markdown>
<div markdown>**Glow** set</div>
<div markdown>**Shine** set</div>
<div markdown>**Dazzle** set</div>
<div markdown>**Prism** set</div>
<div markdown>**Radiant** set</div>
</div>

## Earned

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-island:</div>
**Rising Isle**
Reach island level 100
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-crown-outline:</div>
**Sky Baron**
Reach island level 1,000
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-book-open-page-variant:</div>
**Curator**
Finish 5 [Codex](codex.md) sets
</div>
</div>

## Your island

These come from your island's progress, so everyone on the island earns them, and they unlock
the moment you get there.

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-star-four-points-outline:</div>
**[Island Spirit](../spirit/index.md)**

- Sprite: Sprite Friend
- Kindred: Kindred Spirit
- Guardian: Guardian's Ward
- Elder: Elder's Chosen

</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-home-heart:</div>
**[Settlers](../settlers/index.md)**

- A settler at job level 5: Skilled Hands
- A settler at the top level: Master's Workshop
- Every settler home filled at the top level: Thriving Village

</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-weather-lightning-rainy:</div>
**[Sky Fronts](../sky-fronts/index.md) witnessed**

- 25 fronts: Cloud Watcher
- 100 fronts: Storm Chaser
- 250 fronts: Sky Sage
- 5 Auroras: Aurora Witness
- 5 Meteor Showers: Star Watcher

</div>
</div>

## Collection

These grow grander the more you collect, and unlock the moment you get there.

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt="">
**Minions in your [Codex](codex.md#collection-milestones)**

- 15: Foreman
- 30: Overseer
- 45: Workshop Master
- Every minion: Minion Mogul

</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_friendship.png" alt="">
**Plushies in your Codex**

- 25: Cuddle Keeper
- 50: Plush Collector
- 75: Shelf Curator
- 100: Plushie Patron
- Every plushie: Keeper of Every Plushie

</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_keepsakes.png" alt="">
**[Heirlooms](heirlooms.md) at T3**

- 1: Heirloom Bearer
- 5: Heirloom Keeper
- 10: Heirloom Warden
- 25: Legend Collector
- 50: Living Legend
- Every heirloom: Keeper of Every Heirloom

</div>
</div>

Earned, island and collection sets unlock on their own. Locked ones say how close you are.

If you leave and rejoin within a few seconds, you get the normal message, so nobody is spammed.
