"""Series 8, The Blackboard. python board.py voices | plan | still | covers [draft] | finish"""
from places import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]; steps = lambda *s: [("step", x, .6) for x in s]
ck = lambda s=.15, g=.5: [("chalk", s, g)]
SERIES = {
    "the_blackboard": [
        ("board", B_, "बोर्ड पर अभी किसी ने कुछ लिखा।", "Someone just wrote on the blackboard.", dict(lines=("HELLO", "BIKASH"), sfx=ck())),
        ("front", B_, "पर क्लास तो ख़ाली है।", "But the classroom is empty.", dict(lines=("HELLO", "BIKASH"), **worry)),
        ("desk", T_, "क्या लिखा है?", "What does it say?", dict(brow=(.5, .5))),
        ("front", B_, "मेरा नाम।", "My name.", dict(lines=("HELLO", "BIKASH"), near=.2, **worry)),
        ("desk", T_, "उसे तुरंत मिटा दो।", "Wipe it off at once.", dict(lid=-.5, brow=(.9, .8))),
        ("front", B_, "मिटा दिया, मैडम।", "Done, madam.", dict(lid=-.1, brow=(.4, .3), smile=.1)),
        ("board", None, 1.8, None, dict(lines=("WHY?",), size=.6, rate=4, sfx=ck(.1, .6) + hitat(1.2))),
        ("front", B_, "वो पूछ रहा है, क्यों।", "It is asking me why.", dict(lines=("WHY?",), **hush)),
        ("desk", T_, "जवाब मत देना। बाहर आओ।", "Don't answer. Come out.", dict(lid=-.8, brow=(1.1, 1), lean=(10, 0))),
        ("front", B_, "दरवाज़ा नहीं खुल रहा!", "The door won't open!", dict(lines=("WHY?",), near=.3, look=(20, 0), head=(0, 4, 14), sfx=[("rattle", 0, .5)], **hush)),
        ("board", B_, "लिखा है, बैठ जाओ।", "It says, sit down.", dict(lines=("SIT", "DOWN"), size=.5, sfx=ck(.05, .6))),
        ("desk", T_, "बिकाश, पीछे कौन बैठा है?", "Bikash, who is sitting behind you?", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("seats", X_, "गुड मॉर्निंग, सर।", "Good morning, sir.", dict(more=.8, sfx=hitat(.1, .7))),
        NEXT(2, "seats"),
    ],
    "attendance": [
        ("board", B_, "बोर्ड पर हाज़िरी लिखी है।", "There is a roll call on the board.", dict(lines=("1 AMIT", "2 SITA", "3 RAVI", "4 ......"), size=.30, rate=16, sfx=ck())),
        ("front", B_, "अमित। सीता। रवि।", "Amit. Sita. Ravi.", dict(lines=("1 AMIT",), **calm)),
        ("seats", X_, "हाज़िर।", "Present.", dict(n=0, more=.3, sfx=hitat(.1, .5))),
        ("front", B_, "किसने बोला?", "Who said that?", hush),
        ("desk", T_, "तुमने नाम पढ़े क्या?", "Did you read the names?", dict(lid=-.5, brow=(.9, .8))),
        ("front", B_, "सिर्फ़ तीन नाम पढ़े।", "I only read three.", worry),
        ("desk", T_, "तो अब वहाँ तीन लोग हैं।", "Then there are three people in there now.", dict(lid=-.7, brow=(1.1, 1))),
        ("seats", None, 1.9, None, dict(n=3, sfx=hitat(.1, .7))),
        ("board", B_, "मैडम, चौथा नाम मेरा है।", "Madam, the fourth name is mine.", dict(lines=("4 BIKASH",), size=.40, sfx=ck())),
        ("desk", T_, "उसे ज़ोर से मत पढ़ना।", "Do not read it out loud.", dict(lid=-.8, brow=(1.1, 1), lean=(10, 0))),
        ("seats", X_, "नंबर चार।", "Number four.", dict(n=3, near=.2)),
        ("front", B_, "मैं नहीं बोलूँगा।", "I won't say it.", dict(near=.3, brow=(-.3, .4), lid=-.1)),
        ("desk", T_, "शाबाश। बिल्कुल चुप रहो।", "Good. Stay completely quiet.", dict(lid=-.3, brow=(.8, .7))),
        ("front", X_, "बिकाश हाज़िर है।", "Bikash is present.", dict(who="G", spot=(.42, 2.35, -6), says=True, near=.2, more=.7, **hush)),
        NEXT(3, "front", who="G", spot=(.42, 2.35, -6), says=True, **hush),
    ],
    "wrong_answer": [
        ("board", B_, "बोर्ड मुझसे सवाल पूछ रहा है।", "The blackboard is asking me questions.", dict(lines=("2 + 2 = ?",), size=.42, sfx=ck())),
        ("front", B_, "चार।", "Four.", dict(lines=("2 + 2 = ?",), more=0, **calm)),
        ("board", X_, "सही।", "Correct.", dict(lines=("CORRECT",), size=.42, sfx=ck(.05))),
        ("board", B_, "इस कमरे में कितने लोग हैं?", "How many people are in this room?", dict(lines=("HOW MANY", "PEOPLE", "ARE HERE?"), size=.36, rate=14, sfx=ck())),
        ("front", B_, "एक। सिर्फ़ मैं।", "One. Just me.", dict(near=.1, lid=-.1, brow=(.5, .4))),
        ("board", X_, "ग़लत।", "Wrong.", dict(lines=("WRONG",), size=.52, dark_=.6, sfx=ck(.05) + hitat(.5, .6))),
        ("desk", T_, "फिर से गिनो, बिकाश।", "Count again, Bikash.", worry),
        ("front", B_, "दो?", "Two?", dict(near=.3, look=(-18, 0), more=.1, **hush)),
        ("board", X_, "ग़लत।", "Wrong.", dict(lines=("WRONG", "WRONG"), size=.52, dark_=.35, rate=16, sfx=ck(.05) + hitat(.5, .7))),
        ("seats", B_, "ये सब कब आए?", "When did they all come in?", dict(says=False, sfx=hitat(.1, .6))),
        ("desk", T_, "जवाब दो, बिकाश! जल्दी!", "Answer it, Bikash! Quick!", dict(lid=-1, brow=(1.2, 1), smile=-.5, lean=(10, 0))),
        ("front", B_, "पाँच! मुझे मिलाकर पाँच!", "Five! Five, counting me!", dict(near=.3, **hush)),
        ("board", None, 1.7, None, dict(lines=("WRONG",), size=.52, dark_=.25, rate=9, sfx=ck(.1, .6))),
        ("seats", X_, "शून्य। यहाँ कोई ज़िंदा नहीं है।", "Zero. Nobody in here is alive.", dict(near=.3, more=.6)),
        NEXT(4, "seats", near=.3),
    ],
    "hundred_times": [
        ("board", B_, "मेरा हाथ अपने आप लिख रहा है।", "My hand is writing by itself.", dict(lines=("I WILL STAY", "I WILL STAY", "I WILL STAY", "I WILL STAY"), size=.29, rate=16, sfx=ck(.1, .5) + ck(1.4, .5))),
        ("front", X_, "मैं यहीं रहूँगा। मैं यहीं रहूँगा।", "I will stay here. I will stay here.", dict(lines=("I WILL STAY",), lid=-.2, brow=(-.2, 0), smile=.5)),
        ("desk", T_, "बिकाश! चॉक नीचे रखो!", "Bikash! Put the chalk down!", dict(lid=-.9, brow=(1.2, 1), lean=(10, 0))),
        ("front", B_, "नहीं हो रहा, मैडम।", "I can't, madam.", dict(lines=("I WILL STAY",), **hush)),
        ("desk", T_, "कितनी बार लिख चुके हो?", "How many times have you written it?", worry),
        ("board", B_, "निन्यानवे बार।", "Ninety-nine times.", dict(lines=("99",), size=.75, rate=5, sfx=ck(.05, .6))),
        ("desk", T_, "सौ मत होने देना!", "Don't let it reach a hundred!", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("front", X_, "बस एक बार और।", "Just one more time.", dict(lines=("I WILL STAY",), near=.3, lid=-.5, brow=(-.3, -.4), smile=.8)),
        ("desk", T_, "चॉक तोड़ दो, बिकाश!", "Break the chalk, Bikash!", dict(lid=-1, brow=(1.2, 1), lean=(10, 0))),
        ("front", None, 1.2, None, dict(near=.4, lid=.9, brow=(-.5, .6), smile=-.5, sfx=[("click", .4, .9), ("hit", .4, .5)])),
        ("front", B_, "टूट गया। मैं बच गया।", "It broke. I'm safe.", dict(near=.1, lid=.05, brow=(.5, .6), smile=.3)),
        ("desk", T_, "शाबाश। अब बाहर आओ।", "Well done. Now come out.", calm),
        ("board", None, 2.2, None, dict(lines=("I WILL STAY",), size=.29, rate=6, sfx=ck(.15, .7))),
        ("front", X_, "सौ।", "One hundred.", dict(lines=("100",), who="G", spot=(.42, 2.35, -6), says=True, near=.3, more=.8, **hush)),
        NEXT(5, "board", lines=("100",), size=.75, rate=5),
    ],
    "new_teacher": [
        ("seats", X_, "सर, आज क्या पढ़ाएँगे?", "Sir, what will you teach us today?", dict(sfx=hitat(.1))),
        ("front", B_, "मैं टीचर नहीं हूँ। मैं गार्ड हूँ।", "I'm not a teacher. I'm the guard.", hush),
        ("board", B_, "बोर्ड पर लिखा है, टीचर बिकाश।", "The board says, teacher Bikash.", dict(lines=("TEACHER:", "BIKASH"), size=.42, sfx=ck())),
        ("desk", T_, "अपना नाम मिटा दो!", "Wipe off your name!", dict(lid=-.8, brow=(1.1, 1), lean=(10, 0))),
        ("front", B_, "यह मिट नहीं रहा।", "It won't come off.", dict(lines=("BIKASH",), **hush)),
        ("desk", T_, "तो वहाँ किसी और का नाम लिख दो।", "Then write somebody else's name.", dict(lid=-.6, brow=(1, .9))),
        ("front", B_, "किसका, मैडम?", "Whose, madam?", dict(lines=("BIKASH",), near=.2, **worry)),
        ("desk", T_, "किसी का भी! जल्दी करो!", "Anybody's! Hurry!", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("board", None, 2.0, None, dict(lines=("TEACHER:", "THAPA"), size=.42, rate=9, sfx=ck(.1, .7))),
        ("front", B_, "मुझे माफ़ करना, मैडम।", "Forgive me, madam.", dict(lines=("THAPA",), lid=.25, brow=(.3, 1), smile=-.5)),
        ("desk", T_, "बिकाश? तुमने किसका नाम लिखा?", "Bikash? Whose name did you write?", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("teacher", H_, "गुड मॉर्निंग, बच्चों।", "Good morning, children.", dict(sfx=hitat(.1, .7))),
        ("teacher", H_, "बिकाश, दरवाज़ा बंद कर दो।", "Bikash, close the door.", dict(near=.5, more=.7)),
        LAST("teacher", near=.3, said=()),
    ],
}


def teacher(t, d, cue, near=0, said=("TEACHER:", "THAPA"), **k):
    """the false Principal Thapa before the blackboard"""
    base("class", False); dim(.6); chalk(said, x=.05, z=2.26, size=.24); vis([key], True); woman(T, t, (X2 - .06, 1.55, 0), 0, speak(cue, t), 7, **k)
    C(mix((X2 + .10, -.30, 1.44), (X2 + .04, .25, 1.44), near + t / d), (X2 - .02, 1.55, 1.46), 35)
LOOKS["teacher"] = (teacher, .1)


def v1(): board(9, 9, None, ("HELLO", "BIKASH"), size=.46, zoom=0); chalk(("HELLO", "BIKASH"), size=.44, z=1.98); vis([piece], True); piece.location = (X2 + .56, 2.80, 1.80); C((X2 + .05, .75, 1.5), (X2, 2.9, 1.55), 30)
def v2(): seats(1, 2, None, 4, False); under(G, 12); key.data.energy = 40; C((X2 + .25, .30, 1.62), (X2 + .33, -1.8, 1.30), 32)
def v3(): front(1, 2, None, ("WRONG",), size=.34, look=(0, 0), **hush); C((X2 + .06, -.15, 1.56), (X2 + .0, 1.55, 1.24), 32); B.mouth(.4, -.5); lit(B, 6)
def v4(): board(9, 9, None, ("I WILL STAY",) * 4, size=.29, zoom=0); chalk(("I WILL STAY",) * 4, size=.30, z=1.98); C((X2, .75, 1.5), (X2, 2.9, 1.55), 30)
def v5(): teacher(1, 2, None, .2); under(T, 12); C((X2 + .06, .10, 1.52), (X2 + .0, 1.55, 1.24), 33)
COVERS = {
    "the_blackboard": (v1, [("WHO", RED), ("WROTE IT?", WHITE)], 1), "attendance": (v2, [("THEY SAID", WHITE), ("PRESENT!", RED)], 2), "wrong_answer": (v3, [("WRONG", RED), ("ANSWER!", WHITE)], 3),
    "hundred_times": (v4, [("100 TIMES", YELLOW), ("OR ELSE!", RED)], 4), "new_teacher": (v5, [("THE NEW", WHITE), ("TEACHER", RED)], 5)}
if __name__ == "__main__": run("p", SERIES, {}, COVERS)
