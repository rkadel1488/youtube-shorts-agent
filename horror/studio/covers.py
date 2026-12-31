"""Thumbnails, 1080x1920. python covers.py [episode ...]  -> ../episodes/<name>/cover.jpg

Words sit between y=250 and y=1670: YouTube and Instagram grids cut the top and the bottom off.
Anton is (c) 2020 The Anton Project Authors, SIL Open Font License 1.1.
"""
import sys

from episodes import *
from PIL import ImageEnhance, ImageFilter

RED, YELLOW, WHITE = (255, 32, 24), (255, 214, 10), (255, 255, 255)


def c1():
    base("c", False, True); refl(1); B.pose(loc=(-.3, 1.5, 0), rz=90); hold_torch((1.45, 1.3, 1.0), .3); key.data.energy = 0
    G.pose(loc=(1.98, 1.6, 0), rz=-90, head=(4, 12, 0), **{**SMILE, "lid": -.9}); under(G, 22); spot.hide_render = True; shiny(False)
    C((.74, 1.50, 1.46), (1.98, 1.56, 1.27), 34)
def c2():
    behind(0, None, 0, look=(-24, 0), lid=-1, brow=(1.2, 1), smile=-.5, head=(0, 5, 0)); B.mouth(.5, -.4)
    G.pose(loc=(-.52, 1.55, 0), rz=12, head=(0, 14, 0), **{**SMILE, "lid": -.9}); under(G, 8); C((.02, -.62, 1.46), (-.17, 1.0, 1.25), 34)
def c3():
    base("c", g=True); n_(False, 1); refl(.4); B.pose(loc=(.62, 1.05, 0), rz=-14, head=(0, 4, 4), look=(20, 0), lid=-1, brow=(1.2, 1), smile=-.5, op=.5, rh=(-.17, -.33, 1.0)); ph(0); hold_torch((1.2, -1, .8), .6)
    G.pose(loc=(1.66, 1.95, 0), rz=-31, head=(2, 10, 0), **{**SMILE, "lid": -.9}); under(G, 8); C((.22, -.42, 1.46), (.92, 1.4, 1.22), 34)
def c4():
    outside(1.0, 2, "x4g", .02); B.pose(loc=(.35, 1.6, 0), rz=72, head=(4, 10, 0), rh=(-.19, -.30, 1.02), **{**SMILE, "lid": -.95}); hold_torch((1.4, 1.6, 1.3), .3); under(B, 9); C((1.33, 1.12, 1.44), (.35, 1.66, 1.27), 31)
def c5():
    e15(3.4, 4.2); B.mouth(.45, -.5); under(T, 8); C((.0, -.82, 1.46), (-.07, 1.0, 1.22), 34)


# picture, words with their colours, part
COVERS = {
    "room_9": (c1, [("THAT'S", WHITE), ("MY VOICE!", RED)], 1),
    "two_guards": (c2, [("WHO'S", WHITE), ("BEHIND YOU?", YELLOW)], 2),
    "do_not_close_it": (c3, [("DON'T", RED), ("CLOSE IT!", WHITE)], 3),
    "goodnight_bikash": (c4, [("IT'S MY", WHITE), ("FACE NOW", RED)], 4),
    "one_question": (c5, [("WHO IS", WHITE), ("SHE?", RED)], 5),
}


def fit(word, wide, tall):
    size = tall
    while ImageFont.truetype("Anton.ttf", size).getlength(word) > wide: size -= 4
    return ImageFont.truetype("Anton.ttf", size)


def lettering(im, words, part, of=5):
    dark = Image.new("L", im.size, 0); ImageDraw.Draw(dark).rectangle((0, 1180, 1080, 1920), fill=215); dark = dark.filter(ImageFilter.GaussianBlur(170))
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, dark); d = ImageDraw.Draw(im)
    fonts = [fit(w, 940, 300) for w, _ in words]; y = 1650
    for (w, col), f in reversed(list(zip(words, fonts))):
        x0, y0, x1, y1 = d.textbbox((0, 0), w, font=f, stroke_width=14); y -= y1 - y0
        d.text((540 - (x0 + x1) / 2 + 8, y - y0 + 10), w, font=f, fill=(0, 0, 0), stroke_width=16, stroke_fill=(0, 0, 0))
        d.text((540 - (x0 + x1) / 2, y - y0), w, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0)); y -= 6
    f = ImageFont.truetype("Anton.ttf", 76); label = f"PART {part}/{of}"; w = f.getlength(label)
    d.rounded_rectangle((56, 258, 56 + w + 60, 378), 16, fill=RED); d.text((86 + w / 2, 317), label, font=f, fill=WHITE, anchor="mm")
    return im


def make(covers):
    S.render.resolution_x, S.render.resolution_y = 1080, 1920; Y.samples = 28; Y.denoising_quality = "HIGH"; Y.denoising_prefilter = "ACCURATE"
    os.makedirs("st", exist_ok=True); draft = "draft" in sys.argv
    if draft: S.render.resolution_percentage = 34; Y.samples = 8
    for ep in [a for a in sys.argv[1:] if a not in ("draft", "covers")] or covers:
        os.makedirs(f"../episodes/{ep}", exist_ok=True); fn, words, part = covers[ep]; raw = f"st/cover_{ep}.jpg"
        fn(); S.render.filepath = os.path.abspath(raw); bpy.ops.render.render(write_still=True)
        im = ImageEnhance.Color(Image.open(raw).convert("RGB").resize((1080, 1920)).point(lambda v: min(255, int(255 * (v / 255) ** .74)))).enhance(1.25)
        lettering(ImageEnhance.Contrast(im).enhance(1.08), words, part).save(f"st/draft_{ep}.jpg" if draft else f"../episodes/{ep}/cover.jpg", quality=90)


if __name__ == "__main__": make(COVERS)
