---
icon: material/sword-cross
title: Heirlooms
---

<!-- Sources (OCG Skyblock repo): docs/design/heirlooms.md, heirloom-conversion.md; live
     heirlooms.yml (heirlooms, costs.upgrade, costs.salvage, costs.pick, bound.blocked-commands),
     each heirloom's perk enchant in EcoEnchants/enchants (display-name, description), and the
     OCGCrates crates/*.yml heirloom rewards; checked 2026-12-14. Codex milestone rewards are empty
     on live, so not covered.
     Visual rework 2026-12-14: hero is assets/props/sky_crate_aurora.webp; crate cards use
     assets/props/sky_crate_{vote,breeze,drizzle,rainbow,aurora}.webp; menu preview
     snippets/menus/heirloom-bench.html; every heirloom is a card (name, perk pill, what it does). -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/props/sky_crate_aurora.webp" alt="The Aurora crate">
<div class="sky-hero__body" markdown>
<span class="sky-label">Collecting</span>

# Heirlooms

Named gear with its own enchants and a signature perk that nothing else has. Each one comes
in **three tiers**, and every tier makes it stronger.

</div>
</div>

<div class="sky-stats" markdown>
<div markdown>**111** heirlooms</div>
<div markdown>**3** tiers each</div>
<div markdown>**60** fragments for a T1 of your choice</div>
<div markdown>**T3** bound to you</div>
</div>

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-numeric-1-circle-outline:</div>
**T1**
Diamond
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-numeric-2-circle-outline:</div>
**T2**
Netherite
</div>
<div class="sky-card" markdown="1">
<div class="sky-card__art" markdown>:material-numeric-3-circle-outline:</div>
**T3**
Netherite with its own custom model
</div>
</div>

<p class="sky-caption">How each tier looks.</p>

Gear with no diamond or netherite version (bows, tridents, shields, elytra and so on) keeps its
material, and its T3 gets the custom model.

## Where they come from

Heirlooms come from crates, along with **Heirloom Fragments**, which you spend on upgrades.
Fragments stack, and you can trade them or sell them on the Auction House.

<div class="sky-gallery" markdown>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_vote.webp" alt="Vote crate">
**Vote**
<span class="sky-num">fragments, T1</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_breeze.webp" alt="Breeze crate">
**Breeze**
<span class="sky-num">fragments, T1, T2</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_drizzle.webp" alt="Drizzle crate">
**Drizzle**
<span class="sky-num">fragments, T1, T2, T3</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_rainbow.webp" alt="Rainbow crate">
**Rainbow**
<span class="sky-num">fragments, T1, T2, T3</span>
</div>
<div class="sky-card" markdown="1">
<img class="sky-portrait" src="/skyblock/assets/props/sky_crate_aurora.webp" alt="Aurora crate">
**Aurora**
<span class="sky-num">fragments, T1, T2, T3</span>
</div>
</div>

<p class="sky-caption">Each crate and the heirlooms it can give.</p>

A crate heirloom is picked at random from all of them. You'll get duplicates: salvage the spares.

## The Heirloom Bench

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/heirloom-bench.html"

</div>
<div markdown>

Type `/heirloom` to open the **Heirloom Bench**. It lists the heirlooms you're carrying.

- ++left-button++ an heirloom to **upgrade** it to the next tier.
- ++right-button++ it to **salvage** it for fragments.
- **Pick a T1** lets you spend **60 fragments** on a T1 heirloom of your choice.

Everything asks you to confirm first. The costs are in the tables below.

</div>
</div>

### Upgrading

| Upgrade | Fragments | Coins |
|---|---|---|
| T1 → T2 | 40 | 25,000 |
| T2 → T3 | 160 | 250,000 |

An upgrade also fully repairs the item. Upgrading is the only way to change an heirloom: it
can't go in an anvil, grindstone, smithing table or enchanting table, or be repaired in a
crafting grid. Tiers with Mending repair themselves as usual.

### Salvaging

| Salvage | Fragments back |
|---|---|
| T1 | 8 |
| T2 | 30 |
| T3 | 100 |

Salvaging always gives back less than the upgrades cost. Salvaging a T3 asks you to type
`salvage` to confirm.

## T3 heirlooms are bound

When you get a T3, by upgrading or from a crate, it's **bound to you** and the server hears
about it. A bound heirloom can't be sold on the Auction House or traded. If you end up with two
of the same T3, salvage the spare.

## The Codex

Heirlooms have their own page in the [Collector's Codex](codex.md): `/heirloom codex`, or the
button on the Bench. It shows every heirloom and the best tier you've reached on it, plus how
many you've taken to T3.

A tier is recorded when you upgrade an heirloom on the Bench, or when you register it with
`/codex register`. Like other Codex items, an heirloom counts for the first player who
registers it. Your record is **kept forever**, even if you salvage, trade or lose the item.

Taking heirlooms to T3 earns [join messages](join-messages.md#collection):

<div class="sky-stats" markdown>
<div markdown>**1** Heirloom Bearer</div>
<div markdown>**5** Heirloom Keeper</div>
<div markdown>**10** Heirloom Warden</div>
<div markdown>**25** Legend Collector</div>
<div markdown>**50** Living Legend</div>
<div markdown>**All** Keeper of Every Heirloom</div>
</div>

## At spawn

!!! info "Heirlooms rest at spawn"
    Their enchants and perks switch off at spawn and come back when you leave.

## Every heirloom

There are **111 heirlooms**. Each perk gets stronger with every tier, and the item's lore shows
that tier's numbers. The pill on each card is its perk.

### Swords and axes

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Flame Axe**
<span class="sky-num">Element of Flame</span>
Right-click to toggle. While on, your hits set the target alight, deal extra damage and hurt mobs around it, but burn and hurt you too.
</div>
<div class="sky-card" markdown="1">
**Aqua Blade**
<span class="sky-num">Element of Water</span>
Dolphin's Grace while held. In water, right-click for a slash that ignores armour.
</div>
<div class="sky-card" markdown="1">
**Vine's Vixen**
<span class="sky-num">Venomfang</span>
Hitting a hostile mob withers it.
</div>
<div class="sky-card" markdown="1">
**Boreal Breaker**
<span class="sky-num">Frostbite</span>
Hitting a hostile mob slows it.
</div>
<div class="sky-card" markdown="1">
**Executioner's Axe**
<span class="sky-num">Swing of Finality</span>
Hitting a weakened hostile mob finishes it off.
</div>
<div class="sky-card" markdown="1">
**Hallowed Steel**
<span class="sky-num">Transmission</span>
Right-click to blink a few blocks forward.
</div>
<div class="sky-card" markdown="1">
**Bloodthirster**
<span class="sky-num">Bloodsworn</span>
Above 60% health you mine faster and your melee hits heal you.
</div>
<div class="sky-card" markdown="1">
**Goredrinker**
<span class="sky-num">Thirsting Slash</span>
Right-click to hurt every hostile mob around you.
</div>
<div class="sky-card" markdown="1">
**Everfrost**
<span class="sky-num">Glaciate</span>
Right-click to fire an ice beam that freezes and hurts hostile mobs.
</div>
<div class="sky-card" markdown="1">
**B. F. Sword**
<span class="sky-num">Sizable Hecking Blade</span>
Your melee hits deal a lot more damage.
</div>
<div class="sky-card" markdown="1">
**Stormbreaker**
<span class="sky-num">Thunder Omen</span>
Every few hits on a hostile mob calls lightning. Right-click to call a storm on hostile mobs around you.
</div>
<div class="sky-card" markdown="1">
**Blossom Axe**
<span class="sky-num">Rainbow, First Strike</span>
Breaking leaves can drop a flower or dye, and your first hit on a mob at full health deals extra damage. Also has Lumberjack.
</div>
<div class="sky-card" markdown="1">
**Blossom Shard**
<span class="sky-num">Trembling Sprouts</span>
Melee hits sometimes root a hostile mob in sprouting roots.
</div>
<div class="sky-card" markdown="1">
**Cyber Samurai's Katana**
<span class="sky-num">Cyber Slash</span>
Your first hit after drawing the katana also slashes hostile mobs around you.
</div>
<div class="sky-card" markdown="1">
**Aspect of Gluttony**
<span class="sky-num">Gluttony</span>
Mob drops multiplied and more XP from kills, but every hit drains your hunger.
</div>
<div class="sky-card" markdown="1">
**Mood Setter**
<span class="sky-num">Romantic Atmosphere</span>
Hits weaken and slow hostile mobs.
</div>
<div class="sky-card" markdown="1">
**Relationship Carver**
<span class="sky-num">Bad Feelings</span>
Each hit deals extra true damage.
</div>
</div>

### Bows, tridents and shields

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Spirit Bow**
<span class="sky-num">Element of Spirit</span>
Getting hit by a mob blasts the mobs around you away for a few seconds.
</div>
<div class="sky-card" markdown="1">
**Shadow Aegis**
<span class="sky-num">Element of Shadow</span>
In the dark, damage from mobs is reduced.
</div>
<div class="sky-card" markdown="1">
**Haunted Pitchfork**
<span class="sky-num">Haunt</span>
A trident that hits a hostile mob makes it glow.
</div>
<div class="sky-card" markdown="1">
**Harbinger of Madness**
<span class="sky-num">Insidious Touch</span>
An arrow that hits a hostile mob turns the mobs around it against it.
</div>
<div class="sky-card" markdown="1">
**The Collector**
<span class="sky-num">Midas</span>
Killing a hostile mob pays you coins.
</div>
<div class="sky-card" markdown="1">
**Sunfire Aegis**
<span class="sky-num">Immolate</span>
Blocking a hit sets the hostile mobs around you on fire.
</div>
<div class="sky-card" markdown="1">
**Mortal Reminder**
<span class="sky-num">Sepsis</span>
Arrows cut a hostile mob's healing and deal a little true damage.
</div>
<div class="sky-card" markdown="1">
**Neptune**
<span class="sky-num">Tidal</span>
Trident hits on hostile mobs slow them, pull you in and toughen you up. Costs 1 Lapis from your offhand.
</div>
<div class="sky-card" markdown="1">
**Jupiter**
<span class="sky-num">Thundershock</span>
Trident hits on hostile mobs call lightning, deal true damage and warp you to the target. Costs 1 Amethyst Shard from your offhand.
</div>
<div class="sky-card" markdown="1">
**Corotrangul**
<span class="sky-num">Aquaveil</span>
You don't take fire-tick damage, and trident hits blind and slow hostile mobs.
</div>
<div class="sky-card" markdown="1">
**Svalinn**
<span class="sky-num">Sunward</span>
Blocking a hostile mob's hit reflects damage, sets it alight and shields you.
</div>
<div class="sky-card" markdown="1">
**Aspect of Lust**
<span class="sky-num">Lust</span>
Every 3 seconds, players near you get buffs, but you take 50% more damage.
</div>
<div class="sky-card" markdown="1">
**Aspect of Wrath**
<span class="sky-num">Wrath</span>
Thrown trident hits send out a wave that hurts hostile mobs, but your regeneration is cut by 80%.
</div>
<div class="sky-card" markdown="1">
**Smog Spear**
<span class="sky-num">Dust Storm</span>
Trident hits blind hostile mobs. Uses 1 Coal from your offhand.
</div>
<div class="sky-card" markdown="1">
**Cupid's Bow**
<span class="sky-num">Arrow of Attraction</span>
Arrows home in on hostile mobs; hits weaken and slow them.
</div>
<div class="sky-card" markdown="1">
**Rubber Shield of Protection**
<span class="sky-num">Rubber</span>
Blocking a hostile mob's melee hit bounces it away.
</div>
</div>

### Pickaxes, shovels, hoes and wands

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Staff of Light**
<span class="sky-num">Element of Light</span>
In a well-lit spot, right-click to call down an explosion of light around you after a short delay.
</div>
<div class="sky-card" markdown="1">
**Stalbreaker**
<span class="sky-num">Dripdoubler</span>
Mining an ore has a chance to double its drops.
</div>
<div class="sky-card" markdown="1">
**Pasture Piercer**
<span class="sky-num">Verdant Touch</span>
Right-click to ripen the crops around you.
</div>
<div class="sky-card" markdown="1">
**Treasure Trowel**
<span class="sky-num">Sand Sifter</span>
Digging sand, gravel, clay or dirt sometimes turns up a small treasure.
</div>
<div class="sky-card" markdown="1">
**Goo Grabber**
<span class="sky-num">Slime Line</span>
Some catches come up with slime as well.
</div>
<div class="sky-card" markdown="1">
**Grave Digger**
<span class="sky-num">Grave Strike</span>
Every few hits slows the hostile mob you strike.
</div>
<div class="sky-card" markdown="1">
**The Reaper's Scythe**
<span class="sky-num">Soul Harvest</span>
Killing a hostile mob that isn't undead heals you.
</div>
<div class="sky-card" markdown="1">
**Hallowed Breaker**
<span class="sky-num">Bone Dust</span>
Mining stone or ore sometimes turns up bone meal.
</div>
<div class="sky-card" markdown="1">
**Touch of Death**
<span class="sky-num">Rebirth</span>
Hits can kill a hostile mob outright, and crops you harvest drop more.
</div>
<div class="sky-card" markdown="1">
**Malignance**
<span class="sky-num">Hatefog</span>
Right-click to fill the air around you with a fog that blinds, poisons and slows hostile mobs.
</div>
<div class="sky-card" markdown="1">
**Sapphire Scepter**
<span class="sky-num">Rimefrost</span>
Right-click to freeze every hostile mob around you.
</div>
<div class="sky-card" markdown="1">
**Hekate**
<span class="sky-num">Shadow Magic</span>
Right-click to hurt and blind every hostile mob around you. The wand never wears down.
</div>
<div class="sky-card" markdown="1">
**Hephaestus**
<span class="sky-num">Heart of the Forge</span>
Extra block reach and Fire Resistance. Right-click to vein-mine obsidian for a while.
</div>
<div class="sky-card" markdown="1">
**Leprechaun's Shovel**
<span class="sky-num">Lucky Scoop</span>
Every so often, digging natural dirt, sand, gravel or clay turns up something gold.
</div>
<div class="sky-card" markdown="1">
**World Breaker**
<span class="sky-num">Dynamite</span>
Right-click to charge, then right-click or mine a block to blast the area around it.
</div>
<div class="sky-card" markdown="1">
**Leprechaun's Wand**
<span class="sky-num">Gifts of Gold</span>
Right-click another player to give them a random gold item. Long cooldown.
</div>
<div class="sky-card" markdown="1">
**Particle Accelerator**
<span class="sky-num">Gravitic Flux</span>
Right-click: a beam lifts hostile mobs into the air, then slams them down.
</div>
<div class="sky-card" markdown="1">
**Air Strike Switch**
<span class="sky-num">Air Strike</span>
Right-click to call lightning strikes on hostile mobs around the block you're looking at.
</div>
<div class="sky-card" markdown="1">
**Aspect of Envy**
<span class="sky-num">Envy</span>
Ores drop as if mined with high Fortune, but every block costs triple durability.
</div>
<div class="sky-card" markdown="1">
**Sand Smelter**
<span class="sky-num">Infernal Touch</span>
Blocks you mine sometimes drop already smelted, XP included.
</div>
<div class="sky-card" markdown="1">
**Glass Cutter**
<span class="sky-num">Glass Shatter</span>
Instantly mines glass and drops it.
</div>
<div class="sky-card" markdown="1">
**Concrete Mixer**
<span class="sky-num">Concrete Mixer</span>
Mined concrete powder drops as concrete.
</div>
<div class="sky-card" markdown="1">
**Wand of Storks**
<span class="sky-num">Baby Maker</span>
On your own island, right-click a passive mob to spawn a baby of it that never grows up.
</div>
</div>

### Helmets

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Thunder Helm**
<span class="sky-num">Element of Thunder</span>
Melee hits sometimes strike the target with lightning that ignores armour and slows it. Mobs under cover are safe.
</div>
<div class="sky-card" markdown="1">
**Tide Tunneler**
<span class="sky-num">Tideminer</span>
In water you get Haste, and it lingers for a few seconds after you climb out.
</div>
<div class="sky-card" markdown="1">
**Hallowed Helm**
<span class="sky-num">Haunting</span>
When you die, hostile mobs around you take damage.
</div>
<div class="sky-card" markdown="1">
**Bone Mask**
<span class="sky-num">Grim Visage</span>
A hostile mob that hits you in melee is weakened.
</div>
<div class="sky-card" markdown="1">
**Reaper's Remnant**
<span class="sky-num">Black Ward</span>
A hostile mob that hits you in melee is thrown back and stalled.
</div>
<div class="sky-card" markdown="1">
**Crown of the Shattered Queen**
<span class="sky-num">Safeguard</span>
Getting hit gives you a moment of Resistance.
</div>
<div class="sky-card" markdown="1">
**Abyssal Mask**
<span class="sky-num">Unmake</span>
Melee hits build charges; each charge adds true damage to your hits.
</div>
<div class="sky-card" markdown="1">
**Hubris**
<span class="sky-num">Eminence</span>
Killing a hostile mob gives you Strength.
</div>
<div class="sky-card" markdown="1">
**Hödur**
<span class="sky-num">Last Stand</span>
Night Vision at night. Dropping low on health sets you alight but fires you up.
</div>
<div class="sky-card" markdown="1">
**Ares**
<span class="sky-num">Bringer of War</span>
Melee hits deal extra true damage while you're on fire, blinded, darkened or slowed.
</div>
<div class="sky-card" markdown="1">
**Blossom Helm**
<span class="sky-num">Forest's Surprise</span>
Breaking natural leaves sometimes drops a bonus apple or a sapling of that tree.
</div>
<div class="sky-card" markdown="1">
**Kórŭs**
<span class="sky-num">Spartan</span>
Worn as your only armour piece: big armour, toughness and melee damage.
</div>
<div class="sky-card" markdown="1">
**Aspect of Greed**
<span class="sky-num">Greed</span>
Natural ores sometimes drop double, but you gain 25% less XP.
</div>
<div class="sky-card" markdown="1">
**Night Optics**
<span class="sky-num">Darkvision</span>
Night Vision: while sneaking, then also at night, then always.
</div>
<div class="sky-card" markdown="1">
**Super Snorkel**
<span class="sky-num">SCUBA</span>
Water Breathing: in bursts at first, then always.
</div>
<div class="sky-card" markdown="1">
**Valentine's Cap**
<span class="sky-num">Armor of Love</span>
Extra armour and armour toughness while worn.
</div>
</div>

### Chestplates

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Canopy Cuirasse**
<span class="sky-num">Heartwood Guard</span>
Standing on grass, moss or forest floor heals you, and hostile mobs near you are hurt when you're hit.
</div>
<div class="sky-card" markdown="1">
**Hallowed Mail**
<span class="sky-num">Arachnoproof</span>
You take less damage from spiders, cave spiders and silverfish.
</div>
<div class="sky-card" markdown="1">
**Headless Horseman's Chestplate**
<span class="sky-num">Headless Resolve</span>
At low health you get Resistance.
</div>
<div class="sky-card" markdown="1">
**Reaper's Robe**
<span class="sky-num">Toll Collector</span>
Killing a hostile mob pays you a few coins.
</div>
<div class="sky-card" markdown="1">
**Spirit Visage**
<span class="sky-num">Boundless Vitality</span>
You regenerate health faster.
</div>
<div class="sky-card" markdown="1">
**Frostfire Coat**
<span class="sky-num">Snowbind</span>
Getting hit slows the hostile mobs around you.
</div>
<div class="sky-card" markdown="1">
**Dead Man's Plate**
<span class="sky-num">Shipwrecker</span>
Moving builds momentum: more speed, then a heavy next hit.
</div>
<div class="sky-card" markdown="1">
**Atlas**
<span class="sky-num">Weight of the Sky</span>
Sneaking toughens you up but slows you. Stand up after 3 seconds of sneaking to release a shockwave.
</div>
<div class="sky-card" markdown="1">
**Blossom Chestplate**
<span class="sky-num">Petal Weave</span>
Taking damage sometimes wraps you in petals: Absorption I.
</div>
<div class="sky-card" markdown="1">
**Cryogenic Reactor**
<span class="sky-num">Cryogenic Freeze</span>
When a hit drops you low, heal and freeze yourself and nearby hostile mobs.
</div>
<div class="sky-card" markdown="1">
**Nano Plating**
<span class="sky-num">Nanotechnology</span>
When something hurts you, the nanomachines harden: Resistance I.
</div>
<div class="sky-card" markdown="1">
**Aspect of Pride**
<span class="sky-num">Pride</span>
More XP, but getting hit can blind you with Darkness.
</div>
<div class="sky-card" markdown="1">
**Valentine's Tunic**
<span class="sky-num">Armor of Love</span>
Extra armour and armour toughness while worn.
</div>
</div>

### Leggings

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Wind Greaves**
<span class="sky-num">Element of Wind</span>
Keep sprinting to build up Speed.
</div>
<div class="sky-card" markdown="1">
**Alpine Ascenders**
<span class="sky-num">Echo Stride</span>
High above your island, a fall that hurts gives you Jump Boost and Slow Falling.
</div>
<div class="sky-card" markdown="1">
**Hallowed Legs**
<span class="sky-num">Superior</span>
A little more speed, melee damage and health.
</div>
<div class="sky-card" markdown="1">
**Headless Horseman's Leggings**
<span class="sky-num">Phantom Gait</span>
You move faster.
</div>
<div class="sky-card" markdown="1">
**Reaper's Cuisses**
<span class="sky-num">Rigor</span>
Hostile mobs near you are slowed.
</div>
<div class="sky-card" markdown="1">
**Hades**
<span class="sky-num">Ferryman's Toll</span>
Sneak + right-click with a Gold Block to pay the ferryman. Your next fatal blow is cancelled.
</div>
<div class="sky-card" markdown="1">
**Blossom Leggings**
<span class="sky-num">Petal Stride</span>
While sprinting you move faster and leave a trail of petals.
</div>
<div class="sky-card" markdown="1">
**Valentine's Pants**
<span class="sky-num">Armor of Love</span>
Extra armour and armour toughness while worn.
</div>
</div>

### Boots

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Boots of Earth**
<span class="sky-num">Element of Earth</span>
A long fall sends out a shockwave that hurts mobs around you, and you take less fall damage.
</div>
<div class="sky-card" markdown="1">
**Sandy Sandals**
<span class="sky-num">Dune Step</span>
Walking on sand, or anywhere on a desert island, scorches nearby hostile mobs.
</div>
<div class="sky-card" markdown="1">
**Hallowed Boots**
<span class="sky-num">Spooked</span>
Getting hit gives you a burst of Speed.
</div>
<div class="sky-card" markdown="1">
**Headless Horseman's Boots**
<span class="sky-num">Hoofbeats</span>
You take less fall damage.
</div>
<div class="sky-card" markdown="1">
**Reaper's Rovers**
<span class="sky-num">Soul Step</span>
Killing a hostile mob gives you Speed.
</div>
<div class="sky-card" markdown="1">
**Hermes**
<span class="sky-num">Talaria</span>
Speed I. Sneak in mid-air to dash forward (sprinting) or leap up (not sprinting).
</div>
<div class="sky-card" markdown="1">
**Blossom Boots**
<span class="sky-num">Getaway</span>
Below 20% health you move faster.
</div>
<div class="sky-card" markdown="1">
**Antigravity Boots**
<span class="sky-num">Anti-Grav</span>
Slow Falling in the air. Jump with a diamond in your offhand for a levitation boost.
</div>
<div class="sky-card" markdown="1">
**Aspect of Sloth**
<span class="sky-num">Sloth</span>
More XP, but you're permanently slowed and weakened while you wear these.
</div>
<div class="sky-card" markdown="1">
**Bouncy Boots**
<span class="sky-num">Sproingy</span>
No fall damage: you bounce back up instead. Sneak to land normally.
</div>
<div class="sky-card" markdown="1">
**Valentine's Boots**
<span class="sky-num">Armor of Love</span>
Extra armour and armour toughness while worn.
</div>
</div>

### Elytra and offhand items

<div class="sky-gallery sky-gallery--wide" markdown>
<div class="sky-card" markdown="1">
**Funny Bone**
<span class="sky-num">Humerus</span>
Hitting a hostile mob launches it into the air.
</div>
<div class="sky-card" markdown="1">
**Edge of Night**
<span class="sky-num">Annul</span>
Charges over time; when full, the next hit you take is cancelled.
</div>
<div class="sky-card" markdown="1">
**Cryptbloom**
<span class="sky-num">Life From Death</span>
Kills give the players near the kill Regeneration.
</div>
<div class="sky-card" markdown="1">
**Boreas**
<span class="sky-num">Cruel Wind</span>
Starting a glide slows and weakens hostile mobs around you.
</div>
<div class="sky-card" markdown="1">
**Fang of Fenrir**
<span class="sky-num">Wolf's Hunger</span>
In your offhand, pulls dropped items toward you on your own island. Sneak to pause.
</div>
<div class="sky-card" markdown="1">
**Quantum Stopwatch**
<span class="sky-num">Chronobreak</span>
Right-click to warp back to where you were a few seconds ago.
</div>
<div class="sky-card" markdown="1">
**Cupid's Wings**
<span class="sky-num">Love in the Air</span>
Hearts trail behind you while you glide.
</div>
</div>
