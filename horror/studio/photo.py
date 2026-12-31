"""Series 4, Three in the Photo. python photo.py voices | photos | plan | still | covers [draft] | finish"""
from kit import *

B_, T_, X_, H_ = "uneasy", "cold", "thing", "her"
ON["thing"] = "far"; calm = dict(smile=.15, brow=(.2, .1), lid=.02); worry = dict(lid=-.6, brow=(1, 1)); hush = dict(lid=-1, brow=(1.2, 1), smile=-.5)
hitat = lambda s, g=.45: [("hit", s, g)]
SERIES = {
    "third_person": [
        ("table", B_, "यह फ़ोटो आज शाम की है।", "This photo is from this evening."),
        ("photo", B_, "इसमें मैं हूँ, और मैडम।", "That's me, and madam.", dict(name="far")),
        ("close", B_, "तो पीछे यह तीसरा कौन है?", "Then who is the third one, behind us?", worry),
        ("desk", T_, "फ़ोटो में हम सिर्फ़ दो थे।", "There were only two of us."),
        ("photo", B_, "अब तीन हैं।", "Now there are three.", dict(name="far", aim_=(0, .065), z=.3, sfx=hitat(.1), more=.1)),
        ("close", B_, "मैडम, यह फ़ोटो खींची किसने?", "Madam, who took this photo?", dict(side=1, brow=(.8, .6))),
        ("desk", T_, "मुझे लगा, तुमने खींची।", "I thought you did.", worry),
        ("table", B_, "पर मैं तो फ़ोटो में हूँ।", "But I'm in the photo.", dict(near=.3, **worry)),
        ("desk", T_, "उसे पास से मत देखना।", "Don't look at it closely.", dict(lid=-.8, brow=(1.1, 1), lean=(10, 0))),
        ("photo", B_, "उसने हमारी वर्दी पहनी है।", "He is wearing our uniform.", dict(name="far", aim_=(0, .065), z=.5)),
        ("close", B_, "मैडम, वो सीधा मुझे देख रहा है।", "Madam, he is looking straight at me.", worry),
        ("photo", None, 1.9, None, dict(name="near", aim_=(0, .065), z=.1, sfx=[("sting", .1, .5), ("hit", .1, .5)])),
        ("close", B_, "वो पास आ गया।", "He came closer.", hush),
        ("desk", T_, "फ़ोटो हिलती नहीं है, बिकाश।", "Photos don't move, Bikash.", worry),
        ("photo", X_, "एक और फ़ोटो लो।", "Take one more photo.", dict(name="close", aim_=(0, .075), z=.2, more=.5)),
    ],
    "one_step_closer": [
        ("table", B_, "हर घंटे वो एक कदम पास आता है।", "Every hour he takes one step closer."),
        ("photo", B_, "दस बजे वो यहाँ था।", "At ten he was here.", dict(name="far", aim_=(0, .065), z=.4)),
        ("photo", B_, "ग्यारह बजे, यहाँ।", "At eleven, here.", dict(name="near", aim_=(0, .065), z=.4, sfx=hitat(0))),
        ("desk", T_, "और बारह बजे?", "And at twelve?", worry),
        ("close", B_, "बारह बजने में एक मिनट है।", "It's one minute to twelve.", worry),
        ("close", B_, "मैडम, अब वो हिल रहा है।", "Madam, he is moving now.", dict(side=1, **worry)),
        ("desk", T_, "फ़ोटो को उल्टा रख दो।", "Turn the photo face down.", dict(lid=-.7, brow=(1.1, 1), lean=(9, 0))),
        ("table", B_, "रख दिया।", "Done.", dict(thing="turned", near=.3)),
        ("photo", None, 1.9, None, dict(name="turned", shake=1, sfx=[("step", .1, .8), ("step", .32, .8), ("step", .9, .8), ("step", 1.12, .8)])),
        ("close", B_, "मैडम, फ़ोटो के अंदर से दस्तक आ रही है।", "Madam, something is knocking inside the photo.", hush),
        ("desk", T_, "उसे सीधा मत करना!", "Do not turn it over!", dict(lid=-1, brow=(1.2, 1))),
        ("close", B_, "वो मेरी आवाज़ में बोल रहा है।", "It is speaking in my voice.", dict(side=1, **hush)),
        ("desk", T_, "वो अब कितनी दूर है?", "How far away is he now?", worry),
        ("photo", B_, "वो अब फ़ोटो में नहीं है।", "He is not in the photo any more.", dict(name="two", aim_=(0, .065), sfx=hitat(.1))),
        ("walked", X_, "क्योंकि मैं बाहर हूँ।", "Because I am out.", dict(says=True, spot=(-.46, 1.7, 12), more=.5)),
    ],
    "not_in_photo": [
        ("desk", T_, "बिकाश, फ़ोटो में तुम कहाँ हो?", "Bikash, where are you in the photo?", worry),
        ("photo", B_, "मैं यहीं था। आपके बगल में।", "I was right here. Next to you.", dict(name="gone", aim_=(.05, 0), z=.2)),
        ("close", B_, "मेरी जगह वो खड़ा है।", "He is standing in my place.", hush),
        ("desk", T_, "तुम कैमरे में भी नहीं दिख रहे।", "You are not on the camera either.", worry),
        ("screen", T_, "सिर्फ़ एक टॉर्च हवा में है।", "There is only a torch in the air.", dict(name="torch", sfx=hitat(.1), more=.1)),
        ("alone", B_, "पर मैं आपसे बात कर रहा हूँ।", "But I am talking to you.", worry),
        ("desk", T_, "तो मेरे सामने कौन खड़ा है?", "Then who is standing in front of me?", dict(lid=-.8, brow=(1.1, 1))),
        ("close", B_, "मैं तो कॉरिडोर में हूँ, मैडम।", "I am in the corridor, madam.", worry),
        ("alone", B_, "कौन है वो, मैडम?", "Who is it, madam?", hush),
        ("desk", T_, "तुम।", "You.", dict(more=.4, look=(0, 6), sfx=hitat(.1), **worry)),
        ("ghost", X_, "फ़ोन रख दीजिए, मैडम।", "Hang up the phone, madam."),
        ("alone", B_, "मैडम! वो मैं नहीं हूँ!", "Madam! That is not me!", hush),
        ("desk", T_, "तुम्हारी आवाज़ बहुत दूर से आ रही है।", "Your voice sounds so far away.", worry),
        ("photo", B_, "क्योंकि मैं फ़ोटो के अंदर हूँ।", "Because I am inside the photo.", dict(name="trapped", shake=1, aim_=(.04, .03), z=.1, more=.7)),
    ],
    "behind_the_glass": [
        ("inside", B_, "मैडम! यहाँ! फ़ोटो में देखिए!", "Madam! Here! Look at the photo!", dict(a=-.8, b=-.2)),
        ("madam", T_, "यह फ़ोटो हिल रही है।", "This photo is moving.", dict(look=(12, -10), **worry)),
        ("ghost", X_, "हवा है, मैडम।", "It's the wind, madam.", dict(near=.1)),
        ("photo", B_, "मैं यहाँ हूँ! काँच के पीछे!", "I'm here! Behind the glass!", dict(name="trapped", shake=1, aim_=(.03, .02))),
        ("madam", T_, "फ़ोटो में बिकाश डरा हुआ है।", "In the photo, Bikash looks afraid.", dict(near=.2, look=(12, -10), brow=(.7, .8))),
        ("ghost", X_, "फ़ोटो में सब अजीब दिखते हैं।", "Everyone looks strange in photos.", dict(near=.3, side=-1)),
        ("inside", B_, "मैडम! आपके पीछे!", "Madam! Behind you!", dict(a=-.2, b=.5, sfx=[("rattle", .3, .4)])),
        ("madam_and", T_, "मेरे पीछे?", "Behind me?", dict(look=(-14, 0), more=.2, **hush)),
        ("madam_and", X_, "मत मुड़िए।", "Don't turn around.", dict(says=True, spot=(-.46, 1.65, 12), look=(-18, 0), **hush)),
        ("madam", T_, "तुम्हारी परछाईं कहाँ है?", "Where is your shadow?", dict(near=.2, lid=-.2, brow=(-.2, .5))),
        ("ghost", X_, "फ़ोटो में रह गई।", "It stayed in the photo.", dict(near=.4)),
        ("photo", None, 1.5, None, dict(name="two", shake=1, sfx=[("slam", .1, 1), ("rattle", .2, .8)])),
        ("alone", B_, "काँच टूट गया। मैं बाहर हूँ।", "The glass broke. I'm out.", dict(smile=.2, brow=(.8, .4))),
        ("photo", B_, "पर मैडम कहाँ हैं?", "But where is madam?", dict(name="her", shake=1, aim_=(-.04, .03), z=.1, more=.7)),
    ],
    "smile_please": [
        ("photo", T_, "बिकाश! मुझे बाहर निकालो!", "Bikash! Get me out!", dict(name="her", shake=1, aim_=(-.03, .02))),
        ("close", B_, "एक बाहर आता है, तो एक अंदर जाता है।", "When one comes out, one goes in.", worry),
        ("ghost", X_, "तो अंदर कौन जाएगा?", "Then who will go in?"),
        ("close", B_, "वो पहली फ़ोटो किसने खींची थी?", "Who took that first photo?", dict(side=1, brow=(-.3, .3), lid=0)),
        ("ghost", X_, "मैंने।", "I did.", dict(near=.3, more=.1)),
        ("alone", B_, "तो तुम्हारी फ़ोटो कभी किसी ने नहीं ली।", "Then nobody ever took yours.", dict(brow=(-.4, .1), smile=.15, lid=0)),
        ("ghost", X_, "वो फ़ोन नीचे रखो।", "Put that phone down.", dict(near=.5, smile=-.2, grin=0, brow=(-.6, -.6))),
        ("alone", B_, "मुस्कुराओ।", "Smile.", dict(brow=(-.5, -.1), smile=.3, lid=.05, more=0)),
        ("flash", None, 1.8, None, dict(sfx=[("slam", 0, .7), ("sting", .1, .7)])),
        ("photo", B_, "अब वो अंदर है।", "Now he is inside.", dict(name="him", aim_=(0, .02))),
        ("madam", T_, "शुक्रिया, बिकाश। सब ख़त्म हुआ।", "Thank you, Bikash. It is over.", dict(smile=.25, brow=(.2, 0), lid=0)),
        ("photo", B_, "मैडम। आप अब भी फ़ोटो में हैं।", "Madam. You are still in the photo.", dict(name="both", aim_=(-.04, .03), z=.1, sfx=hitat(.2, .6))),
        ("walked", H_, "तो फिर मैं कौन हूँ?", "Then who am I?", dict(who="U", says=True, spot=(-.50, 1.75, 12), more=.9)),
    ],
}


def torch_only():
    base("c"); B.pose(loc=(.10, 1.6, 0), rz=-8, rh=(-.17, -.33, 1.0)); hold_torch((.0, -2, .5), .7); vis(bik, False); vis(torch_objs, True); vis([spot, beam], True); C((-.75, -1.25, 2.25), (.10, 1.9, .95), 34)
def trapped(who):
    """hands on the inside of the glass"""
    pair(who == "B", who == "T"); a = B if who == "B" else T; a.pose(loc=(.12 if who == "B" else -.12, .75, 0), rz=0, lh=(.20, -.40, 1.34), rh=(-.20, -.40, 1.34), lhr=(0, 0, 0), rhr=(0, 0, 0), op=.7, head=(0, 6, 0), **SCARED); C((0, -.75, 1.38), (0, .75, 1.18), 36)
def bothin():
    pair(False, dict(smile=-.5), (.36, 1.75, -4)); T.pose(loc=(-.30, 1.2, 0), rz=6, op=.6, rh=(-.18, -.38, 1.30), lh=(.18, -.38, 1.30), rhr=(0, 0, 0), lhr=(0, 0, 0), **SCARED)
PICTURES = {"photos": {
    "far": lambda: pair(third=(0, 5.6, 0)), "near": lambda: pair(third=(0, 3.5, 0)), "close": lambda: pair(third=(0, 2.25, 0)), "two": pair, "gone": lambda: pair(False, True, (.34, 1.75, -4)),
    "trapped": lambda: trapped("B"), "her": lambda: trapped("T"), "him": lambda: pair(False, False, (0, 1.5, 0)), "both": bothin}, "screens": {"torch": ("CAM 04  CORRIDOR", torch_only)}}


def v1(): j12(1.2, 3); vis(crowd_, False); rowmates(0, [(-.52, 1.75, 12)], None, e=11); B.pose(loc=(.04, 1.0, 0), rh=(-.17, -.33, 1.0), look=(-22, 0), head=(0, 5, 0), op=.3, **SCARED); vis(phone.children, False); C((.02, -.66, 1.48), (-.16, 1.0, 1.21), 34)
def v2(): shot_photo(1, 1, None, "close"); C((BX, .10, 1.52), (BX, BY - .155, .88), 40); key.data.energy = 11
def v3(): shot_photo(1, 1, None, "trapped"); C((BX, .10, 1.52), (BX, BY - .155, .88), 40); key.data.energy = 11
def v4(): madam_and(1, 2, None, (-.50, 1.65, 12), look=(-20, 0), **hush); under(G, 11); C((.02, -.62, 1.46), (-.18, 1.0, 1.20), 34)
def v5(): walked(1.5, 3, None, "U", (-.52, 1.7, 12)); vis(phone.children, False); B.pose(loc=(.04, 1.0, 0), rh=(-.17, -.33, 1.0), look=(-22, 0), head=(0, 5, 0), op=.2, **SCARED); under(U, 11); C((.02, -.62, 1.46), (-.18, 1.0, 1.20), 34)
COVERS = {
    "third_person": (v1, [("WHO TOOK", WHITE), ("THIS PHOTO?", RED)], 1), "one_step_closer": (v2, [("HE IS", WHITE), ("CLOSER!", RED)], 2), "not_in_photo": (v3, [("LET ME", WHITE), ("OUT!", YELLOW)], 3),
    "behind_the_glass": (v4, [("HE IS NOT", WHITE), ("BIKASH!", RED)], 4), "smile_please": (v5, [("WHICH ONE", WHITE), ("IS REAL?", YELLOW)], 5)}
if __name__ == "__main__": run("h", SERIES, PICTURES, COVERS)
