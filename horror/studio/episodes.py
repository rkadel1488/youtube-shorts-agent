"""The daily episodes 2 to 4. Same cast and sets as Room 9, cut faster: 15 drawings a second, a new shot every 2 seconds.

    python episodes.py cctv | still two_guards:1.2 ... | render two_guards | finish two_guards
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
    G.pose(loc=(2.10 - .10 * E(t, 0, d), 1.6 + shake * math.sin(t * 38) * .012, 0), rz=-90, op=talk(cue, t - .1), **k); glasscam(t, d, a, b); hinge.rotation_euler[2] = D(shake * .5 * math.sin(t * 38))
def h5(t, d): inside(t, d, "e4e", -1.2, -.5, 1, lid=-.8, brow=(.9, 1), smile=-.35, look=(0, -8))
def h6(t, d):
    base("c"); n_(False, 0); u = E(t, .75, 1.25); B.pose(loc=(-.10, 2.3 + .95 * t, 0), rz=180, walk=.95 * t / .72, step=.18, head=(0, 8 * u, 78 * u), look=(16 * u, 0), op=talk("e4f", t - .35) * u, rh=(-.17, -.33, .95), **SMILE); ph(0); hold_torch((.2, 9, .3)); key.data.energy = 0; under(B, 5 * u)
    C(mix((.35, .25, 1.40), (.30, .75, 1.42), t / d), (-.08, 3.2, 1.24), 38)
def h7(t, d): inside(t, d, "e4g", -.1, .75, .5 * (t > 1.0), lid=-1, brow=(1.2, 1), smile=-.5)


# shot, extra seconds after its line (or its whole length), line, when the line starts
EPISODES = {
    "two_guards": [(g1, .25, "e2a", .12), (g2, .45, "e2b", .1), (g3, .75, "e2c", .1), (g4, .55, "e2d", .1), (g5, .70, "e2e", .75), (g6, .25, "e2f", .12), (g7, 2.2, None, 0)],
    "do_not_close_it": [(d1, .15, "e3a", .1), (d2, .35, "e3b", .08), (d3, 1.3, None, 0), (d4, .35, "e3e", .08), (d5, .55, "e3c", 1.0), (d6, 1.4, "e3d", .55)],
    "goodnight_bikash": [(h1, .15, "e4a", .05), (h2, .5, "e4b", .05), (h3, .20, "e4c", .08), (h4, .25, "e4d", .08), (h5, .5, "e4e", .1), (h6, .5, "e4f", .35), (h7, 1.0, "e4g", .1)],
}


def plan(ep):
    """[(shot function, first frame, frames, line, second in the film when it starts)]"""
    out, f = [], 0
    for fn, extra, cue, at in EPISODES[ep]:
        n = round((extra + (at + L(cue) if cue else 0)) * FPS15)
        out.append((fn, f, n, cue, f / FPS15 + at)); f += n
    return out, f / FPS15


def draw(fn, i, n, path):
    fn(i / FPS15, n / FPS15); S.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)


def cctv():
    size = S.render.resolution_x, S.render.resolution_y; S.render.resolution_x, S.render.resolution_y = 960, 660
    wave = lambda x: dict(lh=(.36 + x, -.06, 1.42), lhr=(0, x * 160, 0), lp=(.6, .2, -.6))
    for name, bk, gk in (("wave0", {}, wave(-.06)), ("wave1", {}, wave(.08)), ("stare", dict(rz=-14, head=(-24, 0, 0), **SMILE), dict(rz=-12, head=(-22, 10, 0)))):
        base("c", g=True); n_(False, 0); B.pose(**{**dict(loc=(.38, .95, 0), lid=-.2, rh=(-.17, -.33, 1.0)), **({} if name == "stare" else EAR), **bk}); ph(name != "stare"); hold_torch((.1, -2, .4), .6)
        G.pose(**{**dict(loc=(-.42, 2.1, 0) if name != "stare" else (-.34, 1.10, 0), rz=-10, head=(-14, 8, 0)), **SMILE, **gk}); under(G, 4)
        C((-1.1, -1.7, 2.45), (.12, 1.4, 1.05), 33 if name != "stare" else 38); cd.sensor_fit = "HORIZONTAL"; lamp.data.energy = 60; fill.data.energy = 30; Y.samples = 40
        S.render.filepath = os.path.abspath("cctv_raw.jpg"); bpy.ops.render.render(write_still=True)
        im = ImageOps.colorize(ImageOps.autocontrast(Image.open("cctv_raw.jpg").convert("L"), cutoff=1), (4, 14, 12), (170, 235, 215)); dr = ImageDraw.Draw(im)
        for y in range(0, im.height, 4): dr.line((0, y, im.width, y), fill=(8, 22, 20))
        ft = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 44); dr.text((34, 26), "CAM 04  CORRIDOR", font=ft, fill=(225, 255, 245)); dr.text((34, im.height - 78), "00:52:0" + ("9" if name == "stare" else "3"), font=ft, fill=(225, 255, 245)); im.save(f"cctv_{name}.png")
    cd.sensor_fit = "AUTO"; S.render.resolution_x, S.render.resolution_y = size; Y.samples = 6


if __name__ == "__main__":
    job, *names = sys.argv[1:]
    if job == "cctv":
        cctv()
    elif job == "still":
        for a in names:
            ep, t = a.split(":"); i = round(float(t) * FPS15)
            fn, f, n, *_ = next(s for s in plan(ep)[0] if s[1] <= i < s[1] + s[2]); draw(fn, i - f, n, f"st/{ep}_{t}.jpg")
    elif job == "render":
        for ep in names:
            for fn, f, n, *_ in plan(ep)[0]:
                for i in range(n):
                    p = f"frames/{ep}/{f + i:04d}.jpg"
                    if not os.path.exists(p): draw(fn, i, n, p)
            print("done", ep, flush=True)
    elif job == "finish":
        from mix import finish
        for ep in names: finish(ep, *plan(ep), FPS15)
