---
icon: material/palette
---

<!-- Sources (OCG Skyblock repo): src/main/resources/look.yml, look/Look.java, look/LookCommand.java.
     The pack is built locally (tools/menuicons) and published here as downloads/ocg-skyblock-look-<sha1>.zip.
     Checked 2026-12-08.
     Visual rework 2026-12-14: the example menu is snippets/menus/spirit-main.html (scripts/render-menus.py),
     which already uses the Cloud Harbour art. -->

<div class="sky-hero sky-hero--photo" markdown>
<img src="/skyblock/assets/shots/getting-started/aetheria-aerial.webp" alt="Aetheria, the Skyblock spawn, from the air">
<div class="sky-hero__body" markdown>
<span class="sky-label">Getting started</span>

# The Cloud Harbour look

An optional look for the game's own screens, in the same sky blues as our menus.

</div>
</div>

<div class="sky-split sky-split--menu" markdown>
<div markdown>

--8<-- "menus/spirit-main.html"

</div>
<div markdown>

Our own menus already look like this. The look brings the same style to the rest of the game:

- sky-blue buttons, sliders and tabs
- cloud-white inventories, chests and other containers
- a navy hotbar, and sky-blue XP and jump bars
- our own loading screen with the OCG Skyblock logo
- restyled advancements and recipe book

</div>
</div>

It's a small extra resource pack that sits on top of the server pack. It only changes how
screens look. Nothing about gameplay changes, and players who skip it don't miss anything.

## Turning it on or off

The first time you join, after the server pack loads, a window asks whether you want the look.
Pick **Use the look** or **Keep vanilla**. Your answer is remembered.

| Command | What it does |
|---|---|
| `/look` | Ask the question again |
| `/look on` | Turn the look on |
| `/look off` | Go back to vanilla screens |

Your game reloads its textures for a few seconds when the look changes.

!!! tip "Nothing happens?"
    If `/look on` says your game turned the pack down, open the server list, select OCG,
    press **Edit**, set **Server Resource Packs** to **Enabled**, and rejoin.

## The title screen too

The server can only change what you see while you're connected. To get the look on the title
screen as well (a cloud sky with our staff plushies, the OCG Skyblock logo and our own splash
lines), install the pack yourself:

1. Download [the Cloud Harbour look](../downloads/ocg-skyblock-look-184e0e3d.zip) (about 700 KB).
2. In Minecraft, open **Options**, then **Resource Packs**, then **Open Pack Folder**.
3. Move the downloaded zip into that folder. Don't unzip it.
4. Back in Minecraft, move **OCG Skyblock: Cloud Harbour look** to the right-hand list and press **Done**.

The pack is made for the Minecraft version OCG Skyblock runs on. Installed this way it shows in
singleplayer and on other servers as well; take it out of the right-hand list to stop that.
