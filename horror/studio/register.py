"""Series 3, The Night Register. python register.py cctv | plan | still a1:1.0 | render sign_here | finish sign_here | covers [draft]"""
import lost_box
from lost_box import *
from lines_register import LINES

# ---------------------------------------------------------------- the register on its stand, the clock, ink, the guards before him
b0 = begin()
stand = [o for o in crate if o.name.split(".")[0] in ("stand", "leg")]
paper = grime("paper_old", (.62, .54, .38), .9, .22, 7); ink, ink2 = mat("ink", (0, 0, 0)), mat("ink_red", (0, 0, 0))
box("plinth", (BX, BY, .74), (.56, .44, .24), None, trim, .01); box("cover_", (BX, BY, .872), (.60, .47, .022), None, mat("leather", (.10, .012, .012), .6), .006)
for x in (-1, 1): box("page", (BX + x * .142, BY, .897), (.278, .43, .026), None, paper, .008, (0, x * .03, 0))
book = [*(begin() - b0)]


def page(lines, size=.043, heading=None):
    """[(left, right, red)] on the open book"""
    b = begin(); y = BY + .175
    if heading: text(heading, (BX, y, .918), (0, 0, 0), .050, ink2); y -= .075
    for a, c, m in lines:
        if a: text(a, (BX - .155, y, .9185), (0, .03, 0), size, m)
        if c: o = text(c, (BX + .135, y, .9185), (0, -.03, 0), size * 1.15, m); o.data.shear = .35
        y -= size * 1.62
    return [*(begin() - b)]
hours = [("10 PM", "Bikash", ink), ("11 PM", "Bikash", ink), ("12 AM", "Bikash", ink)]
PAGES = {
    "eleven": page(hours[:2]), "hours": page(hours + [("1 AM", "Bikash", ink2)]), "run": page(hours + [("1 AM", "Bikash", ink2), ("2 AM", "RUN", ink2)]),
    "rule": page([("IF YOUR", "NAME IS", ink), ("CALLED", "AT 2 AM", ink), ("DO NOT", "ANSWER", ink2)], .046), "notme": page([("THAT", "IS", ink), ("NOT", "ME", ink)], .068),
    "years": page([("1987", "Bikash", ink), ("1996", "Bikash", ink), ("2007", "Bikash", ink), ("2018", "Bikash", ink), ("2026", "Bikash", ink2)], .046, "GUARD"),
    "boss": page([("1987", "Thapa", ink), ("1996", "Thapa", ink), ("2007", "Thapa", ink), ("2018", "Thapa", ink), ("2026", "Thapa", ink2)], .046, "PRINCIPAL"),
}
b0 = begin(); CY, CZ = .30, 1.78  # the clock hangs on the wall just before Room 9
face_ = lathe("clock", [(0, 0), (.235, 0), (.235, .03), (0, .03)], None, mat("dial", (.75, .70, .58), .5)); face_.rotation_euler = (0, D(-90), 0); face_.location = (X - .005, CY, CZ)
r_ = lathe("clockr", [(.225, 0), (.262, 0), (.262, .05), (.225, .05), (.225, 0)], None, trim); r_.rotation_euler = (0, D(-90), 0); r_.location = (X - .002, CY, CZ)
for i in range(12): a = D(30 * i); box("tick", (X - .037, CY - .19 * math.sin(a), CZ + .19 * math.cos(a)), (.004, .012, .040 if i % 3 == 0 else .022), None, ink, 0, (a, 0, 0))
hands = []
for n, l, w in (("hh", .11, .020), ("mh", .165, .013)): e = empty(n, None, (X - .043, CY, CZ)); box(n, (0, 0, l / 2 - .01), (.004, w, l), e, ink, 0); hands.append(e)
wallclock = [*(begin() - b0)]
b0 = begin(); inkspot = mat("inkspot", (.006, .006, .010), .25); inkred = mat("inkred", (.40, .005, .005), .2)
stain = [ell("st", c, s, None, inkspot) for c, s in (((0, 0, 0), (.024, .005, .022)), ((.018, 0, .022), (.010, .008, .012)), ((-.020, 0, .016), (.009, .008, .014)), ((.004, 0, -.028), (.007, .007, .012)))]
ROW = []  # copies of the one in the glass: same face, no extra modelling
for i in range(3):
    m_ = {o: o.copy() for o in gl}
    for o, c in m_.items(): S.collection.objects.link(c); c.parent = m_.get(o.parent)
    ROW.append(m_)
crowd_ = [c for m_ in ROW for c in m_.values()]
for o in begin() - b0: o.hide_render = True
for m_ in bpy.data.materials: m_.cycles.emission_sampling = "NONE"
older_base = episodes.base


def base(room, b=True, g=False):
    older_base(room, b, g); vis(book + stain + crowd_, False); vis(wallclock, room == "c"); vis(moonlight, room == "c")
    for p in PAGES.values(): vis(p, False)
    clock(12)
def clock(h):
    hands[0].rotation_euler = (D(30 * (h % 12)), 0, 0); hands[1].rotation_euler = (D(360 * (h % 1)), 0, 0)
def lost(open_=0, thing="hours", **k):
    """the register stands where the box stood"""
    vis(stand + book, True); vis(PAGES[thing or "hours"], True)
episodes.base = lost_box.base = base; lost_box.lost = lost


def read(t, d, thing, z=0, near=1.0, e=7, col=(1, .80, .58), row=0):
    """the open register from above; row > 0 creeps down to that line"""
    base("c", False); lost(1, thing); vis([key], True); aim(key, (BX - .35, .10, 1.65), (BX, BY, .92)); key.data.energy = e; key.data.color = col; u = z + t / d
    C(mix((BX, .16, 1.78), (BX, .30 - .05 * row, 1.62 - .10 * near), u), mix((BX, BY - .02, .92), (BX, BY + .10 - .070 * row, .92), u if row else 0), 31)
def rowmates(t, spots, cue=None, at=.1, e=5, **k):
    """the guards before him, all with his face, speaking together; spots = [(x, y, rz)]"""
    o_ = talk(cue, t - at) if cue else 0; vis(gl, True)
    G.pose(loc=(spots[0][0], spots[0][1], 0), rz=spots[0][2], **{**THING, "op": o_ * .8, "smile": 1 - .35 * o_, "grin": .85 * (1 - o_), "head": (0, 10, 0), **k}); under(G, e)
    for m_, (x, y, rz) in zip(ROW, spots[1:]):
        for o, c in m_.items(): c.matrix_basis = o.matrix_basis; c.hide_render = False
        r = m_[G.root]; r.location = (x, y, 0); r.rotation_euler = (0, 0, D(rz))
def palm(t, d, cue, who=None, red_=False, at=.08, near=0, **k):
    """a hand held up to the camera, with ink on it"""
    a = who or B; base("c", a is B, a is G); o = talk(cue, t - at) if cue else 0; u = E(t, .05, .45)
    a.pose(**{**dict(loc=(-.05, 1.0, 0), op=o, lh=mix((.27, -.12, .8), (.13, -.40, 1.16), u), lhr=(0, 0, 0), rh=(-.17, -.33, 1.0), head=(4, 4, 0), look=(10, -8), lid=-.6, brow=(1, 1), smile=-.3), **k})
    if a is B: ph(0); hold_torch((.35, -2, .7), .55)
    else: lit(a, 3); under(a, 5)
    bpy.context.view_layer.update(); p = a.body.matrix_world @ a.arms[1]["wrist"]; vis(stain, True)
    for s, (x, z) in zip(stain, ((0, .045), (.018, .067), (-.020, .061), (.004, .017))): s.location = p + V((x, -.027, z)); s.data.materials[0] = inkred if red_ else inkspot
    C(mix((.10, -.62, 1.42), (.08, -.42, 1.40), near + t / d), (.0, 1.0, 1.31), 36)
STILL = dict(lid=-.5, brow=(.8, .9), smile=-.35)


# ---------------------------------------------------------------- 1. Someone signed for 1 AM
def a1(t, d): over(t, d, "n1a", 1, "eleven", he=dict(loc=(BX - .03, 1.55 - .33 * E(t, 0, .6), 0)))
def a2(t, d): read(t, d, "hours", row=2)
def a3(t, d): cu(t, d, "n1c", brow=(.6, .6))
def a4(t, d): office(t, "n1d", d, lid=-.2)
def a5(t, d): over(t, d, "n1e", 1, near=.3)
def a6(t, d): office(t, "n1f", d, lid=-.45, brow=(.8, .8), lean=(9, 0))
def a7(t, d): cu(t, d, "n1g", near=.2, side=1, look=(0, -12), head=(8, 4, 0), **{"brow": (.8, .8), "lid": -.3})
def a8(t, d): office(t, "n1h", d, lid=-.6, brow=(1, 1), head=(0, 6, 0))
def a9(t, d):
    base("c", False); vis([key], True); aim(key, (.35, .05, 2.0), (X, CY, CZ)); key.data.energy = 6; key.data.color = (1, .82, .60); clock(12.02 + .98 * E(t, .35, 1.25)); C(mix((.30, .20, 1.74), (.55, .24, 1.76), t / d), (X, CY, CZ), 36)
def a10(t, d): cu(t, d, "n1i", near=.3, **SCARED)
def a11(t, d): office(t, "n1j", d, lid=-.7, brow=(1.1, 1))
def a12(t, d): palm(t, d, "n1k")
def a13(t, d): office(t, "n1l", d, lid=-.6, brow=(1, 1), lean=(10, 0))
def a14(t, d): read(t, d, "run", z=.2, row=3.2, col=(1, .62, .45))
def a15(t, d): behind(t, None, .2, g=False, head=(0, 5, jit(t, 3, .6)), look=(-20 * E(t, .5, .9), 0), **SCARED); rowmates(t, [(-.60, 3.0 - .4 * t, 8)], None, e=6)


# ---------------------------------------------------------------- 2. Do not answer your name
def c_1(t, d): over(t, d, "n2a", 1, "rule", near=.1)
def c_2(t, d): read(t, d, "rule", near=.6)
def c_3(t, d):
    base("c", False); n_(False, 0); woman(T, t, (-.05, 6.5, 0), 0, talk("n2c", t - .1), 2); C(mix((.0, .2, 1.40), (0, .6, 1.40), t / d), (-.02, 6.5, 1.15), 40)
def c_4(t, d): cu(t, d, "n2d", **SCARED)
def c_5(t, d): base("c", False); woman(T, t, (-.05, 3.6 - .25 * t, 0), 0, talk("n2e", t - .1), 4); C(mix((.05, .3, 1.42), (.0, .8, 1.42), t / d), (-.04, 3.2, 1.28), 38)
def c_6(t, d): office(t, "n2f", d, lid=-.7, brow=(1.1, 1))
def c_7(t, d): behind(t, None, .15, g=False, look=(-20, 0), head=(0, 5, 0), **SCARED); woman(T, t, (-.62, 2.7, 0), 12, talk("n2g", t - .1), 5)
def c_8(t, d): office(t, "n2h", d, lid=-.6, brow=(1, 1), lean=(9, 0))
def c_9(t, d): behind(t, "n2i", .3, g=False, look=(0, 0), head=(0, 5, 4 * math.sin(t * 5)), lid=-.2, brow=(.8, .9), smile=-.2)
def c_10(t, d): office(t, "n2j", d, lid=-1, brow=(1.2, 1), smile=-.5)
def c_11(t, d):
    """he shouts and nothing comes out"""
    k = max(0, math.sin(t * 9)) * E(t, .2, .5); at_door(t, d, None, .1, lid=-1, brow=(1.2, 1), smile=-.3, op=k, head=(2, 4, 10 * math.sin(t * 5)), lh=(.05, -.22, 1.12)); vis([plate10], False); vis([plate9], True)
def c_12(t, d): base("c", False, True); rowmates(t, [(0, 1.8, 0)], "n2k", e=6); C(mix((.10, .30, 1.42), (.04, .70, 1.40), t / d), (0, 1.8, 1.35), 36)
def c_13(t, d): office(t, "n2l", d, smile=.35, lid=0, brow=(.2, .1))
def c_14(t, d): behind(t, None, .3, g=False, look=(-22, 0), head=(0, 5, jit(t, 3, 1)), **SCARED); B.mouth(.5 * max(0, math.sin(t * 8)), -.4); rowmates(t, [(-.44, 1.66, 12)], "n2m", e=6)


# ---------------------------------------------------------------- 3. What colour is the ink?
def lady(t, d, cue, at=.08, near=0, **k):
    """the real Principal Thapa in the corridor, a hand torch's worth of light on her"""
    base("c", False); vis(no_phone, True); T.pose(**{**dict(loc=(-.05, 1.0, 0), rz=4, op=talk(cue, t - at) * .85 if cue else 0, lid=max(-.2, blink(t, 1.1)), brow=(.6, .6), smile=-.15, head=(1, 6, 0)), **k}); lit(T, 5)
    C(mix((.12, -.66, 1.42), (.06, -.44, 1.42), near + t / d), (-.05, 1.0, 1.36), 37)
def trio(t, d, cue, who, near=0, e=5, **k):
    """she stands between them: Bikash without a voice, and the one who has it"""
    base("c", True, True); o = talk(cue, t - .1) if cue else 0; vis(no_phone, True); g = o if who == "G" else 0
    T.pose(**{**dict(loc=(0, 1.25, 0), rz=0, op=o * .85 if who == "T" else 0, lid=-.2, brow=(.5, .5), smile=-.2, look=(0, 0)), **k}); lit(T, 5)
    B.pose(loc=(.60, 1.65, 0), rz=-12, rh=(-.17, -.33, 1.0), op=.3 * max(0, math.sin(t * 7)), head=(0, 4, 8 * math.sin(t * 5)), look=(-10, 0), **SCARED); ph(0); hold_torch((.5, -2, .6), .3); lit(T, 5)
    G.pose(loc=(-.60, 1.65, 0), rz=12, head=(0, 10, 0), **{**THING, "op": g * .8, "smile": 1 - .35 * g, "grin": .85 * (1 - g)}); under(G, e); C(mix((0, -1.15, 1.42), (0, -.80, 1.42), near + t / d), (0, 1.35, 1.28), 34)
def fake(t, d, cue, near=0, side=1, **k): base("c", False, True); rowmates(t, [(0, 1.8, 0)], cue, e=6, **k); C(mix((.14 * side, .20, 1.42), (.06 * side, .60, 1.40), near + t / d), (0, 1.8, 1.35), 37)
def i1(t, d): base("c", False); vis(no_phone, True); y = 3.4 - .7 * t; T.pose(loc=(-.05, y, 0), walk=.7 * t / .6, step=.15, op=talk("n3a", t - .1) * .85, look=(16 * math.sin(t * 2.4), 0), head=(0, 3, 12 * math.sin(t * 2.4)), lid=-.2, brow=(.6, .5), smile=-.1); lit(T, 5); C((.08, -.5, 1.40), (-.03, 2.6, 1.22), 36)
def i2(t, d): lady(t, d, None, look=(-18 * E(t, .3, .8), 0), lid=-.5, brow=(.9, .8)); rowmates(t, [(-.66, 2.5, 12)], "n3b", e=6)
def i3(t, d): base("c", False); lost(1, "notme"); vis(no_phone, True); T.pose(loc=(BX - .03, 1.22, 0), op=talk("n3c", t - .08) * .85, head=(10, 4, 0), look=(0, -12), lid=max(.05, blink(t, .9)), brow=(.4, .3)); lit(T, 5); C(mix((BX - .36, -.98, 1.62), (BX - .28, -.62, 1.55), t / d), (BX - .02, .92, 1.14), 34)
def i4(t, d): read(t, d, "notme", near=.5)
def i5(t, d): trio(t, d, "n3e", "T", look=(14, 0), head=(0, 3, 14)); vis(gl, False)
def i6(t, d): lady(t, d, "n3f", near=.2, look=(14, 0), lid=-.5, brow=(1, .9))
def i7(t, d): fake(t, d, "n3g", brow=(.6, .9), smile=.1, grin=0, lid=-.4)
def i8(t, d): lady(t, d, "n3h", near=.1, lid=.05, brow=(-.2, 0), look=(0, 0))
def i9(t, d): palm(t, d, None, look=(0, 0), op=.3 * max(0, math.sin(t * 8)))
def i10(t, d): palm(t, d, "n3i", G, True, **{**THING, "smile": .8, "grin": .3, "lid": -.6})
def i11(t, d): lady(t, d, "n3j", near=.3, lid=.1, brow=(-.3, -.2), smile=.15)
def i12(t, d): fake(t, d, "n3k", .3, -1)
def i13(t, d): lady(t, d, "n3l", near=.5, lid=-.4, brow=(.4, .8), smile=-.3)
def i14(t, d): u = E(t, 0, d); fake(t, d, "n3m", .5); C(mix((.10, .45, 1.42), (.02, 1.02, 1.39), u), (0, 1.8, 1.37), 37)


# ---------------------------------------------------------------- 4. Every guard had my name
FOUR = [(-.62, 2.6, 8), (.55, 3.1, -6), (-.42, 4.0, 4), (.30, 4.6, -3)]
def j1(t, d): behind(t, "n4a", .1, g=False, head=(0, 5, 4 * math.sin(t * 6)), lid=-.3, brow=(.8, .4), smile=.3)
def j2(t, d): office(t, "n4b", d, lid=.1, brow=(-.1, .4))
def j3(t, d): read(t, d, "years", near=.4, row=.8 + 1.6 * E(t, 1.5, 3.5))
def j4(t, d): cu(t, d, "n4d", **SCARED)
def j5(t, d): office(t, "n4e", d, lid=.05, brow=(.3, .8), smile=-.3)
def j6(t, d): cu(t, d, "n4f", near=.4, side=1, **SCARED)
def j7(t, d): office(t, "n4g", d, lid=.2, brow=(0, .8), look=(0, -10), head=(8, 0, 0))
def j8(t, d): at_door(t, d, "n4h", .1, lid=-.3, brow=(.5, 1)); vis([plate10], False); vis([plate9], True)
def j9(t, d): office(t, "n4i", d, lid=0, brow=(.1, .9), smile=-.4)
def j10(t, d): behind(t, "n4j", .1, g=False, head=(0, 5, 0), **SCARED); rowmates(t, [(x, y + 3.5 - .8 * t, r) for x, y, r in FOUR], None, e=1.5)
def j11(t, d): office(t, "n4k", d, lid=-.4, brow=(1, 1), lean=(10, 0))
def j12(t, d): behind(t, None, .1, g=False, head=(0, 5, jit(t, 3, .8)), look=(-20 * E(t, .4, .8), 0), **SCARED); rowmates(t, FOUR, "n4l", e=6)


# ---------------------------------------------------------------- 5. How long has she been here?
def k1(t, d): office(t, "n5a", d, lid=-.9, brow=(1.2, 1), lean=(10, 0))
def k2(t, d): base("c", False, True); rowmates(t, [(-.12, 1.7, 2), (.62, 2.5, -8), (-.66, 2.8, 8), (.22, 3.5, -2)], "n5b", e=6); C(mix((.08, -.30, 1.42), (.04, .05, 1.42), t / d), (.0, 1.8, 1.30), 34)
def k3(t, d): over(t, d, "n5c", 1, "years", near=.3, he={**SCARED, "look": (20 * math.sin(t * 6), -10), "head": (8, 0, 16 * math.sin(t * 6))})
def k4(t, d): base("c", False, True); rowmates(t, [(-.12, 1.7, 2), (.62, 2.5, -8), (-.66, 2.8, 8), (.22, 3.5, -2)], "n5d", e=6); C(mix((-.06, -.05, 1.42), (-.06, .40, 1.41), t / d), (-.06, 1.8, 1.33), 35)
def k5(t, d): cu(t, d, "n5e", near=.3, lid=.05, brow=(-.4, -.1), smile=.1)
def k6(t, d): palm(t, d, "n5f", near=.2, lid=.05, brow=(-.4, -.1), smile=.15, look=(0, 0))
def k7(t, d): base("c", False, True); rowmates(t, [(-.12, 1.7 - .5 * E(t, 0, 1.4), 2), (.62, 2.5, -8), (-.66, 2.8, 8), (.22, 3.5, -2)], None, e=7); k = talk("n5g", t - .1); G.mouth(k, -.6, grin=.3 * k); C((.05, -.15, 1.42), (.0, 1.7, 1.32), 35)
def k8(t, d):
    """the hand comes down on the page"""
    u = E(t, .1, .5) ** 2; over(t, d, "n5h", 1, "years", near=.5, he=dict(lh=mix((.16, -.40, 1.25), (.12, -.47, .955), u), lhr=(90 * u, 0, 0), brow=(-.4, .2), lid=0))
def k9(t, d):
    base("c", False, True); g = [t < s for s in (1.35, .95, .65, .35)]; rowmates(t, [(-.12, 1.7, 2), (.62, 2.5, -8), (-.66, 2.8, 8), (.22, 3.5, -2)], None, e=6 * (1 - E(t, .9, 1.35)), smile=.35, grin=0, lid=.35, brow=(.3, .3), head=(4, 0, 0))
    vis(gl, g[0]); [vis(m_.values(), q) for m_, q in zip(ROW, g[1:])]; fill.data.energy = 5 + 25 * E(t, .6, 1.8); fill.data.color = (1, .84, .62); C(mix((.05, -.25, 1.42), (.05, .0, 1.42), t / d), (.05, 1.9, 1.28), 34)
def dawn(cue, t, d, a, near=0, **k):
    base("c", a is B); morning(); lost(1, k.pop("leaf", "boss")); o = talk(cue, t - .08) if cue else 0
    if a is T: vis(no_phone, True)
    a.pose(**{**dict(loc=(BX - .03, 1.22, 0), op=o * (.85 if a is T else 1), lid=max(0, blink(t, .9)), brow=(.4, .3), smile=.25, head=(3, 4, 0)), **k}); vis(torch_objs + [spot, beam], False); ph(0) if a is B else None; lit(a, 5)
    C(mix((BX - .34, -.80, 1.58), (BX - .24, -.35, 1.50), near + t / d), (BX - .02, 1.0, 1.24), 36)
def k10(t, d): dawn("n5i", t, d, T, smile=.35, leaf="years")
def k11(t, d): dawn("n5j", t, d, B, leaf="years", look=(0, -12), head=(9, 4, 0))
def k12(t, d): read(t, d, "boss", near=.4, row=.8 + 1.4 * E(t, 1.6, 3.2)); morning(); fill.data.energy = 10
def k13(t, d): dawn("n5l", t, d, B, .3, **SCARED)
def k14(t, d):
    dawn(None, t, d, T, .2); f = 1 - .85 * E(t, .3, .8); morning(); fill.data.energy = 34 * f; W.node_tree.nodes["Background"].inputs[0].default_value = (.10 * f, .085 * f, .065 * f, 1); paint(moon, (1, .80, .52), 5 * f)
    for o in moonlight: o.data.energy = 60 * f
    k = talk("n5m", t - .1); u = E(t, .2, .8); T.pose(loc=(BX - .03, 1.22, 0), head=(3, 12 * u, 0), op=k * .8, smile=.3 + .7 * u - .35 * k, grin=.85 * u * (1 - k), lid=-.8 * u, brow=(-.3 * u, -.6 * u)); key.data.energy = 5 * f; under(T, 7 * u); C(mix((BX - .24, -.42, 1.50), (BX - .12, .12, 1.45), t / d), (BX - .02, 1.15, 1.33), 37)


MINE = {
    "sign_here": [q(a1, "n1a"), q(a2, "n1b"), q(a3, "n1c"), q(a4, "n1d", at=.08), q(a5, "n1e"), q(a6, "n1f", -.45, .08), q(a7, "n1g"), q(a8, "n1h", -.45, .08), (a9, 1.5, None, 0), q(a10, "n1i"), q(a11, "n1j", at=.08), q(a12, "n1k", -.2, .08), q(a13, "n1l", at=.08), q(a14, "n1m", -.3), (a15, 1.8, None, 0)],
    "do_not_answer": [q(c_1, "n2a"), q(c_2, "n2b", -.2), q(c_3, "n2c", 0, .1), q(c_4, "n2d", -.1, .1), q(c_5, "n2e", -.5, .1), q(c_6, "n2f", at=.08), q(c_7, "n2g", -.4, .1), q(c_8, "n2h", at=.08), q(c_9, "n2i", -.2), q(c_10, "n2j", at=.08), (c_11, 1.8, None, 0), q(c_12, "n2k", -.4, .1), q(c_13, "n2l", at=.08), q(c_14, "n2m", .4, .1)],
    "black_ink": [q(i1, "n3a", at=.1), q(i2, "n3b", -.4, .1), q(i3, "n3c", at=.08), q(i4, "n3d", 0, .1), q(i5, "n3e", at=.1), q(i6, "n3f", at=.08), q(i7, "n3g", -.4, .1), q(i8, "n3h", at=.08), (i9, 1.7, None, 0), q(i10, "n3i", -.4), q(i11, "n3j", at=.08), q(i12, "n3k", -.2, .1), q(i13, "n3l", -.1, .08), q(i14, "n3m", .6, .1)],
    "same_name": [q(j1, "n4a"), q(j2, "n4b", at=.08), q(j3, "n4c", -.1, .1), q(j4, "n4d"), q(j5, "n4e", at=.08), q(j6, "n4f", -.2), q(j7, "n4g", 0, .3), q(j8, "n4h"), q(j9, "n4i", 0, .3), q(j10, "n4j", .3), q(j11, "n4k", .3, .4), q(j12, "n4l", .7, .1)],
    "sign_out": [q(k1, "n5a", at=.08), q(k2, "n5b", -.4, .1), q(k3, "n5c", 0), q(k4, "n5d", -.4, .1), q(k5, "n5e"), q(k6, "n5f", -.1, .2), q(k7, "n5g", -.5, .1), q(k8, "n5h", -.1, .5), (k9, 2.2, None, 0), q(k10, "n5i", at=.08), q(k11, "n5j", at=.08), q(k12, "n5k", -.2, .1), q(k13, "n5l", at=.08), q(k14, "n5m", .9, .1)],
}


def noises(ep, at, end):
    from mix import hit, ring, rise, slam, step, sting
    tick = lambda a, n: [(step(), a + i * .5, .22) for i in range(n)]
    last = lambda s, n=2: [(rise(at[s] - at[b]), at[b], .9) for b in [[*at][[*at].index(s) - n]]] + [(hit(), at[s], .7), (sting(2), at[s], .7), (hit(), end - .15, .6)]
    return {
        "sign_here": lambda: [(hit(), 0, .4), *tick(.2, 6), (hit(), at["a2"] + .6, .4), (rise(1.2), at["a9"] + .1, 1), (hit(), at["a9"] + 1.25, .7), (hit(), at["a12"], .4), (hit(), at["a14"] + 1, .5), *last("a15")],
        "do_not_answer": lambda: [(hit(), 0, .4), (hit(), at["c_3"], .6), (hit(), at["c_5"], .4), *[(step(), at["c_5"] + .4 * i, .4) for i in range(9)], (hit(), at["c_7"], .5), (hit(), at["c_10"], .6), (sting(1.4), at["c_11"], .5), (hit(), at["c_12"], .4), *last("c_14")],
        "black_ink": lambda: [(hit(), 0, .4), *[(step(), .1 + .42 * i, .4) for i in range(6)], (hit(), at["i2"] + .1, .5), (hit(), at["i4"], .5), (hit(), at["i7"], .3), (hit(), at["i10"], .4), (hit(), at["i12"], .4), *last("i14")],
        "same_name": lambda: [(hit(), 0, .4), (hit(), at["j3"], .4), (hit(), at["j5"], .3), (hit(), at["j7"] + .3, .4), *[(step(), at["j10"] + .28 * i, .4) for i in range(16)], (hit(), at["j11"] + .4, .6), *last("j12")],
        "sign_out": lambda: [(hit(), 0, .5), (hit(), at["k2"], .5), (hit(), at["k6"], .4), (rise(at["k8"] + .4 - at["k7"]), at["k7"], 1), (slam(), at["k8"] + .45, .9), *[(hit(), at["k9"] + s, .35) for s in (.35, .65, .95, 1.35)], (hit(), at["k12"], .4), *last("k14")],
    }[ep]()


def w1(): over(1, 2, None, 1, "hours", he=dict(lh=(.16, -.42, 1.02), op=0, look=(0, 0), head=(4, 5, 0), **{k: v for k, v in SCARED.items()})); B.mouth(.5, -.4); under(B, 5); C((BX - .16, -.10, 1.56), (BX - .02, 1.1, 1.13), 33)
def w2(): c_14(1.2, 3); B.pose(loc=(0, 1.0, 0), op=0, rh=(-.17, -.33, 1.0), lh=(.03, -.26, 1.20), lhr=(0, 0, 60), look=(-22, 0), head=(0, 5, 0), **SCARED); vis(phone.children, False); rowmates(0, [(-.52, 1.55, 14)], None, e=9); C((.02, -.62, 1.46), (-.17, 1.0, 1.23), 34)
def w3(): palm(1, 2, None, G, True, **{**THING}); under(G, 12); C((.10, -.55, 1.44), (.0, 1.0, 1.17), 35)
def w4(): j12(1.2, 3); rowmates(0, [(-.62, 2.0, 10), (.62, 2.3, -10), (-.36, 3.0, 4), (.34, 3.4, -4)], None, e=12); C((.02, -.95, 1.50), (.0, 1.0, 1.16), 33)
def w5(): k14(1.5, 3); under(T, 13); C((BX - .20, -.40, 1.52), (BX - .02, 1.15, 1.13), 36)
COVERS = {
    "sign_here": (w1, [("I DIDN'T", WHITE), ("SIGN THIS!", RED)], 1), "do_not_answer": (w2, [("DON'T", RED), ("ANSWER!", WHITE)], 2), "black_ink": (w3, [("WHY IS", WHITE), ("IT RED?", RED)], 3),
    "same_name": (w4, [("5 GUARDS", WHITE), ("1 NAME", YELLOW)], 4), "sign_out": (w5, [("SINCE", WHITE), ("1987?!", RED)], 5),
}

if __name__ == "__main__":
    if sys.argv[1] == "covers": from covers import make; make(COVERS)
    else: main(MINE, LINES, noises)
