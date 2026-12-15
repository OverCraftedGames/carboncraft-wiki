---
icon: material/cash-multiple
---

<!-- Sources (OCG Skyblock repo): prices.yml (base prices, buy >= 3x sell, flex settings,
     auto-pricing), sell-wands.yml, menus/shop.yml, messages.yml (shop, sell, wand),
     config.yml shop.income-caps, prestige.yml (income-cap perk);
     code: shop/SellCommand, shop/menu/ShopMenus, shop/IncomeCaps, wand/SellWands, wand/WeeklyWands.
     Checked 2026-12-06; checked against live 2026-12-12.
     Visual rework 2026-12-14: hero is the Merchant Marlow guide skin (assets/guides/shop.webp);
     shop menu is snippets/menus/shop.html from scripts/render-menus.py; category icons from
     assets/menus/icons/. -->

<div class="sky-hero sky-hero--portrait" markdown>
<img class="sky-hero__art" src="/skyblock/assets/guides/shop.webp" alt="Merchant Marlow, the shop guide at spawn">
<div class="sky-hero__body" markdown>
<span class="sky-label">Getting started</span>

# Coins & selling

**Coins** are Skyblock's money. Earn them by selling what your island makes, and spend them in
the shop, on [island upgrades](your-island.md#island-upgrades) and with other players.

</div>
</div>

<div class="sky-gallery sky-gallery--pair" markdown>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_coins.png" alt="">
**Coins**
Skyblock only. Big amounts are shortened: 1.2k, 3.4M and so on.
</div>
<div class="sky-card" markdown="1">
<img class="sky-icon" src="/skyblock/assets/menus/icons/ocg_network__menu_credits.png" alt="">
**Credits**
The network currency, the same balance on every OCG server.
</div>
</div>

## The shop

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/shop.html"

</div>
<div markdown>

`/shop` opens the shop from anywhere. It has 12 categories, and you can open one directly with
`/shop <category>`, for example `/shop crops` or `/shop minion-supplies`.

Each item shows its buy price (each and per 64) and its sell price right now. A purchase only
goes through if it all fits in your inventory.

</div>
</div>

| Click | Does |
|---|---|
| ++left-button++ | Buy 1 |
| ++shift++ + ++left-button++ | Choose how many: 1, 8, 16, 32, 64 or a custom amount (up to 2,304) |
| ++right-button++ | Sell 1 |
| ++shift++ + ++right-button++ | Sell every one you're carrying |

The 12 categories: Stone and Earth · Ores and Minerals · Crops · Wood and Plants · Animal
Products · Mob Drops · Fishing · Nether and End · Sky Front Finds · Building Blocks · Tools and
Gear · Minion Supplies.

Buying always costs at least three times the sell price. **Tools and Gear** and **Minion Supplies**
can only be bought, and **Sky Front Finds**, many mob drops, meats and fish can only be sold.

## Selling

| Command | Sells |
|---|---|
| `/sell hand` | The stack in your hand |
| `/sell all` | Everything sellable in your inventory and hotbar (not armour you're wearing or your off hand) |
| `/worth` | Sells nothing: shows what the item in your hand is worth |
| `/sell limit` | Sells nothing: shows how much you and your island have earned from selling today |

!!! warning "No confirmation"
    `/sell all` doesn't ask first, so check what you're carrying.

Hover over the chat message to see what each item sold for.

### Things with no listed price

If every ingredient of an item can be sold, the item sells for what its ingredients are
worth: an iron block sells for nine iron ingots. Smelted items are worth 10% more than what
went in. Tools and armour never get a price this way.

A few plain things the sky collector catches (experience bottles, breeze rods, oxidized copper,
echo shards and trial keys) sell in the **Sky Front Finds** category. Everything else from
[Sky Fronts](../sky-fronts/index.md) and [settlers](../settlers/index.md) can't be sold to the
shop, but you can trade it with other players.

### Sell prices move

<div class="sky-stats" markdown>
<div markdown>**−40%** lowest sell price</div>
<div markdown>**−50%** for bulk items</div>
<div markdown>**6 h** to recover half</div>
</div>

The more of an item the whole server sells, the lower its sell price goes, down to **40% below
normal** (50% for cobblestone, mob drops, cactus, bamboo and kelp). Prices recover on their
own, by half every 6 hours. The shop shows when a price is falling or recovering. Buy prices
never move.

!!! tip "Sell a mix"
    It pays to sell a mix of things rather than one item in bulk.

### Daily selling caps

There's a limit on how much selling pays in full each day:

<div class="sky-stats" markdown>
<div markdown>**50,000** coins a day for you</div>
<div markdown>**150,000** for your island (all members together)</div>
<div markdown>**25%** pay after a cap</div>
<div markdown>**00:00** UTC reset</div>
</div>

Once you or your island pass a cap, you can still sell, but everything pays **25%** of its
price until the day resets at **00:00 UTC**. A sale that crosses the cap pays in full up to
it. Every way of selling counts: the shop, `/sell` and sell wands.

You get a message the first time a sale pays less each day, and `/sell limit` shows how much
you and your island have earned and when the day resets. Each prestige level raises both
caps by 20%.

## Sell wands

A sell wand sells a whole container in one click, at a better price. Right-click a **chest,
trapped chest, barrel, shulker box** or a [**minion**](../minions/index.md) while holding it,
and everything sellable inside is sold at the current price times the wand's multiplier.

- A click that sells something uses one use. A click that sells nothing is free.
- The wand breaks when its uses run out. Wands never expire, and you can trade them.
- You need access to that island's chests (or the Minions permission, for a minion).

| Where from | Multiplier | Uses |
|---|---|---|
| [Credits store](../store/credits-store.md#sell-wands) | 1.25× / 1.5× / 2× | 15 / 15 / 10 |
| Crates | 1.25× / 1.5× / 2× | 10 / 10 / 5 |
| OCG+ weekly wand | 1.5× | 5, 10 or 20 by tier |

### The OCG+ weekly wand

With OCG+, claim a 1.5× sell wand once a week with `/weeklywand`: 5 uses on Charged, 10 on
Overcharged and 20 on Supercharged. The week resets on Monday at 00:00 UTC, and unclaimed
weeks don't stack, so claim it every week. You'll get a reminder when you join if you
haven't.
