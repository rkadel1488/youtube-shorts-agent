"""Three more places for the same cast: a staircase, a classroom, a statue in the school yard. Used by stairs.py, board.py and statue.py like kit.py.
`more` is the last shot of every film: somebody asks the viewer to follow. ReenieBeanie is (c) 2010 Typeco, SIL Open Font License 1.1."""
import kit
from kit import *

X1, X2, X3 = 40, 60, 80  # where the places stand, far from the corridor
chalkf, boldf = bpy.data.fonts.load(os.path.abspath("ReenieBeanie.ttf")), bpy.data.fonts.load(os.path.abspath("Anton.ttf"))
night = mat("darkroom", (.02, .022, .028), .9)
plaster, low = grime("plaster", (.34, .36, .33), .9, .4, 1.6), grime("low", (.10, .12, .17), .7, .4, 3)


def words(name, loc, size, m, parent=None, font=None, rot=(D(90), 0, 0)):
    o = text(name, loc, rot, size, m, parent); o.data.body = ""; o.data.extrude = .001
    if font: o.data.font = font
    return o


# ---------------------------------------------------------------- the staircase: 12 steps, or 13
RISE, RUN = .17, .28
b0 = begin(); flight = empty("flight"); concrete, edge, paint_ = grime("concrete", (.30, .28, .25), .8, .4, 5), mat("edge", (.10, .035, .02), .5), mat("count", (.80, .76, .60), .7)
numbers_ = []
for i in range(1, 14):
    box("st_", (X1, RUN * (i - .5), RISE * i / 2), (1.9, RUN, RISE * i), flight, concrete, 0); box("se_", (X1, RUN * (i - 1) + .012, RISE * i - .012), (1.9, .03, .026), flight, edge, .004)
    numbers_.append(words(f"n_{i}", (X1, RUN * (i - 1) - .005, RISE * (i - .5) - .008), .135, paint_, flight, boldf))
box("st_", (X1, RUN * 13 + 1, RISE * 13 / 2), (1.9, 2, RISE * 13), flight, concrete, 0)
box("sf", (X1, -2.1, -.05), (1.9, 4.2, .1), None, floor, 0); box("sb", (X1, 5.55, 3), (2.1, .1, 6.2), None, plaster, 0); box("sb", (X1, -4.2, 3), (2.1, .1, 6.2), None, plaster, 0); box("sc", (X1, .7, 5.1), (2.1, 10, .1), None, ceil, 0)
for s in (-1, 1): box("sw", (X1 + s, .7, 3), (.1, 10, 6.4), None, plaster, 0); box("sl", (X1 + s * .945, -2.1, .5), (.012, 4.2, 1.0), None, low, 0)
slope = math.atan2(RISE, RUN)
for z, w in ((.92, .05), (.50, .02)): box("sr", (X1 + .90, 1.7, 1.05 + z), (w, 4.3, w), None, trim, .01, (slope, 0, 0))
for i in range(0, 13, 2): box("sp", (X1 + .90, RUN * (i + .5), RISE * i + .47), (.022, .022, .92), None, night, 0)
box("swf", (X1, 5.47, 3.75), (1.06, .06, 1.1), None, trim)
for i in (-1, 1): box("swp", (X1 + i * .25, 5.43, 3.75), (.45, .02, .96), None, moon, 0)
box("sbulb", (X1 + .2, .2, 4.95), (.16, .5, .05), None, tube)
s_lamp, s_moon = light("s_lamp", "AREA", (X1 + .2, .2, 4.8), (X1, 1.2, 0), 60, (1, .76, .46), .5), light("s_moon", "AREA", (X1, 5.3, 3.9), (X1, 1, .6), 45, (.34, .52, 1), .9)
s_hall = light("s_hall", "AREA", (X1 - .6, -2.6, 2.6), (X1, .4, .5), 10, (.5, .65, 1), .8)
stairs = [*(begin() - b0)]
b0 = begin(); hole = box("gap", (X1, RUN * 12 - .004, RISE * 12.5 - .01), (.80, .010, .105), flight, mat("gap", (.003, .003, .004), .9), .003)
eyes_ = [ell("peep", (0, 0, 0), (.046,) * 3, flight, eye_mat("bikash_eye", LOOK["bikash"]["iris"])) for x in (-.088, .088)]
for o, x in zip(eyes_, (-.088, .088)): o.location = (X1 + x, RUN * 12 + .030, RISE * 12.5 - .010)
peep = [*(begin() - b0)]
b0 = begin(); SHOES = []  # SHOES[n - 1] stands in front of number n
for i in range(0, 13):
    pair_ = []
    for g, x in zip(B.legs, (-.09, .09)): o = g["f"].copy(); S.collection.objects.link(o); o.parent = None; o.location = (X1 + .28 + x, RUN * (i - .5) + .03, RISE * i); o.rotation_euler = (0, 0, D((i * 37) % 17 - 8)); pair_.append(o)
    SHOES.append(pair_)
def steps_(extra=False):
    """the numbers on the risers; extra: one step more than there was"""
    flight.location = (0, 0, 0) if extra else (0, -RUN, -RISE - .005)
    for i, o in enumerate(numbers_, 1 if extra else 0): o.data.body = str(i) if i else ""; o.data.materials[0] = red13 if i == 13 else paint_
red13 = mat("red13", (.75, .02, .015), .5)
def on(k, x=0):
    """the place of somebody on step k; between two steps the foot goes up first"""
    n = math.floor(k); return (X1 + x, RUN * (k - .5), RISE * (n + E(k - n, .1, .7)) if k > 0 else 0)


# ---------------------------------------------------------------- the classroom
b0 = begin(); slate, chalkm = grime("slate", (.018, .055, .042), .75, .35, 1.3), mat("chalkm", (.86, .88, .84), .95, **{"Emission Color": (.86, .88, .84, 1), "Emission Strength": .25})
box("cf", (X2, -.8, -.05), (5.4, 7.8, .1), None, floor, 0); box("cc", (X2, -.8, 3.05), (5.4, 7.8, .1), None, ceil, 0); box("cb", (X2, 3.0, 1.5), (5.4, .1, 3), None, plaster, 0); box("ce", (X2, -4.6, 1.5), (5.4, .1, 3), None, plaster, 0)
for s in (-1, 1): box("cw", (X2 + s * 2.6, -.8, 1.5), (.1, 7.8, 3), None, plaster, 0); box("cl", (X2 + s * 2.54, -.8, .5), (.012, 7.8, 1), None, low, 0)
box("cbl", (X2, 2.945, .42), (5.2, .012, .84), None, low, 0); box("bf", (X2, 2.935, 1.72), (3.5, .04, 1.62), None, trim, .01); box("bb", (X2, 2.915, 1.72), (3.38, .03, 1.50), None, slate, 0); box("bl", (X2, 2.86, .90), (3.5, .12, .03), None, trim, .006)
for x in (-.5, .35, .9): box("ck", (X2 + x, 2.85, .925), (.07, .016, .016), None, chalkm, .004)
for y in (-3.4, -2.3, -1.2):
    for x in (-1.5, 0, 1.5): box("dt", (X2 + x, y, .74), (.95, .42, .04), None, wood, .008); box("df", (X2 + x, y + .17, .48), (.9, .03, .50), None, trim); [box("dg", (X2 + x + q, y, .36), (.04, .36, .72), None, night, 0) for q in (-.42, .42)]
for y in (-2.6, -.6, 1.2):
    box("cwf", (X2 - 2.55, y, 1.9), (.06, 1.2, 1.3), None, trim)
    for q in (-1, 1): box("cwp", (X2 - 2.51, y + q * .28, 1.9), (.02, .50, 1.14), None, moon, 0)
    light(f"c_moon{y}", "AREA", (X2 - 2.4, y, 1.95), (X2 + .6, y - .2, .5), 16, (.30, .50, 1), 1.0)
box("ct", (X2, 1.6, 2.95), (1.2, .12, .05), None, tube); c_lamp = light("c_lamp", "AREA", (X2, 1.6, 2.88), (X2, 2.3, 1.2), 34, (1, .82, .56), .8)
classroom = [*(begin() - b0)]
b0 = begin(); LINES_ = [words(f"chalk{i}", (X2, 2.894, 1.7), .3, chalkm, None, chalkf) for i in range(4)]
for o in LINES_: o.data.align_x = "LEFT"
piece = box("piece", (X2, 2.86, 1.7), (.020, .020, .085), None, chalkm, .004, (D(35), D(25), 0)); chalks = [*(begin() - b0)]
def chalk(lines, t=99, x=0, z=1.86, size=.34, rate=11, gap=.86):
    """writes the lines letter by letter; the piece of chalk holds itself"""
    left = int(max(0, t) * rate); vis(LINES_, True); tip = None; z += gap * size * (len(lines) - 1) / 2
    for i, o in enumerate(LINES_):
        s = lines[i] if i < len(lines) else ""; o.data.size = size; o.data.body = s; bpy.context.view_layer.update(); w = o.dimensions.x; o.location = (X2 + x - w / 2, 2.894, z - i * gap * size); part = s[:left]
        if s and 0 < len(part) < len(s): o.data.body = part; bpy.context.view_layer.update(); tip = V((X2 + x - w / 2 + o.dimensions.x + .02, 2.85, z - i * gap * size + .05 * math.sin(t * 40)))
        o.data.body = part; left -= len(part)
    vis([piece], tip is not None)
    if tip: piece.location = tip


# ---------------------------------------------------------------- the statue in the yard
b0 = begin(); stone, granite = grime("stone", (.40, .41, .40), .9, .5, 9), grime("granite", (.20, .20, .21), .7, .4, 6)
box("yg", (X3, 1, -.05), (16, 16, .1), None, tiles("paving", (.16, .16, .17), (.10, .11, .12), .62, .5), 0)
box("yw", (X3, 6.2, 2.6), (16, .2, 5.2), None, plaster, 0); box("yl", (X3, 6.08, .5), (16, .03, 1), None, low, 0); box("yr", (X3, 6.0, 5.25), (16, .6, .14), None, night, 0); box("yo", (X3, -6.5, 1.2), (16, .2, 2.4), None, plaster, 0)
warm = emit("yw_warm", (1, .66, .30), 2.2); black_ = mat("yw_dark", (.012, .016, .026), .08)
for j, z in enumerate((1.75, 3.95)):
    for i in range(-4, 5): box("yf", (X3 + i * 1.45, 6.07, z), (.98, .05, 1.28), None, trim); [box("yp", (X3 + i * 1.45 + q * .22, 6.03, z), (.41, .02, 1.16), None, warm if (i, j) == (1, 1) else black_, 0) for q in (-1, 1)]
box("yb", (X3, 1.8, .09), (1.10, 1.10, .18), None, granite, .02); box("yb", (X3, 1.8, .36), (.80, .80, .40), None, granite, .015); box("yb", (X3, 1.8, .58), (.92, .92, .06), None, granite, .012)
box("yq", (X3, 1.392, .37), (.60, .02, .27), None, mat("bronze", (.22, .13, .05), .45, Metallic=.7), .006)
for x, y, s in ((-1.9, 3.6, .5), (-2.7, 3.2, .42), (2.0, 3.9, .55), (2.9, 3.3, .45), (1.3, 4.8, .5), (-1.2, 4.9, .45)): ell("yh", (X3 + x, y, s * .6), (s, s * .9, s * .8), None, grime("hedge", (.020, .045, .022), .95, .6, 14))
y_moon, y_rim = light("y_moon", "AREA", (X3 - 2.4, -1.2, 4.6), (X3, 1.6, 1.2), 190, (.42, .58, 1), .8), light("y_rim", "AREA", (X3 + 2.0, 4.2, 3.4), (X3, 1.6, 1.6), 90, (.50, .66, 1), .6)
y_front = light("y_front", "AREA", (X3 + 1.0, -1.4, 1.1), (X3, 1.6, 1.3), 26, (.8, .88, 1), .6)
cloth, cloth2 = grime("cloth", (.20, .21, .22), .9, .45, 9), grime("cloth2", (.11, .115, .125), .9, .45, 9); yard_ = [*(begin() - b0)]
gold_ = mat("gilt", (.86, .62, .22), .4); PLATE = [words(f"plate{i}", (X3, 1.379, .40), .1, gold_) for i in range(2)]; PLATE[0].data.font = PLATE[1].data.font = boldf
def plate_(top, under_="", s=.115):
    for o, w, z, h in zip(PLATE, (top, under_), (.405 if under_ else .37, .290), (s, s * .55)): o.data.body = w; o.data.size = h; o.location.z = z
b0 = begin(); dust = mat("dust", (.62, .62, .60), .95); PRINTS = []
for i in range(9):
    o = B.legs[i % 2]["f"].copy(); S.collection.objects.link(o); o.parent = None; o.location = (X3 + (-.11 if i % 2 else .11) + .03 * i, 1.0 - .32 * i, .001); o.rotation_euler = (0, 0, D(4)); o.scale = (1, 1, .012); PRINTS.append(o)
b0 = begin(); SB, ST = Actor("bikash", "_stone"), Actor("thapa", "_stone"); STONES = [*(begin() - b0)]
def skin_(objs, m):
    """m on the objects, or their own colours again (None)"""
    for o in objs:
        for s in getattr(o, "material_slots", []): s.link = "OBJECT" if m else "DATA"; s.material = m or s.material
for o in PRINTS: skin_([o], dust)
tree = lambda o: [o] + [c for q in o.children for c in tree(q)]
def statue(a=SB, warm_=(), z=.61, loc=None, rz=0, **k):
    """somebody made of stone; warm_ = the parts that are not: eyes, hand, head"""
    objs = tree(a.root); vis(objs, True)
    for o in objs: n = o.data.materials[0].name if o.data else ""; skin_([o], cloth if "shirt" in n else cloth2 if "pants" in n or n in ("cap", "black", "collar") else stone)
    if "head" in warm_: skin_(tree(a.neck), None)
    if "eyes" in warm_: skin_(a.eyes, None)
    if "hand" in warm_: skin_([a.arms[0]["h"]], None)
    a.pose(**{**dict(loc=loc or (X3, 1.8, z), rz=rz, lid=.05, brow=(0, 0), smile=-.1), **k})


# ---------------------------------------------------------------- every shot starts with none of this
EVERY = stairs + peep + [o for p in SHOES for o in p] + classroom + chalks + yard_ + PLATE + PRINTS + STONES
CTA = [words(f"more{i}", (0, 0, -1), .07, emit(f"more{i}", c, 1.6 - .6 * i), cam, boldf, (0, 0, 0)) for i, c in enumerate(((1, 1, 1), (.85, .012, .008)))]
for o in CTA: o.visible_diffuse = o.visible_glossy = o.visible_shadow = False
for m_ in bpy.data.materials: m_.cycles.emission_sampling = "NONE"
kit_base = kit.base
def base(room, b=True, g=False):
    place = {"stairs": stairs, "class": classroom, "yard": yard_ + PLATE}.get(room); kit_base("x" if place else room, b, g); vis(EVERY, False); vis(CTA, False); skin_([B.arms[0]["h"], B.arms[1]["h"]], None)
    if not place: return
    vis(place, True); vis(bik, b); vis([cold], True); vis([key], True); vis([spot, *torch_objs], b); vis([*phone.children], False); steps_(False); plate_("")
    s_lamp.data.energy, s_moon.data.energy, s_hall.data.energy, c_lamp.data.energy = 60, 45, 10, 34
    tube.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6
    if room == "yard": W.node_tree.nodes["Background"].inputs[0].default_value = (.020, .034, .075, 1)
for m_ in (episodes, lost_box, register, kit): m_.base = base
def dim(f):
    """the lamp at f of its strength; the moon stays"""
    for l, e in ((s_lamp, 60), (c_lamp, 34)): l.data.energy = e * f
    tube.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6 * f


def one(who, t, cue, loc, rz=6, e=5, **k):
    """the one who should not be here; G has his face, T and U have hers"""
    o = speak(cue, t)
    if who == "G": vis(gl, True); G.pose(**{**dict(loc=loc, rz=rz), **THING, "op": o * .8, "smile": 1 - .35 * o, "grin": .85 * (1 - o), "head": (0, 10, 0), **k}); under(G, e)
    else: woman(T if who == "T" else U, t, loc, rz, o, e, **k)
ARM = dict(rh=(-.17, -.33, 1.0))


# ---------------------------------------------------------------- looks: the staircase
def climb(t, d, cue, frm=1, to=4, x=0, extra=False, who=None, k=12, shoes=0, off=None, he=True, **o_):
    """the whole staircase from below. frm > to: he comes down. off=(a, b): no light between these seconds, and then `who` stands on step k2"""
    base("stairs", he); steps_(extra); u = frm + (to - frm) * t / d; up = to > frm; still = frm == to
    for p in SHOES[:shoes]: vis(p, True)
    if he: B.pose(**{**dict(loc=on(u, x - .12), rz=180 if up else 0, walk=None if still else u * .5, step=.10, op=speak(cue, t), head=(-6 if up else 8, 0, 0), look=(0, -6), lid=-.3, brow=(.7, .6), smile=-.2, **ARM), **o_}); ph(0); hold_torch((X1, 5, 3) if up else (X1 + .2, -3, .2), .5); lit(B, 3) if not up else None
    k_ = k
    if off and off[0] < t < off[1]: dim(.0); s_moon.data.energy = 5; s_hall.data.energy = 1
    if isinstance(k, tuple): k_ = k[0] if not off or t < off[0] else k[1]
    if who and k_: one(who, t, None, on(k_, .22), 0, 7)
    C(mix((X1 + .05, -3.55, 1.50), (X1 + .03, -3.15, 1.50), t / d), (X1, 1.0, 1.42), 27)
def count(t, d, cue, a=1, b=12, extra=False, shoes=0, last=False, peep_=0, **k):
    """the numbers on the steps, one after the other; last: the camera stays on step b and pushes in"""
    base("stairs", False); steps_(extra); u = E(t, 0, d * .85); n = b if last else a + (b - a) * u; near = .55 - .2 * t / d if last else .95
    for p in SHOES[:shoes]: vis(p, True)
    if peep_ and t > peep_:
        vis(peep, True); numbers_[12].data.body = ""
        for o in eyes_: s = min(1, (t - peep_) * 4) * (1 - blink(t, peep_ + 1.1)); o.scale = (1, 1, max(.05, s)); o.rotation_euler = (0, 0, D(14 * math.sin(t * 2.3)))
    y, z = RUN * (n - 1), RISE * (n - .5); key.data.color = (1, .80, .58); aim(key, (X1 - .5, y - 1.0, z + .7), (X1, y, z)); key.data.energy = 9
    if extra and last: key.data.color = (1, .55, .42)
    C((X1 + .02, y - near * 1.5, z + near * .62), (X1 + .02, y, z + (.02 if last else .05)), 34)
def onstep(t, d, cue, k=6, extra=False, who=None, k2=8, x2=.25, says=False, near=0, e=5, other={}, **o_):
    """Bikash on step k, the stairs rising behind him, and perhaps somebody on them"""
    base("stairs"); steps_(extra); x, y, z = on(k, -.06); o = 0 if says else speak(cue, t)
    B.pose(**{**dict(loc=(x, y, z), op=o, head=(3, 4, 3 * math.sin(t * 4)), look=(0, 0), lid=max(-.3, blink(t, 1.1)), brow=(.7, .7), smile=-.2, **ARM), **o_}); ph(0); hold_torch((X1 + .3, y - 3, z + .4), .6)
    if who: one(who, t, cue if says else None, on(k2, x2), 10, e, **other)
    C(mix((x + .16, y - 1.72, z + 1.50), (x + .14, y - 1.50, z + 1.48), near + t / d), (x + .07, y, z + 1.42), 36)
def above(t, d, cue, k=0, says=False, who=None, k2=11, x2=-.30, **o_):
    """from the top, past whoever stands there, down to him"""
    base("stairs"); x, y, z = on(k, .05); o = 0 if says else speak(cue, t)
    B.pose(**{**dict(loc=(x, y - .5, z), rz=180, op=o, head=(-22, 0, 0), look=(0, 14), lid=-.5, brow=(.9, .8), smile=-.25, **ARM), **o_}); ph(0); hold_torch((X1, 4, 3.2), .35); lit(B, 7)
    if who: vis(gl, True); G.pose(loc=on(k2, x2), rz=0, head=(8, 0, 0), **THING)
    C(mix((X1 + .18, 4.3, 3.95), (X1 + .12, 3.5, 3.55), t / d), (X1 + .02, y - .2, z + 1.15), 36)
def herstep(t, d, cue, k=10, extra=False, near=0, **o_):
    """Principal Thapa on the stairs"""
    base("stairs", False); steps_(extra); vis(no_phone, True); vis(TS, True); x, y, z = on(k, 0)
    T.pose(**{**dict(loc=(x, y, z), op=speak(cue, t) * .85, head=(12, 3, 0), look=(0, -12), lid=max(.05, blink(t, .9)), brow=(.3, .2), smile=-.1), **o_}); lit(T, 5)
    C(mix((x + .18, y - 1.55, z + 1.42), (x + .12, y - 1.25, z + 1.40), near + t / d), (x, y, z + 1.33), 38)


# ---------------------------------------------------------------- looks: the classroom
def board(t, d, cue, lines=(), writes=True, size=.34, zoom=.25, dark_=1, wait=.15, rate=11):
    """the blackboard; the chalk writes by itself"""
    base("class", False); dim(dark_); chalk(lines, t - wait if writes else 99, size=size, rate=rate); aim(key, (X2 + .9, .9, 2.4), (X2, 2.9, 1.8)); key.data.energy = 8 * dark_ + 2; key.data.color = (1, .86, .66); u = t / d
    C((X2 + .12 - .1 * u, .62 + zoom * u, 1.52), (X2, 2.9, 1.66), 30)
def front(t, d, cue, lines=(), near=0, who=None, spot=(.55, 2.45, -8), says=False, writes=None, size=.24, other={}, **o_):
    """Bikash with his back to the blackboard"""
    base("class"); chalk(lines, t - writes if writes is not None else 99, x=.05, z=2.29, size=size); o = 0 if says else speak(cue, t)
    B.pose(**{**dict(loc=(X2 - .10, 1.55, 0), op=o, head=(2, 4, 3 * math.sin(t * 4)), look=(0, 0), lid=max(-.3, blink(t, 1.2)), brow=(.7, .7), smile=-.2, **ARM), **o_}); ph(0); hold_torch((X2 + .3, -2, .7), .55)
    if who: one(who, t, cue if says else None, (X2 + spot[0], spot[1], 0), spot[2], 5, **other)
    C(mix((X2 + .10, -.30, 1.44), (X2 + .06, .0, 1.44), near + t / d), (X2 + .0, 1.55, 1.46), 35)
SEATS = ((.30, -1.60, 180), (.74, -2.72, 184), (-.22, -2.72, 178), (.34, -3.84, 180))
def seats(t, d, cue, n=4, he=True, near=0, dark_=.6, says=True, she=False, e=6, **o_):
    """from the blackboard: he looks at it, and the desks behind him are not empty"""
    base("class", he); dim(dark_); o = speak(cue, t)
    if n: rowmates(t, [(X2 + x, y, r) for i, (x, y, r) in enumerate(SEATS[:n])], cue if says else None, e=e)
    aim(key, (X2 + .5, 1.2, 2.4), (X2, -2, 1.2)); key.data.energy = 24 if n else 12; key.data.color = (.62, .78, 1)
    if he: B.pose(**{**dict(loc=(X2 - .17, .60, 0), rz=180, op=0 if says else o, look=(0, 0), head=(0, 4, 0), lid=-.8, brow=(1.1, 1), smile=-.45, **ARM), **o_}); ph(0); hold_torch((X2, 2.9, .9), .35)
    C(mix((X2 + .10, 2.45, 1.58), (X2 + .06, 2.15, 1.55), near + t / d), (X2, .2, 1.34), 32)


# ---------------------------------------------------------------- looks: the yard
def yard(t, d, cue, a=SB, near=0, empty_=False, top="NIGHT GUARD", under_="1926", prints=0, says=False, **k):
    """the statue from the front; says: it speaks"""
    base("yard", False); plate_(top, under_, .105 if len(top) > 8 else .115); vis(PRINTS[:prints], True)
    if not empty_: o = speak(cue, t) if says else 0; statue(a, **{**k, "op": max(o * .8, k.get("op", 0))})
    C(mix((X3 + .30, -1.75, .95), (X3 + .22, -1.35, 1.0), near + t / d), (X3, 1.8, 1.26), 31)
def face_(t, d, cue, a=SB, near=0, says=True, **k):
    """the stone face"""
    base("yard", False); o = speak(cue, t) if says else 0; statue(a, **{**k, "op": o * .8}); y_front.data.energy = 24
    C(mix((X3 + .26, .25, 1.72), (X3 + .16, .55, 1.80), near + t / d), (X3, 1.8, 1.97), 38)
def plate(t, d, cue, top, under_="", new=None, at=.9, near=0):
    """the plate on the plinth; new = (top, under) after `at` seconds"""
    base("yard", False); statue(); w = new if new and t > at else (top, under_); plate_(*w, .105 if len(w[0]) > 8 else .125); aim(key, (X3 + .7, .3, .9), (X3, 1.4, .38)); key.data.energy = 7; key.data.color = (1, .82, .60)
    C(mix((X3 + .10, .10, .62), (X3 + .04, .42, .50), near + t / d), (X3, 1.4, .40), 34)
def him(t, d, cue, a=SB, stat={}, empty_=False, near=0, who=None, spot=(.62, .9, 10), says=False, **o_):
    """Bikash in the yard, the statue over his shoulder; stat = how it stands"""
    base("yard"); o = 0 if says else speak(cue, t)
    if not empty_: statue(a, **stat)
    B.pose(**{**dict(loc=(X3 - .30, .10, 0), rz=-4, op=o, head=(2, 4, 3 * math.sin(t * 4)), look=(0, 0), lid=max(-.3, blink(t, 1.2)), brow=(.7, .7), smile=-.2, **ARM), **o_}); ph(0); hold_torch((X3 + .2, -3, .5), .55)
    if who: one(who, t, cue if says else None, (X3 + spot[0], spot[1], 0), spot[2], 6)
    C(mix((X3 + .05, -1.90, 1.38), (X3 + .03, -1.66, 1.40), near + t / d), (X3 - .08, .10, 1.44), 33)
def prints(t, d, cue, n=9):
    """steps of stone dust leave the plinth"""
    base("yard", False); plate_("NIGHT GUARD", "1926", .085); vis(PRINTS[:1 + int(n * E(t, 0, d * .6))], True); aim(key, (X3 - .8, -1.2, 1.3), (X3 + .1, 0, 0)); key.data.energy = 10; key.data.color = (1, .82, .60)
    C(mix((X3 + .55, -2.5, 1.55), (X3 + .45, -2.2, 1.35), t / d), (X3 + .08, .15, .02), 30)
def herself(t, d, cue, near=0, a=SB, stat={}, **o_):
    """Principal Thapa in the yard, the statue behind her"""
    base("yard", False); statue(a, **stat); vis(no_phone, True); vis(TS, True)
    T.pose(**{**dict(loc=(X3 - .30, .10, 0), rz=-4, op=speak(cue, t) * .85, head=(1, 4, 0), look=(0, 0), lid=max(0, blink(t, .9)), brow=(.3, .2), smile=-.1), **o_}); lit(T, 5)
    C(mix((X3 + .05, -1.90, 1.38), (X3 + .03, -1.66, 1.40), near + t / d), (X3 - .08, .10, 1.44), 33)
def stalks(t, d, cue, says=False, y=1.95, **k):
    """the corridor: stone behind him"""
    behind(t, None if says else cue, .18, g=False, **{**dict(head=(0, 5, jit(t, 3, .5)), look=(-18 * E(t, .4, .8), 0) if says else (0, 0)), **SCARED, **k}); statue(loc=(-.55, y, 0), rz=10, head=(0, 8, 0), warm_=("eyes",), lid=-.6, op=speak(cue, t) * .8 if says else 0); under(SB, 9)
def hand(t, d, cue, **k):
    """his hand in front of the camera: stone"""
    palm(t, d, cue, **{**dict(lid=-.7, brow=(1.1, 1), lh=(.19, -.40, 1.10)), **k}); vis(stain, False); skin_([B.arms[1]["h"]], stone)


def more(t, d, cue, of, big=("FOLLOW", "FOR PART 2"), **k):
    """the last shot: the one in the picture asks for a follow; the words come with a knock each"""
    LOOKS[of][0](t, d, cue, **k); w = 20.2 / cd.lens  # width of the picture, one metre from the camera
    for i, (o, s) in enumerate(zip(CTA, big)):
        vis([o], t > .35 + .55 * i); o.data.body = s; o.data.size = .1; bpy.context.view_layer.update(); f = .84 * w / o.dimensions.x * .1 if o.dimensions.x else .1; f = min(f, .28 * w); u = 1 + .35 * (1 - E(t, .35 + .55 * i, .55 + .55 * i)); near_ = .25; o.data.size = f * u * near_; o.location = (0, w * (.70 - .27 * i) * near_, -near_)  # close to the lens, so that no step cuts into the letters
LOOKS.update({n: (f, .1) for n, f in dict(climb=climb, count=count, onstep=onstep, above=above, herstep=herstep, board=board, front=front, seats=seats, yard=yard, stoneface=face_, plate=plate, him=him, prints=prints, herself=herself, stalks=stalks, hand=hand).items()}); LOOKS["more"] = (more, .25)
NEXT = lambda n, of, **k: ("more", "thing", "अगले भाग के लिए फ़ॉलो या सब्सक्राइब करो।", "Follow or subscribe for the next part.", dict(of=of, big=("FOLLOW", f"FOR PART {n}"), more=-.9, **k))
LAST = lambda of, **k: ("more", "thing", "ऐसी और कहानियों के लिए फ़ॉलो या सब्सक्राइब करो।", "Follow or subscribe for more.", dict(of=of, big=("FOLLOW", "FOR MORE"), more=-.9, **k))
