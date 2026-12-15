---
icon: material/vote
---

<!-- Sources (OCG Skyblock repo): docs/design/voting.md; live VotingPlugin VoteSites.yml,
     SpecialRewards.yml, Rewards/AllSitesKeys.yml and AllTenSitesKey.yml (checked by file, 2026-12-10);
     the /vote menu from menus/vote.yml (SKY-24, live 2026-12-10).
     The Credits streak isn't paid on Skyblock yet (NET-10) and the Vote Crate's loot may change
     with the crates rework, so neither is covered.
     Visual rework 2026-12-14: hero is the Crier Dunstan guide skin (assets/guides/voting.webp);
     the vote menu is snippets/menus/vote.html (scripts/render-menus.py); keys use the crate renders
     in assets/props/sky_crate_*.webp. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/voting.webp" alt="Crier Dunstan, the voting guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Ranks & store</span>

# Voting

Voting for OCG on server lists is free and helps new players find us. Each vote pays coins,
and voting most days earns crate keys.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**10** sites</div>
<div markdown>**24 h** between votes on a site</div>
<div markdown>**500** coins a vote</div>
<div markdown>**100** votes for a party</div>
</div>

## The vote menu

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/vote.html"

</div>
<div markdown>

Type `/vote` to open it.

- **A button for each site.** Green ones are ready to vote on; grey ones show when you can
  vote there again. Click a site to get its link in chat.
- **Every link at once** sends the links of all the sites you can vote on right now.
- **Today** shows how many sites you've voted on today, how many more you need for the keys,
  and when the next voting day starts.
- **Milestones** shows your vote count and how far you are from the next 5th, 25th and 100th
  vote reward.
- **Vote party** shows how many votes the server still needs for the next party.
- **Top voters this month** lists the top 10, and your own place.

</div>
</div>

Votes are counted across the network, so a vote counts on Skyblock and Survival alike. If
you're offline when a vote comes in, you get its rewards the next time you join Skyblock.

## Rewards

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_vote.webp" alt="">
**Vote Key**
7 sites in a day, all 10 sites, and every 5th vote
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_breeze.webp" alt="">
**Breeze Key**
Every 25th vote
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_rainbow.webp" alt="">
**Rainbow Key**
Every 100th vote
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_drizzle.webp" alt="">
**Drizzle Key**
Every vote party
</div>
</div>

| When | You get |
|---|---|
| Every vote | 500 coins |
| Voting on **any 7 sites** in one day | 2 Vote Keys (4 with double vote keys) |
| Voting on **all 10 sites** in one day | 1 more Vote Key (2 with double vote keys) |
| Every 5th vote | 1 Vote Key |
| Every 25th vote | 2,500 coins and a Breeze Key |
| Every 100th vote | a Rainbow Key |

The 5th, 25th and 100th vote rewards count all your votes ever, and they stack: your 100th
vote gives all three. A voting day starts at 06:00 UTC.

**Double vote keys** come with [Prism and Radiant](ranks.md) and every tier of
[OCG+](ranks.md#ocg).

## Vote party

<div class="sky-split" markdown>
<div markdown>

<img class="sky-shot" src="/skyblock/assets/shots/store/crate-garden.webp" alt="The crates at spawn">

</div>
<div markdown>

Every **100 votes** the server gets, everyone online on Skyblock gets a **Drizzle Key**. You'll
see a reminder when the party is 25 and 10 votes away.

</div>
</div>
