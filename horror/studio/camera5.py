"""Series 5, Camera 5. python camera5.py voices | photos | plan | still | covers [draft] | finish"""
from kit import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]; F5 = "CAM 05"
SERIES = {
    "camera_five": [
        ("desk", T_, "बिकाश, स्कूल में कितने कैमरे हैं?", "Bikash, how many cameras does this school have?"),
        ("alone", B_, "चार, मैडम।", "Four, madam.", calm),
        ("screen", T_, "तो यह कैमरा पाँच क्या है?", "Then what is camera five?", dict(name="five_empty", sfx=hitat(.1))),
        ("alone", B_, "पाँचवाँ कैमरा है ही नहीं।", "There is no fifth camera.", worry),
        ("desk", T_, "यह चल रहा है। एक कमरा दिख रहा है।", "It is on. I can see a room.", worry),
        ("alone", B_, "कमरे में क्या है?", "What is in the room?", dict(brow=(.7, .7))),
        ("screen", T_, "एक मेज़। एक खिड़की।", "A desk. A window.", dict(name="five_empty", zoom=.5)),
        ("alone", B_, "कोई इंसान है वहाँ?", "Is anybody there?", worry),
        ("screen", T_, "हाँ। एक औरत बैठी है।", "Yes. A woman is sitting there.", dict(name="five_woman", sfx=hitat(.1))),
        ("alone", B_, "वो क्या कर रही है?", "What is she doing?", worry),
        ("desk", T_, "फ़ोन पर बात कर रही है।", "She is talking on the phone.", dict(lid=-.9, brow=(1.2, 1), more=.1)),
        ("alone", B_, "मैडम। वो आप हैं।", "Madam. That is you.", hush),
        ("screen", X_, "पीछे मत देखना।", "Don't look behind you.", dict(name="five_behind", zoom=.6, more=1.5)),
    ],
    "ten_seconds": [
        ("screen", T_, "कैमरा पाँच दस सेकंड आगे चल रहा है।", "Camera five runs ten seconds ahead.", dict(name="five_bikash")),
        ("alone", B_, "मतलब, आने वाला समय?", "You mean, the future?", dict(brow=(.8, .6))),
        ("desk", T_, "हाँ। अभी तुम्हारे पीछे दरवाज़ा खुलेगा।", "Yes. A door will open behind you now.", worry),
        ("alone", None, 1.9, None, dict(look=(-18, 0), sfx=[("creak", .3, .6)], **hush)),
        ("alone", B_, "मैडम। खुल गया।", "Madam. It opened.", hush),
        ("desk", T_, "अब तुम्हारा फ़ोन बजेगा।", "Now your phone will ring.", worry),
        ("alone", B_, "पर मैं तो फ़ोन पर ही हूँ।", "But I am on the phone.", worry),
        ("screen", T_, "रुको। अब दो बिकाश हैं।", "Wait. Now there are two of you.", dict(name="five_two", sfx=[("ring", 0, .3), ("hit", .9, .6)])),
        ("close", B_, "मैं यहाँ से भाग जाऊँ?", "Should I run?", hush),
        ("desk", T_, "स्क्रीन पर तुम भागे थे।", "On the screen, you ran.", worry),
        ("close", B_, "फिर क्या हुआ?", "Then what happened?", hush),
        ("screen", T_, "फिर स्क्रीन काली हो गई।", "Then the screen went black.", dict(name="five_two", dead=1.0)),
        ("alone", B_, "कितनी देर में?", "How long do I have?", hush),
        ("desk", T_, "तीन। दो।", "Three. Two.", dict(lid=-1, brow=(1.2, 1), lean=(10, 0))),
        ("walked", X_, "एक।", "One.", dict(says=True, spot=(-.46, 1.65, 12), more=1.0)),
    ],
    "do_not_blink": [
        ("screen", T_, "जब तक मैं देखती हूँ, वो नहीं हिलता।", "While I am watching, he does not move.", dict(name="five_far")),
        ("alone", B_, "कौन, मैडम?", "Who, madam?", dict(brow=(.6, .5))),
        ("desk", T_, "जो तुम्हारे पीछे खड़ा है।", "The one standing behind you.", worry),
        ("walked", B_, "मैं मुड़कर देखूँ?", "Should I turn and look?", dict(spot=(-.62, 4.6, 6))),
        ("desk", T_, "नहीं। बस मुझे पलक नहीं झपकनी है।", "No. I just must not blink.", dict(lid=-1, brow=(1.1, .8))),
        ("desk", None, 1.8, None, dict(lid=-1, brow=(1.2, 1), smile=-.5, look=(0, 0), sfx=[("rise", .2, .5)])),
        ("screen", T_, "मैंने पलक झपक ली।", "I blinked.", dict(name="five_mid", sfx=hitat(0, .7))),
        ("walked", B_, "वो अब कितनी दूर है?", "How far is he now?", dict(spot=(-.62, 3.0, 8))),
        ("desk", T_, "पाँच कदम।", "Five steps.", dict(lid=-1, brow=(1.2, 1))),
        ("screen", T_, "स्क्रीन बंद हो रही है!", "The screen is going off!", dict(name="five_mid", dead=.9, sfx=[("rattle", 0, .4)])),
        ("walked", B_, "मैडम? आप देख रही हैं ना?", "Madam? You are watching, right?", dict(spot=(-.60, 2.3, 10))),
        ("desk", T_, "बिजली चली गई, बिकाश।", "The power is out, Bikash.", worry),
        ("close", B_, "तो उसे कौन देख रहा है?", "Then who is watching him?", hush),
        ("walked", X_, "कोई नहीं।", "Nobody.", dict(says=True, spot=(-.44, 1.6, 13), more=.9)),
    ],
    "find_the_camera": [
        ("desk", T_, "उस कैमरे का तार कमरा नौ में जाता है।", "The cable of that camera goes into Room 9.", worry),
        ("door", B_, "मैं दरवाज़े पर हूँ। अंदर अँधेरा है।", "I'm at the door. It's dark inside.", dict(lid=-.4, brow=(.7, .8))),
        ("screen", T_, "अब स्क्रीन पर तुम्हारा चेहरा है।", "Now your face is on the screen.", dict(name="five_face", sfx=hitat(.1))),
        ("door", B_, "तो कैमरा मेरे सामने है।", "Then the camera is in front of me.", dict(z=.3, **worry)),
        ("desk", T_, "तुम्हें क्या दिख रहा है?", "What do you see?", worry),
        ("door", B_, "कोई कैमरा नहीं। बस एक आदमी।", "No camera. Only a man.", dict(z=.5, open_=1, **hush)),
        ("desk", T_, "वो क्या कर रहा है?", "What is he doing?", dict(lid=-.8, brow=(1.1, 1), lean=(9, 0))),
        ("door", B_, "कुछ नहीं। बस देख रहा है।", "Nothing. He is just looking.", dict(z=.7, open_=1, **hush)),
        ("inside", X_, "कैमरा पाँच मैं हूँ।", "I am camera five.", dict(shake=0, a=-.3, b=.4, sfx=hitat(.1, .6), lid=-.85, smile=.9, grin=.7, brow=(-.3, -.6))),
        ("door", B_, "तुम यह सब किसे दिखाते हो?", "Who do you show all this to?", dict(z=.5, open_=1, **hush)),
        ("ghost", X_, "उन्हें।", "Them.", dict(near=.5, look=(0, 0), more=.3, sfx=hitat(.1))),
        ("close", B_, "किन्हें?", "Who?", dict(look=(0, 0), **worry)),
        ("ghost", X_, "जो अभी यह देख रहे हैं।", "The ones who are watching this now.", dict(near=.7, side=-1)),
        ("to_us", None, 2.3, None, dict(z=.1, look=(0, 0), **hush)),
    ],
    "you_are_watching": [
        ("to_us", B_, "तुम। हाँ, तुम। जो यह देख रहे हो।", "You. Yes, you. The one watching this.", dict(z=.2, brow=(.8, .6))),
        ("desk", T_, "बिकाश, किससे बात कर रहे हो?", "Bikash, who are you talking to?"),
        ("to_us", B_, "कैमरा पाँच के उस तरफ़ कोई है।", "Someone is on the other side of camera five.", worry),
        ("desk", T_, "वो हमें देख सकते हैं?", "They can see us?", dict(lid=-.9, brow=(1.2, 1), look=(0, 2))),
        ("ghost", X_, "जब तक वो देखते हैं, मैं ज़िंदा हूँ।", "As long as they watch, I am alive.", dict(near=.2)),
        ("to_us", B_, "तो देखना बंद करो। अभी।", "Then stop watching. Now.", dict(z=.4, brow=(-.4, .4), lid=-.3)),
        ("ghost", X_, "वो नहीं रुकेंगे।", "They will not stop.", dict(near=.5, side=-1)),
        ("desk", T_, "मैं स्क्रीन बंद कर रही हूँ।", "I am turning the screen off.", worry),
        ("screen", None, 1.7, None, dict(name="five_bikash", dead=1.0, sfx=[("slam", .7, .7)])),
        ("to_us", B_, "तुम अब भी यहाँ हो?", "You are still here?", dict(z=.5, **hush)),
        ("ghost", X_, "अच्छा है। अब मुझे इनकी ज़रूरत नहीं।", "Good. I don't need them any more.", dict(near=.6)),
        ("to_us", B_, "वो अब यहाँ नहीं है।", "He is not here any more.", dict(z=.6, look=(16, 0), **hush)),
        ("to_us", B_, "वो तुम्हारे पीछे है।", "He is behind you.", dict(z=.8, look=(0, 0), more=1.1, **hush)),
    ],
}


def room5(who=None, behind_=False):
    """her office from a high corner nobody put a camera in"""
    base("o", True, behind_); vis(thapa, bool(who)); vis([ml], True)
    if who: tp(1.0, rz=2, lid=.1, smile=-.1); vis(two, False)
    if behind_: vis(gl, True); G.pose(loc=(O + .34, 1.12, -.02), rz=14, **THING, head=(6, 10, 0)); under(G, 8)
    C((O + .95, -1.75, 1.95), (O - .05, .55, 1.02), 27)
def hall(spot=None, two_=False, **k):
    base("c", True, bool(spot)); B.pose(**{**dict(loc=(.10, .95, 0), rz=-14, head=(0, 0, 0), rh=(-.17, -.33, 1.0), lid=-.2, brow=(.4, .4), **EAR), **k}); ph(1); hold_torch((.1, -2, .4), .6)
    if spot: rowmates(0, [spot], None, e=5)
    C((-.75, -1.25, 2.25), (.05, 1.5, 1.05), 36)
def face_(): at_door(0, 1, None, 0, 1, **hush); door10(); C((1.45, 1.75, 1.72), (.35, 1.6, 1.36), 30)
PICTURES = {"screens": {
    "five_empty": (F5, room5), "five_woman": (F5, lambda: room5("T")), "five_behind": (F5, lambda: room5("T", True)), "five_bikash": (F5, hall), "five_two": (F5, lambda: hall((-.42, 1.75, 6))),
    "five_far": (F5, lambda: hall((-.45, 5.4, 4))), "five_mid": (F5, lambda: hall((-.45, 3.0, 4))), "five_face": (F5, face_)}}


def v1(): room5("T", True); C((O - .04, -1.10, 1.42), (O - .06, .75, 1.07), 33); vis([cold], True); under(G, 14); lamp2 = okey; T.pose(loc=(O + .14, .47, -.15), lean=(6, 0), rh=(-.17, -.36, .86), **TE, head=(2, 3, 0), look=(-18, 0), op=.2, **SCARED); G.pose(loc=(O - .36, .98, -.02), rz=8, **THING, head=(2, 12, 0))
def v2(): walked(1.5, 3, None, "G", (-.50, 1.7, 12)); B.pose(loc=(.04, 1.0, 0), rh=(-.17, -.33, 1.0), look=(0, 0), head=(0, 4, 0), op=.45, **EAR, **SCARED); ph(1); under(G, 10); C((.02, -.62, 1.46), (-.16, 1.0, 1.21), 34)
def v3(): office(1, None, 1, lid=-1, brow=(1.2, 1), smile=-.5); T.pose(loc=(O, .47, -.15), lean=(8, 0), rh=(-.17, -.36, .86), **TE, head=(2, 3, 0), op=.1, **SCARED); under(T, 9); vis([cold], True); C((O - .06, -.72, 1.34), (O + .03, .4, 1.10), 37)
def v4(): inside_(1, 2, None, 0, .5, 0, lid=-.9, brow=(-.3, -.6), smile=1, grin=.85); refl(1.6); C((.72, 1.42, 1.43), (2.0, 1.6, 1.17), 38)
def v5(): to_us(1, 1, None, z=.7, **hush); under(B, 8); C((0, -.10, 1.44), (0, 1.0, 1.23), 37)
COVERS = {
    "camera_five": (v1, [("MADAM...", WHITE), ("THAT'S YOU!", RED)], 1), "ten_seconds": (v2, [("10 SECONDS", YELLOW), ("LEFT!", WHITE)], 2), "do_not_blink": (v3, [("DON'T", WHITE), ("BLINK!", RED)], 3),
    "find_the_camera": (v4, [("HE SEES", WHITE), ("YOU!", RED)], 4), "you_are_watching": (v5, [("BEHIND", WHITE), ("YOU!", RED)], 5)}
if __name__ == "__main__": run("k", SERIES, PICTURES, COVERS)
