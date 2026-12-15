---
icon: material/star-shooting-outline
---

<!-- Sources (OCG Skyblock repo): docs/design/prestige.md; prestige.yml (requirements, confirm
     word, wipe, mailbox-keep-sources, lineages, levels, perks, special-islands), menus/prestige.yml,
     messages.yml prestige.*; code: prestige/Prestige, PrestigeRun, PrestigeMenus, hook/PlayerVaultsHook.
     Island schematics checked on the live server (SS2 schematics/). Vaults (wipe.vaults) and the
     Auction House (wipe.commands: ah admin clear <player> false true) are wiped; quests aren't
     (decided 2026-12-10). Checked 2026-12-10.
     Visual rework 2026-12-14: hero spirits/starlit_elder.webp; menus prestige.html and
     prestige-summary.html; island renders islands/{savanna,desert,badlands,cherry_grove,pale_garden}.webp
     on the level cards; keepsake cards spirits/bloom_elder.webp and spirits/wisp.webp; menu icons
     ocg_network__menu_{requirements,timer,wiped,kept,prestige_ready,confirm}.png;
     Material icons for the island fates and special islands. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/spirits/starlit_elder.webp" alt="A Starlit spirit at the Elder stage">
<div class="sky-hero__body" markdown>
<span class="sky-label">Prestige</span>

# Prestige

Once your [Island Spirit](../spirit/index.md) is fully grown, you can start over on a new
island with a prestige level. Each level unlocks new island types, a title and badge, and
small perks that last forever.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**5** prestige levels</div>
<div markdown>**20** island types to unlock</div>
<div markdown>**14** days on your island</div>
<div markdown>**+25%** warmth at level 5</div>
</div>

Type `/prestige` to see where you stand, what the next level gives and what you'd give up.

## When you can prestige

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/prestige.html"

</div>
<div markdown>

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_requirements.png" alt="">
**Elder spirit**
Your island's spirit has reached [**Elder**](../spirit/warmth.md#stages).
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_timer.png" alt="">
**14 days**
You've been a member of that island for at least 14 days. An owner counts from when the
island was made.
</div>
</div>

The menu shows a checklist with both. Until you tick them, the prestige button stays locked.
Hover or tap the icons to read them.

</div>
</div>

## What you give up

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_wiped.png" alt="">
**Goes**

- Your inventory, armour and off hand
- Your ender chest
- Your [player vaults](../store/ranks.md#island-and-convenience-perks) (`/pv`)
- Your Auction House listings, and items waiting to be collected there
- Your experience
- All your coins (you start again with 100, like a new player)
- Your friendships with [settlers](../settlers/friendship.md)
- What's in your [/rewards mailbox](../getting-started/rewards.md), apart from store parcels
- Your place on the island

</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_kept.png" alt="">
**Stays**

- Your prestige level and every island type you've unlocked
- Your [Codex](../collecting/codex.md) and its trophies
- Your [quests](../quests/index.md) and their progress
- Chat tags, [join messages](../collecting/join-messages.md) and other cosmetics
- Your Credits
- Anything you bought in the [Credits store](../store/credits-store.md) (see below)
- Your [minions](../minions/index.md), as tier I items
- A keepsake of your spirit

</div>
</div>

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/prestige-summary.html"

</div>
<div markdown>

Before you confirm, a summary like this one lists exactly what you'd give up.

**Store purchases come back.** Items from the Credits store in your inventory, ender chest or
vaults are mailed to `/rewards` after the prestige, and unclaimed store parcels stay in the
mailbox. Things you've used up (spent wand uses, for example) don't come back.

**Minions come back as tier I.** Every minion you placed is returned as a tier I item, without
its upgrades or what it was storing.

!!! warning "Take store items off the Auction House first"
    Your Auction House listings are deleted when you prestige, **store items included**, and
    they don't come back. Anyone bidding on your listings gets their coins back.

</div>
</div>

### What happens to the island

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
**Alone on it**
The island is deleted, with its spirit, settlers, sky collector and Nether and End islands.
</div>
<div class="sky-card" markdown="1">
**The owner, with other members**
It passes to the highest-ranked member (the longest-serving one if there's a tie), and you
leave.
</div>
<div class="sky-card" markdown="1">
**A member**
It stays as it is, and you leave.
</div>
</div>

Your old team can invite you back as a member afterwards, if you'd like to keep playing
together.

## Prestiging

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_prestige_ready.png" alt="">
**1. Open `/prestige`**
Click the prestige button.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_wiped.png" alt="">
**2. Read the summary**
It shows exactly what goes, what happens to your island and what stays.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_confirm.png" alt="">
**3. Confirm**
Click **Confirm**, then type **`PRESTIGE`** (in capitals) and click **Prestige**.
</div>
</div>

If you type anything else, nothing happens.

!!! tip "A safety copy is kept"
    Before anything is taken, a safety copy of what you're giving up (apart from Auction House
    listings) is saved for 30 days, so if something goes wrong, staff can put it back.

Everyone on the server sees that you've prestiged, and a couple of seconds later the island
menu opens so you can pick your new island.

## The levels

Each level unlocks three island types and one **special island** (in bold).

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img src="/skyblock/assets/islands/savanna.webp" alt="The Savanna island">
**Level 1 · Celestial Keeper**
<span class="sky-num">✦</span>
Savanna, Swamp, Snowy, **Sky Garden**
</div>
<div class="sky-card" markdown="1">
<img src="/skyblock/assets/islands/desert.webp" alt="The Desert island">
**Level 2 · Ancient Warden**
<span class="sky-num">✦✦</span>
Desert, Jungle, Ocean, **Floating Ruins**
</div>
<div class="sky-card" markdown="1">
<img src="/skyblock/assets/islands/badlands.webp" alt="The Badlands island">
**Level 3 · Ethereal Wanderer**
<span class="sky-num">✦✦✦</span>
Badlands, Dark Forest, Stony Peaks, **Crystal Isles**
</div>
<div class="sky-card" markdown="1">
<img src="/skyblock/assets/islands/cherry_grove.webp" alt="The Cherry Grove island">
**Level 4 · Radiant Guardian**
<span class="sky-num">✦✦✦✦</span>
Cherry Grove, Dappled Forest, Bamboo Jungle, **Lighthouse Isle**
</div>
<div class="sky-card" markdown="1">
<img src="/skyblock/assets/islands/pale_garden.webp" alt="The Pale Garden island">
**Level 5 · Eternal Elder**
<span class="sky-num">✦✦✦✦✦</span>
Pale Garden, Mushroom Fields, Lush Caves, **Elder Tree**
</div>
</div>

<p class="sky-caption">The first island each level unlocks. The stars are the level's badge.</p>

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

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/sky-garden.webp" alt=""></div>
**Sky Garden** · level 1
Terraced garden with irrigation and a beehive.
<span class="sky-num">Crops: +10% chance of an extra growth stage</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/floating-ruins.webp" alt=""></div>
**Floating Ruins** · level 2
A suspicious-gravel dig site with relics.
<span class="sky-num">Minions work 5% faster</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/crystal-isles.webp" alt=""></div>
**Crystal Isles** · level 3
A geode with budding amethyst.
<span class="sky-num">+5% spirit warmth</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/lighthouse-isle.webp" alt=""></div>
**Lighthouse Isle** · level 4
Its lamp changes colour before a Sky Front.
<span class="sky-num">+5% sky collector catches</span>
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/elder-tree.webp" alt=""></div>
**Elder Tree** · level 5
Three ready-made settler nooks.
<span class="sky-num">Settlers get +10% job experience</span>
</div>
</div>

## Your spirit's keepsake

<div class="sky-split" markdown>
<div class="sky-gallery sky-gallery--pair">
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/bloom_elder.webp" alt=""><strong>Your old spirit</strong><p>Kept as a keepsake.</p></div>
<div class="sky-card"><img class="sky-portrait" src="/skyblock/assets/spirits/wisp.webp" alt=""><strong>Your new island</strong><p>Starts with a fresh Wisp.</p></div>
</div>
<div markdown>

Your old spirit isn't forgotten. Its name, form, stage and story are kept as a **keepsake**,
listed in the `/prestige` menu.

The fresh Wisp belongs to your prestige level's **lineage** (Celestial, Ancient, Ethereal,
Radiant or Eternal). When it appears, you're offered **[Name it]** in chat to give it your
old spirit's name. Only the island owner can do that.

</div>
</div>
