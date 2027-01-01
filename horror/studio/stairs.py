"""Series 7, The Thirteenth Step. python stairs.py voices | plan | still | covers [draft] | finish"""
from places import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]; steps = lambda *s: [("step", x, .6) for x in s]
SERIES = {
    "twelve_steps": [
        ("climb", B_, "ऊपर जाते हुए बारह सीढ़ियाँ।", "Going up, twelve steps.", dict(frm=1, to=5, sfx=steps(.2, .7, 1.2, 1.7))),
        ("count", B_, "नीचे आते हुए तेरह।", "Coming down, thirteen.", dict(a=13, b=13, extra=True, last=True, sfx=hitat(.1))),
        ("desk", T_, "फिर से गिनो, बिकाश।", "Count again, Bikash.", dict(brow=(.5, .5))),
        ("onstep", B_, "मैडम, मैं तीन बार गिन चुका हूँ।", "Madam, I have counted three times.", dict(k=4, extra=True)),
        ("desk", T_, "तेरहवीं सीढ़ी कहाँ है?", "Where is the thirteenth step?", worry),
        ("count", B_, "सबसे ऊपर।", "Right at the top.", dict(a=8, b=13, extra=True)),
        ("desk", T_, "उस पर पैर मत रखना।", "Do not step on it.", dict(lid=-.7, brow=(1.1, 1))),
        ("onstep", B_, "मैं उसी पर खड़ा हूँ।", "I am standing on it.", dict(k=13, extra=True, look=(0, -8), **hush)),
        ("desk", T_, "तो हिलना मत। वो सीढ़ी नहीं है।", "Then don't move. That is not a step.", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("onstep", B_, "तो क्या है, मैडम?", "Then what is it, madam?", dict(k=13, extra=True, near=.3, **hush)),
        ("desk", T_, "नीचे देखो।", "Look down.", dict(lid=-.9, brow=(1.2, 1))),
        ("count", None, 2.0, None, dict(a=13, b=13, extra=True, last=True, peep_=.5, sfx=[("stone", 0, .5), ("hit", .5, .6)])),
        ("onstep", X_, "बहुत दिनों बाद किसी ने मुझे गिना।", "It has been so long since anyone counted me.", dict(k=10, extra=True, who="G", k2=12, says=True, more=.5, **hush)),
        NEXT(2, "count", a=13, b=13, extra=True, last=True, peep_=.05),
    ],
    "no_last_step": [
        ("climb", B_, "मैं दस मिनट से नीचे उतर रहा हूँ।", "I have been going down for ten minutes.", dict(frm=9, to=4, sfx=steps(.2, .7, 1.2, 1.7, 2.2))),
        ("onstep", B_, "सीढ़ियाँ ख़त्म ही नहीं हो रहीं।", "The stairs do not end.", dict(k=6, **worry)),
        ("desk", T_, "तुम किस मंज़िल पर हो?", "Which floor are you on?", worry),
        ("onstep", B_, "स्कूल में तो दो ही मंज़िलें हैं।", "The school has only two floors.", dict(k=6, near=.2, brow=(.9, .9), lid=-.4)),
        ("count", B_, "यहाँ फिर से तेरह लिखा है।", "It says thirteen here again.", dict(a=13, b=13, extra=True, last=True, sfx=hitat(.1))),
        ("desk", T_, "रुको। ऊपर चढ़ो और उल्टा गिनो।", "Stop. Go up and count backwards.", dict(lid=-.5, brow=(.9, .8))),
        ("climb", B_, "तेरह। बारह। ग्यारह।", "Thirteen. Twelve. Eleven.", dict(frm=2, to=5, sfx=steps(.2, .9, 1.6))),
        ("above", X_, "दस।", "Ten.", dict(k=0, says=True, who="G", more=.4, sfx=hitat(.1, .6))),
        ("onstep", B_, "मैडम, दस मैंने नहीं कहा।", "Madam, I did not say ten.", dict(k=5, **hush)),
        ("desk", T_, "अब गिनना बंद करो।", "Now stop counting.", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("climb", X_, "नौ। आठ। सात।", "Nine. Eight. Seven.", dict(frm=1, to=1, who="G", k=7, op=0, sfx=steps(.5, 1.1, 1.7))),
        ("onstep", B_, "वो मेरी तरफ़ गिन रहा है।", "He is counting down to me.", dict(k=3, near=.2, look=(-16, 0), **hush)),
        ("desk", T_, "बिकाश, एक पर मत पहुँचने देना!", "Bikash, don't let him reach one!", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("onstep", X_, "एक।", "One.", dict(k=3, who="G", k2=4, x2=.27, says=True, near=.3, more=.7, **hush)),
        NEXT(3, "onstep", k=3, who="G", k2=4, x2=.27, says=True, **hush),
    ],
    "lights_off": [
        ("climb", B_, "ऊपर कोई खड़ा है।", "Someone is standing up there.", dict(frm=0, to=0, he=True, who="G", k=12, rz=180, look=(0, 0), sfx=hitat(.1))),
        ("above", B_, "हैलो? स्कूल बंद है।", "Hello? The school is closed.", dict(k=0)),
        ("climb", None, 2.2, None, dict(frm=0, to=0, rz=180, who="G", k=(12, 8), off=(.7, 1.3), sfx=[("click", .7, .6), ("click", 1.3, .6), ("hit", 1.3, .6)])),
        ("desk", T_, "लाइट बार बार क्यों जा रही है?", "Why does the light keep going out?", dict(brow=(.6, .5))),
        ("above", B_, "हर बार वो नीचे आ जाता है।", "Every time, he comes lower.", dict(k=0, **{"lid": -.9})),
        ("desk", T_, "लाइट को बंद मत होने देना।", "Do not let the light go out.", dict(lid=-.7, brow=(1.1, 1))),
        ("climb", None, 2.0, None, dict(frm=0, to=0, rz=180, who="G", k=(8, 4), off=(.5, 1.1), sfx=[("click", .5, .6), ("click", 1.1, .6), ("hit", 1.1, .7)])),
        ("onstep", B_, "स्विच कहाँ है, मैडम?", "Where is the switch, madam?", dict(k=0, **hush)),
        ("desk", T_, "सीढ़ियों के ऊपर।", "At the top of the stairs.", worry),
        ("onstep", B_, "उसके पीछे?", "Behind him?", dict(k=0, near=.3, more=0, **hush)),
        ("desk", T_, "आँखें उसी पर रखो।", "Keep your eyes on him.", dict(lid=-.9, brow=(1.2, 1))),
        ("climb", None, 2.2, None, dict(frm=0, to=0, rz=180, who="G", k=(4, 0), off=(.5, 1.3), sfx=[("click", .5, .6), ("click", 1.3, .6)])),
        ("above", B_, "वो चला गया।", "He is gone.", dict(k=0, lid=-.1, brow=(.4, .3), smile=.1)),
        ("onstep", X_, "मैं नहीं गया। सिर्फ़ लाइट गई थी।", "I never left. Only the light did.", dict(k=0, who="G", k2=1, x2=.27, says=True, near=.3, more=.5, **hush)),
        NEXT(4, "onstep", k=0, who="G", k2=1, x2=.27, says=True, **hush),
    ],
    "twelve_shoes": [
        ("climb", B_, "हर सीढ़ी पर किसी के जूते रखे हैं।", "There are shoes on every step.", dict(shoes=12, frm=0, to=0, he=False, sfx=hitat(.1))),
        ("count", B_, "बारह सीढ़ियाँ। बारह जोड़ी जूते।", "Twelve steps. Twelve pairs of shoes.", dict(a=5, b=12, shoes=12, extra=True)),
        ("desk", T_, "किसके जूते?", "Whose shoes?", dict(brow=(.5, .5))),
        ("onstep", B_, "सब गार्ड के हैं। मेरे जैसे।", "All guards' shoes. Just like mine.", dict(k=0, brow=(.9, .9), lid=-.4)),
        ("desk", T_, "तेरहवीं सीढ़ी देखो।", "Look at the thirteenth step.", dict(lid=-.5, brow=(.9, .8))),
        ("count", B_, "वो ख़ाली है।", "That one is empty.", dict(a=12, b=13, extra=True, shoes=12)),
        ("desk", T_, "अपने जूते मत उतारना।", "Do not take off your shoes.", dict(lid=-.8, brow=(1.1, 1))),
        ("onstep", B_, "क्यों, मैडम?", "Why, madam?", dict(k=0, near=.2, **worry)),
        ("desk", T_, "बस पहने रहो, बिकाश!", "Just keep them on, Bikash!", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("onstep", None, 1.3, None, dict(k=0, near=.3, look=(0, -16), head=(14, 3, 0), lid=-.1)),
        ("onstep", B_, "मैडम, मेरे पैरों में जूते नहीं हैं।", "Madam, I have no shoes on my feet.", dict(k=0, near=.3, **hush)),
        ("count", None, 1.8, None, dict(a=13, b=13, extra=True, shoes=13, sfx=[("hit", .1, .7), ("step", .1, .8)])),
        ("desk", T_, "वहाँ से भागो!", "Get out of there!", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("onstep", X_, "तेरह पूरे हो गए।", "Now there are thirteen.", dict(k=0, who="G", k2=1, x2=.27, says=True, more=.6, **hush)),
        NEXT(5, "count", a=12, b=13, extra=True, shoes=13),
    ],
    "under_the_step": [
        ("count", B_, "आज मैं तेरहवीं सीढ़ी तोड़ दूँगा।", "Tonight I will break the thirteenth step.", dict(a=13, b=13, extra=True, last=True)),
        ("desk", T_, "नहीं! उसके नीचे कोई है।", "No! There is someone under it.", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("onstep", B_, "कौन?", "Who?", dict(k=11, extra=True, more=0, **worry)),
        ("desk", T_, "जिसने तुमसे पहले सीढ़ियाँ गिनी थीं।", "The one who counted before you.", dict(lid=-.4, brow=(.6, .9), smile=-.4)),
        ("count", X_, "मुझे बाहर निकालो।", "Let me out.", dict(a=13, b=13, extra=True, last=True, peep_=.05, sfx=[("stone", 0, .5)])),
        ("onstep", B_, "मैडम, वो ज़िंदा है!", "Madam, he is alive!", dict(k=11, extra=True, **hush)),
        ("desk", T_, "उसे मत निकालना। सीढ़ी ख़ाली नहीं रहती।", "Don't let him out. The step is never left empty.", dict(lid=-.8, brow=(1.1, 1))),
        ("onstep", B_, "मैं उसे ऐसे नहीं छोड़ सकता।", "I can't leave him like this.", dict(k=11, extra=True, near=.2, brow=(-.2, .6), lid=-.2)),
        ("count", None, 1.5, None, dict(a=13, b=13, extra=True, last=True, sfx=[("stone", 0, .7), ("slam", .8, .6)])),
        ("climb", X_, "शुक्रिया, बिकाश।", "Thank you, Bikash.", dict(frm=0, to=0, he=False, extra=True, who="G", k=13, sfx=hitat(.1, .6))),
        ("climb", None, 1.5, None, dict(frm=0, to=0, he=False, extra=True, off=(.3, 9), sfx=[("click", .3, .7), ("slam", .6, .7)])),
        ("herstep", T_, "दस। ग्यारह। बारह।", "Ten. Eleven. Twelve.", dict(k=10, sfx=steps(.1, .8, 1.5))),
        ("count", T_, "तेरह?", "Thirteen?", dict(a=13, b=13, extra=True, last=True)),
        ("count", B_, "मैडम। नीचे देखिए।", "Madam. Look down.", dict(a=13, b=13, extra=True, last=True, peep_=.1, more=.8)),
        LAST("count", a=13, b=13, extra=True, last=True, peep_=.05),
    ],
}


def v1(): onstep(1, 2, None, 11, True, "G", 12, .27, says=True, other=dict(lid=-.9)); under(G, 12); B.pose(loc=on(11, -.08), look=(-16, 0), op=.3, **ARM, **SCARED); hold_torch((X1 + .3, 0, 2), .6); C((X1 + .08, on(11)[1] - 1.55, on(11)[2] + 1.52), (X1 + .04, on(11)[1], on(11)[2] + 1.24), 34)
def v2(): onstep(1, 2, None, 7, True, look=(0, -14), op=.35, **SCARED); x, y, z = on(7, -.03); lit(B, 7); C((x + .10, y - 1.25, z + 1.62), (x + .02, y, z + 1.20), 32)
def v3(): climb(1, 2, None, 0, 0, 0, who="G", k=5, he=False); s_lamp.data.energy = 22; under(G, 30); C((X1 + .2, -1.2, 1.5), (X1 + .2, 1.2, 1.72), 32)
def v4(): climb(1, 2, None, 0, 0, he=False, shoes=12); C((X1 + .40, -1.6, 1.30), (X1 + .28, .9, .72), 34); aim(key, (X1 - .4, -1.2, 1.9), (X1 + .28, .5, .3)); key.data.energy = 30
def v5(): count(2, 2, None, 13, 13, True, last=True, peep_=.05); C((X1, RUN * 12 - .72, RISE * 12.5 + .02), (X1, RUN * 12, RISE * 12.5 - .10), 34); key.data.energy = 12
COVERS = {
    "twelve_steps": (v1, [("12 UP.", WHITE), ("13 DOWN!", RED)], 1), "no_last_step": (v2, [("IT NEVER", WHITE), ("ENDS!", YELLOW)], 2), "lights_off": (v3, [("HE COMES", WHITE), ("CLOSER!", RED)], 3),
    "twelve_shoes": (v4, [("WHOSE", WHITE), ("SHOES?", YELLOW)], 4), "under_the_step": (v5, [("LET ME", WHITE), ("OUT!", RED)], 5)}
if __name__ == "__main__": run("m", SERIES, {}, COVERS)
