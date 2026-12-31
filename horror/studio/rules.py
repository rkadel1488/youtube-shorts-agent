"""Series 6, Five Rules of the Night. python rules.py voices | plan | still | covers [draft] | finish"""
from kit import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
ON["thing"] = "one"; calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]; steps = lambda *s: [("step", x, .6) for x in s]
SHEETS.update({
    "one": leaf_([("RULE 1", 1), ("WHEN YOU STOP", 0), ("THE FOOTSTEPS", 0), ("MUST STOP TOO", 0)], .043), "two": leaf_([("RULE 2", 1), ("IF MADAM", 0), ("SMILES", 0), ("SHE IS NOT", 0), ("MADAM", 0)], .052),
    "three": leaf_([("RULE 3", 1), ("NEVER TURN", 0), ("AROUND", 0)], .060), "four": leaf_([("RULE 4", 1), ("DO NOT READ", 0), ("RULE 5", 0)], .053),
    "five": leaf_([("RULE 5", 1), ("THERE IS NO", 0), ("NIGHT GUARD", 0), ("IN THIS", 0), ("SCHOOL", 0)], .050)})
for s_ in SHEETS.values(): vis(s_, False)
SERIES = {
    "rule_one": [
        ("table", B_, "नाइट गार्ड के लिए पाँच नियम।", "Five rules for the night guard.", calm),
        ("sheet", B_, "पहला। तुम रुको, तो कदमों की आवाज़ भी रुके।", "One. When you stop, the footsteps must stop too.", dict(name="one")),
        ("close", B_, "अजीब नियम है।", "That is a strange rule.", dict(smile=.3, brow=(.3, -.2))),
        ("walks", None, 2.6, None, dict(stop=1.3, sfx=steps(.05, .35, .65, .95, 1.25, 1.7, 2.1))),
        ("alone", B_, "मैडम, मैं तो रुक गया था।", "Madam, I had stopped.", worry),
        ("desk", T_, "कितने कदम ज़्यादा थे?", "How many extra steps?", worry),
        ("alone", B_, "दो।", "Two.", worry),
        ("desk", T_, "फिर से चलो। और गिनो।", "Walk again. And count.", dict(lid=-.7, brow=(1.1, 1))),
        ("walks", None, 3.0, None, dict(stop=1.0, frm=3.9, sfx=steps(.05, .35, .65, .95, 1.4, 1.75, 2.1, 2.45))),
        ("alone", B_, "अब चार ज़्यादा थे।", "Four extra this time.", hush),
        ("desk", T_, "भागना मत। वो भी भागेगा।", "Don't run. It will run too.", dict(lid=-.9, brow=(1.2, 1))),
        ("walked", B_, "तो मैं क्या करूँ?", "Then what do I do?", dict(spot=(-.62, 3.6, 8))),
        ("desk", T_, "अपने जूते उतार दो।", "Take off your shoes.", worry),
        ("alone", B_, "उतार दिए।", "Done.", hush),
        ("walked", X_, "अब सिर्फ़ मेरे कदम सुनाई देंगे।", "Now you will only hear mine.", dict(says=True, spot=(-.48, 1.75, 12), more=.6)),
    ],
    "rule_two": [
        ("sheet", B_, "दूसरा। मैडम मुस्कुराएँ, तो वो मैडम नहीं हैं।", "Two. If madam smiles, she is not madam.", dict(name="two")),
        ("close", B_, "मैडम तो कभी मुस्कुराती ही नहीं।", "But madam never smiles.", dict(smile=.3, brow=(.3, -.2))),
        ("madam", T_, "बिकाश, अकेले क्या कर रहे हो?", "Bikash, what are you doing alone?", dict(smile=-.5)),
        ("door", B_, "मैडम? आप तो ऑफ़िस में थीं।", "Madam? You were in your office.", worry),
        ("madam", T_, "काम ख़त्म हो गया।", "I finished my work.", dict(near=.1, smile=-.5)),
        ("door", B_, "आप ठीक तो हैं?", "Are you all right?", dict(brow=(.7, .8))),
        ("madam", T_, "मुझे कोई चुटकुला सुनाओ।", "Tell me a joke.", dict(near=.3, smile=-.4, lid=-.3, brow=(-.1, .1), sfx=hitat(.1, .3))),
        ("door", B_, "चुटकुला? क्यों, मैडम?", "A joke? Why, madam?", worry),
        ("madam", T_, "बहुत दिनों से हँसी नहीं हूँ।", "I haven't laughed in a long time.", dict(near=.5, smile=-.3, lid=-.4, brow=(-.2, 0))),
        ("close", None, 1.5, None, dict(look=(0, -14), sfx=[("ring", 0, .5)], **worry)),
        ("desk", T_, "बिकाश, मैं ऑफ़िस में हूँ। तुम्हारे साथ कौन है?", "Bikash, I'm in my office. Who is with you?", dict(lid=-.7, brow=(1.1, 1))),
        ("alone", B_, "कोई नहीं, मैडम।", "Nobody, madam.", hush),
        ("madam", H_, "फ़ोन पर मैडम हैं? उन्हें भी बुला लो।", "Is that madam? Call her here too.", dict(near=.4, false=True, more=.6)),
    ],
    "rule_three": [
        ("sheet", B_, "तीसरा। कोई भी बुलाए, पीछे मत मुड़ना।", "Three. Whoever calls you, never turn around.", dict(name="three")),
        ("walked", H_, "बिकाश, तुम्हारा बटुआ गिर गया।", "Bikash, you dropped your wallet.", dict(says=True, who="T", spot=(-.62, 3.6, 8))),
        ("close", B_, "मेरे पास बटुआ है ही नहीं।", "I don't own a wallet.", dict(smile=.2, brow=(-.1, .3))),
        ("walked", H_, "बिकाश, छत गिर रही है!", "Bikash, the roof is falling!", dict(says=True, who="T", spot=(-.60, 2.9, 9))),
        ("close", B_, "नियम तीन। मैं नहीं मुड़ूँगा।", "Rule three. I won't turn.", dict(side=1, brow=(-.4, .3), lid=-.1)),
        ("walked", H_, "बेटा। मैं माँ हूँ।", "Son. It's your mother.", dict(says=True, who="T", spot=(-.58, 2.3, 10), more=0, sfx=hitat(.1, .3))),
        ("close", B_, "माँ?", "Mother?", dict(lid=-.4, brow=(1.1, 1), smile=-.4, more=.1)),
        ("walked", H_, "बस एक बार देख लो, बेटा।", "Just look at me once, son.", dict(says=True, who="T", spot=(-.54, 1.95, 11))),
        ("close", B_, "माँ मुझे कभी बेटा नहीं कहती।", "My mother never calls me son.", dict(side=1, brow=(-.4, .2), lid=0)),
        ("desk", T_, "बिकाश! जल्दी पीछे मुड़ो!", "Bikash! Turn around, quick!", dict(lid=-1, brow=(1.2, 1), lean=(10, 0))),
        ("alone", B_, "मैडम, यह भी चाल है?", "Madam, is this a trick too?", worry),
        ("desk", T_, "नहीं! वो तुम्हारे सामने है!", "No! It is in front of you!", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("ghost", X_, "बहुत देर कर दी।", "Too late.", dict(near=.8, more=.8)),
    ],
    "rule_four": [
        ("sheet", B_, "चौथा। पाँचवाँ नियम कभी मत पढ़ना।", "Four. Never read rule five.", dict(name="four")),
        ("close", B_, "पाँचवाँ नियम तो फटा हुआ है।", "Rule five is torn off.", dict(brow=(.6, .4))),
        ("desk", T_, "अच्छा हुआ।", "Good.", dict(more=0)),
        ("alone", B_, "आप जानती हैं उसमें क्या लिखा था?", "Do you know what it said?", dict(brow=(.6, .5))),
        ("desk", T_, "नियम चार याद रखो।", "Remember rule four.", dict(lid=-.5, brow=(.8, .8))),
        ("table", B_, "मैडम, काग़ज़ के पीछे कुछ लिखा है।", "Madam, there is something on the back.", dict(thing="four", near=.3)),
        ("desk", T_, "बिकाश, उसे अभी जला दो।", "Bikash, burn it now.", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("alone", B_, "आप इतना डर क्यों रही हैं?", "Why are you so afraid?", worry),
        ("desk", T_, "क्योंकि पिछले गार्ड ने पढ़ा था।", "Because the last guard read it.", worry),
        ("alone", B_, "वो अब कहाँ है?", "Where is he now?", hush),
        ("desk", T_, "वो अब भी ड्यूटी पर है।", "He is still on duty.", dict(lid=-.8, brow=(1, 1))),
        ("walked", X_, "मैं पढ़कर सुना दूँ?", "Shall I read it to you?", dict(says=True, spot=(-.50, 1.9, 12), sfx=hitat(.1, .6))),
        ("close", B_, "नहीं!", "No!", dict(more=-.1, **hush)),
        ("ghost", X_, "नियम पाँच।", "Rule five.", dict(near=.6, more=.9)),
    ],
    "rule_five": [
        ("sheet", B_, "पाँचवाँ। इस स्कूल में कोई नाइट गार्ड नहीं है।", "Five. There is no night guard in this school.", dict(name="five")),
        ("close", B_, "तो फिर मैं कौन हूँ?", "Then who am I?", hush),
        ("desk", T_, "मैंने कहा था, मत पढ़ना।", "I told you not to read it.", dict(lid=.05, brow=(.1, .9), smile=-.4)),
        ("alone", B_, "मैडम, मैं यहाँ कब आया था?", "Madam, when did I come here?", worry),
        ("desk", T_, "तुम्हें याद नहीं?", "Don't you remember?", dict(brow=(.2, .9), lid=0)),
        ("close", B_, "मुझे अपना घर भी याद नहीं।", "I don't even remember my home.", dict(side=1, lid=-.3, brow=(1.1, 1), smile=-.5)),
        ("desk", T_, "तुम मुझसे कभी दिन में मिले हो?", "Have you ever met me in the daytime?", dict(brow=(.1, .8), lid=.05)),
        ("close", B_, "नहीं। कभी नहीं।", "No. Never.", hush),
        ("ghost", X_, "अब समझे?", "Now you understand?", dict(near=.3)),
        ("door", B_, "तुम पिछले गार्ड हो।", "You are the last guard.", hush),
        ("ghost", X_, "और तुम मुझसे पहले वाले।", "And you are the one before me.", dict(near=.5, side=-1, sfx=hitat(.3, .6))),
        ("day", T_, "तो नए गार्ड, नियम समझ गए?", "So, new guard. Did you understand the rules?", dict()),
        ("day", H_, "बहुत अच्छे।", "Very good.", dict(false=True, near=.4, more=1.2)),
    ],
}


def by_day(t, d, cue, near=0, false=False):
    """she talks to the next guard: whoever is watching"""
    base("c", False); morning(); vis(no_phone, True); vis(TS, True); o = speak(cue, t); s = E(t, .5, 1.5) if false else 0
    T.pose(loc=(0, 1.0, 0), rz=0, op=o * (.85 if not s else .7), lid=max(0, blink(t, .7)) if not s else -.8 * s, brow=(.3 - .6 * s, .1 - .7 * s), smile=-.1 + 1.1 * s, grin=.85 * s * (1 - o), head=(2, 4 + 8 * s, 0), look=(0, 0)); lit(T, 6 - 4 * s); under(T, 6 * s) if s else None
    if s: f = 1 - .8 * s; fill.data.energy = 34 * f; W.node_tree.nodes["Background"].inputs[0].default_value = (.10 * f, .085 * f, .065 * f, 1); paint(moon, (1, .80, .52), 5 * f); [setattr(l.data, "energy", 60 * f) for l in moonlight]
    C(mix((.08, -.62, 1.42), (.02, -.28, 1.41), near + t / d), (0, 1.0, 1.37), 37)
LOOKS["day"] = (by_day, .1)


def v1(): walks(2.4, 3, None, 1.3); rowmates(0, [(-.55, 3.75, 8)], None, e=11); B.pose(loc=(.08, 2.9, 0), rh=(-.17, -.33, 1.0), look=(-22, 0), head=(0, 5, 0), op=.3, **SCARED); hold_torch((.4, 0, .6), .6); C((.02, 1.25, 1.48), (-.14, 2.9, 1.20), 34)
def v2(): madam(2, 2, None, .3, True, 0); under(T, 12); T.pose(loc=(-.02, 1.0, 0), rz=0, head=(2, 12, 0), **THING); C((.02, -.42, 1.46), (-.02, 1.0, 1.20), 36)
def v3(): walked(1.5, 3, None, "T", (-.52, 1.8, 12)); vis(phone.children, False); B.pose(loc=(.05, 1.0, 0), rh=(-.17, -.33, 1.0), look=(0, 0), head=(0, 4, 0), lid=.75, brow=(.6, 1), smile=-.5); under(T, 11); C((.02, -.62, 1.46), (-.16, 1.0, 1.21), 34)
def v4(): sheet_(1, 1, None, "four"); C((BX, .04, 1.68), (BX, BY - .10, .88), 40); key.data.energy = 11
def v5(): fake(1, 2, None, .4); G.pose(loc=(-.36, 2.0, 0), rz=8, head=(0, 12, 0), **THING); vis(bik, True); B.pose(loc=(.30, 1.75, 0), rz=-4, rh=(-.17, -.33, 1.0), look=(-14, 0), op=.3, **SCARED); hold_torch((.6, -1, .6), .6); under(G, 11); lit(B, 4); C((.02, .10, 1.48), (.0, 1.8, 1.20), 34)
COVERS = {
    "rule_one": (v1, [("WHO IS", WHITE), ("WALKING?", RED)], 1), "rule_two": (v2, [("SHE NEVER", WHITE), ("SMILES!", RED)], 2), "rule_three": (v3, [("DON'T", RED), ("TURN!", WHITE)], 3),
    "rule_four": (v4, [("HE READ", WHITE), ("RULE 5!", RED)], 4), "rule_five": (v5, [("WHO", WHITE), ("AM I?", YELLOW)], 5)}
if __name__ == "__main__": run("w", SERIES, {}, COVERS)
