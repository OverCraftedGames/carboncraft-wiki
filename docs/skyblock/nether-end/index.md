---
icon: material/fire
---

<!-- Sources (OCG Skyblock repo): docs/design/dimensions.md (SKY-22, steps 1-7), economy.md
     "Nether and End generators" (rates, set 2026-12-09); OCGSkyblock dimensions.yml (gate stages),
     messages.yml dimensions.*; SS2 modules/upgrades/config.yml nether-gate / end-gate (100,000 and
     300,000), generator-rates nether / the_end, modules/generators match-generator-world false;
     prices.yml blue_ice buy 350; tools/islands/special nether_starter.py / end_starter.py (layout,
     chest kits); code: dimension/Dimensions, spirit/SpiritVisits, settler HomeListener + Picks,
     skyfront Collectors + FrontVisuals. Checked 2026-12-09. Checked against live 2026-12-12.
     Visual rework 2026-12-14: hero is assets/spirits/ember_elder.webp (the spirit comes along); gate
     cards use assets/spirits/ember_kindred.webp and ember_guardian.webp (the stage each gate needs);
     menu icons ocg_network__menu_{cat_nether_end,sky_collector}.png; other cards use Material icons (no Nether or End
     shots yet). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/spirits/ember_elder.webp" alt="An Ember spirit at the Elder stage">
<div class="sky-hero__body" markdown>
<span class="sky-label">Nether & End</span>

# Nether & End

Every island has its own private **Nether island** and **End island**, opened with two gates.
Nobody else's portal leads to yours, and what you build there stays yours.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**2** private islands</div>
<div markdown>**100,000** coins, Nether Gate</div>
<div markdown>**300,000** coins, End Gate</div>
<div markdown>**8** generator levels</div>
</div>

## Opening the gates

Both gates are bought in the island upgrades menu (`/is upgrade`), but only once your
[Island Spirit](../spirit/index.md) has grown enough.

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/ember_kindred.webp" alt="A Kindred spirit">
**Nether Gate**
Your spirit needs to be [Kindred](../spirit/warmth.md#stages).
<span class="sky-num">100,000 coins</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/ember_guardian.webp" alt="A Guardian spirit">
**End Gate**
Your spirit needs to be [Guardian](../spirit/warmth.md#stages), and the island needs the Nether Gate.
<span class="sky-num">300,000 coins</span>
</div>
</div>

When your spirit reaches a gate's stage, it tells you, and island members get a chat message
with a link to `/is upgrade`. Clicking a gate too early tells you what's missing and doesn't
take any coins.

Gates belong to the island, so every member (and anyone you let visit) can use them once
they're open.

## Getting there

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/netherrack.webp" alt=""></div>
**The Nether**
Build a Nether portal anywhere on your island (an obsidian frame, then light it) and step through.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/end_stone.webp" alt=""></div>
**The End**
Your Nether island comes with a lit **End portal** on a blackstone dais.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art sky-card__art--pixel" markdown><img src="/skyblock/assets/menus/icons/ocg_network__menu_home.png" alt=""></div>
**Getting home**
Each island has a portal home on its north edge, or use `/is home`.
</div>
</div>

Before a gate is open, a portal just tells you it doesn't lead anywhere yet.

## The starter islands

The first time your island goes through a portal, its Nether or End island appears.

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/nether-starter.webp" alt=""></div>
**The Nether island**
Half crimson and half warped nylium, with a fungus tree of each, a soul sand patch with nether
wart, a sunken lava pool and the broken corner of an old nether-brick fort.

Its chest has:

- 4 nether wart, 2 crimson fungus, 2 warped fungus, 8 bone meal
- 4 soul torches and 4 bread
- 1 blue ice and 4 soul soil, for your first [Nether generator](#generators)

</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/islands/special/end-starter.webp" alt=""></div>
**The End island**
End stone with a small chorus grove and a little purpur shrine lit by end rods.

The chest is inside the shrine:

- 4 chorus fruit, 2 chorus flowers, 2 end rods
- 2 popped chorus fruit and 4 bread

</div>
</div>

## Generators

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/basalt.webp" alt=""></div>
**Nether: basalt generator**
Water boils away in the Nether, so let lava flow over **soul soil** with **blue ice** next to
it. The blocks it makes are your Nether ores. The starter island's lava pool is a good spot.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown><img src="/skyblock/assets/blocks/cobblestone.webp" alt=""></div>
**End: cobblestone generator**
An ordinary cobblestone generator (water and lava) works in the End.
</div>
</div>

The **generator rates** upgrade covers all three: each level you buy upgrades your main island,
Nether and End generators together.

| Level | Nether generator | End generator |
|---|---|---|
| 1 | netherrack, quartz ore | end stone |
| 2 | + nether gold ore | + purpur |
| 3 | + glowstone | + amethyst blocks |
| 4 | + magma blocks | + obsidian |
| 5 | + gilded blackstone | (more of the same) |
| 6 | (more of the same) | + crying obsidian |
| 7 | blackstone instead of netherrack, more ores | end stone bricks instead of end stone |
| 8 | the most ores | the most |

A Nether generator earns a little more than your main island's at the same level, as a
reward for opening the gate. The End one earns about the same.

!!! tip "More blue ice"
    It's sold in `/shop` under Nether and End (350 coins), or craft it: 9 ice make packed ice,
    and 9 packed ice make blue ice.

## Your spirit comes along

Your spirit visits the Nether or End **with the island owner**. When the owner arrives on the
island's Nether or End island, the spirit appears beside them and follows them around. When
the owner goes back (or logs off), it goes home to the main island. Other members don't take
it along.

Its favourite spot is always on the main island. Mining, building, fishing and fighting in
the Nether and End still warm it up.

## What stays on the main island

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_minion.png" alt="">
**[Minions](../minions/index.md)**
<span class="sky-num">Yes</span>
They work in the Nether and End, using the same minion slots.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_colony.png" alt="">
**[Settlers](../settlers/index.md)**
<span class="sky-num">No</span>
Homes, workstations and the pantry only count on the main island (beds explode there anyway).
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_sky_collector.png" alt="">
**[Sky collector](../sky-fronts/collector.md)**
<span class="sky-num">No</span>
It only works on the main island, under its sky. It still catches at full speed while you're in the Nether or End.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_sky_fronts.png" alt="">
**[Sky Fronts](../sky-fronts/index.md)**
<span class="sky-num">Chat and bar only</span>
You get the chat message and the bar, but the weather, particles and lightning stay in the overworld sky.
</div>
</div>

## Mobs

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_nether_end.png" alt="">
**Nether island**
The usual Nether mobs: ghasts, zombified piglins and magma cubes. **Ghast fireballs can't break
your blocks.**
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_cat_nether_end.png" alt="">
**End island**
Endermen, and they **can't pick up your blocks**.
</div>
</div>

If you'd rather have no monsters, the island owner can turn monster spawning off in the island
settings (`/is settings`).

!!! info "No dragon yet"
    There's **no ender dragon** and there are **no End cities** yet, so elytra and shulker shells
    can't be found at the moment.

## Deleting, resetting and prestige

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Deleting your island**
Clears its Nether and End islands too.
</div>
<div class="sky-card" markdown="1">
**[Prestige](../prestige/index.md)**
A new island with both gates closed again, and fresh Nether and End islands the first time you go through.
</div>
<div class="sky-card" markdown="1">
**Staff reset**
If something goes badly wrong on your Nether or End island, staff can reset just that island. The gate stays open and you get a fresh starter island.
</div>
</div>
