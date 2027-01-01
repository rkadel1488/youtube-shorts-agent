"""A series as a table. Each row is one shot: (look, mood, Hindi, English, options), or (look, None, seconds, None, options) when nobody speaks.
Used by photo.py, camera5.py and rules.py; the looks below are the camera set-ups they share.
options: more=seconds after the line, sfx=[(sound, second in the shot, loudness)], everything else goes to the look."""
import register
from register import *
from PIL import ImageFilter

# ---------------------------------------------------------------- things that lie on the stand
b0 = begin()
plinth = [o for o in book if o.name.startswith("plinth")]
box("frame_", (BX, BY, .872), (.44, .50, .022), None, wood, .008); photo_m = mat("photo_m", (.5, .5, .5), .35); nt = photo_m.node_tree; pic = nt.nodes.new("ShaderNodeTexImage")
nt.links.new(pic.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(BX, BY, .8845)); o = bpy.context.object; o.scale = (.38, .44, 1); o.data.materials.append(photo_m); picture = [o]
frame = [*(begin() - b0 - {o})]
b0 = begin(); box("back_", (BX, BY, .8845), (.40, .46, .002), None, grime("board", (.24, .17, .10), .9, .3, 12), 0); box("hook_", (BX, BY + .15, .888), (.05, .012, .006), None, rust, .002); turned = [*(begin() - b0)]
b0 = begin(); box("sheet_", (BX, BY, .866), (.40, .46, .003), None, paper, 0); sheet = [*(begin() - b0)]


def leaf_(lines, size=.058):
    """[(words, red)] on the loose sheet"""
    b = begin(); y = BY + .165
    for w, m in lines: text(w, (BX, y, .8690), (0, 0, 0), size * (1.5 if w.startswith("RULE") else 1), ink2 if m else ink); y -= size * (2.0 if w.startswith("RULE") else 1.45)
    return [*(begin() - b)]
SHEETS = {}
for o in begin(): 
    if o.name.split(".")[0] in ("frame_", "back_", "hook_", "sheet_") or o in picture: o.hide_render = True
for m_ in bpy.data.materials: m_.cycles.emission_sampling = "NONE"
oldest_base = episodes.base
ON = {"thing": None}  # what lies on the stand in this series


def base(room, b=True, g=False):
    oldest_base(room, b, g); vis(frame + picture + turned + sheet, False)
    for s in SHEETS.values(): vis(s, False)
def lost(open_=0, thing=None, **k):
    thing = thing or ON["thing"]
    if not thing: return
    vis(stand + plinth, True)
    if thing in SHEETS: vis(sheet + SHEETS[thing], True)
    elif thing == "turned": vis(frame + turned, True)
    else: vis(frame + picture, True); pic.image = bpy.data.images.load(os.path.abspath(f"photo_{thing}.jpg"), check_existing=True)
episodes.base = lost_box.base = register.base = base; lost_box.lost = register.lost = lost


# ---------------------------------------------------------------- the looks: (t, d, cue, **options)
def speak(cue, t): return talk(cue, t - .1) if cue else 0
def others(t, d, cue, who, spot, e=5, **k):
    """somebody behind Bikash: G has his face, T and U have hers; spot = (x, y, turn[, steps a second])"""
    x, y, r, *v = spot; loc = (x, y - (v[0] if v else 0) * t, 0); o = speak(cue, t)
    if who == "G": rowmates(t, [(loc[0], loc[1], r)], cue, e=e, **k)
    else: woman({"T": T, "U": U}[who], t, loc, r, o, e, **k)
def walked(t, d, cue, who="G", spot=(-.60, 2.6, 9), other=None, says=False, **k):
    """Bikash on the phone, and what is behind him"""
    behind(t, None if says else cue, .16 if d > 2 else .22, g=False, **{**dict(head=(0, 5, jit(t, 3, .5)), look=(-20 * E(t, .4, .8), 0) if says or not cue else (-6, 0)), **SCARED, **k}); others(t, d, cue if says else None, who, spot, **(other or {}))
def alone(t, d, cue, **k): behind(t, cue, .15, g=False, **{**dict(head=(0, 5, 4 * math.sin(t * 5)), lid=max(-.3, blink(t, 1.1)), brow=(.7, .8), smile=-.2), **k})
def table(t, d, cue, thing=None, near=0, **k): over(t, d, cue, 1, thing, near=near, he={**dict(look=(0, -10)), **k})
def close(t, d, cue, **k): cu(t, d, cue, **k)
def door(t, d, cue, z=0, open_=0, **k): at_door(t, d, cue, z * .4, open_, **k); vis([plate10], False); vis([plate9], True)
def desk(t, d, cue, **k):
    """three camera places in turn, so that the office does not look the same every time"""
    office(t, cue, d, **k); n = int(cue.split("_")[1]) if cue else 0; u = t / d
    if n % 3 == 1: C(mix((O - .58, -.86, 1.36), (O - .50, -.62, 1.34), u), (O + .02, .4, 1.22), 38)
    elif n % 3 == 2: C(mix((O - .10, -1.42, 1.52), (O - .08, -1.10, 1.46), u), (O + .03, .4, 1.14), 40)
def shot_photo(t, d, cue, name, z=0, lens=40, aim_=(0, 0), shake=0):
    """the photograph, filling the screen; aim_ pushes in on one part of it"""
    base("c", False); lost(1, name); vis([key], True); aim(key, (BX - .45, .0, 1.75), (BX, BY, .88)); key.data.energy = 11; key.data.color = (1, .82, .62); u = min(1, z + t / d); j = shake * .010 * math.sin(t * 60) * (t % .8 < .3)
    C(mix((BX, .22, 1.78), (BX + aim_[0] * .8, .34 + aim_[1], 1.62 if aim_ == (0, 0) else 1.36), u), mix((BX + j, BY, .88), (BX + aim_[0] + j, BY + aim_[1], .88), u), lens if aim_ == (0, 0) else lens + (24 if not aim_[0] else 6) * u)
def sheet_(t, d, cue, name, z=0): shot_photo(t, d, cue, name, z, 40)
def screen(t, d, cue, name, zoom=.3, dead=0):
    n = f"cctv_{name}.png" if t < d - dead else "cctv_dark.png"; monitor(t, d, n, zoom)
def ghost(t, d, cue, near=0, side=1, **k): fake(t, d, cue, near, side, **k)
def madam(t, d, cue, near=0, false=False, u0=.4, **k):
    """Principal Thapa in the corridor; false: the smile grows while she speaks"""
    lady(t, d, cue, near=near, **k)
    if false: s = E(t, u0, u0 + .9); o = speak(cue, t); T.mouth(o * .8, .2 + .8 * s, grin=.85 * s * (1 - o)); under(T, 6 * s)
def madam_and(t, d, cue, spot=(-.62, 2.4, 10), says=False, he={}, **k):
    """she stands in front, the one with his face behind her"""
    lady(t, d, None if says else cue, **k); rowmates(t, [spot], cue if says else None, e=6, **he)
def walks(t, d, cue, stop=1.3, frm=4.2):
    """Bikash walks towards us and stops"""
    v = .95; u = min(t, stop); base("c"); y = frm - v * u; go_ = t < stop
    B.pose(loc=(-.02, y, 0), walk=-v * u / .6 if go_ else None, step=.15, rh=(-.17, -.33, 1.0), head=(0, 3, 0 if go_ else 22 * E(t, stop + .5, stop + .9)), look=(0, 0) if go_ else (18 * E(t, stop + .3, stop + .5), 0), lid=0 if go_ else -.8, brow=(.3, .3) if go_ else (1, 1), smile=-.2); ph(0); hold_torch((.1, y - 3, .4), .6)
    C((.06, .55, 1.36), (-.01, 2.6, 1.12), 38)
def inside_(t, d, cue, a=-.5, b=.2, shake=1, **k): inside(t, d, cue, a, b, shake, **{**dict(lid=-.9, brow=(1.1, 1), smile=-.45), **k}); refl(1.8)
def to_us(t, d, cue, a=0, z=0, **k):
    """he looks out of the screen at the viewer"""
    base("c"); o = speak(cue, t); B.pose(**{**dict(loc=(0, 1.0, 0), rz=0, op=o, rh=(-.17, -.33, 1.0), head=(0, 4, 0), look=(0, 0), lid=max(-.4, blink(t, 1.3)), brow=(.7, .7), smile=-.2), **k}); ph(0); hold_torch((.4, -2, .7), .55)
    C(mix((.02, -.62, 1.42), (0, -.02, 1.41), min(1, z + (1 - z) * t / d)), (0, 1.0, 1.39), 38)
def flash(t, d, cue, **k):
    """the photo flash, then the smile is gone"""
    fake(t, d, None, .3, 1, **{**THING, "smile": 1 - 1.5 * E(t, .1, .5), "grin": .85 * (1 - E(t, .1, .4)), "brow": (1, 1), "op": .7 * E(t, .3, .6)}); fill.location = (0, -.4, 1.8); fill.data.color = (1, 1, 1); fill.data.energy = 1500 * math.exp(-t * 7) + 6
LOOKS = {"walked": (walked, .1), "alone": (alone, .1), "table": (table, .05), "close": (close, .05), "door": (door, .08), "desk": (desk, .08), "photo": (shot_photo, .1), "sheet": (sheet_, .1), "screen": (screen, .1), "ghost": (ghost, .1), "madam": (madam, .1),
         "madam_and": (madam_and, .1), "walks": (walks, .1), "inside": (inside_, .1), "to_us": (to_us, .1), "flash": (flash, .1)}


# ---------------------------------------------------------------- pictures on paper and on the monitor
def develop(name, date="31 12 '26"):
    """an old school photograph of whatever the camera sees"""
    raw = os.path.abspath("photo_raw.jpg"); S.render.filepath = raw; bpy.ops.render.render(write_still=True)
    im = ImageOps.colorize(ImageOps.autocontrast(Image.open(raw).convert("L"), cutoff=1), (28, 17, 10), (244, 222, 180)).filter(ImageFilter.GaussianBlur(1.1)); w, h = im.size
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).ellipse((-w * .18, -h * .14, w * 1.18, h * 1.14), fill=255); im = Image.composite(im, Image.new("RGB", (w, h), (30, 18, 10)), mask.filter(ImageFilter.GaussianBlur(90)))
    ImageDraw.Draw(im).text((w - 250, h - 62), date, font=ImageFont.truetype("DejaVuSansMono-Bold.ttf", 34), fill=(235, 120, 40))
    out = Image.new("RGB", (w + 70, h + 70), (226, 212, 182)); out.paste(im, (35, 35)); out.save(f"photo_{name}.jpg", quality=90)
def pair(b=True, her=True, third=None, **k):
    """the photograph itself: she and he side by side in the corridor"""
    base("c", b, bool(third)); vis(torch_objs + [spot, beam], False)
    if b: B.pose(**{**dict(loc=(.34, 1.7, 0), rz=-4, lid=.05, brow=(.1, 0), smile=.35), **k}); ph(0)
    if her: vis(no_phone, True); vis(TS, True); T.pose(**{**dict(loc=(-.34, 1.7, 0), rz=4, lid=.05, brow=(.1, 0), smile=.1), **({} if her is True else her)})
    if third: rowmates(0, [third], None, e=2.5)
    C((0, -.75, 1.35), (0, 1.7, 1.10), 36); lamp.data.energy = 46; fill.data.energy = 26


def series(prefix, table_):
    """table -> (shots, lines, sounds) for episodes.main"""
    mine, lines, sfx, asks = {}, {}, {}, set()  # asks: the last shot, where the viewer is asked to follow; the shock comes before it
    for n, (ep, rows) in enumerate(table_.items(), 1):
        mine[ep] = []
        for i, (look, mood, words, english, *o_) in enumerate(rows, 1):
            o_ = dict(o_[0]) if o_ else {}; name = f"{prefix}{n}_{i}"; fn, at = LOOKS[look]; cue = name if mood else None
            more = o_.pop("more", (-.4 if mood in ("thing", "her") else -.33) if mood else words); sfx[name] = o_.pop("sfx", [])
            shot = lambda t, d, fn=fn, cue=cue, o_=o_: fn(t, d, cue, **o_); shot.__name__ = name; mine[ep].append((shot, more, cue, at if cue else 0))
            if mood: lines[name] = (mood, words, english)
            if look == "more": asks.add(name)
    def noises(ep, at, end):
        import mix as m; names = [c for c in at if c not in asks]; b, last = names[-3], names[-1]
        made = {"hit": m.hit, "sting": lambda: m.sting(1.3), "slam": m.slam, "step": m.step, "ring": m.ring, "creak": lambda: m.creak(1.2), "rattle": m.rattle, "rise": lambda: m.rise(1.4), "chalk": m.chalk, "stone": m.stone, "click": m.click}
        return [(m.hit(), 0, .4), (m.rise(at[last] - at[b]), at[b], .9), (m.hit(), at[last], .7), (m.sting(2), at[last], .7), (m.hit(), end - .15, .6)] + [(made[s](), at[c] + x, g) for c in at for s, x, g in sfx[c]]
    return mine, lines, noises


def run(prefix, table_, pictures, covers, phone=()):
    """voices | photos | cctv | plan | still | covers | part | finish"""
    mine, lines, noises = series(prefix, table_); job = sys.argv[1]
    if job == "voices":
        from suspense import record; record(lines)
    elif job == "photos":
        S.render.resolution_x, S.render.resolution_y = 700, 820; Y.samples = 16; cd.sensor_fit = "AUTO"; only = sys.argv[2:]
        for name, fn in pictures.get("photos", {}).items():
            if not only or name in only: fn(); develop(name)
        S.render.resolution_x, S.render.resolution_y = 960, 660; cd.sensor_fit = "HORIZONTAL"
        for name, (label, fn) in pictures.get("screens", {}).items():
            if only and name not in only: continue
            fn(); lamp.data.energy = 60; fill.data.energy = 30; tape(name, "7", label)
        im = Image.new("RGB", (960, 660), (5, 12, 11)); ImageDraw.Draw(im).text((360, 290), "NO SIGNAL", font=ImageFont.truetype("DejaVuSansMono-Bold.ttf", 44), fill=(150, 190, 180)); im.save("cctv_dark.png")
    elif job == "covers":
        from covers import make; make(covers)
    else: main(mine, lines, noises, phone=phone)
    return mine, lines, noises
