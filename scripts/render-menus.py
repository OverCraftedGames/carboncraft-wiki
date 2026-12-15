"""Draws OCG Skyblock's menus for the wiki, from the live configs and the Cloud Harbour pack art.

Each preview in scripts/menus.yml becomes snippets/menus/<id>.html: the menu's real background
picture, its title and every icon in its slot, with the hover box (name and lore) shown on hover
or focus. Pages pull them in with  --8<-- "menus/<id>.html".  Titles, icons, names and lore come
from the plugin's menus/*.yml as they are on the server; menus.yml only picks the example state
(the spirit's name, its stage, which forms it has, ...) so placeholders read naturally.

Icons: item-model icons come from the ItemsAdder pack (ocg_network); vanilla materials are drawn
from the client jar (flat items as they are, full blocks as a small isometric cube).

usage: py scripts/render-menus.py <server plugins folder> <client jar>
  e.g. py scripts/render-menus.py "E:/OverCrafted Games/OCG Network/Skyblock Server/server-files/plugins" \
         "%APPDATA%/PrismLauncher/libraries/com/mojang/minecraft/26.3/minecraft-26.3-client.jar"
Re-run it whenever a menu changes, and commit snippets/menus and docs/skyblock/assets/menus.
"""
import html, io, json, os, re, shutil, sys, zipfile

import yaml
from PIL import Image

WIKI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNIPPETS = os.path.join(WIKI, "snippets", "menus")
ASSETS = os.path.join(WIKI, "docs", "skyblock", "assets", "menus")
ICONS = os.path.join(ASSETS, "icons")
URL = "/skyblock/assets/menus"

# Cloud Harbour background geometry (OCG Skyblock tools/menuicons/src/menu_backgrounds.py): the chest
# panel sits MX, MT into the picture; slot frames at (7 + 18c, 17 + 18r) in the panel, the item 1 px in.
MX, MT = 36, 18
TITLE_X, TITLE_Y = MX + 8, MT + 6

COLORS = {
    "black": "#000000", "dark_blue": "#0000aa", "dark_green": "#00aa00", "dark_aqua": "#00aaaa",
    "dark_red": "#aa0000", "dark_purple": "#aa00aa", "gold": "#ffaa00", "gray": "#aaaaaa",
    "grey": "#aaaaaa", "dark_gray": "#555555", "dark_grey": "#555555", "blue": "#5555ff",
    "green": "#55ff55", "aqua": "#55ffff", "red": "#ff5555", "light_purple": "#ff55ff",
    "yellow": "#ffff55", "white": "#ffffff",
}
DECOS = {"bold": "b", "b": "b", "italic": "i", "i": "i", "em": "i", "underlined": "u", "u": "u",
         "strikethrough": "s", "st": "s", "obfuscated": "o", "obf": "o"}

warnings = []


# ---- MiniMessage to HTML ------------------------------------------------------------------------

def _hex(c):
    c = c.strip()
    if c.startswith("#"):
        return c.lower()
    return COLORS.get(c.lower())


def _lerp(a, b, t):
    a, b = int(a[1:], 16), int(b[1:], 16)
    out = 0
    for sh in (16, 8, 0):
        x, y = (a >> sh) & 255, (b >> sh) & 255
        out |= round(x + (y - x) * t) << sh
    return "#%06x" % out


def minimessage(text, default="#ffffff"):
    """A small MiniMessage renderer: colours, hex, gradients, decorations, reset. Enough for menus."""
    stack = []          # (tag, value)
    chars = []          # (char, colour, decos, gradient id)
    grads = {}          # id -> [stops, count]
    pos = 0
    for m in re.finditer(r"<(/?)([a-zA-Z_#!][^<>]*)>|([^<]+|<)", text):
        if m.group(3) is not None:
            col, decos, gid = default, set(), None
            for tag, val, *_ in stack:
                if tag == "color":
                    col, gid = val, None
                elif tag == "gradient":
                    gid = val
                elif tag == "deco":
                    decos.add(val)
                elif tag == "nodeco":
                    decos.discard(val)
            for ch in m.group(3):
                chars.append((ch, col, frozenset(decos), gid))
                if gid is not None:
                    grads[gid][1] += 1
            continue
        closing, body = m.group(1) == "/", m.group(2)
        name = body.split(":", 1)[0].lower()
        if closing:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][2 if len(stack[i]) > 2 else 0] == name or stack[i][0] == name:
                    del stack[i:]
                    break
            continue
        if name == "reset":
            stack.clear()
        elif name in ("color", "colour", "c") and ":" in body:
            stack.append(("color", _hex(body.split(":", 1)[1]) or default, name))
        elif _hex(body) and ":" not in body:
            stack.append(("color", _hex(body), name))
        elif name == "gradient":
            stops = [_hex(s) for s in body.split(":")[1:] if _hex(s)] or [default, default]
            if len(stops) == 1:
                stops.append(stops[0])
            gid = len(grads)
            grads[gid] = [stops, 0]
            stack.append(("gradient", gid, name))
        elif name in DECOS:
            stack.append(("deco", DECOS[name], name))
        elif name.startswith("!") and name[1:] in DECOS:
            stack.append(("nodeco", DECOS[name[1:]], name))
        elif name in ("font", "shadow", "hover", "click", "insertion", "rainbow", "transition", "lang", "key"):
            stack.append(("ignore", None, name))
        else:
            # not a tag we know: an unfilled placeholder, most likely; show it so it gets noticed
            warnings.append("unknown tag or placeholder <%s> in %r" % (body, text))
            for ch in m.group(0):
                chars.append((ch, default, frozenset(), None))
    # colour gradient characters
    seen = {}
    out, run, run_key = [], "", None
    for ch, col, decos, gid in chars:
        if gid is not None:
            stops, n = grads[gid]
            i = seen.get(gid, 0)
            seen[gid] = i + 1
            t = i / max(1, n - 1)
            seg = min(len(stops) - 2, int(t * (len(stops) - 1)))
            col = _lerp(stops[seg], stops[seg + 1], t * (len(stops) - 1) - seg)
        key = (col, decos)
        if key != run_key and run:
            out.append(_span(run, *run_key))
            run = ""
        run_key = key
        run += ch
    if run:
        out.append(_span(run, *run_key))
    return "".join(out)


def _span(text, col, decos):
    style = ["color:%s" % col]
    if "b" in decos:
        style.append("font-weight:700")
    if "i" in decos:
        style.append("font-style:italic")
    lines = [d for d, k in (("underline", "u"), ("line-through", "s")) if k in decos]
    if lines:
        style.append("text-decoration:" + " ".join(lines))
    return '<span style="%s">%s</span>' % (";".join(style), html.escape(text))


def plain(text):
    return re.sub(r"<[^<>]+>", "", text)


def fill(text, vars_):
    def rep(m):
        k = m.group(1)
        return str(vars_[k]) if k in vars_ else m.group(0)
    return re.sub(r"<([a-z0-9_-]+)>", rep, text)


# ---- icons ----------------------------------------------------------------------------------------

class Pack:
    """Looks up item textures in the ItemsAdder pack and the client jar."""

    def __init__(self, plugins, jar):
        self.ia = os.path.join(plugins, "ItemsAdder", "contents")
        self.jar = zipfile.ZipFile(jar)
        self.names = set(self.jar.namelist())
        self.done = {}

    def _read(self, ns, kind, path):
        """kind/path.json or .png under namespace ns, from the pack contents or the jar."""
        if ns == "minecraft":
            name = "assets/minecraft/%s/%s" % (kind, path)
            return self.jar.read(name) if name in self.names else None
        for root in os.listdir(self.ia):
            p = os.path.join(self.ia, root, "resourcepack", ns, kind, path)
            if os.path.isfile(p):
                return open(p, "rb").read()
        return None

    @staticmethod
    def _split(rl):
        ns, _, path = rl.partition(":") if ":" in rl else ("minecraft", "", rl)
        return ns, path

    def _texture(self, rl):
        ns, path = self._split(rl)
        data = self._read(ns, "textures", path + ".png")
        if data is None:
            return None
        im = Image.open(io.BytesIO(data)).convert("RGBA")
        if im.height > im.width:      # animated strip: first frame
            im = im.crop((0, 0, im.width, im.width))
        return im

    def _model(self, rl):
        """Walks a model's parents; returns (textures, kind) with kind 'flat', 'cube' or None."""
        textures, kind = {}, None
        seen = 0
        while rl and seen < 12:
            seen += 1
            ns, path = self._split(rl)
            if ns == "minecraft" and path in ("builtin/generated", "item/generated", "item/handheld"):
                kind = kind or "flat"
            if ns == "minecraft" and path.startswith("block/cube"):
                kind = kind or "cube"
            data = self._read(ns, "models", path + ".json")
            if data is None:
                break
            m = json.loads(data)
            for k, v in (m.get("textures") or {}).items():
                textures.setdefault(k, v)
            rl = m.get("parent")
        return textures, kind

    def _resolve_tex(self, textures, key):
        v = textures.get(key)
        for _ in range(6):
            if isinstance(v, str) and v.startswith("#"):
                v = textures.get(v[1:])
        return v

    def _first_model(self, node):
        if isinstance(node, dict):
            if node.get("type", "").endswith("model") and isinstance(node.get("model"), str):
                return node["model"]
            for k in ("model", "fallback", "on_false", "on_true", "cases", "entries", "base"):
                if k in node:
                    r = self._first_model(node[k])
                    if r:
                        return r
            for v in node.values():
                r = self._first_model(v)
                if r:
                    return r
        if isinstance(node, list):
            for v in node:
                r = self._first_model(v)
                if r:
                    return r
        return None

    def icon(self, item_model=None, material=None):
        """Saves the icon PNG and returns its file name, or None."""
        rl = item_model or ("minecraft:" + material.lower() if material else None)
        if not rl:
            return None
        if rl in self.done:
            return self.done[rl]
        ns, path = self._split(rl)
        name = ("%s__%s" % (ns, path)).replace("/", "_").replace(":", "_") + ".png"
        im = None
        data = self._read(ns, "items", path + ".json")
        model = self._first_model(json.loads(data)) if data else None
        if model:
            textures, kind = self._model(model)
            if kind == "cube" or (kind is None and ("all" in textures or "side" in textures)):
                im = self._cube(textures)
            else:
                layers = [self._resolve_tex(textures, "layer%d" % i) for i in range(3)]
                layers = [self._texture(t) for t in layers if t]
                layers = [l for l in layers if l]
                if layers:
                    im = layers[0].copy()
                    for l in layers[1:]:
                        im.alpha_composite(l.resize(im.size, Image.NEAREST))
        if im is None:
            # blocks with their own shapes (beacon, chests, beds): fall back to a texture of the name
            im = self._texture("%s:item/%s" % (ns, path)) or self._texture("%s:block/%s" % (ns, path))
        if im is None and ns == "minecraft":
            im = self._special(path)
        if im is None:
            warnings.append("no icon for %s" % rl)
            self.done[rl] = None
            return None
        os.makedirs(ICONS, exist_ok=True)
        im.save(os.path.join(ICONS, name))
        self.done[rl] = name
        return name

    def _special(self, path):
        """Items the game draws from entity textures: player heads, shields, beds."""
        def ent(p):
            data = self._read("minecraft", "textures", "entity/" + p + ".png")
            return Image.open(io.BytesIO(data)).convert("RGBA") if data else None
        out = Image.new("RGBA", (16, 16))
        if path == "player_head":
            skin = ent("player/wide/steve")
            if skin:
                face = skin.crop((8, 8, 16, 16))
                face.alpha_composite(skin.crop((40, 8, 48, 16)))
                out.paste(face.resize((12, 12), Image.NEAREST), (2, 2))
                return out
        if path == "shield":
            tex = ent("shield/base") or ent("shield_base_nopattern")
            if tex:
                k = tex.width // 64
                front = tex.crop((1 * k, 1 * k, 13 * k, 23 * k)).resize((9, 16), Image.NEAREST)
                out.paste(front, (3, 0))
                return out
        if path.endswith("_bed"):
            # 26.x draws beds from block textures: the head and foot tops, side by side
            head, foot = self._texture("minecraft:block/%s_head_up" % path), self._texture("minecraft:block/%s_foot_up" % path)
            if head and foot:
                bed = Image.new("RGBA", (32, 16))
                bed.paste(head.rotate(90, expand=True), (0, 0)); bed.paste(foot.rotate(90, expand=True), (16, 0))
                out.paste(bed.resize((16, 8), Image.NEAREST), (0, 4))
                return out
        return None

    def _cube(self, textures):
        def tex(*keys):
            for k in keys:
                t = self._resolve_tex(textures, k)
                if t:
                    img = self._texture(t)
                    if img:
                        return img.resize((16, 16), Image.NEAREST)
            return None
        top = tex("up", "top", "end", "all", "side")
        left = tex("north", "front", "side", "all")
        right = tex("east", "side", "all")
        if not (top and left and right):
            return None
        out = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
        po, pt, pl, pr = out.load(), top.load(), left.load(), right.load()

        def shade(c, f):
            return (round(c[0] * f), round(c[1] * f), round(c[2] * f), c[3])
        for y in range(32):
            for x in range(32):
                fx, fy = x + 0.5, y + 0.5
                u, v = (fx / 16 - (fy - 8) / 8) / 2, (fx / 16 + (fy - 8) / 8) / 2
                if 0 <= u < 1 and 0 <= v < 1:       # top rhombus (0,8) (16,0) (32,8) (16,16)
                    po[x, y] = pt[int(u * 16), int(v * 16)]
                    continue
                if fx < 16:
                    u, v = fx / 16, (fy - 8 - fx / 2) / 16
                    if 0 <= v < 1:
                        po[x, y] = shade(pl[min(15, int(u * 16)), int(v * 16)], 0.8)
                else:
                    u, v = (fx - 16) / 16, (fy - 16 + (fx - 16) / 2) / 16
                    if 0 <= v < 1:
                        po[x, y] = shade(pr[min(15, int(u * 16)), int(v * 16)], 0.62)
        return out


# ---- spirit data for dynamic pages ----------------------------------------------------------------

def pct(x):
    s = ("%.1f" % (x * 100)).rstrip("0").rstrip(".")
    return s


class Spirit:
    def __init__(self, plugin):
        self.cfg = yaml.safe_load(open(os.path.join(plugin, "spirit.yml"), encoding="utf-8"))
        self.bl = yaml.safe_load(open(os.path.join(plugin, "spirit-blessings.yml"), encoding="utf-8"))

    def form(self, fid):
        aff = self.cfg.get("affinities", {})
        spec = self.cfg.get("special-forms", {})
        f = aff.get(fid) or spec.get(fid) or {}
        lines = []
        for perk, amount in (self.bl.get("form-perks", {}).get(fid) or {}).items():
            t = self.bl.get("perk-text", {}).get(perk)
            if t:
                lines.append(t.replace("<percent>", pct(amount)).replace("<levels>", str(amount)))
        return {"form": f.get("name", fid), "blessing": f.get("name", fid), "hint": f.get("hint", ""),
                "points": f.get("unlock-points", ""), "_lines": lines}

    def _perk_line(self, perk, amount):
        t = self.bl.get("perk-text", {}).get(perk)
        return t.replace("<percent>", pct(amount)).replace("<levels>", str(amount)) if t else None

    def stage(self, sid):
        """A stage's name, warmth and blessing lines: its flourishes, then its perks."""
        s = self.cfg.get("stages", {}).get(sid, {})
        lines = [f["text"] for f in (self.bl.get("flourishes") or {}).values()
                 if f.get("from") == sid and f.get("text")]
        for perk, p in (self.bl.get("stage-perks") or {}).items():
            if p.get("from") == sid:
                lines.append(self._perk_line(perk, p.get("amount", 0)))
        return {"blessing": s.get("name", sid), "stage_warmth": "{:,}".format(s.get("warmth", 0)),
                "_lines": [l for l in lines if l]}

    def island(self, stage, forms):
        """Every perk an island at this stage with these forms has, added up."""
        order = list(self.cfg.get("stages", {}))
        upto = order[: order.index(stage) + 1] if stage in order else order
        total = {}
        for perk, p in (self.bl.get("stage-perks") or {}).items():
            if p.get("from") in upto:
                total[perk] = total.get(perk, 0) + p.get("amount", 0)
        for fid in forms:
            for perk, amount in (self.bl.get("form-perks", {}).get(fid) or {}).items():
                total[perk] = total.get(perk, 0) + amount
        return [l for l in (self._perk_line(k, v) for k, v in total.items()) if l]


# ---- menus ----------------------------------------------------------------------------------------

def bar(cfg, percent):
    pb = cfg.get("progress-bar") or {"length": 20, "filled": "<green>|", "empty": "<dark_gray>|"}
    n = int(pb.get("length", 20))
    k = round(n * float(percent) / 100)
    return pb["filled"] * k + pb["empty"] * (n - k)


def expand_lore(lore, vars_):
    out = []
    for line in lore or []:
        if line.strip() == "<lines>":
            out.extend(vars_.get("_lines") or [vars_.get("_none", "<dark_gray>Nothing yet.")])
        else:
            out.append(line)
    return out


def slot_html(pack, item, vars_, slot, form_icon, rows):
    material = item.get("material", "stone")
    item_model = item.get("item-model")
    if material == "{form-icon}":
        material = vars_.get("_icon") or form_icon
    icon = pack.icon(item_model, material) if item_model else pack.icon(None, material)
    if icon is None and item_model:
        icon = pack.icon(None, material)
    col, row = slot % 9, slot // 9
    x, y = MX + 7 + 18 * col + 1, MT + 17 + 18 * row + 1
    name = minimessage(fill(item.get("name", ""), vars_))
    # a placeholder can stand for several lines (a cost list, the top voters): split them
    lines = [sub for l in expand_lore(item.get("lore"), vars_) for sub in fill(l, vars_).split("\n")]
    lore = [minimessage(l, default="#aa00aa") if l else "&nbsp;" for l in lines]
    tip = ""
    if plain(fill(item.get("name", ""), vars_)).strip():
        tip = '<span class="sky-menu__tip"><span class="n">%s</span>%s</span>' % (
            name, "".join("<span>%s</span><br>" % l for l in lore))
    cls = ["sky-menu__slot"]
    if item.get("glint"):
        cls.append("is-glint")
    if col >= 5:
        cls.append("tip-left")
    alt = html.escape(plain(fill(item.get("name", ""), vars_)).strip() or " ")
    img = '<img src="%s/icons/%s" alt="%s" loading="lazy">' % (URL, icon, alt) if icon else ""
    focus = ' tabindex="0"' if tip else ""
    return '<span class="%s" style="--x:%d;--y:%d"%s>%s%s</span>' % (
        " ".join(cls), x, y, focus, img, tip)


def render(pack, spirit, plugin, pid, spec):
    cfg = yaml.safe_load(open(os.path.join(plugin, "menus", spec["file"]), encoding="utf-8"))
    view = cfg[spec["view"]] if spec.get("view") else cfg
    rows = int(spec.get("rows") or view.get("rows", 3))
    vars_ = dict(spec.get("vars") or {})
    if "percent" in vars_ and "progress" not in vars_:
        vars_["progress"] = bar(cfg, vars_["percent"])
    form_icon = spec.get("form-icon") or cfg.get("wisp-icon")
    vars_["_none"] = view.get("none-line", "<dark_gray>Nothing yet.")
    if "lines" in spec:
        vars_["_lines"] = spec["lines"]
    if "island" in spec:
        vars_["_lines"] = spirit.island(spec["island"]["stage"], spec["island"].get("forms", []))

    taken = {}
    for key, item in (view.get("items") or {}).items():
        if key in (spec.get("hide") or []) or not isinstance(item, dict) or "slot" not in item:
            continue
        if int(item["slot"]) >= 0 and ("material" in item or "item-model" in item):
            taken[int(item["slot"])] = (item, vars_)
    # auto: every icon directly in the view that has its own slot (menus without an items: list)
    if spec.get("auto"):
        for key, item in view.items():
            if key in (spec.get("hide") or []) or key == "filler" or not isinstance(item, dict):
                continue
            if "slot" in item and ("material" in item or "item-model" in item) and int(item["slot"]) >= 0:
                taken[int(item["slot"])] = (item, vars_)
    # guide: a spawn guide's menu, its header and tips from guides.yml
    if spec.get("guide"):
        g = yaml.safe_load(open(os.path.join(plugin, "guides.yml"), encoding="utf-8"))["guides"][spec["guide"]]
        vars_.update(name=g.get("name", ""), command=g.get("command", ""))
        taken[int(view["header"]["slot"])] = (g["header"], vars_)
        for sl, tip in zip(view["tips"]["slots"], g.get("tips") or []):
            taken[int(sl)] = (tip, vars_)
    # place: templated icons (a state of a node, a listed entry), each in a slot with its own values
    for pl in spec.get("place") or []:
        node, parent = None, view
        if "node" in pl:
            node = view
            for part in pl["node"].split("."):
                parent, node = node, node[part]
        item = dict(node or {})
        item.update(pl.get("item") or {})
        if "append-lore" in pl:
            extra = view
            for part in pl["append-lore"].split("."):
                extra = extra[part]
            item["lore"] = list(item.get("lore") or []) + list(extra)
        slot = pl.get("slot", item.get("slot", parent.get("slot") if isinstance(parent, dict) else None))
        slots = pl.get("slots") or [slot]
        ev = dict(vars_)
        ev.update(pl.get("vars") or {})
        for sl in slots:
            if sl is not None and int(sl) >= 0:
                taken[int(sl)] = (item, ev)
    # dynamic entries: forms, stages, traits, ...
    for dyn in spec.get("dynamic") or []:
        slots = view.get(dyn.get("slots", "slots")) or []
        icons = view.get(dyn.get("icons", "icons")) or {}
        for i, entry in enumerate(dyn["entries"]):
            if i >= len(slots):
                break
            template = view[entry["state"]]
            ev = dict(vars_)
            if "form" in entry:
                ev.update(spirit.form(entry["form"]))
                ev["_icon"] = icons.get(entry["form"], view.get("default-icon", "paper"))
            if "stage" in entry:
                ev.update(spirit.stage(entry["stage"]))
                ev["_icon"] = (view.get("stage-icons") or {}).get(entry["stage"], view.get("default-icon"))
            if "form" in entry and dyn.get("icons-from"):
                # pages that list forms but keep their icons on another page (blessings → forms)
                ev["_icon"] = (cfg[dyn["icons-from"]].get("icons") or {}).get(entry["form"], view.get("default-icon", "paper"))
            ev.update(entry.get("vars") or {})
            if "have" in ev and "points" in ev and "form_progress" not in ev:
                p = 100 * float(str(ev["have"]).replace(",", "")) / float(str(ev["points"]).replace(",", ""))
                ev["form_progress"] = bar(cfg, p)
                ev["form_percent"] = round(p)
            taken[int(slots[i])] = (template, ev)

    filler = view.get("filler") or cfg.get("filler")
    parts = []
    for slot in range(rows * 9):
        if slot in taken:
            item, ev = taken[slot]
            parts.append(slot_html(pack, item, ev, slot, form_icon, rows))
        elif filler and not spec.get("no-filler"):
            parts.append(slot_html(pack, dict(filler, name=" "), vars_, slot, form_icon, rows))

    bg = "bg_%d.png" % rows
    src = os.path.join(plugin, "..", "ItemsAdder", "contents", "ocg_network", "resourcepack",
                       "ocg_network", "textures", "font", "menu", bg)
    shutil.copyfile(src, os.path.join(ASSETS, bg))
    w = Image.open(src).width
    title_src = spec.get("title") or view.get("title") or cfg.get("title", "")
    title = minimessage(fill(title_src, vars_), default="#404040")
    inv_y = MT + 20 + 18 * rows
    label = html.escape(plain(fill(title_src, vars_)))
    out = ['<div class="sky-menu" role="group" aria-label="%s menu" style="--w:%d;--tx:%d;--ty:%d;--iy:%d">'
           % (label, w, TITLE_X, TITLE_Y, inv_y),
           '<img class="sky-menu__bg" src="%s/%s" alt="" width="%d">' % (URL, bg, w * 2),
           '<span class="sky-menu__title">%s</span>' % title,
           '<span class="sky-menu__inv-label">Inventory</span>']
    out += parts
    out.append("</div>")
    if spec.get("hint", True):
        out.append('<span class="sky-menu__hint">Hover or tap an icon to read it</span>')
    path = os.path.join(SNIPPETS, pid + ".html")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("<!-- Generated by scripts/render-menus.py from menus/%s (%s). Don't edit. -->\n"
                % (spec["file"], spec.get("view") or "main"))
        f.write('<div class="sky-menu-wrap" markdown="0">' + "".join(out) + "</div>\n")
    return path


def main(plugins, jar):
    plugin = os.path.join(plugins, "OCGSkyblock")
    manifest = yaml.safe_load(open(os.path.join(WIKI, "scripts", "menus.yml"), encoding="utf-8"))
    os.makedirs(SNIPPETS, exist_ok=True)
    if os.path.isdir(ICONS):
        shutil.rmtree(ICONS)
    os.makedirs(ICONS, exist_ok=True)
    pack = Pack(plugins, jar)
    spirit = Spirit(plugin)
    # page-icons: extra item icons the pages use outside the menus (same folder, same names)
    for rl in manifest.pop("page-icons", None) or []:
        pack.icon(item_model=rl)
    for pid, spec in manifest.items():
        print("wrote", os.path.relpath(render(pack, spirit, plugin, pid, spec), WIKI))
    for w in dict.fromkeys(warnings):
        print("warning:", w)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
