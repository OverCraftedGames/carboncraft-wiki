---
icon: material/script-text-outline
title: Quests
---

<!-- Sources (OCG Skyblock repo): docs/design/quests.md (SKY-19); quests.yml (resets, recent-block
     rule, story chapters and rewards, challenge tiers and unlock-next, island life challenges,
     daily and weekly pools and bonuses); code: quest/QuestCommand. Updated 2026-12-10 for the
     launch challenge list (7 categories, 110 challenges) and the bigger daily (17) and weekly (14)
     pools, as loaded on live. Challenge coins shared between members since 2026-12-10 (SKY-29). -->

# Quests

`/quests` (or `/quest`) opens your quest book. It has four tabs:

| Tab | What it is | Whose |
|---|---|---|
| **Story** | Ten chapters that follow your island spirit | Yours |
| **Challenges** | A long list of goals in tiers | Your island's |
| **Daily** | Three quick quests a day | Yours |
| **Weekly** | Three bigger quests a week | Yours |

`/quests story`, `/quests challenges`, `/quests daily` and `/quests weekly` open a tab
straight away.

- **Left-click** a quest to pin it, and its progress shows on your sidebar.
- Some steps ask you to hand items in: click the quest to hand them in (shift-click pins it
  instead).
- Rewards that don't fit in your inventory go to your [/rewards mailbox](../getting-started/rewards.md).

## Story

The story starts when you finish (or skip) the [tutorial](../getting-started/first-steps.md)
and follows your [Island Spirit](../spirit/index.md) from a little wisp to a Kindred
friend. Finishing a chapter opens the next. When a chapter is new, right-click your spirit to
read it as a book.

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

Along the way you'll meet your spirit, start a farm and a first home, put a minion to work,
make your first sale, welcome a [settler](../settlers/index.md), catch something from a
[Sky Front](../sky-fronts/index.md) and visit your neighbours.

## Challenges

Challenges belong to the **island**: everything any member does counts. Each one is finished
once per island, and everyone who was a member when it was finished can claim its reward
once, whenever they like (even after leaving).

**Coins are shared.** A challenge's coins (and a tier's) are split evenly between everyone who
can claim it, so on a 3-member island each claim pays a third. Everything else (minions, keys,
plushies, warmth) goes whole to each member. On a solo island you get the full amount.

There are about **110 challenges** in seven categories: **Farming**, **Mining**,
**Foraging**, **Fishing**, **Combat**, **Building** and **Island life** (all about your
spirit: petting it, bringing offerings and growing it through every stage and form).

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

Each day you get **3 daily quests**, picked at random. Don't fancy one? **Right-click** it to
swap it for another, once a day. Each week you get **3 weekly quests**, which can't be
swapped.

Daily quests reset at **00:00 UTC**, and weekly ones on **Monday** at the same time.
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
