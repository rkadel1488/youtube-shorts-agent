"""Episodes 2 to 5. Same cast and sets as Room 9, cut faster: 15 drawings a second, a new shot every 2 seconds.

    python episodes.py cctv | plan | still x2a:1.2 ... | render two_guards | finish two_guards
"""
import subprocess
import sys

from film import *  # the school, the cast, the camera helpers
from PIL import Image, ImageDraw, ImageFont, ImageOps

FPS15 = 15
L = lambda cue: sf.info(f"aud/{cue}.wav").duration
SCREEN = next(n for n in sm.node_tree.nodes if n.type == "TEX_IMAGE")
thapa = [T.root, *T.root.children_recursive]
torch_objs = [torch, *torch.children_recursive]
cold = light("cold", "AREA", (0, 0, 0), (0, 0, 1), 0, (.45, .75, 1), .35)
RIM = rim.location.copy(), rim.rotation_euler.copy()


def base(room, b=True, g=False):
    world(room, b, g)
    vis(thapa, room == "o"); vis([cold], room == "c")
    key.data.color = (1, .78, .55); cold.data.energy = 0
    rim.location, rim.rotation_euler = RIM
    for o in torch_objs: o.hide_render = room != "c" or not b


def under(actor, e):
    """cold light from below, only ever on the one who should not be there"""
    bpy.context.view_layer.update(); m = actor.H.matrix_world
    aim(cold, m @ V((.05, -.75, -.55)), m @ V((0, -.1, 0))); cold.data.energy = e


SMILE = dict(smile=1, grin=.85, lid=-.55, brow=(-.3, -.6))


def monitor(t, d, name, zoom=.12):
    base("o"); vis(thapa, False)
    p = os.path.abspath(name)
    SCREEN.image = bpy.data.images.load(p, check_existing=True)
    m = mon.matrix_world @ V((0, -.027, .30)); n = V((-math.sin(D(20)), math.cos(D(20)), 0))
    C(m + n * (1.12 - zoom * t / d) + V((0, 0, .03)), m, 40)


def thapa_face(t, cue, at=.12, **k):
    base("o"); tp(t, rz=2, op=talk(cue, t - at) * .85, head=(1 + 2 * math.sin(t * 3), 3, 0), look=(0, 0), lean=(6, 0), lid=max(k.pop("lid", -.15), blink(t, .45)), brow=k.pop("brow", (.4, .5)), smile=-.2)
    C(mix((O - .14, -.86, 1.30), (O - .08, -.62, 1.29), t / 2.2), (O + .02, .4, 1.26), 46)


# ---------------------------------------------------------------- 2. The camera shows two guards
def g1(t, d): thapa_face(t, "e2a")
def behind(t, cue, near, g=True, at=.1, voice=None, **k):
    base("c", g=g); B.pose(loc=(0, 1.0, 0), op=talk(cue, t - at) if cue else .12, rh=(-.17, -.33, 1.0), **EAR, **k); ph(1); hold_torch((.35, -2, .7), .6)
    if g: G.pose(loc=(-.52, 2.75 - .35 * t, 0), rz=8, head=(0, 12, 0), **SMILE); under(G, 5)
    C(mix((.10, -.72, 1.42), (.08, -.72 + near, 1.42), t / 1.8), (-.06, 1.0, 1.36), 38)
def g2(t, d): behind(t, "e2b", .10, head=(0, 5, -4 * E(t, .5, .9)), look=(3, 0), lid=max(-.1, blink(t, .2)), brow=(.4, .4), smile=.05)
def g3(t, d): monitor(t, d, f"cctv_wave{int(t * 5) % 2}.png")
def g4(t, d): behind(t, None, .22, look=(-22 * E(t, .15, .5), 0), lid=-.9, brow=(1.1, 1), smile=-.45, head=(0, 5, 0))
def g5(t, d):
    base("c"); u = E(t, .05, .75); B.pose(loc=(0, 1.0, 0), rz=175 * u, rh=(-.17, -.33, 1.05), head=(0, 0, 10 * math.sin(t * 5) * u), op=0); ph(0)
    a = D(175 * u); hold_torch((3 * math.sin(a) + .3 * math.sin(t * 4), 1 - 3 * math.cos(a), .9)); C(mix((-.30, -1.5, 1.45), (-.24, -1.1, 1.45), t / d), (.05, 1.6, 1.12), 34)
def g6(t, d): thapa_face(t, "e2f", lid=-.6, brow=(1, .9))
def g7(t, d): monitor(t, d, "cctv_stare.png", .62)


# ---------------------------------------------------------------- 3. Do not close it
note = [box("note", (X - .012, DY - HW - .36, 1.50), (.006, .50, .62), None, mat("notep", (.72, .66, .50), .9), 0)]
for i, w in enumerate(("IF ROOM 9", "IS OPEN,", "DO NOT", "CLOSE IT.")):
    note.append(text(w, (X - .018, DY - HW - .36, 1.70 - .135 * i), (D(90), 0, D(-90)), .082, mat("ink_red" if i > 1 else "ink", (.35, .01, .008) if i > 1 else (.01, .01, .012), .6)))
def n_(on, open_=1): vis(note, on); hinge.rotation_euler[2] = D(-88 * open_)
def d1(t, d):
    base("c"); n_(True); B.pose(loc=(-.1, .3, 0), rz=90, rh=(-.19, -.30, 1.1)); vis([o for o in bik if o not in torch_objs and o is not key], False); hold_torch((1.4, .85 + .15 * t / d, 1.55 + jit(t, 1, .01)), .5); vis([beam], False)
    C(mix((.02, .84, 1.50), (.30, .83, 1.50), t / d), (1.4, .82, 1.50), 34)
def d_face(t, cue, z0, z1, d, **k):
    base("c", g=k.pop("g", False)); n_(False, k.pop("open_", 1)); B.pose(loc=(.35, 1.6, 0), rz=90, op=talk(cue, t - .08) if cue else k.pop("op", 0), rh=(-.19, -.30, 1.02), **k); ph(0); hold_torch((1.4, 1.6 + jit(t, 1, .02), 1.3))
    C(mix((1.32, 1.22, 1.42), (.35, 1.6, 1.42), z0 + (z1 - z0) * t / d), (.35, 1.6, 1.405), 40)
def d2(t, d): d_face(t, "e3b", 0, .10, d, brow=(.2, -.2), lid=max(.12, blink(t, 1.1)), smile=.25, head=(0, 6, 5 * math.sin(t * 4)), look=(-6, 0))
def d3(t, d):
    base("c"); u = E(t, .15, .62); u = u ** 1.6; n_(True, 1 - u); x = .52 - .30 * E(t, .1, .7)
    B.pose(loc=(x, 1.5, 0), rz=78, lean=(8 * (1 - u), 0), rh=(-.17, -.33, 1.0), lh=mix((.20, -.44, 1.08), (.24, -.22, .95), u), lid=.1, brow=(.1, -.2), smile=.2); ph(0); hold_torch((1.45, 1.5, 1.1))
    s = .02 * math.exp(-max(0, t - .62) * 9) * math.sin(t * 70) if t > .62 else 0
    C((-1.0, -.55 + s, 1.32 + s), (.70, 1.6, 1.15), 38)
def d4(t, d): d_face(t, "e3e", .04, .12, d, open_=0, brow=(.3, -.2), lid=max(.05, blink(t, .15)), smile=.55, head=(4 * E(t, .3, .6), 5, 0))
def d5(t, d):
    base("c", False); n_(False, 0); B.pose(loc=(-.2, 1.5, 0), rz=90, rh=(-.17, -.33, 1.1)); hold_torch((1.4, 1.6 + jit(t, .8, .02), 1.45), .5)
    for o in torch_objs + [beam]: o.hide_render = o.type != "LIGHT"
    spot.hide_render = False; C(mix((.15, 1.38, 1.50), (.62, 1.5, 1.49), E(t, 0, d)), (1.45, 1.6, 1.50), 40)
def d6(t, d):
    u = E(t, .0, .7); k = talk("e3d", t - .55)
    d_face(t, None, .0, .10, d, g=True, open_=0, lid=-1, brow=(1.2, 1), smile=-.5, op=.15 + .25 * E(t, .5, 1), look=(26 * E(t, .5, .8), 0), head=(0, 0, jit(t, 3, .5)))
    C(mix((1.32, 1.42, 1.44), (1.16, 1.46, 1.43), t / d), (.15, 1.82, 1.41), 33); G.pose(loc=(-.10, 1.74 + .46 * u, .04), rz=72, head=(2, 14 * u, 0), op=k * .8, **{**SMILE, "smile": 1 - .35 * k, "grin": .85 * (1 - k)}); under(G, 5)


# ---------------------------------------------------------------- 4. Goodnight, Bikash
def dark(t, d, z0, z1, phone_on=False, **k):
    """Inside Room 9, though nobody has noticed yet: no torch, no corridor lamp, a cold light."""
    base("c"); n_(False, 0); B.pose(loc=(2.35, 2.3, 0), **(EAR if phone_on else {}), **k); ph(phone_on); hold_torch((2.3, -2, .8), .5)
    for o in torch_objs: o.hide_render = True
    key.data.color = (.62, .80, 1); key.data.energy = 5; aim(rim, (3.2, 3.6, 2.3), (2.35, 2.3, 1.4)); rim.data.energy = 26
    C(mix((2.20, 1.05, 1.42), (2.35, 2.3, 1.42), z0 + (z1 - z0) * t / d), (2.36, 2.3, 1.40), 40)
def h1(t, d): dark(t, d, 0, .05, op=talk("e4a", t - .05), smile=.45, lid=max(.12, blink(t, .9)), brow=(.2, -.1), head=(2, 5, 0))
def h2(t, d): dark(t, d, .10, .24, op=.22 * E(t, .5, .9), smile=.4 - .9 * E(t, .3, .7), lid=.1 - 1.1 * E(t, .3, .6), brow=(1.1 * E(t, .3, .7), 1 * E(t, .3, .7)), look=(18 * E(t, .7, 1), 0), head=(0, 5 - 5 * E(t, .3, .6), 0))
def h3(t, d): dark(t, d, .02, .10, True, op=talk("e4c", t - .08), lid=max(-.4, blink(t, .7)), brow=(.7, .8), smile=-.1, head=(0, 4, 6))
def h4(t, d): dark(t, d, .12, .24, True, op=.18 * E(t, 1.5, 2), lid=max(-.3 - .6 * E(t, 1.3, 1.9), blink(t, .6)), brow=(.5 + .6 * E(t, 1.3, 1.9), .9), smile=-.2 - .25 * E(t, 1.4, 2), look=(-14 * E(t, 1.7, 2.1), 0))
def inside(t, d, cue, a, b, shake=0, **k):
    base("c", False, True); n_(False, 0); refl(1); B.pose(loc=(-.3, 1.5, 0), rz=90); hold_torch((1.45, 1.3, 1.0), .25); key.data.energy = 0
    G.pose(loc=(2.10 - .10 * E(t, 0, d), 1.6 + shake * math.sin(t * 38) * .012, 0), rz=-90, op=talk(cue, t - .1) if cue else 0, **k); glasscam(t, d, a, b); hinge.rotation_euler[2] = D(shake * .5 * math.sin(t * 38))
def h5(t, d): inside(t, d, "e4e", -1.2, -.5, 1, lid=-.8, brow=(.9, 1), smile=-.35, look=(0, -8))
def h6(t, d):
    base("c"); n_(False, 0); u = E(t, .75, 1.25); B.pose(loc=(-.10, 2.3 + .95 * t, 0), rz=180, walk=.95 * t / .72, step=.18, head=(0, 8 * u, 78 * u), look=(16 * u, 0), op=talk("e4f", t - .35) * u, rh=(-.17, -.33, .95), **SMILE); ph(0); hold_torch((.2, 9, .3)); key.data.energy = 0; under(B, 5 * u)
    C(mix((.35, .25, 1.40), (.30, .75, 1.42), t / d), (-.08, 3.2, 1.24), 38)
def h7(t, d): inside(t, d, "e4g", -.1, .75, .5 * (t > 1.0), lid=-1, brow=(1.2, 1), smile=-.5)


# ---------------------------------------------------------------- the longer cut of 2 to 4
def x2a(t, d): monitor(t, d, "cctv_two.png", .30)
def x2b(t, d): behind(t, "x2b", .10, head=(0, 5, 5 * math.sin(t * 3)), look=(0, 0), lid=max(.12, blink(t, 1.5)), brow=(.5, -.2), smile=.3); G.pose(loc=(-.55, 2.5, 0), rz=8, head=(0, 14, 0), **SMILE); under(G, 5)
def x2c(t, d): thapa_face(t, "x2c", lid=-.35, brow=(.8, .8))
def xblink(t, d):
    """It only moves while his eyes are shut."""
    near = (t > .75) + (t > 1.75); shut = max(blink(t, .75), blink(t, 1.75))
    behind(t, None, .16, head=(0, 5, 0), look=(-10 * (t > 1.95), 0), lid=max(-.5, min(1, shut * 1.6)), brow=(.8, .9), smile=-.3)
    G.pose(loc=((-.60, 3.6, 0), (-.50, 2.3, 0), (-.40, 1.62, 0))[near], rz=8, head=(0, 14, 0), **SMILE); under(G, 5)
def x2d(t, d): behind(t, "x2d", .10, look=(-18, 0), lid=-1, brow=(1.2, 1), smile=-.4, head=(0, 5, jit(t, 3, .6))); G.pose(loc=(-.36, 1.42, 0), rz=14, head=(0, 16 + 4 * math.sin(t * 2), 0), **{**SMILE, "op": .15}); under(G, 5)
def x2e(t, d): thapa_face(t, "x2e", lid=-.5, brow=(1, 1))
def xwalk(t, d):
    base("c", g=True); y = 4.6 - .62 * t; w = .62 * t / .72; B.pose(loc=(.12, y, 0), walk=w, step=.16, lid=-.9, brow=(1.1, 1), smile=-.4, head=(0, 0, 0), look=(-14 * math.sin(t * 2), 0), **TH); ph(0); hold_torch((.1, y - 3, .5), .8)
    G.pose(loc=(-.36, y + 1.0, 0), rz=4, walk=w, step=.16, head=(0, 12, 0), **SMILE); under(G, 5); C(mix((-.15, .2, 1.05), (-.10, .45, 1.10), t / d), (-.05, 3.2, 1.10), 36)
def x2f(t, d): thapa_face(t, "x2f", lid=-.45, brow=(1, .9), at=.15)

def x3a(t, d): behind(t, "x3a", .10, g=False, head=(0, 5, 8), look=(14, 0), lid=max(.05, blink(t, 1.2)), brow=(.4, .1), smile=.1)
def x3b(t, d): thapa_face(t, "x3b", lid=.02, brow=(.7, .1))
def x3c(t, d): behind(t, "x3c", .12, g=False, head=(3, 5, 10), look=(16, -4), lid=max(.05, blink(t, .9)), brow=(.3, .1), smile=.15)
def x3d(t, d): thapa_face(t, "x3d", lid=-.7, brow=(1.1, 1))
def x3e(t, d):
    base("c", False); n_(True, 1); B.pose(loc=(-.4, 1.4, 0), rz=90, rh=(-.17, -.33, 1.1)); hold_torch((1.45, 1.6 + jit(t, .8, .03), 1.2), .8); spot.hide_render = False
    C(mix((-.95, 1.0, 1.35), (-.35, 1.25, 1.35), E(t, 0, d)), (1.45, 1.55, 1.25), 34)
def x3f(t, d): thapa_face(t, "x3f", lid=-.5, brow=(1, .9))
def x3g(t, d): behind(t, "x3g", .10, g=False, head=(0, 5, 6 * math.sin(t * 3)), lid=max(.15, blink(t, .3)), brow=(.4, -.3), smile=.4)
def x3h(t, d): thapa_face(t, "x3h", lid=-.5, brow=(1, .9))
def x3i(t, d): behind(t, "x3i", .14, g=False, look=(18 * E(t, .9, 1.3), 0), lid=-.6, brow=(.9, .9), smile=-.25, head=(0, 5, 0))
def x3j(t, d): thapa_face(t, "x3j", lid=-.75, brow=(1.1, 1))

def x4a(t, d): dark(t, d, .04, .10, True, op=talk("x4a", t - .1), lid=max(-.2, blink(t, 1.2)), brow=(.6, .4), smile=.1, head=(0, 4, 5 * math.sin(t * 4)))
def x4b(t, d): dark(t, d, .14, .24, True, op=.2 * E(t, 1.4, 1.9), lid=max(-.4 - .6 * E(t, 1.3, 1.8), blink(t, .5)), brow=(.6 + .6 * E(t, 1.3, 1.8), 1), smile=-.4)
def x4c(t, d): dark(t, d, .02, .08, op=talk("x4c", t - .1), look=(26 * math.sin(t * 3), 6 * math.sin(t * 2)), head=(0, 0, 22 * math.sin(t * 2.6)), lid=-.7, brow=(.9, 1), smile=-.35)
def x4d(t, d):
    dark(t, d, 0, 0, op=talk("x4d", t - .15), rz=40, head=(0, 0, 30 * math.sin(t * 2)), lid=-.8, brow=(1, 1), smile=-.4)
    fill.location = (3.0, .2, 2.5); fill.data.energy = 14; C(mix((2.75, -.75, 1.75), (2.70, -.45, 1.65), t / d), (2.75, 2.2, .95), 30)
def outside(t, d, cue, z):
    d_face(t, cue, z, z + .08, d, open_=0, lid=-.55, brow=(-.3, -.6), head=(2, 9, 0)); k = talk(cue, t - .08); B.mouth(k * .8, 1 - .35 * k, grin=.85 * (1 - k)); hold_torch((1.4, 1.6, 1.3), .25); under(B, 6)
def x4e(t, d): outside(t, d, "x4e", .02)
def x4f(t, d): inside(t, d, "x4f", -.4, .1, 0, lid=-1, brow=(1.1, 1), smile=-.4)
def x4g(t, d): outside(t, d, "x4g", .14)
def x4h(t, d): inside(t, d, "x4h", -.7, -.1, 1, lid=-1, brow=(1.2, 1), smile=-.5, head=(0, 6 * math.sin(t * 9), 0))
def x4i(t, d):
    base("c"); n_(False, 0); B.pose(loc=(0, 4.2 + .85 * t, 0), rz=180, walk=.85 * t / .72, step=.18, head=(0, 5, 0), rh=(-.17, -.33, .95), **EAR); ph(1); hold_torch((.1, 11, .3)); key.data.energy = 0
    C(mix((.30, 1.2, 1.35), (.25, 1.7, 1.38), t / d), (0, 5.2, 1.15), 36)


# ---------------------------------------------------------------- 5. One question
no_phone = [o for o in thapa if o is not tel and o not in tel.children_recursive]
def ladies(t, op=0, at=(.30, .95), rz=90, **k):
    """Principal Thapa in the corridor, without her telephone."""
    vis(no_phone, True); T.pose(**{**dict(loc=(at[0], at[1], 0), rz=rz, op=op, smile=-.2, lid=-.2, brow=(.4, .4)), **k})
def lit(actor, e=6, col=(1, .80, .60)):
    bpy.context.view_layer.update(); m = actor.H.matrix_world; aim(key, m @ V((.10, -.95, -.30)), m @ V((0, -.1, 0))); key.data.energy = e; key.data.color = col; vis([key], True)
def lady_cu(t, d, cue, z, at=.1, **k):
    base("c", False); n_(False, k.pop("open_", 0)); ladies(t, talk(cue, t - at) * .85 if cue else 0, (.35, 1.6), **k); lit(T)
    C(mix((1.32, 1.22, 1.44), (.35, 1.6, 1.44), z + .07 * t / d), (.35, 1.6, 1.42), 40)
def e1(t, d): inside(t, d, "e5a", -.5, .25, 1, lid=-1, brow=(1.2, 1), smile=-.45, head=(0, 7 * math.sin(t * 9), 0))
def two_shot(t, d, cue, who, zoom=0, **k):
    """She stands at the door of Room 9 and he stands at her shoulder."""
    base("c"); n_(False, 0); ladies(t, talk(cue, t - .1) * .85 if who == "T" else 0, (.40, 1.45), rz=60, look=(0, 0), **k)
    o = talk(cue, t - .1) if who == "B" else 0; B.pose(loc=(.36, 2.30, 0), rz=24, op=o * .8, rh=(-.17, -.33, 1.0), **{**SMILE, "smile": .9 - .3 * o, "grin": .7 * (1 - o)}); ph(0); hold_torch((1.4, 1.7, .9), .5); lit(T, 6); under(B, 4)
    C(mix((1.25, .10, 1.42), (1.12, .30, 1.42), zoom + t / d * .5), (.36, 1.80, 1.36), 36)
def e2(t, d): two_shot(t, d, "e5b", "B", lid=-.1, brow=(.3, .6))
def e3(t, d): lady_cu(t, d, "e5c", 0, lid=max(-.1, blink(t, 1.7)), brow=(-.2, -.2), head=(2 * math.sin(t * 2), 4, 0))
def e4(t, d): outside(t, d, "e5d", .04)
def e5(t, d): inside(t, d, "e5e", -.2, .35, 0, lid=-.8, brow=(1, 1), smile=-.35)
def e6(t, d): lady_cu(t, d, "e5f", .12, lid=-.7 * E(t, 0, .3), brow=(1 * E(t, 0, .3), .6), look=(14, 0))
def e7(t, d): outside(t, d, "e5g", .16)
def e8(t, d):
    base("c", False); shiny(False); u = E(t, .35, 1.9); n_(False, u); ladies(t, 0, (.42 - .12 * u, 1.35), rz=70, lh=mix((.22, -.44, 1.05), (.24, -.25, .95), u)); lit(T, 5)
    C(mix((-1.0, -.65, 1.35), (-.85, -.35, 1.35), t / d), (.75, 1.6, 1.14), 36)
def e9(t, d):
    base("c", g=True); n_(False, 1); vis(bik, False); refl(.5); x = 2.35 - .95 * E(t, 0, 1.6); G.pose(loc=(x, 1.6, 0), rz=-90, walk=(2.35 - x) / .6 if t < 1.6 else None, step=.14, op=talk("e5i", t - 1.0), lid=max(-.2, blink(t, .9)), brow=(.6, .9), smile=.25 * E(t, .8, 1.4)); lit(G, 6 * E(t, .2, 1.4))
    C(mix((.10, 1.25, 1.42), (.22, 1.35, 1.42), t / d), (1.9, 1.6, 1.32), 38)
def e10(t, d): lady_cu(t, d, "e5j", .04, open_=1, lid=-.5, brow=(.8, .8), look=(18 * math.sin(t * 2.5), 0), head=(0, 3, 16 * math.sin(t * 2.2)))
def e11(t, d):
    base("c", False); n_(False, 1); B.pose(loc=(0, 1, 0)); lampflick(t); vis(torch_objs, True); vis([beam, key], False); torch.location = (-.15, 1.6, .045); torch.rotation_euler = (D(1), 0, D(200 + 26 * math.exp(-t * 1.3) * math.sin(t * 6))); spot.data.energy = 150; spot.hide_render = False
    C(mix((.25, -.55, .55), (.20, -.25, .50), t / d), (-.10, 2.4, .42), 30)
def beside(t, d, cue, z, who="B", phone_=True, she={}, **k):
    base("c"); n_(False, 0); B.pose(loc=(.24, 1.0, 0), rz=-4, op=talk(cue, t - .1) if who == "B" and cue else .1, rh=(-.17, -.33, 1.0), **EAR, **k); ph(1); hold_torch((.35, -2, .7), .6)
    ladies(t, at=(-.42, 1.42), rz=10, **she); C(mix((.02, -.90, 1.42), (.0, -.50, 1.42), z + t / d * .3), (.01, 1.0, 1.38), 36)
def e12(t, d): beside(t, d, None, 0, head=(0, 5, 0), lid=max(-.1, blink(t, .4)), brow=(.6, .3), smile=.1 - .4 * E(t, 1.4, 2))
def e13(t, d): thapa_face(t, "e5l", lid=-.2, brow=(.5, .5))
def e14(t, d): monitor(t, d, "cctv_woman.png", .45)
def e15(t, d):
    k = talk("e5n", t - 1.1); u = E(t, .2, .8)
    beside(t, d, None, .5, head=(0, 5, 0), look=(-24 * E(t, .1, .5), 0), lid=-1, brow=(1.2, 1), smile=-.5, she=dict(op=k * .8, smile=1 - .35 * k, grin=.85 * (1 - k) * u, lid=-.6, brow=(-.3, -.6), head=(2, 10 * u, 14 * u), look=(8, 0)))
    under(T, 6 * u)


# shot, extra seconds after its line (or its whole length), line, when the line starts
LEAST = 35  # seconds; no episode may be shorter
EPISODES = {
    "two_guards": [(g1, .25, "e2a", .12), (g2, .45, "e2b", .1), (x2a, .7, "x2a", .15), (x2b, .5, "x2b", .1), (x2c, .55, "x2c", .12), (xblink, 3.2, None, 0), (g3, .75, "e2c", .1), (g4, .55, "e2d", .1), (x2d, .6, "x2d", .1),
                   (x2e, .5, "x2e", .12), (xwalk, 3.8, None, 0), (g5, .70, "e2e", .75), (x2f, .5, "x2f", .15), (g6, .25, "e2f", .12), (g7, 2.2, None, 0)],
    "do_not_close_it": [(d1, .15, "e3a", .1), (d2, .35, "e3b", .08), (x3a, .4, "x3a", .1), (x3b, .5, "x3b", .12), (x3c, .4, "x3c", .1), (x3d, .5, "x3d", .12), (x3e, .9, "x3e", .7), (x3f, .5, "x3f", .12), (x3g, .4, "x3g", .1),
                        (d3, 1.3, None, 0), (d4, .35, "e3e", .08), (x3h, .4, "x3h", .12), (d5, .55, "e3c", 1.0), (x3i, .6, "x3i", .1), (x3j, .6, "x3j", .12), (d6, 1.4, "e3d", .55)],
    "goodnight_bikash": [(h1, .15, "e4a", .05), (h2, .5, "e4b", .05), (h3, .20, "e4c", .08), (h4, .25, "e4d", .08), (x4a, .35, "x4a", .1), (x4b, .5, "x4b", .1), (x4c, .4, "x4c", .1), (x4d, .7, "x4d", .15), (h5, .5, "e4e", .1),
                         (x4e, .4, "x4e", .08), (x4f, .45, "x4f", .1), (x4g, .5, "x4g", .08), (h6, .5, "e4f", .35), (x4h, .3, "x4h", .1), (x4i, .6, "x4i", .2), (h7, 1.0, "e4g", .1)],
    "one_question": [(e1, .45, "e5a", .1), (e2, .5, "e5b", .1), (e3, .5, "e5c", .1), (e4, .5, "e5d", .08), (e5, .6, "e5e", .1), (e6, .7, "e5f", .3), (e7, .7, "e5g", .08), (e8, .6, "e5h", .3), (e9, .7, "e5i", 1.0),
                     (e10, .5, "e5j", .1), (e11, 2.4, None, 0), (e12, .5, "e5k", .3), (e13, .6, "e5l", .12), (e14, .9, "e5m", .2), (e15, 1.4, "e5n", 1.1)],
}


def plan(ep):
    """[(shot function, first frame, frames, line, second in the film when it starts)]"""
    out, f = [], 0
    for fn, extra, cue, at in EPISODES[ep]:
        n = round((extra + (at + L(cue) if cue else 0)) * FPS15)
        out.append((fn, f, n, cue, f / FPS15 + at)); f += n
    assert f / FPS15 >= LEAST, f"{ep} is {f / FPS15:.1f} s, at least {LEAST} s are wanted"
    return out, f / FPS15


def draw(fn, i, n, path):
    fn(i / FPS15, n / FPS15); S.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)


def cctv():
    size = S.render.resolution_x, S.render.resolution_y; S.render.resolution_x, S.render.resolution_y = 960, 660
    wave = lambda x: dict(lh=(.36 + x, -.06, 1.42), lhr=(0, x * 160, 0), lp=(.6, .2, -.6))
    far = dict(loc=(-.45, 3.3, 0))
    for name, bk, gk in (("two", {}, far), ("woman", dict(loc=(.38, .95, 0)), {}), ("wave0", {}, wave(-.06)), ("wave1", {}, wave(.08)), ("stare", dict(rz=-14, head=(-24, 0, 0), **SMILE), dict(rz=-12, head=(-22, 10, 0)))):
        base("c", g=True); n_(False, 0); B.pose(**{**dict(loc=(.38, .95, 0), lid=-.2, rh=(-.17, -.33, 1.0)), **({} if name == "stare" else EAR), **bk}); ph(name != "stare"); hold_torch((.1, -2, .4), .6)
        if os.path.exists(f"cctv_{name}.png"): continue
        G.pose(**{**dict(loc=(-.42, 2.1, 0) if name != "stare" else (-.34, 1.10, 0), rz=-10, head=(-14, 8, 0)), **SMILE, **gk}); under(G, 4)
        if name == "woman": vis(gl, False); cold.data.energy = 0; ladies(0, 0, (-.34, 1.10), rz=-12, head=(-22, 8, 0), **SMILE); under(T, 4)
        C((-1.1, -1.7, 2.45), (.12, 1.4, 1.05), 38 if name in ("stare", "woman") else 33); cd.sensor_fit = "HORIZONTAL"; lamp.data.energy = 60; fill.data.energy = 30; Y.samples = 40
        tape(name, "9" if name == "stare" else "3")
    cd.sensor_fit = "AUTO"; S.render.resolution_x, S.render.resolution_y = size; Y.samples = 6


def tape(name, second="3", label="CAM 04  CORRIDOR"):
    """render the view as the school's old camera sees it"""
    S.render.filepath = os.path.abspath("cctv_raw.jpg"); bpy.ops.render.render(write_still=True)
    im = ImageOps.colorize(ImageOps.autocontrast(Image.open("cctv_raw.jpg").convert("L"), cutoff=1), (4, 14, 12), (170, 235, 215)); dr = ImageDraw.Draw(im)
    for y in range(0, im.height, 4): dr.line((0, y, im.width, y), fill=(8, 22, 20))
    ft = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 44); dr.text((34 if "04" in label else 205, 26), label, font=ft, fill=(225, 255, 245)); dr.text((34 if "04" in label else 205, im.height - 78), "00:52:0" + second, font=ft, fill=(225, 255, 245)); im.save(f"cctv_{name}.png")


def main(series, lines=None, sounds=None, pictures=None, phone=()):
    """a series: its shots, what is said, its sound effects, extra pictures for the monitor, the lines heard through a phone"""
    EPISODES.clear() if lines else None; EPISODES.update(series)
    job, *names = sys.argv[1:]
    if job == "cctv" and pictures:
        size = S.render.resolution_x, S.render.resolution_y; S.render.resolution_x, S.render.resolution_y = 960, 660
        for name, fn in pictures.items(): fn(); cd.sensor_fit = "HORIZONTAL"; lamp.data.energy = 60; fill.data.energy = 30; Y.samples = 40; tape(name)
    elif job == "cctv":
        cctv()
    elif job == "still":
        for a in names:
            name, t = a.split(":")
            fn, _, n, *_ = next(s for ep in EPISODES for s in plan(ep)[0] if s[0].__name__ == name); draw(fn, round(float(t) * FPS15), n, f"st/{name}_{t}.jpg")
    elif job == "plan":
        for ep in EPISODES: print(ep, round(plan(ep)[1], 1), [(s[0].__name__, s[2]) for s in plan(ep)[0]])
    elif job == "render":
        for ep in names:
            for fn, f, n, *_ in plan(ep)[0]:
                for i in range(n):
                    p = f"frames/{fn.__name__}/{i:04d}.jpg"
                    if not os.path.exists(p): draw(fn, i, n, p)
            print("done", ep, flush=True)
    elif job == "part":  # python episodes.py part 3 20 one_question ...   the 3rd of 20 equal shares, for .github/workflows/render_horror.yml
        k, of, names = int(names[0]), int(names[1]), names[2:]
        todo = [(fn, i, n) for ep in names for fn, _, n, *_ in plan(ep)[0] for i in range(n)]
        for fn, i, n in todo[len(todo) * (k - 1) // of:len(todo) * k // of]: draw(fn, i, n, f"frames/{fn.__name__}/{i:04d}.jpg")
    elif job == "finish":
        import mix
        if lines: mix.LINES, mix.PHONE, mix.ECHO, mix.effects = lines, set(phone), set(), sounds
        for ep in names: mix.finish(ep, *plan(ep), FPS15)


if __name__ == "__main__": main(EPISODES)
