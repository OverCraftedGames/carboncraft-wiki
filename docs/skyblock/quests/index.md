---
icon: material/script-text-outline
title: Quests
---

<!-- Sources (OCG Skyblock repo): docs/design/quests.md (SKY-19); quests.yml (resets, recent-block
     rule, story chapters and rewards, challenge tiers and unlock-next, island life challenges,
     daily and weekly pools and bonuses); code: quest/QuestCommand. Updated 2026-12-10 for the
     launch challenge list (7 categories, 110 challenges) and the bigger daily (17) and weekly (14)
     pools, as loaded on live. Challenge coins shared between members since 2026-12-10 (SKY-29).
     Visual rework 2026-12-14: hero spirits/grove_kindred.webp; story cards spirits/wisp.webp and
     spirits/tide_kindred.webp; menu icons ocg_network__menu_{story,cat_crops,cat_ores,cat_wood,
     cat_fishing,cat_mob,cat_building,forms}.png; Material icons for the tabs and the challenge
     rules. No quest-book menu preview exists yet. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/spirits/grove_kindred.webp" alt="A Grove spirit at the Kindred stage">
<div class="sky-hero__body" markdown>
<span class="sky-label">Quests</span>

# Quests

`/quests` (or `/quest`) opens your quest book: a story with your spirit, island challenges,
and fresh daily and weekly quests.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**10** story chapters</div>
<div markdown>**~110** challenges</div>
<div markdown>**3** daily quests</div>
<div markdown>**3** weekly quests</div>
</div>

## The quest book

It has four tabs. Each command opens its tab straight away.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_story.png" alt="">
**Story**
Ten chapters that follow your island spirit.
<span class="sky-num">Yours · `/quests story`</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-trophy-outline:</div>
**Challenges**
A long list of goals in tiers.
<span class="sky-num">Your island's · `/quests challenges`</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-white-balance-sunny:</div>
**Daily**
Three quick quests a day.
<span class="sky-num">Yours · `/quests daily`</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-calendar-week:</div>
**Weekly**
Three bigger quests a week.
<span class="sky-num">Yours · `/quests weekly`</span>
</div>
</div>

| You | It |
|---|---|
| ++left-button++ a quest | Pins it, and its progress shows on your sidebar |
| Click a quest that asks for items | Hands them in |
| ++shift++ + click that quest | Pins it instead |
| ++right-button++ a daily quest | Swaps it for another, once a day |

Rewards that don't fit in your inventory go to your [/rewards mailbox](../getting-started/rewards.md).

## Story

<div class="sky-split" markdown>
<div class="sky-gallery sky-gallery--pair">
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/wisp.webp" alt=""><strong>Chapter 1</strong><p>A little wisp appears.</p></div>
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/tide_kindred.webp" alt=""><strong>Chapter 10</strong><p>A Kindred friend.</p></div>
</div>
<div markdown>

The story starts when you finish (or skip) the [tutorial](../getting-started/first-steps.md)
and follows your [Island Spirit](../spirit/index.md) from a little wisp to a Kindred friend.
Finishing a chapter opens the next. When a chapter is new, right-click your spirit to read it
as a book.

Along the way you'll meet your spirit, start a farm and a first home, put a minion to work,
make your first sale, welcome a [settler](../settlers/index.md), catch something from a
[Sky Front](../sky-fronts/index.md) and visit your neighbours.

</div>
</div>

| Chapter | Rewards |
|---|---|
| 1. A wisp appears | 250 coins, 30 warmth, 8 sweet berries, 4 poppies |
| 2. Putting down roots | 400 coins, a tier I cobblestone minion, 4 lanterns |
| 3. Helping hands | 600 coins, 16 coal |
| 4. To market | 750 coins |
| 5. Brighter | 1,000 coins, 50 warmth, 4 amethyst shards |
| 6. A friendly face | 1,000 coins, a random plushie |
| 7. Watching the sky | 1,200 coins |
| 8. Neighbors | 1,200 coins, 25 warmth |
| 9. Finding its shape | 1,500 coins, 75 warmth |
| 10. Growing together | 2,500 coins, 50 warmth, a random plushie |

## Challenges

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-island:</div>
**They belong to the island**
Everything any member does counts. Each challenge is finished once per island, and everyone
who was a member when it was finished can claim its reward once, whenever they like (even
after leaving).
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-hand-coin-outline:</div>
**Coins are shared**
A challenge's coins (and a tier's) are split evenly between everyone who can claim it, so on
a 3-member island each claim pays a third. Everything else (minions, keys, plushies, warmth)
goes whole to each member. On a solo island you get the full amount.
</div>
</div>

There are about **110 challenges** in seven categories:

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_crops.png" alt="">
**Farming**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_ores.png" alt="">
**Mining**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_wood.png" alt="">
**Foraging**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_fishing.png" alt="">
**Fishing**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_mob.png" alt="">
**Combat**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_building.png" alt="">
**Building**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_forms.png" alt="">
**Island life**
All about your spirit: petting it, bringing offerings and growing it through every stage and
form.
</div>
</div>

Each category has four tiers: **Novice**, **Adept**, **Expert** and **Master**. Finish 3
challenges in a tier to open the next one. Every challenge pays coins (more in higher tiers),
and finishing a whole tier gives a tier reward too:

| Tier | Tier reward (most categories) | Island life |
|---|---|---|
| Novice | 1,500 coins and a tier I minion for that kind of work | 1,000 coins, 25 warmth |
| Adept | 3,000 coins and another minion | 2,500 coins, 50 warmth |
| Expert | 6,000 coins, a minion and a random plushie | 5,000 coins, a random plushie |
| Master | 12,000 coins, a minion and a Vote Key | 10,000 coins, a random plushie |

A few tiers swap the minion for something else: Mining's Adept tier adds an auto smelter,
Fishing's Adept tier gives minion fuel, and Building gives flower pots, a bed and plushies.

## Daily and weekly quests

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-white-balance-sunny:</div>
**Daily: 3 a day**
Picked at random. Don't fancy one? ++right-button++ it to swap it for another, once a day.
<span class="sky-num">Resets at 00:00 UTC</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-calendar-week:</div>
**Weekly: 3 a week**
Bigger quests, which can't be swapped.
<span class="sky-num">Resets on Monday at 00:00 UTC</span>
</div>
</div>

Unfinished quests are simply replaced: no streaks to lose.

| Daily quest | Reward |
|---|---|
| Pet your island's spirit | 150 coins |
| Give your spirit 3 offerings | 250 coins |
| Pet another island's spirit | 250 coins |
| Harvest 64 wheat, or 64 sugar cane | 300 coins |
| Craft 16 bread | 300 coins |
| Sell items worth 1,500 coins | 300 coins |
| Place 40 decor blocks | 350 coins |
| Place 200 blocks | 350 coins |
| Collect from or refuel your minions 10 times | 350 coins |
| Chop 64 logs | 350 coins |
| Smelt 16 iron ingots | 350 coins |
| Harvest 128 grown crops | 400 coins |
| Mine 256 blocks | 400 coins |
| Catch 15 fish | 400 coins |
| Defeat 25 mobs | 400 coins |
| Be on your island when a [Sky Front](../sky-fronts/index.md) ends | 400 coins |

| Weekly quest | Reward |
|---|---|
| Pet your spirit 5 times (once a day each) | 1,500 coins |
| Give spirits 20 offerings | 2,000 coins |
| Visit 5 other islands | 2,000 coins |
| Have 3 visitors come to your island | 2,500 coins |
| Place 300 decor blocks | 2,500 coins |
| Harvest 1,000 grown crops | 3,000 coins |
| Hand in 256 wheat | 3,000 coins |
| Mine 2,000 blocks | 3,000 coins |
| Chop 1,000 logs | 3,000 coins |
| Catch 100 fish or treasures | 3,000 coins |
| Defeat 300 mobs | 3,000 coins |
| Place 3,000 blocks | 3,000 coins |
| Sell items worth 15,000 coins | 3,000 coins |
| Catch 5 things in your [sky collector](../sky-fronts/collector.md) during fronts | 3,500 coins |

Every finished quest also gives a **bonus**: usually extra coins or spirit warmth, and now
and then a plushie (or, on a weekly quest, a Vote Key).

!!! note "No place-and-break farming"
    Breaking a block placed in the last 10 minutes, or placing one where a block was just
    broken, doesn't count toward mining or building quests.
