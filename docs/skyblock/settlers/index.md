---
icon: material/home-heart
title: Settlers
---

<!-- Sources (OCG Skyblock repo): docs/design/settlers.md (steps 1-10 built); settlers.yml
     (cap 1/2/3 at wisp/kindred/elder; arrival: first 10 min, every 10 min, max 3 waiting,
     send-on cooldown 60 min); menus/settlers.yml; messages.yml settlers.*. Checked 2026-12-03. "Settling in" from settlers.md
     step 11 and SettlersCommand (/settlers tutorial), 2026-12-10. -->

# Settlers

Build a cozy home on your island and, before long, someone drifts in looking for a place to
live. **Settlers** move into your homes, take up a [job](jobs.md), make goods, give your
island a boost and become friends with every member.

Settlers never leave on their own and never make anything worse. Looking after them just
makes them better at what they do.

`/settlers` (or `/colony`) opens your island's colony menu: your settlers, free homes, when
the next candidate is due, anyone waiting, and the [pantry](needs.md#the-pantry).

## How many settlers

Your [Island Spirit](../spirit/warmth.md#stages) decides how many settlers your island has
room for:

| Spirit stage | Settlers |
|---|---|
| Wisp, Sprite | 1 |
| Kindred, Guardian | 2 |
| Elder | 3 |

There are six jobs and an island never has two settlers with the same job, so at most you'll
have half of them. Choose well.

## Candidates

Candidates come while your island has a **free home** (a valid [home](homes.md) nobody lives
in) and room under its cap:

- The first arrives **10 minutes** after a home becomes free, then one more every 10 minutes,
  up to **3** waiting at a time. The clock only runs while that part of your island is loaded.
- Each one appears in a puff of cloud at the edge of your island and walks to the free home's
  door. Island members are told in chat.
- Every candidate has a name, a personality, a job, and favourite gifts and decorations. They
  only come with jobs your island doesn't have yet.

Click a candidate (or their icon in `/settlers`) to meet them:

- **Invite** them in: they walk into your best free home and the other candidates head off.
- **Send the candidates on**: everyone waiting leaves and new ones come on the usual clock.
  You can do this once an hour.

Both need the island's
[Manage Settlers permission](../getting-started/your-island.md#members-and-permissions).
Candidates wait as long as you like.

### Settling in

The first time a candidate is waiting on your island while you're there, they talk you through
it, and then the settler who moves in takes over. A bar at the top of the screen shows the step:

1. **Meet** the candidate: right-click them.
2. **Invite** one in, or wait to see who else turns up.
3. **Workstation:** pick your new settler's workstation from their menu.
4. **Pantry:** set your colony's [pantry](needs.md#the-pantry) in `/settlers` (skipped if you
   already have one).
5. **Friendship:** give them a [gift](friendship.md), or choose **Later**.

Each line has **Tell me more** and **Skip** in chat. Only you see the lines. If you can't manage
settlers on that island, they'll suggest asking the owner, and the walkthrough moves on when
someone does the step. You get it once, even if your island already has settlers.
`/settlers tutorial` repeats the current step, or gives you a short recap once you're done.

## A settler's day

Settlers live on Minecraft's day, the same on every island:

- **Day**: at their [workstation](jobs.md#workstations), working
- **Evening**: some wander the island, visiting other settlers, the spirit and quiet spots;
  the rest wait by their door
- **Night**: home in bed, asleep

Two settlers on each island take turns being "walkers" who break up their day with short
strolls. During a [Thunderstorm or a Frost](../sky-fronts/index.md) everyone goes home and
waits it out, with work paused. During a [Meteor Shower](../sky-fronts/index.md) they gather on
their porch to watch instead: work pauses, and the show cheers them up a little while it lasts
and for an hour after, so they make a bit more once they're back at work.

## Moving on

If you'd like a different settler, open their menu and click the **feather** (needs Manage
Settlers). They say goodbye, hand their stored goods to you and leave in a puff of cloud. Their
job level and everyone's friendship with them go with them, and their home is free for the
next candidate.

## Settlers and your Island Spirit

Caring for settlers [warms your spirit](../spirit/warmth.md#earning-warmth): your daily chat
and every gift they accept, plus a bonus for the first chat each day with a Happy or Joyful
settler. That warmth, and every hour they work, also feeds the spirit's form that matches their
job. Settlers unlock the [Ribbon, Patchwork and Heartstring traits](../spirit/traits.md#spirit-and-settlers),
and an [Alchemist](recipes.md#alchemist) makes votives for the spirit.
