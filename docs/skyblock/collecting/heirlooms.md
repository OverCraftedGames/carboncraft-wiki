---
icon: material/sword-cross
title: Heirlooms
---

<!-- Sources (OCG Skyblock repo): docs/design/heirlooms.md, heirloom-conversion.md; live
     heirlooms.yml (heirlooms, costs.upgrade, costs.salvage, costs.pick, bound.blocked-commands),
     each heirloom's perk enchant in EcoEnchants/enchants (display-name, description), and the
     OCGCrates crates/*.yml heirloom rewards; checked 2026-12-14. Codex milestone rewards are empty
     on live, so not covered. -->

# Heirlooms

**Heirlooms** are named gear with their own enchants and a signature perk that nothing else
has. Each one comes in **three tiers**, and every tier makes it stronger:

| Tier | Look |
|---|---|
| T1 | diamond |
| T2 | netherite |
| T3 | netherite with its own custom model |

Gear with no diamond or netherite version (bows, tridents, shields, elytra and so on) keeps its
material, and its T3 gets the custom model.

Heirlooms come from crates, along with **Heirloom Fragments**, which you spend on upgrades.
Fragments stack, and you can trade them or sell them on the Auction House.

| Crate | Heirlooms it can give |
|---|---|
| Vote | fragments, T1 |
| Breeze | fragments, T1, T2 |
| Drizzle, Rainbow, Aurora | fragments, T1, T2, T3 |

A crate heirloom is picked at random from all of them. You'll get duplicates: salvage the spares.

## The Heirloom Bench

Type `/heirloom` to open the **Heirloom Bench**. It lists the heirlooms you're carrying.

- **Left-click** an heirloom to **upgrade** it to the next tier.
- **Right-click** it to **salvage** it for fragments.
- **Pick a T1** lets you spend **60 fragments** on a T1 heirloom of your choice.

Everything asks you to confirm first.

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

Taking heirlooms to T3 earns [join messages](join-messages.md#collection): **Heirloom Bearer**
at 1, then **Heirloom Keeper** (5), **Heirloom Warden** (10), **Legend Collector** (25),
**Living Legend** (50) and **Keeper of Every Heirloom** for all of them.

## At spawn

Heirlooms don't work at spawn: their enchants and perks switch off there and come back when you
leave.

## Every heirloom

There are **112 heirlooms**. Each perk gets stronger with every tier, and the item's lore shows
that tier's numbers.

### Swords and axes

| Heirloom | Perk | What it does |
|---|---|---|
| Flame Axe | Element of Flame | Right-click to toggle. While on, your hits set the target alight, deal extra damage and hurt mobs around it, but burn and hurt you too. |
| Aqua Blade | Element of Water | Dolphin's Grace while held. In water, right-click for a slash that ignores armour. |
| Vine's Vixen | Venomfang | Hitting a hostile mob withers it. |
| Boreal Breaker | Frostbite | Hitting a hostile mob slows it. |
| Executioner's Axe | Swing of Finality | Hitting a weakened hostile mob finishes it off. |
| Hallowed Steel | Transmission | Right-click to blink a few blocks forward. |
| Bloodthirster | Bloodsworn | Above 60% health you mine faster and your melee hits heal you. |
| Goredrinker | Thirsting Slash | Right-click to hurt every hostile mob around you. |
| Everfrost | Glaciate | Right-click to fire an ice beam that freezes and hurts hostile mobs. |
| B. F. Sword | Sizable Hecking Blade | Your melee hits deal a lot more damage. |
| Stormbreaker | Thunder Omen | Every few hits on a hostile mob calls lightning. Right-click to call a storm on hostile mobs around you. |
| Blossom Axe | Rainbow, First Strike | Breaking leaves can drop a flower or dye, and your first hit on a mob at full health deals extra damage. Also has Lumberjack. |
| Blossom Shard | Trembling Sprouts | Melee hits sometimes root a hostile mob in sprouting roots. |
| Cyber Samurai's Katana | Cyber Slash | Your first hit after drawing the katana also slashes hostile mobs around you. |
| Aspect of Gluttony | Gluttony | Mob drops multiplied and more XP from kills, but every hit drains your hunger. |
| Mood Setter | Romantic Atmosphere | Hits weaken and slow hostile mobs. |
| Relationship Carver | Bad Feelings | Each hit deals extra true damage. |

### Bows, tridents and shields

| Heirloom | Perk | What it does |
|---|---|---|
| Spirit Bow | Element of Spirit | Getting hit by a mob blasts the mobs around you away for a few seconds. |
| Shadow Aegis | Element of Shadow | In the dark, damage from mobs is reduced. |
| Haunted Pitchfork | Haunt | A trident that hits a hostile mob makes it glow. |
| Harbinger of Madness | Insidious Touch | An arrow that hits a hostile mob turns the mobs around it against it. |
| The Collector | Midas | Killing a hostile mob pays you coins. |
| Sunfire Aegis | Immolate | Blocking a hit sets the hostile mobs around you on fire. |
| Mortal Reminder | Sepsis | Arrows cut a hostile mob's healing and deal a little true damage. |
| Neptune | Tidal | Trident hits on hostile mobs slow them, pull you in and toughen you up. Costs 1 Lapis from your offhand. |
| Jupiter | Thundershock | Trident hits on hostile mobs call lightning, deal true damage and warp you to the target. Costs 1 Amethyst Shard from your offhand. |
| Corotrangul | Aquaveil | You don't take fire-tick damage, and trident hits blind and slow hostile mobs. |
| Svalinn | Sunward | Blocking a hostile mob's hit reflects damage, sets it alight and shields you. |
| Aspect of Lust | Lust | Every 3 seconds, players near you get buffs, but you take 50% more damage. |
| Aspect of Wrath | Wrath | Thrown trident hits send out a wave that hurts hostile mobs, but your regeneration is cut by 80%. |
| Smog Spear | Dust Storm | Trident hits blind hostile mobs. Uses 1 Coal from your offhand. |
| Cupid's Bow | Arrow of Attraction | Arrows home in on hostile mobs; hits weaken and slow them. |
| Rubber Shield of Protection | Rubber | Blocking a hostile mob's melee hit bounces it away. |

### Pickaxes, shovels, hoes and wands

| Heirloom | Perk | What it does |
|---|---|---|
| Stormcatcher Pickaxe | Static Charge | Mining an ore sometimes gives you Haste. Also has Veinminer. |
| Staff of Light | Element of Light | In a well-lit spot, right-click to call down an explosion of light around you after a short delay. |
| Stalbreaker | Dripdoubler | Mining an ore has a chance to double its drops. |
| Pasture Piercer | Verdant Touch | Right-click to ripen the crops around you. |
| Treasure Trowel | Sand Sifter | Digging sand, gravel, clay or dirt sometimes turns up a small treasure. |
| Goo Grabber | Slime Line | Some catches come up with slime as well. |
| Grave Digger | Grave Strike | Every few hits slows the hostile mob you strike. |
| The Reaper's Scythe | Soul Harvest | Killing a hostile mob that isn't undead heals you. |
| Hallowed Breaker | Bone Dust | Mining stone or ore sometimes turns up bone meal. |
| Touch of Death | Rebirth | Hits can kill a hostile mob outright, and crops you harvest drop more. |
| Malignance | Hatefog | Right-click to fill the air around you with a fog that blinds, poisons and slows hostile mobs. |
| Sapphire Scepter | Rimefrost | Right-click to freeze every hostile mob around you. |
| Hekate | Shadow Magic | Right-click to hurt and blind every hostile mob around you. The wand never wears down. |
| Hephaestus | Heart of the Forge | Extra block reach and Fire Resistance. Right-click to vein-mine obsidian for a while. |
| Leprechaun's Shovel | Lucky Scoop | Every so often, digging natural dirt, sand, gravel or clay turns up something gold. |
| World Breaker | Dynamite | Right-click to charge, then right-click or mine a block to blast the area around it. |
| Leprechaun's Wand | Gifts of Gold | Right-click another player to give them a random gold item. Long cooldown. |
| Particle Accelerator | Gravitic Flux | Right-click: a beam lifts hostile mobs into the air, then slams them down. |
| Air Strike Switch | Air Strike | Right-click to call lightning strikes on hostile mobs around the block you're looking at. |
| Aspect of Envy | Envy | Ores drop as if mined with high Fortune, but every block costs triple durability. |
| Sand Smelter | Infernal Touch | Blocks you mine sometimes drop already smelted, XP included. |
| Glass Cutter | Glass Shatter | Instantly mines glass and drops it. |
| Concrete Mixer | Concrete Mixer | Mined concrete powder drops as concrete. |
| Wand of Storks | Baby Maker | On your own island, right-click a passive mob to spawn a baby of it that never grows up. |

### Helmets

| Heirloom | Perk | What it does |
|---|---|---|
| Thunder Helm | Element of Thunder | Melee hits sometimes strike the target with lightning that ignores armour and slows it. Mobs under cover are safe. |
| Tide Tunneler | Tideminer | In water you get Haste, and it lingers for a few seconds after you climb out. |
| Hallowed Helm | Haunting | When you die, hostile mobs around you take damage. |
| Bone Mask | Grim Visage | A hostile mob that hits you in melee is weakened. |
| Reaper's Remnant | Black Ward | A hostile mob that hits you in melee is thrown back and stalled. |
| Crown of the Shattered Queen | Safeguard | Getting hit gives you a moment of Resistance. |
| Abyssal Mask | Unmake | Melee hits build charges; each charge adds true damage to your hits. |
| Hubris | Eminence | Killing a hostile mob gives you Strength. |
| Hödur | Last Stand | Night Vision at night. Dropping low on health sets you alight but fires you up. |
| Ares | Bringer of War | Melee hits deal extra true damage while you're on fire, blinded, darkened or slowed. |
| Blossom Helm | Forest's Surprise | Breaking natural leaves sometimes drops a bonus apple or a sapling of that tree. |
| Kórŭs | Spartan | Worn as your only armour piece: big armour, toughness and melee damage. |
| Aspect of Greed | Greed | Natural ores sometimes drop double, but you gain 25% less XP. |
| Night Optics | Darkvision | Night Vision: while sneaking, then also at night, then always. |
| Super Snorkel | SCUBA | Water Breathing: in bursts at first, then always. |
| Valentine's Cap | Armor of Love | Extra armour and armour toughness while worn. |

### Chestplates

| Heirloom | Perk | What it does |
|---|---|---|
| Canopy Cuirasse | Heartwood Guard | Standing on grass, moss or forest floor heals you, and hostile mobs near you are hurt when you're hit. |
| Hallowed Mail | Arachnoproof | You take less damage from spiders, cave spiders and silverfish. |
| Headless Horseman's Chestplate | Headless Resolve | At low health you get Resistance. |
| Reaper's Robe | Toll Collector | Killing a hostile mob pays you a few coins. |
| Spirit Visage | Boundless Vitality | You regenerate health faster. |
| Frostfire Coat | Snowbind | Getting hit slows the hostile mobs around you. |
| Dead Man's Plate | Shipwrecker | Moving builds momentum: more speed, then a heavy next hit. |
| Atlas | Weight of the Sky | Sneaking toughens you up but slows you. Stand up after 3 seconds of sneaking to release a shockwave. |
| Blossom Chestplate | Petal Weave | Taking damage sometimes wraps you in petals: Absorption I. |
| Cryogenic Reactor | Cryogenic Freeze | When a hit drops you low, heal and freeze yourself and nearby hostile mobs. |
| Nano Plating | Nanotechnology | When something hurts you, the nanomachines harden: Resistance I. |
| Aspect of Pride | Pride | More XP, but getting hit can blind you with Darkness. |
| Valentine's Tunic | Armor of Love | Extra armour and armour toughness while worn. |

### Leggings

| Heirloom | Perk | What it does |
|---|---|---|
| Wind Greaves | Element of Wind | Keep sprinting to build up Speed. |
| Alpine Ascenders | Echo Stride | High above your island, a fall that hurts gives you Jump Boost and Slow Falling. |
| Hallowed Legs | Superior | A little more speed, melee damage and health. |
| Headless Horseman's Leggings | Phantom Gait | You move faster. |
| Reaper's Cuisses | Rigor | Hostile mobs near you are slowed. |
| Hades | Ferryman's Toll | Sneak + right-click with a Gold Block to pay the ferryman. Your next fatal blow is cancelled. |
| Blossom Leggings | Petal Stride | While sprinting you move faster and leave a trail of petals. |
| Valentine's Pants | Armor of Love | Extra armour and armour toughness while worn. |

### Boots

| Heirloom | Perk | What it does |
|---|---|---|
| Boots of Earth | Element of Earth | A long fall sends out a shockwave that hurts mobs around you, and you take less fall damage. |
| Sandy Sandals | Dune Step | Walking on sand, or anywhere on a desert island, scorches nearby hostile mobs. |
| Hallowed Boots | Spooked | Getting hit gives you a burst of Speed. |
| Headless Horseman's Boots | Hoofbeats | You take less fall damage. |
| Reaper's Rovers | Soul Step | Killing a hostile mob gives you Speed. |
| Hermes | Talaria | Speed I. Sneak in mid-air to dash forward (sprinting) or leap up (not sprinting). |
| Blossom Boots | Getaway | Below 20% health you move faster. |
| Antigravity Boots | Anti-Grav | Slow Falling in the air. Jump with a diamond in your offhand for a levitation boost. |
| Aspect of Sloth | Sloth | More XP, but you're permanently slowed and weakened while you wear these. |
| Bouncy Boots | Sproingy | No fall damage: you bounce back up instead. Sneak to land normally. |
| Valentine's Boots | Armor of Love | Extra armour and armour toughness while worn. |

### Elytra and offhand items

| Heirloom | Perk | What it does |
|---|---|---|
| Funny Bone | Humerus | Hitting a hostile mob launches it into the air. |
| Edge of Night | Annul | Charges over time; when full, the next hit you take is cancelled. |
| Cryptbloom | Life From Death | Kills give the players near the kill Regeneration. |
| Boreas | Cruel Wind | Starting a glide slows and weakens hostile mobs around you. |
| Fang of Fenrir | Wolf's Hunger | In your offhand, pulls dropped items toward you on your own island. Sneak to pause. |
| Quantum Stopwatch | Chronobreak | Right-click to warp back to where you were a few seconds ago. |
| Cupid's Wings | Love in the Air | Hearts trail behind you while you glide. |
