---
icon: material/home-heart
title: Settlers
---

<!-- Sources (OCG Skyblock repo): docs/design/settlers.md (steps 1-10 built); settlers.yml
     (cap 1/2/3 at wisp/kindred/elder; arrival: first 10 min, every 10 min, max 3 waiting,
     send-on cooldown 60 min); menus/settlers.yml; messages.yml settlers.*. Checked 2026-12-03. "Settling in" from settlers.md
     step 11 and SettlersCommand (/settlers tutorial), 2026-12-10.
     Visual rework 2026-12-14: hero is shots/islands/island-life.webp; menu snippets/menus/settlers-colony.html;
     spirit stage renders (spirits/wisp_scaled_bloom, bloom_*_scaled); trait renders (spirits/trait_ribbon,
     trait_patchwork, trait_heartstring); shots/islands/settler-ingame.webp; menu icons (timer, home, send_on,
     move_on, goods, pantry, gift, player_head, composter). -->

<div class="sky-hero sky-hero--photo" markdown>
<img src="/skyblock/assets/shots/islands/island-life.webp" alt="An island with a settler at her house, a sky collector and a Wisp spirit">
<div class="sky-hero__body" markdown>
<span class="sky-label">Settlers</span>

# Settlers

Build a cozy home and, before long, someone drifts in looking for a place to live. Settlers
take up a [job](jobs.md), make goods, boost your island and become friends with every member.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**1–3** settlers, by spirit stage</div>
<div markdown>**6** jobs, one settler each</div>
<div markdown>**5** hearts with every member</div>
<div markdown>**10 min** between candidates</div>
</div>

Settlers never leave on their own and never make anything worse. Looking after them just
makes them better at what they do.

## Your colony

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/settlers-colony.html"

</div>
<div markdown>

`/settlers` (or `/colony`) opens your island's colony menu. Hover or tap any icon to read it.

- **Your settlers**, with their home and mood
- **Free homes**, and when the next candidate is due
- **Anyone waiting**: click to meet them
- **The [pantry](needs.md#the-pantry)** your settlers eat from
- **Send the candidates on**

The settlers in the preview are examples.

</div>
</div>

## How many settlers

Your [Island Spirit](../spirit/warmth.md#stages) decides how many settlers your island has
room for.

<ol class="sky-path sky-path--spirits">
<li><img src="/skyblock/assets/spirits/wisp_scaled_bloom.webp" alt="Wisp"><strong>Wisp</strong><em>1 settler</em></li>
<li><img src="/skyblock/assets/spirits/bloom_sprite_scaled.webp" alt="Sprite"><strong>Sprite</strong><em>1 settler</em></li>
<li><img src="/skyblock/assets/spirits/bloom_kindred_scaled.webp" alt="Kindred"><strong>Kindred</strong><em>2 settlers</em></li>
<li><img src="/skyblock/assets/spirits/bloom_guardian_scaled.webp" alt="Guardian"><strong>Guardian</strong><em>2 settlers</em></li>
<li><img src="/skyblock/assets/spirits/bloom_elder_scaled.webp" alt="Elder"><strong>Elder</strong><em>3 settlers</em></li>
</ol>

<p class="sky-caption">Room for settlers at each spirit stage.</p>

There are six jobs and an island never has two settlers with the same job, so at most you'll
have half of them. Choose well.

## Candidates

Candidates come while your island has a **free home** (a valid [home](homes.md) nobody lives
in) and room under its cap.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_timer.png" alt="">
**On a clock**
The first arrives **10 minutes** after a home becomes free, then one more every 10 minutes.
<span class="sky-num">up to 3 waiting</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_home.png" alt="">
**At your door**
Each appears in a puff of cloud at the edge of your island and walks to the free home's door. Members are told in chat.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/minecraft__player_head.png" alt="">
**Someone new**
A name, a personality, a job, and favourite gifts and decorations. Only jobs your island doesn't have yet.
</div>
</div>

The clock only runs while that part of your island is loaded. Click a candidate (or their icon
in `/settlers`) to meet them:

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_home.png" alt="">
**Invite**
They walk into your best free home and the other candidates head off.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_send_on.png" alt="">
**Send the candidates on**
Everyone waiting leaves and new ones come on the usual clock.
<span class="sky-num">once an hour</span>
</div>
</div>

Both need the island's
[Manage Settlers permission](../getting-started/your-island.md#members-and-permissions).
Candidates wait as long as you like.

### Settling in

The first time a candidate is waiting on your island while you're there, they talk you through
it, and then the settler who moves in takes over. A bar at the top of the screen shows the step.

<ol class="sky-path">
<li><img src="/skyblock/assets/menus/icons/minecraft__player_head.png" alt=""><strong>Meet</strong>right-click the candidate</li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_home.png" alt=""><strong>Invite</strong>one in, or wait to see who else turns up</li>
<li><img src="/skyblock/assets/menus/icons/minecraft__composter.png" alt=""><strong>Workstation</strong>pick it from your new settler's menu</li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_pantry.png" alt=""><strong>Pantry</strong>set it in <code>/settlers</code><br><em>skipped if you have one</em></li>
<li><img src="/skyblock/assets/menus/icons/ocg_network__menu_gift.png" alt=""><strong>Friendship</strong>give a gift, or choose Later</li>
</ol>

Each line has **Tell me more** and **Skip** in chat, and only you see them. If you can't manage
settlers on that island, they'll suggest asking the owner, and the walkthrough moves on when
someone does the step. You get it once, even if your island already has settlers.
`/settlers tutorial` repeats the current step, or gives you a short recap once you're done.

More on each step: [workstations](jobs.md#workstations), the [pantry](needs.md#the-pantry)
and [gifts](friendship.md).

## A settler's day

Settlers live on Minecraft's day, the same on every island.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-weather-sunny:</div>
**Day**
At their [workstation](jobs.md#workstations), working.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-weather-sunset:</div>
**Evening**
Some wander the island, visiting other settlers, the spirit and quiet spots. The rest wait by their door.
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-weather-night:</div>
**Night**
Home in bed, asleep.
</div>
</div>

<div class="sky-split" markdown>
<img class="sky-shot" src="/skyblock/assets/shots/islands/settler-ingame.webp" alt="A Cook settler by her smoker and chests outside her house">
<div markdown>

Two settlers on each island take turns being **walkers** who break up their day with short
strolls.

**During a [Thunderstorm or a Frost](../sky-fronts/index.md)** everyone goes home and waits it
out, with work paused.

**During a [Meteor Shower](../sky-fronts/index.md)** they gather on their porch to watch. Work
pauses, and the show cheers them up a little while it lasts and for an hour after, so they make
a bit more once they're back at work.

</div>
</div>

## Moving on

<div class="sky-split" markdown>
<div class="sky-gallery sky-gallery--pair">
<div class="sky-card"><img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_move_on.png" alt=""><strong>The feather</strong><p>In the settler's menu. Needs Manage Settlers.</p></div>
<div class="sky-card"><img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_goods.png" alt=""><strong>Goods to you</strong><p>They hand over everything they've stored.</p></div>
</div>
<div markdown>

If you'd like a different settler, open their menu and click the **feather**. They say goodbye,
hand their stored goods to you and leave in a puff of cloud. Their job level and everyone's
friendship with them go with them, and their home is free for the next candidate.

</div>
</div>

## Settlers and your Island Spirit

Caring for settlers [warms your spirit](../spirit/warmth.md#earning-warmth): your daily chat
and every gift they accept, plus a bonus for the first chat each day with a Happy or Joyful
settler. That warmth, and every hour they work, also feeds the spirit's form that matches their
job. An [Alchemist](recipes.md#alchemist) makes votives for the spirit.

Settlers unlock three [traits](../spirit/traits.md#spirit-and-settlers):

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/trait_ribbon.webp" alt="Ribbon">
**Ribbon**
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/trait_patchwork.webp" alt="Patchwork">
**Patchwork**
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/spirits/trait_heartstring.webp" alt="Heartstring">
**Heartstring**
</div>
</div>
