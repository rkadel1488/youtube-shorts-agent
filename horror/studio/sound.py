"""All sound is synthesised here, so nothing is borrowed. Writes mix.wav and subs.ass"""
import re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
src=open('film.py').read(); SH=re.findall(r"\('(\w+)',([\d.]+),\w+\)",src.split('SHOTS=[')[1].split('\n')[0]); VO=eval(src.split('VO=')[1].split('\n')[0])
FPS=12; SR=48000; st={}; T=0
for n,d in SH: st[n]=T; T+=round(float(d)*FPS)/FPS
TAIL=1.2; L=int((T+TAIL)*SR); rng=np.random.default_rng(3); t=np.arange(L)/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def verb(x,sec,wet):
    n=int(sec*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/sec); ir=lp(ir,3500); ir/=np.sqrt((ir**2).sum()); return np.concatenate([x,np.zeros(n-1)])+wet*fftconvolve(x,ir)
mix=np.zeros(L); vo=np.zeros(L)
def add(b,x,at,g=1):
    i=int(at*SR); x=x[:max(0,L-i)]; b[i:i+len(x)]+=x*g
# voices: behind the door = muffled with a long echo; phone = narrow band
for n,(f,o) in VO.items():
    a,sr=sf.read(f'aud/{f}.wav'); a=resample_poly(a,2,1); a=a/np.abs(a).max()
    if f in('help','guard','why'): a=verb(lp(a,2600),1.6,.30); g=.85
    elif f=='turn': a=verb(a,1.8,.22)+0; g=.85
    elif f=='madam': a=np.tanh(bp(a,350,3200)*2.2)*.8; a=verb(a,.4,.05); g=.62
    else: a=verb(a,.9 if n in 'BDL' else .35,.10 if n in 'BDL' else .05); g=.8
    add(vo,a/np.abs(a).max(),st[n]+o,g)
# drone, wind, hum
dr=sum(np.sin(2*np.pi*f*t+p+1.5*np.sin(2*np.pi*.07*t+p)) for f,p in((41.2,0),(43.6,1),(61.7,2),(82.4,3)))*.035
wind=bp(rng.standard_normal(L),180,700)*(.5+.5*np.sin(2*np.pi*.11*t))*.035
office=(t>=st['G'])&(t<st['K']); w=np.convolve(office.astype(float),np.ones(2400)/2400,'same')
hum=(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t)+.2*np.sin(2*np.pi*400*t))*.010
mix+=dr*(1-.45*w)+wind*(1-.8*w)+hum
# rising dissonant strings through the glass scene and the last shot
def swell(a,b,fs,g):
    n=int((b-a)*SR); u=np.arange(n)/SR; e=(np.arange(n)/n)**2; x=sum(sum(np.sin(2*np.pi*f*h*u*(1+.0008*np.sin(2*np.pi*5.1*u+h)))/h for h in range(1,7)) for f in fs); add(mix,lp(x,2400)*e*np.minimum(1,(n-np.arange(n))/600),a,g)
swell(st['E1']+.4,st['F'],(233,247),.035); swell(st['I']+.2,st['J']+.4,(196,208),.03); swell(st['M']+.6,st['M2'],(277,294,311),.04); swell(st['O']+1.6,st['P']+3.4,(147,156,220,233),.03)
def hit(at,g):
    n=int(2.2*SR); u=np.arange(n)/SR; add(mix,(np.sin(2*np.pi*(38*u+22*(1-np.exp(-u*9))/9*4))*np.exp(-u*2.2)+lp(rng.standard_normal(n),900)*np.exp(-u*14)*.5),at,g)
for n,o,g in(('E2',0,.38),('J',.35,.30),('M2',0,.5),('P',4.45,.6)): hit(st[n]+o,g)
def step(at,g=.22):
    n=int(.16*SR); u=np.arange(n)/SR; x=np.sin(2*np.pi*85*u)*np.exp(-u*45)+bp(rng.standard_normal(n),700,3500)*np.exp(-u*75)*.5; add(mix,verb(x,1.1,.18),at,g)
v=.85; k=.36/v
i=1
while i*k/1<3.3: step(st['A']+i*k); i+=1
for o in(.35,.85,1.35): step(st['F']+o,.18)
for i,n in enumerate(range(int((st['M']-st['K'])/.9))): pass
def beat(at,g):
    for o,a in((0,1),(.2,.7)):
        n=int(.25*SR); u=np.arange(n)/SR; add(mix,np.sin(2*np.pi*(52*u+3*np.exp(-u*30)))*np.exp(-u*18),at+o,g*a)
a=st['K']
while a<st['P']+3: beat(a,.26); a+=max(.55,.95-.02*(a-st['K']))
# door creak: stick-slip pulses through wood resonances; latch click first
c0=st['P']+.7; n=int(2.4*SR); u=np.arange(n)/SR; rate=38+30*np.sin(2*np.pi*.55*u)+14*np.sin(2*np.pi*1.7*u); ph=np.cumsum(rate)/SR; pul=np.diff(np.floor(ph),prepend=0)*(1+.4*rng.standard_normal(n)); cr=sum(bp(pul,f*.93,f*1.07) for f in(410,870,1420,2300)); cr*=np.sin(np.pi*u/2.4)**.6; cr=verb(cr/np.abs(cr).max(),1.4,.25); add(mix,cr,c0,.30)
n=int(.09*SR); u=np.arange(n)/SR; add(mix,verb(bp(rng.standard_normal(n),900,5000)*np.exp(-u*90),.9,.2),c0-.25,.8)
# torch dying
n=int(1.4*SR); bz=np.sign(np.sin(2*np.pi*100*np.arange(n)/SR))*(rng.random(n//2400+1).repeat(2400)[:n]>.5); add(mix,bp(bz,300,4000),st['P']+2.9,.05)
# duck the bed under speech
e=np.convolve(np.abs(vo),np.ones(4800)/4800,'same'); mix*=1-.5*np.clip(e/.06,0,1)
out=mix+vo; s=np.ones(L); f=int(.5*SR); s[-f:]=np.linspace(1,0,f); s[:f]=np.linspace(0,1,f); out=np.tanh(out*1.15)*s; out*=.89/np.abs(out).max()
wd=int(.011*SR); sf.write('mix.wav',np.stack([out,np.roll(mix,wd)*.35*s+out-mix*.35*s],1)/1.05,SR)
# subtitles
TXT=dict(help='Help me. Please. Open the door.',who="Who's in there?",guard="It's Bikash. The night guard.",no="No. I'm Bikash.",why=["Then why are you out there,","and I'm still in here?"],madam=["Madam, someone is locked in Room 9.","He has my voice."],midnight=["Bikash, you walked into Room 9 at midnight.","You never came out."],nobody="And there is nobody in that corridor.",only="That's only me.",turn="It's my turn to go home.")
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
o="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: S,DejaVu Sans,58,&H00FFFFFF,&H00000000,&H80000000,-1,1,5,2,2,90,90,230
[Events]
Format: Layer,Start,End,Style,Text
"""
for n,(f,q) in VO.items():
    a,sr=sf.read(f'aud/{f}.wav'); d=len(a)/sr; x=TXT[f]; b=st[n]+q
    if isinstance(x,str): x=[x]
    # split at the longest silence when there are two parts
    cut=d
    if len(x)>1:
        m=np.convolve(np.abs(a),np.ones(sr//12)/(sr//12),'same'); lo,hi=int(.3*len(a)),int(.8*len(a)); cut=(lo+int(np.argmin(m[lo:hi])))/sr
    for i,y in enumerate(x): o+=f"Dialogue: 0,{ts(b+(cut if i else 0))},{ts(b+(d+.25 if i==len(x)-1 else cut))},S,{y}\n"
open('subs.ass','w').write(o); print(round(T,2),{k:round(v,2) for k,v in st.items()}); print(o[-900:])
