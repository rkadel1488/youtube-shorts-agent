"""Series 9, The Statue. python statue.py voices | plan | still | covers [draft] | finish"""
from places import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]; steps = lambda *s: [("step", x, .6) for x in s]
awake = ("eyes",); st = lambda s=0, g=.6: [("stone", s, g)]
SERIES = {
    "the_statue": [
        ("yard", B_, "कल यह मूर्ति गेट की तरफ़ देख रही थी।", "Yesterday this statue was facing the gate.", dict(rz=200)),
        ("him", B_, "आज यह मेरी तरफ़ देख रही है।", "Today it is facing me.", dict(sfx=st(), **worry)),
        ("desk", T_, "कौन सी मूर्ति?", "What statue?", dict(brow=(.6, .4))),
        ("him", B_, "मैदान वाली, मैडम।", "The one in the yard, madam.", dict(brow=(.5, .4))),
        ("desk", T_, "हमारे मैदान में कोई मूर्ति नहीं है।", "There is no statue in our yard.", dict(lid=-.6, brow=(1, .9), sfx=hitat(.1))),
        ("plate", B_, "इस पर लिखा है, नाइट गार्ड।", "It says, night guard.", dict(top="NIGHT GUARD", under_="1926")),
        ("stoneface", B_, "और इसका चेहरा मेरे जैसा है।", "And it has my face.", dict(says=False)),
        ("desk", T_, "उससे दूर हट जाओ।", "Get away from it.", dict(lid=-.8, brow=(1.1, 1), lean=(10, 0))),
        ("him", B_, "यह तो बस पत्थर है, मैडम।", "It is only stone, madam.", dict(smile=.2, brow=(.3, .2), lid=-.1, near=.2)),
        ("stoneface", None, 2.0, None, dict(near=.4, lid=-.5, warm_=awake, sfx=st(0, .5) + hitat(.1, .7))),
        ("desk", T_, "बिकाश, उसकी आँखें देखो।", "Bikash, look at its eyes.", dict(lid=-1, brow=(1.2, 1))),
        ("him", B_, "ये आँखें पत्थर की नहीं हैं।", "Those eyes are not stone.", dict(stat=dict(warm_=awake, lid=-.6, head=(8, 0, 6)), near=.3, **hush)),
        ("stoneface", X_, "सौ साल से तुम्हारा इंतज़ार था।", "I have waited a hundred years for you.", dict(near=.3, warm_=awake, lid=-.6, more=.6)),
        NEXT(2, "stoneface", warm_=awake, lid=-.6, near=.2),
    ],
    "empty_plinth": [
        ("yard", B_, "मूर्ति ग़ायब है।", "The statue is gone.", dict(empty_=True, sfx=hitat(.1))),
        ("him", B_, "इतना भारी पत्थर कौन ले गया?", "Who could carry a stone that heavy?", dict(empty_=True, **worry)),
        ("desk", T_, "ज़मीन पर देखो।", "Look at the ground.", dict(lid=-.5, brow=(.9, .8))),
        ("prints", B_, "पैरों के निशान हैं।", "There are footprints.", dict(sfx=steps(.2, .6, 1.0, 1.4))),
        ("desk", T_, "किस तरफ़ जा रहे हैं?", "Which way do they go?", worry),
        ("prints", B_, "स्कूल के अंदर।", "Into the school.", dict()),
        ("desk", T_, "मुझे भारी कदम सुनाई दे रहे हैं।", "I can hear heavy footsteps.", dict(lid=-.9, brow=(1.2, 1), sfx=[("step", x, 1.0) for x in (.1, .9, 1.7)])),
        ("alone", B_, "मैडम, दरवाज़ा बंद रखिए!", "Madam, keep the door shut!", hush),
        ("desk", None, 1.8, None, dict(lid=-1, brow=(1.2, 1), smile=-.5, head=(0, 3, 16), look=(14, 0), sfx=[("slam", .2, .9), ("slam", 1.0, .9)])),
        ("desk", T_, "वो चला गया।", "It went away.", dict(lid=-.3, brow=(.8, .8))),
        ("alone", B_, "किस तरफ़ गया?", "Which way did it go?", worry),
        ("desk", T_, "बिकाश, वो तुम्हें ढूँढ रहा है।", "Bikash, it is looking for you.", dict(lid=-.9, brow=(1.2, 1))),
        ("alone", B_, "यहाँ तो कोई नहीं है।", "There is nobody here.", dict(look=(16, 0), head=(0, 5, 8), **hush)),
        ("stalks", X_, "मिल गए।", "Found you.", dict(says=True, more=.8, sfx=st(0, .5))),
        NEXT(3, "stalks", says=True),
    ],
    "stone_hand": [
        ("hand", B_, "मैडम, मेरा हाथ पत्थर बन गया है।", "Madam, my hand has turned to stone.", dict(sfx=hitat(.1))),
        ("desk", T_, "तुमने मूर्ति को छुआ था?", "Did you touch the statue?", dict(lid=-.5, brow=(.9, .8))),
        ("alone", B_, "बस एक बार।", "Only once.", worry),
        ("desk", T_, "उँगलियाँ हिल रही हैं?", "Can you move your fingers?", worry),
        ("hand", B_, "नहीं। बिल्कुल ठंडी हैं।", "No. They are ice cold.", dict(near=.3, **{"look": (-10, -12)})),
        ("desk", T_, "मूर्ति के पास वापस जाओ।", "Go back to the statue.", dict(lid=-.7, brow=(1.1, 1))),
        ("yard", B_, "मैडम, इसका हाथ अब गर्म है।", "Madam, its hand is warm now.", dict(warm_=("hand",), rh=(-.26, -.40, 1.0), sfx=hitat(.2))),
        ("desk", T_, "वो तुमसे शरीर बदल रहा है।", "It is trading bodies with you.", dict(lid=-.9, brow=(1.2, 1))),
        ("him", B_, "मैं अपना हाथ वापस कैसे लूँ?", "How do I get my hand back?", dict(stat=dict(warm_=("hand", "eyes"), lid=-.5), **hush)),
        ("desk", T_, "उसे दोबारा मत छूना!", "Do not touch it again!", dict(lid=-1, brow=(1.2, 1), lean=(10, 0))),
        ("him", B_, "मैंने नहीं छुआ। उसने मुझे छुआ।", "I didn't touch it. It touched me.", dict(stat=dict(warm_=("hand", "eyes"), lid=-.6, head=(10, 0, 8)), near=.3, sfx=hitat(1.0), **hush)),
        ("stoneface", None, 1.6, None, dict(warm_=awake, lid=-.5, near=.3, sfx=st())),
        ("stoneface", X_, "अब अपना चेहरा दे दो।", "Now give me your face.", dict(warm_=("eyes", "head"), lid=-.6, smile=.8, brow=(-.3, -.6), near=.3, more=.7, sfx=hitat(.1, .7))),
        NEXT(4, "stoneface", warm_=("eyes", "head"), lid=-.6, smile=.8, brow=(-.3, -.6)),
    ],
    "three_am": [
        ("plate", B_, "पत्थर पर मेरा नाम लिखा है।", "My name is on the stone.", dict(top="BIKASH", under_="3:00 AM", sfx=hitat(.1))),
        ("him", B_, "और एक समय। रात तीन बजे।", "And a time. Three in the morning.", worry),
        ("desk", T_, "अभी कितने बजे हैं?", "What time is it now?", dict(lid=-.5, brow=(.9, .8))),
        ("him", B_, "दो बजकर अट्ठावन मिनट।", "Two fifty-eight.", dict(near=.2, **hush)),
        ("desk", T_, "नाम खुरच दो! अभी!", "Scratch the name off! Now!", dict(lid=-1, brow=(1.2, 1), lean=(10, 0))),
        ("plate", B_, "मिट रहा है, मैडम।", "It's coming off, madam.", dict(top="BIKASH", under_="3:00 AM", new=("B  K   H", "3:00 AM"), at=.6, near=.3, sfx=st(.2, .7))),
        ("him", B_, "रुकिए। नया नाम आ रहा है।", "Wait. A new name is coming up.", dict(look=(0, -4), **hush)),
        ("plate", None, 2.2, None, dict(top="", under_="3:00 AM", new=("THAPA", "3:00 AM"), at=.9, near=.4, sfx=st(.1, .6) + hitat(.9, .8))),
        ("desk", T_, "किसका नाम है, बिकाश?", "Whose name is it, Bikash?", worry),
        ("him", B_, "मैडम, वहाँ से भागिए!", "Madam, run!", dict(near=.3, **hush)),
        ("desk", T_, "मेरे पैर नहीं हिल रहे।", "I can't move my feet.", dict(lid=-1, brow=(1.2, 1), smile=-.5)),
        ("him", B_, "मैडम? मैडम!", "Madam? Madam!", dict(near=.4, **hush)),
        ("yard", H_, "तीन बज गए।", "It is three o'clock.", dict(a=ST, top="THAPA", under_="3:00 AM", says=True, near=.3, more=.7, sfx=hitat(.1, .7))),
        NEXT(5, "stoneface", a=ST, warm_=awake, lid=-.4),
    ],
    "two_statues": [
        ("yard", B_, "मैडम पत्थर की बन गई हैं।", "Madam has turned to stone.", dict(a=ST, top="THAPA", under_="3:00 AM", sfx=hitat(.1))),
        ("stoneface", T_, "बिकाश, मैं सुन सकती हूँ।", "Bikash, I can hear you.", dict(a=ST, warm_=awake, lid=-.3, brow=(.5, .8))),
        ("him", B_, "मैं आपको कैसे निकालूँ?", "How do I get you out?", dict(a=ST, stat=dict(warm_=awake), **hush)),
        ("stoneface", T_, "मेरी जगह किसी को खड़ा करो।", "Put someone else in my place.", dict(a=ST, warm_=awake, lid=-.3, brow=(.5, .8), near=.3)),
        ("him", B_, "यहाँ मेरे सिवा कौन है?", "Who else is here but me?", dict(a=ST, stat=dict(warm_=awake), near=.1, **worry)),
        ("stoneface", T_, "हाँ। कोई नहीं।", "Yes. Nobody.", dict(a=ST, warm_=awake, lid=-.2, brow=(0, .2), near=.5)),
        ("him", B_, "ठीक है। मैं खड़ा हो जाता हूँ।", "All right. I will stand there.", dict(a=ST, stat=dict(warm_=awake), near=.2, lid=.1, brow=(.4, .9), smile=-.4)),
        ("yard", B_, "मैडम, वादा कीजिए। मुझे निकालेंगी।", "Madam, promise you will free me.", dict(warm_=("head", "hand"), top="BIKASH", under_="FOREVER", lid=-.3, brow=(.6, 1), says=True, near=.3, sfx=st(.2, .6))),
        ("herself", T_, "वादा।", "I promise.", dict(stat=dict(warm_=awake, lid=-.5), lid=.1, brow=(.1, .3), more=.2)),
        ("stoneface", None, 1.5, None, dict(lid=-.3, warm_=awake, near=.3, sfx=st(0, .6))),
        ("herself", T_, "यह मूर्ति हमेशा से यहीं थी।", "This statue has always been here.", dict(near=.2, lid=.15, brow=(0, 0))),
        ("herself", H_, "नया गार्ड कल आएगा।", "The new guard comes tomorrow.", dict(near=.4, lid=-.3, brow=(-.3, -.5), smile=.8, sfx=hitat(.1, .6))),
        ("stoneface", B_, "झूठी।", "Liar.", dict(warm_=awake, lid=-.5, brow=(-.6, -.3), near=.5, more=1.0)),
        LAST("stoneface", warm_=awake, lid=-.5, brow=(-.6, -.3), near=.2),
    ],
}


def v1(): face_(1, 2, None, warm_=awake, lid=-.8, near=.1); y_front.data.energy = 46; C((X3 + .14, .30, 1.90), (X3, 1.8, 1.80), 34)
def v2(): him(1, 2, None, empty_=True, look=(14, 0), op=.3, **hush); B.pose(loc=(X3 - .30, .10, 0), rz=-4, look=(14, 0), head=(0, 4, 10), op=.3, **ARM, **SCARED); hold_torch((X3 + .2, -3, .5), .55); C((X3 + .05, -1.50, 1.50), (X3 - .16, .10, 1.14), 31)
def v3(): hand(1, 2, None, look=(-10, -8), lid=-1, lh=(.17, -.42, 1.24)); lit(B, 7); C((.08, -.50, 1.46), (.05, 1.0, 1.10), 34)
def v4(): plate(1, 2, None, "BIKASH", "3:00 AM"); key.data.energy = 16; C((X3 + .03, .55, .56), (X3, 1.4, .22), 32)
def v5(): yard(1, 2, None, ST, top="THAPA", warm_=awake, lid=-.6); y_front.data.energy = 60; C((X3 + .16, .0, 1.72), (X3, 1.8, 1.56), 32)
COVERS = {
    "the_statue": (v1, [("IT HAS", WHITE), ("MY FACE!", RED)], 1), "empty_plinth": (v2, [("WHERE", YELLOW), ("IS IT?", WHITE)], 2), "stone_hand": (v3, [("DON'T", RED), ("TOUCH IT!", WHITE)], 3),
    "three_am": (v4, [("3:00 AM", RED), ("MY NAME!", WHITE)], 4), "two_statues": (v5, [("SHE IS", WHITE), ("STONE!", YELLOW)], 5)}
if __name__ == "__main__": run("q", SERIES, {}, COVERS)
