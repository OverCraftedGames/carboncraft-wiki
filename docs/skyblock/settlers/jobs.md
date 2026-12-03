---
icon: material/hammer-wrench
---

<!-- Sources (OCG Skyblock repo): settlers.yml jobs (workstations, boosts, radius 12),
     leveling (experience per minute, level thresholds, output 40-100%), production
     (storage 27, catch-up ~44% up to 12 h), routine; docs/design/settlers.md steps 5-7.
     Checked 2026-12-03. -->

# Jobs & work

## The six jobs

Every settler has one job for life. Each job gives your island a **boost** while the settler
has a workstation, and the boost grows with their level and mood.

| Job | Workstation | Boost (level 1 → 10) |
|---|---|---|
| **Gardener** | Composter | 10% → 50% chance of an extra drop when you harvest grown crops, flowers or leaves on trees, within 12 blocks |
| **Cook** | Smoker | Their food goes straight into the [pantry](needs.md#the-pantry) |
| **Smith** | Smithing table | [Minion](../minions/index.md#tiers) tier upgrades on the whole island cost 5% → 25% less |
| **Alchemist** | Brewing stand | Brewing stands and furnaces within 12 blocks work 10% → 40% faster |
| **Carpenter** | Fletching table | Every settler home on the island gets 5 → 20 more [comfort](homes.md#comfort) |
| **Tailor** | Loom | 10% → 40% chance of an extra drop when you shear or kill animals or a chicken lays, within 12 blocks |

Extra drops only come from what players do, not minions, and blocks you placed yourself don't
count.

### Workstations

Click the workstation icon in the settler's menu, then right-click their job's block on your
island within 30 seconds (needs Manage Settlers). Without one they wait by their door and
don't work. If it's broken, members are told and you can pick another.

## Making goods

By day, at their workstation, a settler makes goods from their job's
[recipes](recipes.md). Pick what they make from the recipe icon in their menu (needs Manage
Settlers). Until you do, they make their first recipe, which needs no materials.

- **Materials**: recipes that need ingredients take them from the settler's **materials
  chest** (a chest, barrel, trapped chest or hopper you pick the same way as the workstation).
  Hoppers and minions can feed it.
- **Goods** go into the settler's own storage (27 slots). Open **Goods** in their menu and
  click a stack, or **Take everything**.
- Work stops, with no experience either, while their storage is full or materials run out.
  The menu says why.
- **While you're away**, they catch up on the share of the day they'd have spent working (a
  little under half), up to 12 hours.

## Job levels

Settlers earn 1 experience per minute of work, times their [mood](needs.md#mood)'s
experience bonus. Levels never go down.

| Level | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| Experience | 200 | 550 | 1,050 | 1,700 | 2,500 | 3,450 | 4,550 | 5,800 | 7,200 |
| Work speed | 47% | 53% | 60% | 67% | 73% | 80% | 87% | 93% | 100% |

A level 1 settler works at 40% speed. Level 10 takes about 60 hours of work for a Joyful
settler. Each level can unlock new recipes, and members online hear about it.
