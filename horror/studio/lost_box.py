"""Series 2, The Lost Box. Same jobs as episodes.py: python lost_box.py cctv | plan | still b1:1.0 | render my_badge | finish my_badge"""
import episodes
from episodes import *
from lines_lost_box import LINES

# ---------------------------------------------------------------- the box, what is in it, a second Principal Thapa, door 10
BX, BY, TOP = .62, .55, .96  # where it stands outside Room 9, height of its rim
b0 = begin()
plank = grime("plank", (.20, .10, .045), .7, .55, 9); inner = mat("inner", (.030, .014, .008), .95); rust = grime("rust", (.46, .19, .06), .75, .6, 30); red = mat("ink_red", (.35, .01, .008), .6); pale = mat("chalk", (.80, .74, .58), .8)
box("stand", (BX, BY, .60), (.74, .60, .04), None, trim)
for x in (-1, 1):
    for y in (-1, 1): box("leg", (BX + x * .32, BY + y * .25, .29), (.05, .05, .58), None, trim)
box("floor_", (BX, BY, .635), (.62, .50, .03), None, inner, 0)
for x in (-1, 1): box("side", (BX + x * .305, BY, .79), (.022, .50, .34), None, plank, .004); box("in_", (BX + x * .292, BY, .79), (.004, .47, .335), None, inner, 0)
for y in (-1, 1): box("side", (BX, BY + y * .245, .79), (.62, .022, .34), None, plank, .004); box("in_", (BX, BY + y * .232, .79), (.58, .004, .335), None, inner, 0)
text("LOST", (BX, BY - .258, .79), (D(90), 0, 0), .19, pale)
lid = empty("lid", None, (BX, BY + .255, TOP + .002)); box("lid_", (0, -.255, .012), (.65, .53, .024), lid, plank, .004); box("lidin", (0, -.255, -.001), (.58, .46, .003), lid, inner, 0)
for i, w in enumerate(("TAKE ONLY", "WHAT IS", "YOURS")): text(w, (0, -.115 - .14 * i, .026), (0, 0, 0), .115 if i < 2 else .15, pale if i < 2 else red, lid)
crate = begin() - b0


def item(name, make):
    b = begin(); e = empty(name); make(e); return e, [*(begin() - b)]
def _badge(e):
    box("bp", (0, 0, 0), (.24, .105, .014), e, rust, .012); text("BIKASH", (0, 0, .009), (0, 0, 0), .060, mat("ink", (0, 0, 0)), e); ell("bs", (-.105, .038, .008), (.008, .008, .004), e, rust); ell("bs", (.105, -.038, .008), (.008, .008, .004), e, rust)
def _glasses(e):
    for x in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.082, minor_radius=.0065, major_segments=48, location=(x * .094, 0, 0)); o = bpy.context.object; o.parent = e; o.data.materials.append(mat("black", (0, 0, 0))); o.data.shade_smooth()
        box("ga", (x * .172, .10, -.006), (.007, .22, .008), e, mat("black", (0, 0, 0)), .002, (0, 0, x * (.5 if x > 0 else .15)))
    box("gb", (0, 0, 0), (.032, .008, .010), e, mat("black", (0, 0, 0)), .002)
    shard = mat("shard", (.75, .88, .95), .05)
    for a, b, c in (((.03, .03), (.10, .06), (.07, -.01)), ((.12, -.05), (.16, .01), (.10, -.01)), ((-.13, .05), (-.05, .04), (-.10, -.02)), ((.02, -.12), (.07, -.10), (.05, -.15))): mesh("sh_", [(*p, .004) for p in (a, b, c)], [(0, 1, 2)], e, shard, False)
def _key(e):
    bpy.ops.mesh.primitive_torus_add(major_radius=.040, minor_radius=.009, location=(-.12, .03, 0)); o = bpy.context.object; o.parent = e; o.data.materials.append(rust); o.data.shade_smooth()
    box("kb", (-.01, .03, 0), (.15, .017, .014), e, rust, .003)
    for x in (.03, .055): box("kt", (x, .008, 0), (.014, .034, .012), e, rust, .002)
    box("tag", (-.07, -.085, .002), (.15, .11, .005), e, pale, .003, (0, 0, .12)); text("10", (-.07, -.085, .007), (0, 0, .12), .095, red, e)
def _cell(e):
    box("cp", (0, 0, 0), (.115, .225, .014), e, mat("black", (0, 0, 0)), .010); box("cs", (0, 0, .008), (.100, .205, .002), e, emit("cell", (.10, .34, .75), .8), 0); text("BIKASH", (0, .045, .011), (0, 0, 0), .026, emit("cellt", (1, 1, 1), 2.5), e); ell("cc", (0, -.055, .010), (.018, .018, .003), e, emit("callg", (.05, 1, .2), 3))
ITEMS = {"badge": item("badge", _badge), "glasses": item("glasses", _glasses), "key": item("keyten", _key), "phone": item("cell", _cell)}
b0 = begin(); U = Actor("thapa", "_two"); two = [*(begin() - b0)]  # the other Principal Thapa
specs = lambda a: [o for o in a.H.children if o.name.startswith("Torus") or "_bridge" in o.name or "_arm" in o.name]
TS, US = specs(T), specs(U)
plate9 = bpy.data.objects["ROOM 9"]
b0 = begin(); plate10 = text("ROOM 10", (-.038, -.46, 1.945), (D(90), 0, D(-90)), .078, red, hinge)
for y, w in ((5, "7"), (8.4, "8"), (11.8, "9")): box("np", (X - .055, y, 1.90), (.012, .20, .20), None, pale, .006); text(w, (X - .064, y, 1.90), (D(90), 0, D(-90)), .17, mat("ink", (0, 0, 0)))
numbers = [*(begin() - b0 - {plate10})]
pins = [o for o in bik if "_star" in o.name or "_name" in o.name]
moonlight = [o for o in corridor if o.type == "LIGHT" and o.name.startswith("ml")]
for m_ in bpy.data.materials: m_.cycles.emission_sampling = "NONE"
for m_ in ("thapa_skin", "bikash_skin"): bpy.data.materials[m_].node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = 0
old_base = episodes.base
paint = lambda m, c, e: (setattr(m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"], "default_value", (*c, 1)), setattr(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", e))


def base(room, b=True, g=False):
    """every shot starts from the plain school, whatever the shot before it changed"""
    old_base(room, b, g); vis(crate, False); vis(two, False); vis(TS, room == "o"); vis([plate9], room == "c"); vis([plate10], False); vis(numbers, room == "c"); vis(pins, b and room == "c"); vis(note, False)
    for _, os_ in ITEMS.values(): vis(os_, False)
    for a in (T, U, G): a.root.scale = (1, 1, 1); a.root.rotation_euler = (0, 0, 0)
    paint(moon, (.22, .40, .85), 1.1); W.node_tree.nodes["Background"].inputs[0].default_value = (.010, .016, .030, 1)
    for o in moonlight: o.data.energy = 7; o.data.color = (.30, .50, 1)
    lamp.data.color = (1, .76, .46); fill.data.color = (.45, .6, 1); fill.location = (-.8, -.8, 2.3)
episodes.base = base


def lost(open_=0, thing=None, at=(0, 0, 0), rot=.2):
    """the box; open_ 0 shut .. 1 open"""
    vis(crate, True); lid.rotation_euler = (D(-250 * open_), 0, 0)  # hangs down the back when open
    if thing:
        e, os_ = ITEMS[thing]; vis(os_, True); e.location = (BX + at[0], BY - .02 + at[1], .665 + at[2]); e.rotation_euler = (0, 0, rot)
def morning():
    paint(moon, (1, .80, .52), 5); W.node_tree.nodes["Background"].inputs[0].default_value = (.10, .085, .065, 1); fill.data.energy = 34; fill.data.color = (1, .84, .62); lamp.data.energy = 10
    for o in moonlight: o.data.energy = 60; o.data.color = (1, .76, .48)
SCARED = dict(lid=-1, brow=(1.2, 1), smile=-.5)
THING = {**SMILE, "lid": -.85}


def over(t, d, cue, open_=0, thing=None, at=.05, near=0, he={}, torch_=(0, 0), **k):
    """Bikash behind the box, the box below him"""
    base("c"); lost(open_, thing, **k.pop("put", {})); o = talk(cue, t - at) if cue else 0
    B.pose(**{**dict(loc=(BX - .03, 1.22, 0), rz=2, op=o, rh=(-.27, -.27, 1.04), head=(9, 4, 0), look=(0, -9), lid=max(0, blink(t, .9)), brow=(.4, .3), smile=-.1), **he}); ph(0); hold_torch((BX + torch_[0], .50 + torch_[1] + jit(t, 1, .01), .90), .55)
    C(mix((BX - .36, -.98, 1.62), (BX - .28, -.72, 1.57), near + t / d), (BX - .02, .92, 1.14), 34)
def cu(t, d, cue, at=.05, near=0, side=-1, light_=5, **k):
    """his face, lit from the box"""
    base("c"); lost(1); o = talk(cue, t - at) if cue else k.pop("op", 0)
    B.pose(**{**dict(loc=(BX - .03, 1.22, 0), rz=0, op=o, rh=(-.27, -.27, 1.0), head=(3, 4, 0), look=(0, -3), lid=max(-.1, blink(t, 1.1)), brow=(.5, .5), smile=-.15), **k}); ph("lh" in k); hold_torch((BX, .5, .9), .5); under(B, light_)
    C(mix((BX + side * .30, .02, 1.45), (BX + side * .22, .22, 1.43), near + t / d), (BX - .03, 1.2, 1.36), 36)
def into(t, d, thing=None, o0=1, o1=1, z=0, col=(1, .80, .58), e=7, **k):
    """straight down into the box"""
    base("c", False); lost(o0 + (o1 - o0) * E(t, .1, .7), thing, **k); vis([key], True); aim(key, (BX - .30, .05, 1.75), (BX, BY, .75)); key.data.energy = e; key.data.color = col
    C(mix((BX + .02, .13, 1.80), (BX, .22, 1.58), z + t / d), (BX, BY - .01, .80), 40)
def head_in_box(t, d, cue, at=.1, up=(0, .6)):
    """what lives in it"""
    into(t, d, e=1.6, col=(.5, .75, 1)); vis([o for o in gl if o in G.H.children_recursive], True); k = talk(cue, t - at) if cue else 0; u = E(t, *up)
    G.pose(head=(0, 6 * math.sin(t * 1.5), 0), **{**THING, "op": k * .8, "smile": 1 - .35 * k, "grin": .85 * (1 - k)}); G.root.rotation_euler = (D(-90), 0, 0); G.root.scale = (.86,) * 3; G.root.location = (BX, BY - 1.17, .50 + .16 * u)
    vis([cold], True); aim(cold, (BX, BY - .10, 1.45), (BX, BY + .08, .8)); cold.data.energy = 5 * u
def office(t, cue, d=2, fake=0, bare=False, **k):
    """Principal Thapa at her desk; fake: she is not"""
    base("o"); vis(TS, not bare); o = talk(cue, t - .08) * .85 if cue else 0
    tp(t, **{**dict(rz=2, op=o, head=(1 + 2 * math.sin(t * 3), 3, 0), look=(0, 0), lean=(6, 0), lid=max(k.pop("lid", -.15), blink(t, .5)), brow=(.4, .5), smile=-.2), **({"smile": 1 - .35 * o, "grin": .85 * (1 - o), "lid": -.7, "brow": (-.3, -.6)} if fake else {}), **k})
    if fake: under(T, 5); vis([cold], True)
    C(mix((O - .14, -.90, 1.30), (O - .08, -.64, 1.29), t / d), (O + .05, .4, 1.26), 41)
def door10(): vis([plate9], False); vis([plate10], True)
def at_door(t, d, cue, z=0, open_=0, **k): d_face(t, cue, z * .4, z * .4 + .06, d, open_=open_, **{**dict(lid=max(-.5, blink(t, .8)), brow=(.7, .8), smile=-.25), **k}); door10()
def woman(a, t, loc, rz=8, o=0, e=5, **k):
    """the false Thapa (a = T or U), always smiling"""
    vis(two if a is U else no_phone, True); vis(US if a is U else TS, True); a.pose(**{**dict(loc=loc, rz=rz, head=(0, 12, 0)), **THING, "op": o * .8, "smile": 1 - .35 * o, "grin": .85 * (1 - o), **k}); under(a, e)


# ---------------------------------------------------------------- 1. My Badge Was Already in the Box
def b1(t, d): over(t, d, "l1a", he=dict(loc=(BX - .03, 1.55 - .33 * E(t, 0, .6), 0)))
def b2(t, d): into(t, d, o0=0, o1=0); C(mix((BX, .05, 2.05), (BX, .12, 1.90), t / d), (BX, BY + .02, .97), 34)
def b3(t, d): into(t, d, "badge", 0, 1)
def b4(t, d): office(t, "l1d", d)
def b5(t, d): cu(t, d, "l1e", smile=.15, brow=(.3, -.2)); C(mix((BX - .28, -.12, 1.40), (BX - .22, .10, 1.36), t / d), (BX - .03, 1.2, 1.24), 36)
def b6(t, d): office(t, "l1f", d, lid=-.35, brow=(.8, .8))
def b7(t, d): over(t, d, "l1g", 1, "badge", near=.2, put=dict(at=(0, 0, .30 + .05 * E(t, 0, .5))), he=dict(lh=(.10, -.44, 1.02)))
def b8(t, d): office(t, "l1h", d, lid=-.6, brow=(1, 1), lean=(9, 0))
def b9(t, d): cu(t, d, "l1i", side=1, look=(0, -12), head=(8, 4, 0), brow=(.2, .1), smile=.2)
def b10(t, d): office(t, "l1j", d, lid=-.7, brow=(1.1, 1), head=(0, 10, 10))
def b11(t, d): over(t, d, "l1k", .045 * max(0, math.sin(t * 17)) * (t % 1.1 < .45), near=.4, he=dict(**SCARED, loc=(BX - .03, 1.30, 0)))
def b12(t, d): u = E(t, 1.7, 2.5); cu(t, d, "l1l", side=1, **{**SCARED, "look": (0, -16 * u), "head": (12 * u, 4, 0)}); vis(pins, False); C(mix((BX + .30, .02, 1.45), (BX + .12, .10, 1.32), E(t, .8, 2.4)), mix((BX - .03, 1.2, 1.36), (BX - .03, 1.2, 1.16), E(t, .8, 2.4)), 36)
def b13(t, d): head_in_box(t, d, "l1m", .1)


# ---------------------------------------------------------------- 2. Her Glasses Have No Glass
def s1(t, d): over(t, d, "l2a", 1, "glasses", put=dict(at=(0, 0, .26), rot=0), near=.1)
def s2(t, d): office(t, "l2b", d, smile=.1, brow=(0, .1))
def s3(t, d): into(t, d, "glasses", rot=.15, z=.3)
def s4(t, d): office(t, "l2d", d, lid=.05, brow=(-.1, -.1), smile=.25)
def s5(t, d): monitor(t, d, "cctv_glasses.png", .40)
def s6(t, d): office(t, "l2f", d, lid=.45, brow=(-.2, .2), lean=(12, 0), smile=0)
def s7(t, d): cu(t, d, "l2g", look=(-8, 0), brow=(-.2, .3), lid=.1)
def s8(t, d): office(t, "l2h", d, smile=.45, lid=0, brow=(-.2, -.1), head=(2, 8, 0))
def s9(t, d): cu(t, d, "l2i", near=.3, side=1, lid=-.5, brow=(.7, .8))
def s10(t, d): office(t, "l2j", d, smile=.6, lid=-.4, brow=(-.3, -.5), head=(0, 0, 0))
def s11(t, d): cu(t, d, "l2k", near=.6, **SCARED)
def s12(t, d): office(t, None, d, smile=.8, lid=-.6, brow=(-.3, -.6), head=(0, 5, 0), rh=mix((-.17, -.36, .95), (-.105, -.285, 1.375), E(t, .1, .8)), rhr=(150, 0, 0)); C(mix((O + .20, -.85, 1.34), (O + .16, -.66, 1.33), t / d), (O - .02, .4, 1.28), 44)
def s13(t, d):
    office(t, "l2l", d, 1); f = [1, .2, .9, .1, .5, 0][min(5, int(max(0, t - .5) * 7))]
    for l, e in ((dl, 9), (okey, 9)): l.data.energy = e * f
    ml.data.energy = 2.6
def s14(t, d): behind(t, None, .2, g=False, head=(0, 5, jit(t, 3, .6)), look=(-20 * E(t, 1, 1.4), 0), **SCARED); woman(T, t, (-.62, 5.6 - 1.05 * t, 0), 6, talk("l2m", t - .1), 6)


# ---------------------------------------------------------------- 3. What is door 10?
def r1(t, d): cu(t, d, "l3a", brow=(.2, .1), smile=.1, look=(6, 0))
def r2(t, d): into(t, d, "key", z=.3, rot=-.1)
def r3(t, d): behind(t, None, .1, g=False, head=(0, 5, 14 * E(t, .4, .9)), look=(-18 * E(t, .3, .7), 0), lid=-.7, brow=(1, 1), smile=-.35); woman(T, t, (-.58, 6.5, 0), 5, 0, 4)
def r4(t, d):
    """seven, eight, nine: one door each"""
    base("c", False); i = (t > .95) + (t > 1.75); y = (5, 8.4, 11.8)[i]; s = t - (0, .95, 1.75)[i]; vis([key], True); aim(key, (.2, y - .7, 1.7), (X, y, 1.75)); key.data.energy = 6; key.data.color = (1, .8, .58)
    C((-.25 + .25 * s, y - 1.05 + .12 * s, 1.52), (X, y, 1.72), 38)
def r5(t, d):
    base("c", False); door10(); hinge.rotation_euler[2] = 0; vis([key], True); aim(key, (.1, 1.0, 1.9), (X, DY, 1.75)); key.data.energy = 6; key.data.color = (1, .55, .40)
    C(mix((-.50, 1.05, 1.50), (.30, 1.35, 1.72), E(t, 0, d)), (X, 1.6, 1.80), 36)
def r6(t, d): at_door(t, d, None, .02, look=(-16, 0)); woman(T, t, (-.80, 1.62, 0), 72, talk("l3f", t - .1), 5); C(mix((1.32, .92, 1.44), (1.25, .96, 1.44), t / d), (.05, 1.56, 1.38), 32)
def r7(t, d): at_door(t, d, "l3g", .10, lid=-.5, brow=(.9, .9))
def r8(t, d): at_door(t, d, None, .1, **SCARED); woman(T, t, (-.20, 1.17, 0), 80, talk("l3h", t - .1), 3.5); C(mix((1.36, 1.02, 1.44), (1.24, 1.08, 1.44), t / d), (.10, 1.44, 1.38), 31)
def r9(t, d):
    base("c", False); door10(); n_(False, E(t, 0, .8)); vis([plate10], True); refl(.5 * E(t, .3, 1)); x = 2.55 - .55 * E(t, .3, 2.4); vis(no_phone, True); vis(TS, False)
    T.pose(loc=(x, 1.6, 0), rz=-90, op=talk("l3i", t - .5) * .85, lid=max(-.3, blink(t, .9)), brow=(1, 1), smile=-.35, head=(4, 4, 0)); lit(T, 5 * E(t, .3, 1.2), (.75, .85, 1)); C(mix((.30, 1.30, 1.42), (.55, 1.40, 1.42), t / d), (2.0, 1.6, 1.34), 38)
def r10(t, d): at_door(t, d, "l3j", .06, 1, **SCARED)
def r11(t, d): lady_cu(t, d, "l3k", .06, open_=1, lid=-.4, brow=(1, 1), head=(3, 5, 0)); door10(); vis(TS, False)
def r12(t, d): at_door(t, d, "l3l", .14, 1, lid=-.7, brow=(1, 1))
def r13(t, d): lady_cu(t, d, "l3m", .20, open_=1, lid=-.7, brow=(1.1, 1)); door10(); vis(TS, False)
def r14(t, d):
    base("c"); door10(); n_(False, 1); vis(no_phone, True); vis(TS, False); u = E(t, .3, 1.1)
    B.pose(loc=(.42, 1.0, 0), rz=-6, look=(16 * u, 0), rh=(-.17, -.33, 1.0), op=.15, **SCARED); ph(0); hold_torch((.6, -2, .7), .5); T.pose(loc=(-.50, 1.10, 0), rz=8, look=(-16 * u, 0), op=.15, **SCARED); lit(T, 5)
    woman(U, t, (-.03, 2.5 - .55 * E(t, 0, 2.6), .06), 0, talk("l3n", t - .1), 7); C(mix((.0, -1.20, 1.44), (.0, -.92, 1.44), t / d), (-.03, 1.1, 1.36), 35)


# ---------------------------------------------------------------- 4. Tomorrow's me is calling
CALL = dict(EAR, rh=(-.27, -.27, 1.0))
def p1(t, d): into(t, d, "phone", z=.1, rot=.12 + .03 * math.sin(t * 60) * (t % .9 < .5), col=(.55, .75, 1), e=4)
def p2(t, d): over(t, d, "l4a", 1, "phone", he=dict(brow=(.8, .7), lid=-.3, lh=(.20, -.34, 1.05)), near=.1); phone.location = (.205, -.40, 1.13); phone.rotation_euler = (0, D(12), D(80)); vis(phone.children, True)
def p3(t, d): cu(t, d, "l4b", **CALL, look=(8, 0), brow=(.5, .4))
def p4(t, d): cu(t, d, None, near=.2, side=1, **CALL, lid=max(-.3 - .6 * E(t, 1.8, 2.4), blink(t, .8)), brow=(.5 + .6 * E(t, 1.8, 2.4), .9), smile=-.2 - .3 * E(t, 1.8, 2.4), op=.2 * E(t, 2.2, 2.6))
def p5(t, d): behind(t, "l4d", .1, g=False, head=(0, 5, 6 * math.sin(t * 5)), lid=-.4, brow=(.6, .8), smile=-.3)
def p6(t, d):
    behind(t, None, .12, g=False, look=(0, -14), head=(8, 5, 0), lid=-.5, brow=(.9, .9), smile=-.35); f = 1 if t < d - .75 else [.2, .8, .05, .5, 0][min(4, int((t - d + .75) * 12))]; hold_torch((.35, -2, .7), .6 * f); lamp.data.energy = 5 + 21 * f
    vis([beam], f > .05)
def nolight(t, d, cue, near=.2, **k):
    behind(t, cue, near, g=False, **k); hold_torch((.35, -2, .7), 0); key.data.energy = 3.2; key.data.color = (.50, .72, 1); vis([spot, beam], False); lamp.data.energy = 5
def p7(t, d): nolight(t, d, "l4f", .1, head=(0, 5, 8 * math.sin(t * 4)), **SCARED)
def p8(t, d): nolight(t, d, None, .15, head=(0, 5, jit(t, 3, .6)), look=(-20 * E(t, 1.2, 1.6), 0), **SCARED); woman(T, t, (-.66, 3.1 - .15 * t, 0), 8, 0, 1 + 5 * E(t, .7, 1.3))
def p9(t, d): nolight(t, d, "l4h", .18, head=(0, 5, 0), look=(-22, 0), **SCARED); woman(T, t, (-.62, 2.4, 0), 12, 0, 5)
def p10(t, d): base("c", False); woman(T, t, (0, 1.8, 0), 0, 0, 6, head=(0, 6 + 8 * E(t, .3, 1.4), 0)); C(mix((.10, .45, 1.42), (.04, .95, 1.40), t / d), (0, 1.8, 1.37), 36)
def p11(t, d): nolight(t, d, "l4j", .26, head=(0, 5, 0), look=(8, 0), **SCARED)
def p12(t, d): into(t, d, None, z=.1 + .8 * t / d, col=(.55, .75, 1), e=3)
def p13(t, d): cu(t, d, "l4l", near=.2, **CALL, **SCARED)
def p14(t, d): cu(t, d, None, near=.5, side=1, light_=4, **CALL, lid=-1, brow=(1.2, 1), smile=-.5, op=.3 * E(t, .8, 1.5), head=(0, 4, 4 * math.sin(t * 6)))
def p15(t, d): cu(t, d, "l4n", near=.1, **CALL, lid=-.5, brow=(-.3, .6), head=(2, 4, 12 * math.sin(t * 5)))
def p16(t, d):
    k = talk("l4o", t - .1); nolight(t, d, None, .25, head=(0, 5, 0), look=(-22, 0), **SCARED); vis(gl, True)
    G.pose(loc=(-.42, 1.62, 0), rz=12, **{**EAR, **THING, "op": k * .8, "smile": 1 - .35 * k, "grin": .85 * (1 - k)}, head=(0, 12, 0)); under(G, 6)


# ---------------------------------------------------------------- 5. Give it one more thing
def her(t, d, cue, near=0, side=-1, e=6, **k):
    """the false one behind the box"""
    base("c", False); lost(1); woman(T, t, (BX - .03, 1.22, 0), 0, talk(cue, t - .1) if cue else 0, e, **k); vis([spot], False); C(mix((BX + side * .40, -.62, 1.50), (BX + side * .28, -.25, 1.45), near + t / d), (BX - .02, 1.05, 1.24), 36)
def him(t, d, cue, z=0, **k): at_door(t, d, cue, z, **k); vis([plate10], False); vis([plate9], True)
def f1(t, d): her(t, d, "l5a", head=(2, 10 * math.sin(t * 1.1), 0))
def f2(t, d): him(t, d, "l5b", 0, lid=max(-.2, blink(t, 1)), brow=(.3, .5))
def f3(t, d): her(t, d, "l5c", .5, 1)
def f4(t, d): him(t, d, "l5d", .08, lid=.1, brow=(-.4, -.1), smile=.1, head=(4, 5, 0))
def f5(t, d): her(t, d, "l5e", .7, brow=(.9, .6), smile=.2, grin=0, lid=-.9)
def f6(t, d):
    """badge, glasses, key: one after another"""
    into(t, d, None, z=.1)
    for i, (n, xy, r) in enumerate((("badge", (-.13, .12), .3), ("glasses", (.07, .13), -.2), ("key", (.02, -.01), .1))):
        s = t - .15 - .55 * i
        if s < 0: continue
        e, os_ = ITEMS[n]; vis(os_, True); e.location = (BX + xy[0], BY - .02 + xy[1], .668 + .012 * i + max(0, .75 - 4.9 * s * s)); e.rotation_euler = (0, 0, r + max(0, .3 - s) * 2)
def f7(t, d): k = talk("l5g", t - .1); her(t, d, None, .6 + .5 * E(t, .3, 1.2), e=8, op=k, smile=-.6, grin=.4, lid=-1, brow=(-.6, -1), head=(-4, 0, jit(t, 3, 2)), lean=(10 * E(t, .3, 1), 0))
def f8(t, d): him(t, d, "l5h", .12, lid=.05, brow=(-.5, -.2), smile=.25)
def f9(t, d):
    """it goes in after its things, and the lid falls"""
    her(t, d, None, -.1, e=7, op=.9, smile=-.6, lid=-1, brow=(1.2, 1)); u = E(t, .15, .95); s = max(.02, 1 - .98 * u); T.root.scale = (s, s, s); T.root.location = mix((BX - .03, 1.22, 0), (BX - .02, BY, .75), u); T.root.rotation_euler = (0, D(35 * u), 0); vis(no_phone, u < .97)
    if u >= .97: vis(TS, False)
    q = E(t, 1.15, 1.40) ** 2; lid.rotation_euler = (D(-250 * (1 - q)), 0, 0); cold.data.energy *= 1 - .6 * u; fill.data.energy = 14; j = .02 * math.exp(-max(0, t - 1.4) * 9) * math.sin(t * 70) * (t > 1.4); cam.location.z += j
def day():
    """the next morning"""
    base("c"); morning(); vis(torch_objs + [spot, beam], False)
def m1(t, d):
    base("c"); lost(0); vis(no_phone, True); vis(TS, False); B.pose(loc=(.40, 1.45, 0), rz=-10, op=talk("l5i", t - .08), rh=(-.17, -.33, 1.0), lid=max(.1, blink(t, .8)), brow=(.5, .2), smile=.35, look=(-10, 0)); ph(0); hold_torch((.8, -1, .7), .5)
    T.pose(loc=(-.42, 1.55, 0), rz=12, lid=.05, brow=(.5, .4), smile=.15, look=(10, 0)); lit(T, 5); C(mix((.05, -1.05, 1.42), (.02, -.75, 1.42), t / d), (.0, 1.4, 1.30), 36)
def m2(t, d): day(); ph(0); B.pose(loc=(-.05, 1.0, 0), rz=-6, op=talk("l5j", t - .08), look=(-14, 0), lid=-.2, brow=(.7, .6), smile=-.1); lit(B, 5); C(mix((.12, -.70, 1.42), (.08, -.50, 1.42), t / d), (-.05, 1.0, 1.36), 38)
def m3(t, d):
    base("c", False, True); morning(); lost(0); vis(no_phone, True); vis(TS, True); T.pose(loc=(-.30, 1.35, 0), rz=10, op=talk("l5k", t - .08) * .85, lid=max(0, blink(t, 1)), brow=(.2, 0), smile=.3, look=(-8, 0)); lit(T, 6)
    G.pose(loc=(.58, 1.55, 0), rz=-8, lid=.1, brow=(0, 0), smile=.45, head=(6, 0, 0), look=(0, -6)); C(mix((.10, -1.0, 1.42), (.12, -.75, 1.42), t / d), (.12, 1.4, 1.28), 35)
def m4(t, d): m2(t, d); B.pose(loc=(-.05, 1.0, 0), rz=-6, op=talk("l5l", t - .08), look=(-14, 0), lid=-.5, brow=(1, 1), smile=-.3); C(mix((.10, -.52, 1.42), (.06, -.35, 1.42), t / d), (-.05, 1.0, 1.37), 38); vis(pins, False)
def m5(t, d): base("c", False); morning(); vis(no_phone, True); vis(TS, True); T.pose(loc=(-.05, 1.0, 0), rz=4, op=talk("l5m", t - .08) * .85, lid=max(-.1, blink(t, 1.2)), brow=(.6, .6), smile=-.05, head=(2, 8, 0)); lit(T, 6); C(mix((.10, -.62, 1.42), (.06, -.45, 1.42), t / d), (-.05, 1.0, 1.36), 38)
def m6(t, d):
    base("c", False, True); morning(); k = talk("l5n", t - .1); u = E(t, .2, .8); fill.data.energy = 12; G.pose(loc=(-.05, 1.0, 0), rz=0, rh=mix((-.25, -.12, .7), (-.15, -.38, 1.10), u), rhr=(0, 0, 0), **{**THING, "op": k * .8, "smile": 1 - .35 * k, "grin": .85 * (1 - k)}, head=(2, 10 * u, 0)); lit(G, 3); under(G, 6)
    e, os_ = ITEMS["badge"]; vis(os_, True); e.location = (-.20, 1 - .43, 1.17 * u + .5 * (1 - u)); e.rotation_euler = (D(90), 0, 0); C(mix((.02, -.72, 1.40), (-.02, -.38, 1.39), t / d), (-.07, 1.0, 1.31), 36)


# shot, seconds after its line (the recordings end in .8 s of room), line, when it starts
q = lambda fn, cue, extra=-.35, at=.05: (fn, extra, cue, at)
MINE = {
    "my_badge": [q(b1, "l1a"), q(b2, "l1b", -.3), q(b3, "l1c", 0, .55), q(b4, "l1d", at=.08), q(b5, "l1e"), q(b6, "l1f", at=.08), q(b7, "l1g"), q(b8, "l1h", at=.08), q(b9, "l1i"), q(b10, "l1j", -.1, .4), q(b11, "l1k", -.2), q(b12, "l1l", .1), q(b13, "l1m", .3, .1)],
    "her_glasses": [q(s1, "l2a"), q(s2, "l2b", at=.08), q(s3, "l2c", 0), q(s4, "l2d", at=.08), q(s5, "l2e", 0, .1), q(s6, "l2f", .2, .5), q(s7, "l2g"), q(s8, "l2h", at=.08), q(s9, "l2i", -.1), q(s10, "l2j", .5, .5), q(s11, "l2k"), (s12, 2.2, None, 0), q(s13, "l2l", .2, .3), q(s14, "l2m", .3, .1)],
    "room_ten": [q(r1, "l3a"), q(r2, "l3b", .1), q(r3, "l3c", 0, .1), q(r4, "l3d", -.3, 0), q(r5, "l3e", 1.2, .5), q(r6, "l3f", -.1, .1), q(r7, "l3g"), q(r8, "l3h", .3, .1), q(r9, "l3i", 0, .5), q(r10, "l3j"), q(r11, "l3k", 0, .1), q(r12, "l3l"), q(r13, "l3m", 0, .1), q(r14, "l3n", .9, .1)],
    "tomorrow_calls": [(p1, 1.5, None, 0), q(p2, "l4a"), q(p3, "l4b", -.1), q(p4, "l4c", -.2, .08), q(p5, "l4d"), q(p6, "l4e", .6, .08), q(p7, "l4f", 0, .3), q(p8, "l4g", .1, .08), q(p9, "l4h", 0), q(p10, "l4i", .1, .08), q(p11, "l4j", 0), q(p12, "l4k", 0, .08), q(p13, "l4l", .1), q(p14, "l4m", .1, .5), q(p15, "l4n", -.2), q(p16, "l4o", .7, .1)],
    "one_more_thing": [q(f1, "l5a", -.5, .1), q(f2, "l5b"), q(f3, "l5c", -.5, .1), q(f4, "l5d"), q(f5, "l5e", -.5, .1), q(f6, "l5f", .1, .3), q(f7, "l5g", -.4, .1), q(f8, "l5h"), (f9, 2.0, None, 0), q(m1, "l5i", 0, .08), q(m2, "l5j", 0, .08), q(m3, "l5k", -.2, .08), q(m4, "l5l", -.2, .08), q(m5, "l5m", -.1, .08), q(m6, "l5n", .8, .1)],
}


def noises(ep, at, end):
    from mix import creak, hit, rattle, ring, rise, slam, step, sting
    knock = lambda s: [(step(), s, .7), (step(), s + .22, .7)]
    return {
        "my_badge": lambda: [(hit(), 0, .4), (creak(1.2), at["b3"], .35), (hit(), at["b3"] + .5, .4), (hit(), at["b8"], .3), *knock(at["b10"]), (rise(at["b13"] - at["b11"]), at["b11"], .9), *knock(at["b11"] + 1.1), *knock(at["b11"] + 2.2), (hit(), at["b13"], .7), (sting(2), at["b13"] + .1, .6)],
        "her_glasses": lambda: [(hit(), 0, .4), (hit(), at["s3"], .3), (hit(), at["s6"], .3), (rise(at["s12"] - at["s9"]), at["s9"], .8), (hit(), at["s12"] + .5, .6), (sting(1.3), at["s12"] + .5, .5), (hit(), at["s13"] + .5, .5), *[(step(), at["s14"] + .2 + .5 * i, .4) for i in range(7)], (sting(2), at["s14"], .5), (hit(), end - .15, .6)],
        "room_ten": lambda: [(hit(), 0, .4), (hit(), at["r2"], .35), *[(hit(), at["r4"] + s, .35) for s in (0, .95, 1.75)], (hit(), at["r5"], .7), (hit(), at["r8"], .6), (sting(1.2), at["r8"], .5), (creak(), at["r9"], .4), (rise(at["r14"] - at["r11"]), at["r11"], .9), (hit(), at["r14"], .7), (sting(2), at["r14"], .7), (hit(), end - .15, .6)],
        "tomorrow_calls": lambda: [(hit(), 0, .4), (ring(), 0, .4), (ring(), 1.5, .25), (rise(at["p7"] - at["p6"]), at["p6"], .9), (hit(), at["p7"] - .3, .6), (hit(), at["p8"] + .8, .5), (hit(), at["p10"], .6), (sting(1.4), at["p10"], .5), (hit(), at["p14"] + .5, .5), (rise(at["p16"] - at["p14"]), at["p14"], .9), (hit(), at["p16"], .7), (sting(2), at["p16"], .7), (hit(), end - .15, .6)],
        "one_more_thing": lambda: [(hit(), 0, .5), *[(slam(), at["f6"] + .5 + .55 * i, .35) for i in range(3)], (sting(2), at["f7"], .7), (rise(at["f9"] + .9 - at["f8"]), at["f8"], 1), (slam(), at["f9"] + 1.38, 1), (hit(), at["f9"] + 1.38, .8), (hit(), at["m3"] + .1, .3), (rise(at["m6"] - at["m4"]), at["m4"], .8), (hit(), at["m6"], .7), (sting(2), at["m6"], .7), (hit(), end - .15, .6)],
    }[ep]()


def pictures():
    """what the principal's monitor shows"""
    def glasses():
        base("c"); B.pose(loc=(.10, .95, 0), rz=-14, head=(-22, 0, 0), lid=-.2, brow=(.3, .4), rh=(-.17, -.33, 1.0), lh=(.17, -.40, 1.18)); ph(0); hold_torch((.1, -2, .4), .6)
        e, os_ = ITEMS["glasses"]; vis(os_, True); e.location = (.17, .47, 1.33); e.rotation_euler = (D(62), 0, D(-14)); C((-.75, -1.25, 2.25), (.10, 1.2, 1.10), 40)
    return {"glasses": glasses}


def v1():
    head_in_box(1, 2, None); G.pose(head=(0, 8, 0), **THING); G.root.rotation_euler = (D(-90), 0, 0); G.root.scale = (.86,) * 3; G.root.location = (BX, BY - 1.17, .66); aim(cold, (BX, BY - .20, 1.30), (BX, BY + .06, .8)); cold.data.energy = 9; key.data.energy = 5; C((BX, .02, 1.95), (BX, BY - .16, .80), 40)
def v2(): office(1, None, 1, 1); T.pose(loc=(O, .47, -.15), lean=(6, 0), head=(4, 12, 0), **TE, **THING); under(T, 14); C((O - .12, -.92, 1.32), (O + .03, .4, 1.13), 36)
def v3(): r8(1.0, 2); woman(T, 0, (-.14, 1.10, 0), 78, 0, 6); C((1.38, .98, 1.46), (.13, 1.47, 1.24), 25)
def v4(): p9(1, 2); woman(T, 0, (-.56, 1.75, 0), 14, 0, 7); key.data.energy = 7; B.mouth(.5, -.4); C((.02, -.62, 1.46), (-.19, 1.0, 1.22), 33)
def v5(): her(.1, 2, None, .3, e=16); key.data.energy = 5; C((BX - .22, -.52, 1.55), (BX - .02, 1.05, 1.13), 35)
from covers import RED, YELLOW, WHITE  # noqa: E402
COVERS = {
    "my_badge": (v1, [("IT KNOWS", WHITE), ("MY NAME!", RED)], 1), "her_glasses": (v2, [("THAT'S NOT", WHITE), ("MADAM!", RED)], 2), "room_ten": (v3, [("DON'T OPEN", WHITE), ("DOOR 10!", YELLOW)], 3),
    "tomorrow_calls": (v4, [("SHE'S", WHITE), ("BEHIND YOU", RED)], 4), "one_more_thing": (v5, [("YOU", WHITE), ("OR HER?", YELLOW)], 5),
}


if __name__ == "__main__":
    if sys.argv[1] == "covers": from covers import make; make(COVERS)
    else: main(MINE, LINES, noises, pictures(), phone={"l4c", "l4e", "l4g", "l4i", "l4k", "l4m"})
