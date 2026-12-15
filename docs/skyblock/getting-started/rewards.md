---
icon: material/mailbox-outline
---

<!-- Sources (OCG Skyblock repo): rewards.yml (senders, join reminder, expiry), menus/rewards.yml,
     prestige.yml mailbox-keep-sources; code: reward/RewardsCommand, reward/RewardMailbox.
     Checked 2026-12-10.
     Visual rework 2026-12-14: the mailbox menu is snippets/menus/rewards.html from
     scripts/render-menus.py; icons from assets/menus/icons/. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_parcel.png" alt="A parcel">
<div class="sky-hero__body" markdown>
<span class="sky-label">Getting started</span>

# Rewards mailbox

`/rewards` is your mailbox. When a reward can't fit in your inventory, or you're offline, it
arrives here as a **parcel** and waits for you.

</div>
</div>

## Claiming

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/rewards.html"

</div>
<div markdown>

- **Click a parcel** to claim it, or **Claim everything** to take them all. `/rewards claim`
  does the same as the button.
- A parcel can hold items, coins and bonus rewards. Its lines show what's inside.
- If your inventory fills up partway, the rest stays in the parcel for later.

Parcels never run out, so there's no rush. When one arrives while you're online, you get a chat
message with an **[Open]** button, and when you join with parcels waiting, you're reminded.

</div>
</div>

## Where parcels come from

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_story.png" alt="">
**Quests and the tutorial**
[Quests](../quests/index.md) and the [tutorial](first-steps.md).
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_credits.png" alt="">
**The Credits store**
From the [Credits store](../store/credits-store.md), when your inventory is full.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__trial_key.png" alt="">
**Crates**
Crate rewards that didn't fit.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_gift.png" alt="">
**Staff**
Anything staff send you.
</div>
</div>

## When you prestige

[Prestiging](../prestige/index.md) empties the mailbox, except for parcels from the Credits store.
Store items you were carrying come back here afterwards too.
