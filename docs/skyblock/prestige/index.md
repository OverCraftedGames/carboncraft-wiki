---
icon: material/star-shooting-outline
---

<!-- Sources (OCG Skyblock repo): docs/design/prestige.md; prestige.yml (requirements, confirm
     word, wipe, mailbox-keep-sources, lineages, levels, perks, special-islands), menus/prestige.yml,
     messages.yml prestige.*; code: prestige/Prestige, PrestigeRun, PrestigeMenus, hook/PlayerVaultsHook.
     Island schematics checked on the live server (SS2 schematics/). Vaults (wipe.vaults) and the
     Auction House (wipe.commands: ah admin clear <player> false true) are wiped; quests aren't
     (decided 2026-12-10). Checked 2026-12-10. -->

# Prestige

Once your [Island Spirit](../spirit/index.md) is fully grown, you can **prestige**: give up
your island and what you're carrying, and start over on a new island with a prestige level.
Each level unlocks new island types, a title and badge, and small perks that last forever.
There are **5 levels**.

Type `/prestige` to see where you stand, what the next level gives and what you'd give up.

## When you can prestige

- Your island's spirit has reached [**Elder**](../spirit/warmth.md#stages), and
- you've been a member of that island for at least **14 days** (an owner counts from when the
  island was made).

The menu shows a checklist with both. Until you tick them, the prestige button stays locked.

## What you give up

| Goes | Stays |
|---|---|
| Your inventory, armour and off hand | Your prestige level and every island type you've unlocked |
| Your ender chest | Your [Codex](../collecting/codex.md) and its trophies |
| Your [player vaults](../store/ranks.md#island-and-convenience-perks) (`/pv`) | Your [quests](../quests/index.md) and their progress |
| Your Auction House listings, and items waiting to be collected there | Chat tags, [join messages](../collecting/join-messages.md) and other cosmetics |
| Your experience | Your Credits |
| All your coins (you start again with 100, like a new player) | Anything you bought in the [Credits store](../store/credits-store.md) (see below) |
| Your friendships with [settlers](../settlers/friendship.md) | Your [minions](../minions/index.md), as tier I items |
| What's in your [/rewards mailbox](../getting-started/rewards.md), apart from store parcels | A keepsake of your spirit |
| Your place on the island | |

**Store purchases come back.** Items from the Credits store in your inventory, ender chest or
vaults are mailed to `/rewards` after the prestige, and unclaimed store parcels stay in the
mailbox. Things you've used up (spent wand uses, for example) don't come back.

!!! warning "Take store items off the Auction House first"
    Your Auction House listings are deleted when you prestige, **store items included**, and
    they don't come back. Anyone bidding on your listings gets their coins back.

**Minions come back as tier I.** Every minion you placed is returned as a tier I item, without
its upgrades or what it was storing.

### What happens to the island

| You are | Your island |
|---|---|
| Alone on it | Is deleted, with its spirit, settlers, sky collector and Nether and End islands |
| The owner, with other members | Passes to the highest-ranked member (the longest-serving one if there's a tie), and you leave |
| A member | Stays as it is, and you leave |

Your old team can invite you back as a member afterwards, if you'd like to keep playing
together.

## Prestiging

1. Open `/prestige` and click the prestige button.
2. A summary shows exactly what goes, what happens to your island and what stays.
3. Click **Confirm**, then type **`PRESTIGE`** (in capitals) and click **Prestige**.

If you type anything else, nothing happens. Before anything is taken, a safety copy of what
you're giving up (apart from Auction House listings) is saved for 30 days, so if something goes
wrong, staff can put it back.

Everyone on the server sees that you've prestiged, and a couple of seconds later the island
menu opens so you can pick your new island.

## The levels

| Level | Title | Badge | Unlocks these islands |
|---|---|---|---|
| 1 | Celestial Keeper | ✦ | Savanna, Swamp, Snowy, **Sky Garden** |
| 2 | Ancient Warden | ✦✦ | Desert, Jungle, Ocean, **Floating Ruins** |
| 3 | Ethereal Wanderer | ✦✦✦ | Badlands, Dark Forest, Stony Peaks, **Crystal Isles** |
| 4 | Radiant Guardian | ✦✦✦✦ | Cherry Grove, Dappled Forest, Bamboo Jungle, **Lighthouse Isle** |
| 5 | Eternal Elder | ✦✦✦✦✦ | Pale Garden, Mushroom Fields, Lush Caves, **Elder Tree** |

Your title is a chat tag you can wear, and your badge shows next to your name. Island types
stay unlocked for good, so when you make an island you can pick any you've unlocked, the
[starter islands](../getting-started/your-island.md#starter-islands) included.

### Perks

Every level adds the same perks on top of the last, so they grow as you prestige:

| Perk | Each level | At level 5 |
|---|---|---|
| [Spirit warmth](../spirit/warmth.md) you earn | +5% | +25% |
| [Minion](../minions/index.md#while-youre-away) catch-up while you're away | +1 hour | +5 hours |
| [Sky collector](../sky-fronts/collector.md) catches | +2% | +10% |
| [Settler](../settlers/jobs.md#job-levels) job experience | +5% | +25% |
| [Daily selling caps](../getting-started/money.md#daily-selling-caps) | +20% | +100% |

Warmth and your own selling cap use **your** level. The rest belong to the whole island, so
they use the **island owner's** level.

### Special islands

The last island each level unlocks is a special one, with a perk for everyone on it. It
stacks with prestige perks.

| Island | Level | What's special | Perk |
|---|---|---|---|
| Sky Garden | 1 | Terraced garden with irrigation and a beehive | Crops: +10% chance of an extra growth stage |
| Floating Ruins | 2 | A suspicious-gravel dig site with relics | Minions work 5% faster |
| Crystal Isles | 3 | A geode with budding amethyst | +5% spirit warmth |
| Lighthouse Isle | 4 | Its lamp changes colour before a Sky Front | +5% sky collector catches |
| Elder Tree | 5 | Three ready-made settler nooks | Settlers get +10% job experience |

## Your spirit's keepsake

Your old spirit isn't forgotten. Its name, form, stage and story are kept as a **keepsake**,
listed in the `/prestige` menu.

Your new island starts with a fresh Wisp, which belongs to your prestige level's **lineage**
(Celestial, Ancient, Ethereal, Radiant or Eternal). When it appears, you're offered **[Name
it]** in chat to give it your old spirit's name. Only the island owner can do that.
