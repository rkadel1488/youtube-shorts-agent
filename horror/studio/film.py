"""Room 9. python3 film.py still NAME:sec ... | python3 film.py render SHOT ...  -> frames/SHOT/####.jpg"""
import bpy,sys,os,time,random,math; sys.path.insert(0,'.')
from cast import *; import numpy as np, soundfile as sf
FPS=12; D=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.030,1)
def aim(o,a,b): o.location=a; o.rotation_euler=(V(b)-V(a)).to_track_quat('-Z','Y').to_euler()
def light(n,kind,loc,to,e,col,size=.3,**k):
    l=bpy.data.lights.new(n,kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    for a,v in k.items(): setattr(l,a,v)
    o=bpy.data.objects.new(n,l); S.collection.objects.link(o); aim(o,loc,to); return o
def text(s,loc,rot,size,m,parent=None):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.002; c.materials.append(m)
    o=bpy.data.objects.new(s,c); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=parent; return o
def tiles(name,a,b,scale,rough,mortar=.012):
    m=mat(name,a,rough); t=m.node_tree; k=t.nodes.new('ShaderNodeTexBrick'); k.offset=0; k.inputs['Color1'].default_value=(*a,1); k.inputs['Color2'].default_value=(*b,1); k.inputs['Mortar'].default_value=(.01,.01,.01,1)
    k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=scale; k.inputs['Row Height'].default_value=scale; k.inputs['Mortar Size'].default_value=mortar
    c=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(c.outputs['Position'],k.inputs['Vector']); t.links.new(k.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def grime(name,col,rough=.8,amt=.45,scale=2.2):
    m=mat(name,col,rough); t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=4
    r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(*[c*(1-amt) for c in col],1); e[1].position=.62; e[1].color=(*col,1)
    g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
# ------------------------------------------------ corridor
def begin(): return set(bpy.data.objects)
b0=begin()
green=grime('wall_low',(.045,.13,.115)); cream=grime('wall_up',(.42,.38,.29)); floor=tiles('floor',(.30,.25,.19),(.21,.17,.13),.40,.28); wood=grime('wood',(.16,.065,.028),.5,.5,6); dark=mat('darkroom',(.02,.022,.028),.9); trim=mat('trim',(.09,.035,.016),.5); ceil=mat('ceil',(.30,.28,.24),.9)
X,DY,HW=1.4,1.6,.46
box('floor',(1.5,5,-.05),(7,20,.1),None,floor,0); box('ceil',(0,5,2.85),(3,20,.1),None,ceil,0)
def wall(x,y0,y1,z0=0,z1=2.8):
    for a,b,m in((0,1.1,green),(1.1,2.8,cream)):
        a=max(a,z0); b=min(b,z1)
        if b>a: box('wall',(x,(y0+y1)/2,(a+b)/2),(.1,y1-y0,b-a),None,m,0)
    if z0<1.1: box('rail',(x-.055*(1 if x>0 else -1),(y0+y1)/2,1.1),(.02,y1-y0,.045),None,trim,0)
R=X+.05
wall(R,-5,DY-HW); wall(R,DY+HW,14); wall(R,DY-HW,DY+HW,2.12); wall(-R,-5,14)
box('end',(0,14,1.4),(3,.1,2.8),None,dark,0); box('endb',(0,-5,1.4),(3,.1,2.8),None,dark,0)
box('rb',(5,DY,1.4),(.1,8,2.8),None,dark,0); box('rl',(3.3,DY-2.6,1.4),(3.6,.1,2.8),None,dark,0); box('rr',(3.3,DY+2.6,1.4),(3.6,.1,2.8),None,dark,0); box('rc',(3.2,DY,2.85),(3.6,6,.1),None,dark,0)
for i in range(3):
    for j in range(2): box('dk',(3.2+j*.9,DY-1.3+i*1.3,.70),(.45,.8,.04),None,wood); box('dl',(3.2+j*.9,DY-1.3+i*1.3,.35),(.05,.7,.7),None,trim)
for z in(0,): 
    for y in(DY-HW-.03,DY+HW+.03): box('fr',(X-.005,y,1.07),(.14,.07,2.14),None,trim,.01)
box('frt',(X-.005,DY,2.15),(.14,2*HW+.13,.07),None,trim,.01)
# the door of Room 9, hinged at its far side
hinge=empty('hinge',None,(X+.03,DY+HW,0))
def leaf(y0,y1,z0,z1,m=wood,d=.045,bev=.006): return box('leaf',(0,-(y0+y1)/2,(z0+z1)/2),(d,y1-y0,z1-z0),hinge,m,bev)
g0,g1,h0,h1=.17,.75,1.13,1.80
leaf(0.005,.915,.01,h0); leaf(.005,.915,h1,2.11); leaf(.005,g0,h0,h1); leaf(g1,.915,h0,h1)
for a in((.10,.43,.12,.95),(.49,.82,.12,.95)): leaf(*a,trim,.062,.012)
for a in((g0-.02,g1+.02,h0-.02,h0+.012),(g0-.02,g1+.02,h1-.012,h1+.02),(g0-.02,g0+.012,h0,h1),(g1-.012,g1+.02,h0,h1)): leaf(*a,trim,.062,.004)
glass=mat('glass',(.01,.012,.016),.06,Alpha=.22); leaf(g0,g1,h0,h1,glass,.008,0)
brass=mat('brass',(.62,.40,.13),.3,Metallic=1.); k=ell('knob',(-.065,-.845,1.02),(.035,.035,.035),hinge,brass); ell('kp',(-.026,-.845,1.02),(.008,.045,.075),hinge,brass)
box('plate',(-.030,-.46,1.945),(.012,.36,.16),hinge,mat('plate',(.62,.58,.46),.5),.006); text('ROOM 9',(-.038,-.46,1.945),(D(90),0,D(-90)),.078,mat('ink',(.01,.01,.012),.5),hinge)
# other doors, boards, windows
for y in(5,8.4,11.8): 
    box('od',(X-.01,y,1.05),(.06,.92,2.1),None,wood); box('og',(X-.045,y,1.47),(.01,.55,.6),None,mat('ogl',(.01,.013,.02),.08),0)
    for q in(-.5,.5): box('of',(X-.02,y+q,1.07),(.1,.07,2.14),None,trim)
box('nb',(-X+.03,DY+.6,1.62),(.04,1.1,.75),None,trim); box('nc',(-X+.045,DY+.6,1.62),(.03,1.0,.66),None,mat('cork',(.26,.15,.07),.9),0)
random.seed(4)
for i in range(6): box('paper',(-X+.064,DY+.24+.15*i+random.uniform(-.02,.02),1.62+random.uniform(-.17,.17)),(.003,.13,.18),None,mat('pap%d'%(i%3),[(.6,.57,.48),(.55,.40,.18),(.35,.48,.55)][i%3],.9),0,(random.uniform(-.12,.12),0,0))
moon=emit('moonpane',(.22,.40,.85),1.1)
for y in(-1.2,4.6,7.6,10.6):
    box('wf',(-X+.02,y,1.75),(.08,1.1,1.25),None,trim); 
    for i in(-1,1):
        for j in(-1,1): box('wp',(-X+.055,y+i*.25,1.75+j*.29),(.02,.44,.52),None,moon,0)
    if y<5: light('ml%g'%y,'AREA',(-X+.12,y,1.8),(1.0,y-.4,.3),7,(.30,.50,1),.9)
tube=emit('tube',(1,.80,.50),6); box('tb',(0,6.4,2.72),(.12,1.0,.05),None,tube); lamp=light('lamp','AREA',(0,6.4,2.66),(0,6.4,0),26,(1,.76,.46),.6)
rim=light('rim','AREA',(-.9,4.0,2.5),(.3,1.6,1.3),22,(.36,.55,1),.6)
fill=light('fill','AREA',(-.8,-.8,2.3),(.2,1.6,1.2),5,(.45,.6,1),1.0)
glow=light('glow','AREA',(1.75,DY,.75),(2.3,DY,1.5),0,(.45,.75,1),.4); glow2=light('glow2','AREA',(1.62,DY-.9,1.9),(2.3,DY,1.4),0,(.5,.8,1),.35)
corridor=begin()-b0; b1=begin()
# ------------------------------------------------ office, 20 m away
O=20
owall=grime('owall',(.20,.085,.045),.6,.4,5); rug=mat('rug',(.12,.05,.035),.95)
box('ofl',(O,0,-.05),(5,7,.1),None,rug,0); box('obw',(O,1.75,1.4),(5,.1,2.8),None,owall,0); box('ofw',(O,-3.3,1.4),(5,.1,2.8),None,owall,0); box('olw',(O-1.9,0,1.4),(.1,7,2.8),None,owall,0); box('orw',(O+1.9,0,1.4),(.1,7,2.8),None,owall,0); box('oc',(O,0,2.85),(5,7,.1),None,ceil,0)
random.seed(7)
for z in(.55,.98,1.41,1.84,2.27):
    box('sh',(O-.45,1.57,z),(1.7,.30,.035),None,trim)
    x=O-1.26
    while x<O+.33:
        w=random.uniform(.045,.09); h=random.uniform(.24,.34); box('bk',(x+w/2,1.56,z+.02+h/2),(w-.004,.2,h),None,mat('bk%d'%random.randrange(6),[(.22,.04,.03),(.04,.10,.16),(.30,.22,.10),(.05,.14,.09),(.33,.30,.24),(.10,.05,.12)][random.randrange(6)],.7),.004); x+=w+(.12 if random.random()<.1 else .002)
box('ow',(O+1.05,1.69,1.75),(.95,.05,1.25),None,trim)
for i in(-1,1):
    for j in(-1,1): box('owp',(O+1.05+i*.22,1.66,1.75+j*.29),(.39,.02,.52),None,moon,0)
box('desk',(O,0,.64),(1.7,.75,.05),None,wood,.012); box('dfr',(O,-.30,.32),(1.6,.04,.62),None,trim); 
box('blot',(O-.05,.12,.669),(.55,.36,.008),None,mat('blot',(.03,.07,.05),.9)); 
for i in range(4): box('fil',(O+.10+.005*i,-.18,.68+.022*i),(.30,.22,.02),None,mat('fil%d'%(i%2),[(.42,.30,.14),(.5,.46,.36)][i%2],.9),.002,(0,0,.1*i))
lathe('lb',[(.0,.0),(.085,.0),(.085,.02),(.012,.03),(.012,.36)],None,brass,c=(O-.58,.02,.665)); lathe('ls',[(.045,.50),(.075,.48),(.13,.36),(.126,.36),(.07,.475)],None,mat('shade',(.03,.16,.09),.4),c=(O-.58,.02,.665)); ell('lbulb',(O-.58,.02,1.07),(.03,.03,.04),None,emit('bulb',(1,.72,.38),14))
dl=light('desk_l','POINT',(O-.58,.02,1.04),(0,0,0),9,(1,.68,.36),.05)
okey=light('okey','AREA',(O-1.1,-1.1,1.7),(O,.45,1.25),9,(1,.72,.45),.5); orim=light('orim','AREA',(O+1.2,1.35,2.1),(O,.45,1.3),20,(.35,.55,1),.5); 
mon=empty('mon',None,(O+.40,-.02,.665)); mon.rotation_euler=(0,0,D(200)); box('mb',(0,0,.30),(.58,.05,.40),mon,mat('black',(.012,.012,.014),.3),.012); box('ms',(0,.02,.06),(.06,.04,.12),mon,mat('black',(0,0,0)),.004); box('mf',(0,.02,.01),(.24,.17,.02),mon,mat('black',(0,0,0)),.005)
scr=mesh('screen',[(-.27,-.027,.115),(.27,-.027,.115),(.27,-.027,.485),(-.27,-.027,.485)],[(0,1,2,3)],mon,None,False)
uv=scr.data.uv_layers.new(); 
for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
sm=mat('screen_m',(0,0,0),.4); 
if os.path.exists('cctv.png'):
    im=sm.node_tree.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath('cctv.png')); sm.node_tree.links.new(im.outputs[0],sm.node_tree.nodes['Principled BSDF'].inputs['Emission Color']); sm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6
scr.data.materials.append(sm)
ml=light('mon_l','AREA',(O+.36,.10,.98),(O,.55,1.28),2.6,(.55,.9,.85),.4)
T=Actor('thapa')
tel=empty('tel',T.body); box('tp',(0,0,0),(.026,.055,.20),tel,mat('black',(0,0,0)),.012); 
for z in(-.085,.085): ell('tc',(-.018,0,z),(.024,.034,.032),tel,mat('black',(0,0,0)))
tel.location=(.262,-.03,1.37); tel.rotation_euler=(D(18),D(-6),0)
office=begin()-b1; b2=begin()
# ------------------------------------------------ Bikash, his torch and phone, the one in the glass
B=Actor('bikash')
torch=empty('torch'); 
for n,p,m in(('tb',[(0,0),(.020,0),(.022,.02),(.022,.15),(.034,.18),(.036,.225),(.030,.225)],mat('black',(0,0,0))),('tl',[(.030,.220),(0,.220)],emit('lens',(1,.86,.6),25))):
    o=lathe(n,p,torch,m,seg=24); o.rotation_euler=(-math.pi/2+math.pi,0,0)
spot=light('spot','SPOT',(0,-.26,0),(0,-1,0),190,(1,.84,.60),.03,spot_size=D(38),spot_blend=.7); spot.parent=torch
bm=bpy.data.materials.new('beam'); bm.use_nodes=True; t=bm.node_tree; t.nodes.clear(); N_=t.nodes.new
ou=N_('ShaderNodeOutputMaterial'); ad=N_('ShaderNodeAddShader'); tr=N_('ShaderNodeBsdfTransparent'); em=N_('ShaderNodeEmission'); em.inputs[0].default_value=(1,.82,.55,1); lw=N_('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; tc=N_('ShaderNodeTexCoord'); sx=N_('ShaderNodeSeparateXYZ'); mr=N_('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=2.2; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0
inv=N_('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; pw=N_('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.5; p2=N_('ShaderNodeMath'); p2.operation='POWER'; p2.inputs[1].default_value=2; mu=N_('ShaderNodeMath'); mu.operation='MULTIPLY'; m2=N_('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.16
for a,b in((tc.outputs['Object'],sx.inputs[0]),(sx.outputs[2],mr.inputs[0]),(mr.outputs[0],p2.inputs[0]),(lw.outputs['Facing'],inv.inputs[1]),(inv.outputs[0],pw.inputs[0]),(pw.outputs[0],mu.inputs[0]),(p2.outputs[0],mu.inputs[1]),(mu.outputs[0],m2.inputs[0]),(m2.outputs[0],em.inputs[1]),(tr.outputs[0],ad.inputs[0]),(em.outputs[0],ad.inputs[1]),(ad.outputs[0],ou.inputs[0])): t.links.new(a,b)
beam=lathe('beam',[(.034+.30*z,z) for z in(0,.5,1,1.6,2.2)],torch,bm); beam.location=(0,-.226,0); beam.rotation_euler=(math.pi/2,0,0); beam.visible_shadow=False; beam.visible_glossy=False; beam.visible_diffuse=False
phone=empty('phone',B.body); box('pb',(0,0,0),(.012,.075,.15),phone,mat('black',(0,0,0)),.006); box('ps',(-.007,0,0),(.002,.066,.135),phone,emit('pscr',(.45,.7,1),1.2),0)
key=light('key','AREA',(0,0,0),(0,0,1),6,(1,.78,.55),.35)
bik=begin()-b2; b3=begin(); G=Actor('bikash','_glass'); gl=begin()-b3
def vis(objs,on):
    for o in objs: o.hide_render=not on
KEY=7
def hold_torch(at,flick=1.0):
    """torch sits in Bikash's right hand and points at a world point"""
    bpy.context.view_layer.update(); p=B.body.matrix_world@B.arms[0]['wrist']+V((0,0,0)); d=(V(at)-p).normalized(); q=d.to_track_quat('-Y','Z')
    torch.location=p+d*.0+V((0,0,.0)); torch.rotation_euler=q.to_euler(); B.arms[0]['h'].matrix_basis=B.body.matrix_world.inverted()@M.Translation(p-d*.0)@(q.to_matrix().to_4x4()@Euler((D(90),0,0)).to_matrix().to_4x4()@M.Translation((0,.030,-.045))@M.Identity(4))
    m_=B.H.matrix_world; aim(key,m_@V((.10,-.95,-.42)),m_@V((0,-.1,-.02))); key.data.energy=KEY*(.25+.75*flick)
    spot.data.energy=190*flick; bm.node_tree.nodes[m2.name].inputs[1].default_value=.16*flick; mat('lens',(0,0,0)).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=25*flick
EAR=dict(lh=(.318,-.035,1.285),lhr=(8,0,-90),lp=(.8,.1,-.7))
def ph(on=1):
    phone.location=(.268,-.045,1.385); phone.rotation_euler=(D(14),D(-6),0); 
    for o in phone.children: o.hide_render=not on
def E(t,a,b,x=0,y=1):
    u=max(0,min(1,(t-a)/(b-a))); u=u*u*(3-2*u); return x+(y-x)*u
def mix(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
env={}
def talk(n,t):
    if n not in env:
        a,sr=sf.read(f'aud/{n}.wav'); env[n]=(a,sr)
    a,sr=env[n]; i=int(t*sr); 
    if t<0 or i>=len(a): return 0
    return min(1,(float(np.sqrt((a[max(0,i-sr//40):i+sr//18]**2).mean()))/.20)**.8)
def blink(t,*at): return max([0]+[1-abs(t-a)/.13 for a in at])
def jit(t,k,s): return s*(math.sin(t*k*6.1)+.6*math.sin(t*k*11.3+1))
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam; cd.clip_start=.02
def C(a,b,lens): aim(cam,a,b); cd.lens=lens
def world(room,b=True,g=False):
    vis(corridor,room=='c'); vis(office,room=='o'); vis(bik,b and room=='c'); vis(gl,g); hinge.rotation_euler[2]=0; glow.data.energy=glow2.data.energy=0; spot.hide_render=room!='c'; spot.data.energy=190
    shiny(True); lamp.data.energy=26; rim.data.energy=22; fill.data.energy=5
def lampflick(t): 
    f=.35 if (int(t*FPS)*7919)%23 in(3,4,11) else 1; lamp.data.energy=26*f; tube.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=6*f
TH=dict(rh=(-.20,-.30,.90))
def A(t):
    world('c'); lampflick(t); st=E(t,2.9,3.6); d=.85*min(t,2.9)+.85*(min(max(t-2.9,0),.7)-min(max(t-2.9,0),.7)**2/1.4); y=6.0-d
    amp=1-E(t,3.2,3.7); B.pose(loc=(0,y,0),walk=d/.72 if amp>.02 else None,step=.18*max(amp,.02),head=(2,0,E(t,3.3,3.8)*22+4*math.sin(t*1.6)*(1-st)),look=(E(t,3.2,3.5)*16+6*math.sin(t*1.3)*(1-st),0),lid=max(blink(t,1.2),-.45*st),brow=(st*.9,.2+st*.6),smile=-.15-.2*st,op=.22*st,**TH); ph(0)
    hold_torch((.35*math.sin(t*1.5)*(1-st)+.9*st,y-3,.55)); C(mix((-.25,-.2,1.0),(-.18,.55,1.15),E(t,0,5.2)),(0,3.4,1.12),32)
def B_(t):
    world('c'); u=E(t,.1,.9); B.pose(loc=(.05,1.6,0),rz=10+62*u,head=(0,-4*u,14*u),look=(12,0),lid=max(-.4,blink(t,.35)),brow=(.7,.8),op=talk('who',t-1.25),smile=-.2,rh=(-.17,-.33,1.0)); ph(0)
    hold_torch((1.4,1.2+.4*u,1.35+jit(t,1,.015))); C(mix((.42,-1.15,1.36),(.46,-.95,1.36),t/2.8),(.42,1.6,1.20),42)
def C_(t):
    world('c',False); B.pose(loc=(-.2,1.5,0),rz=90,rh=(-.17,-.33,1.1)); hold_torch((1.4,1.62+jit(t,.6,.02),1.5+jit(t+3,.5,.02)),.55); C(mix((-.10,1.15,1.50),(.22,1.28,1.50),t/2.9),(1.45,1.6,1.52),40)
def face(t,n,at,z0,z1,T_,lid=-.6,**k):
    world('c'); u=t/T_; B.pose(loc=(.35,1.6,0),rz=90,op=talk(n,t-at) if n else k.pop('op',0),lid=k.pop('lid_',lid),rh=(-.19,-.30,1.02),**k); ph(0); hold_torch((1.4,1.6+jit(t,1,.02),1.3)); fill.data.energy=5
    a=mix((1.32,1.22,1.42),(.35,1.6,1.42),z0+(z1-z0)*u); C(a,(.35,1.6,1.405),40)
def D_(t): face(t,'no',.35,0,.08,2.1,lid=max(-.4,blink(t,1.7)),head=(0,-3+6*math.sin(t*5)*E(t,.3,.5)*(1-E(t,.9,1.3)),0),brow=(.3,.5),look=(3,0),smile=-.2)
def E1(t):
    world('c',False); B.pose(loc=(-.2,1.5,0),rz=90,rh=(-.17,-.33,1.1)); hold_torch((1.4,1.60+jit(t,1.2,.03),1.45),.5); C(mix((.45,1.45,1.48),(.80,1.53,1.48),E(t,0,2.3)),(1.45,1.6,1.48),40)
def E2(t): face(t,None,0,.06,.22,2.0,lid=-.4-.6*E(t,0,.7),brow=(.6+.6*E(t,0,.6),1),op=.35*E(t,.2,.9),head=(-2,0,jit(t,2.2,.5)),smile=-.45,look=(0,jit(t,2,.8)))
def F(t):
    world('c'); u=E(t,0,1.7); p=E(t,1.1,1.9); x=.35-1.0*u; e={k:v for k,v in EAR.items()}; e['lh']=mix((.28,-.12,.62),EAR['lh'],p)
    if p<.8: e['lhr']=None
    B.pose(loc=(x,1.6,0),rz=90-28*E(t,1.4,2.2),walk=-(1.0*u)/.6 if u<.99 else None,step=.15*(1 if .01<u<.99 else .1),head=(0,5*p,0),look=(8,0),lid=-.7,brow=(1,1),smile=-.4,op=.25,rh=(-.17,-.33,1.0),**e); ph(p>.8); hold_torch((1.4,1.6+jit(t,2,.05),1.3)); C((.35,-1.25,1.28),mix((.30,1.6,1.12),(-.35,1.6,1.12),E(t,.1,1.9)),40)
TE=dict(lh=(.312,-.02,1.275),lhr=(8,0,-90),lp=(.8,.1,-.7))
def tp(t,**k):
    world('o'); d=dict(loc=(O,.47,-.15),rh=(-.17,-.36,.86),rp=(-.7,.3,-.4),rhr=(80,0,8),**TE); d.update(k); T.pose(**d)
def G_(t): tp(t,rz=8,head=(3,3,12),look=(8,-6),lid=max(blink(t,1.1,3.4),.03),brow=(.1+.5*E(t,2.4,2.9),.2*E(t,2.4,3)),smile=-.15,lean=(2*math.sin(t*.7),0)); C(mix((O-.45,-2.35,1.30),(O-.40,-2.0,1.30),t/4.6),(O+.08,.4,1.06),42)
def H_(t): tp(t,rz=2,op=talk('midnight',t-.4)*.85,head=(2+2*math.sin(t*1.9),3,2-5*E(t,2.7,3.2)),look=(12-12*E(t,2.7,2.9),-6+6*E(t,2.7,2.9)),lid=max(blink(t,2.6),0),brow=(-.1+.5*E(t,2.7,3.1),.3),smile=-.1); C(mix((O-.28,-.95,1.32),(O-.22,-.78,1.31),t/5),(O+.02,.4,1.265),46)
def I_(t): tp(t,loc=(O-.20,.47,-.15),rz=30,lean=(3+9*E(t,.2,1.2),0),head=(4,0,6),look=(4,-4),lid=0); C(mix((O+.24,1.45,1.46),(O+.26,1.22,1.38),E(t,0,2.4)),(O+.29,0,1.02),38)
def J_(t): u=E(t,.1,.45); tp(t,rz=2,op=talk('nobody',t-.6)*.85,lean=(9,0),head=(3-3*u,2,14-14*u),look=(14-14*u,-6+6*u),lid=max(blink(t,.3),-.5*u),brow=(.3+.8*u,.8*u),smile=-.3); C(mix((O-.10,-.80,1.28),(O-.07,-.66,1.28),t/3.6),(O+.02,.4,1.255),46)
def shiny(on):
    key.visible_glossy=on
    for o in list(torch.children): o.visible_glossy=on and o is not beam
def refl(on=1): glow.data.energy=2.6*on; glow2.data.energy=7.5*on
def K(t):
    world('c',g=True); shiny(False); refl(E(t,1.6,2.4)); p=E(t,.2,1.1); q=E(t,1.0,2.0); 
    B.pose(loc=(.60,1.6,0),rz=90,head=(0,5*(1-p),0),lid=-.5,brow=(.6,.8),lh=mix(EAR['lh'],(.28,-.12,.66),p),lhr=EAR['lhr'] if p<.1 else None,rh=mix((-.17,-.33,.92),(-.21,-.30,1.17),q),rp=(-.8,.3,-.6)); ph(p<.1); hold_torch((1.45,1.52+jit(t,.8,.015),.8+.60*q),.75)
    G.pose(loc=(2.24,1.6,0),rz=-90,lid=-.5,brow=(.6,.8)); C(mix((-.62,.90,1.60),(-.38,1.02,1.56),t/4.2),(1.3,1.62,1.38),42)
def L_(t): face(t,'only',.45,.04,.12,2.2,lid=max(-.2,blink(t,.25,1.6)),brow=(.2,.5),smile=.12*E(t,1.0,1.5),head=(2*math.sin(t*2),0,0))
def glasscam(t,T_,a,b):
    spot.hide_render=True; shiny(False); C(mix((.62,1.42,1.47),(.98,1.50,1.47),a+(b-a)*t/T_),(2.24,1.6,1.425),40)
def M_(t): world('c',False,True); refl(1); B.pose(loc=(-.3,1.5,0),rz=90); hold_torch((1.45,1.3,1.0),.16); s=E(t,1.3,2.8); G.pose(loc=(2.24,1.6,0),rz=-90,lid=-.35-.25*s,brow=(.4-.5*s,.6-1.1*s),smile=-.1+1.15*s,grin=.9*E(t,1.9,2.9),head=(4*s,9*s,0)); glasscam(t,3.6,-1.1,.25)
def M2(t): face(t,None,0,.12,.24,1.6,lid=-1.0,brow=(1.2,1),smile=-.5,op=.12+.3*E(t,.3,1.2),head=(-3*E(t,0,1),0,jit(t,2.5,.5)))
def O_(t): world('c',False,True); refl(1); B.pose(loc=(-.3,1.5,0),rz=90); hold_torch((1.45,1.3,1.0),.12); k=talk('turn',t-.5); G.pose(loc=(2.24-.18*E(t,0,3),1.6,0),rz=-90,lid=-.55,brow=(-.3,-.6),smile=1-.35*k,grin=.8*(1-k),op=k*.8,head=(6,10,0)); glasscam(t,3.0,.30,.75)
def P(t):
    world('c'); shiny(False); u=E(t,.7,3.0); hinge.rotation_euler[2]=D(-88*u); f=1
    if t>2.9: f=[1,.15,.8,.05,.9,.4,.02,.6,.0,.3,0,0][min(11,int((t-2.9)*FPS*.8))]
    B.pose(loc=(.28-.10*E(t,1,2),1.6,0),rz=90,lid=-1,brow=(1,1),smile=-.4,op=.3,lean=(-5*E(t,.9,2),0),rh=(-.21,-.30,1.12)); ph(0); hold_torch((1.45,1.55+jit(t,2,.03),1.2),f)
    for l,e in((lamp,26),(rim,22),(fill,7)): l.data.energy=e*(.35+.65*f if t>2.9 else 1)
    C(mix((-1.05,-.80,1.30),(-.80,-.30,1.32),t/4.6),(.68,1.6,1.12),38)
SHOTS=[('A',5.2,A),('B',2.8,B_),('C',2.9,C_),('D',2.1,D_),('E1',2.3,E1),('E2',2.0,E2),('F',2.8,F),('G',4.6,G_),('H',5.2,H_),('I',2.4,I_),('J',3.8,J_),('K',4.2,K),('L',2.2,L_),('M',3.6,M_),('M2',1.6,M2),('O',3.0,O_),('P',4.6,P)]
VO={'A':('help',2.6),'B':('who',1.25),'C':('guard',.4),'D':('no',.35),'E1':('why',.35),'G':('madam',.5),'H':('midnight',.4),'J':('nobody',.6),'L':('only',.45),'O':('turn',.5)}
S.render.engine='CYCLES'; Y=S.cycles; Y.samples=6; Y.use_adaptive_sampling=False; Y.adaptive_threshold=.06; Y.use_denoising=True; Y.denoising_use_gpu=False; Y.max_bounces=3; Y.diffuse_bounces=2; Y.glossy_bounces=2; Y.transparent_max_bounces=6; Y.sample_clamp_indirect=2; Y.sample_clamp_direct=8; Y.caustics_reflective=Y.caustics_refractive=False; Y.seed=1
S.render.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.5
S.render.resolution_x,S.render.resolution_y=480,854; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=94
Y.use_light_tree=False; Y.denoising_quality='FAST'; Y.denoising_prefilter='NONE'
for m_ in bpy.data.materials: m_.cycles.emission_sampling='NONE'
for o_ in bpy.data.objects:
    if o_.type=='LIGHT': o_.visible_camera=False
for w_ in('bikash_skin','thapa_skin'): bpy.data.materials[w_].node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0
def go(name,t,path):
    fn={n:f for n,_,f in SHOTS}[name]; fn(t); S.render.filepath=path; q=time.time(); bpy.ops.render.render(write_still=True); return time.time()-q
if __name__=='__main__':
    if sys.argv[1]=='cctv':
        world('c',False); spot.hide_render=True; S.render.resolution_x,S.render.resolution_y=960,660; C((-1.1,-2.4,2.6),(.35,3.6,.7),24); cd.sensor_fit='HORIZONTAL'; lamp.data.energy=60; fill.data.energy=30; Y.samples=48; S.render.filepath=os.path.abspath('cctv_raw.jpg'); bpy.ops.render.render(write_still=True)
    elif sys.argv[1]=='still':
        for a in sys.argv[2:]:
            n,t=a.split(':'); print(a,round(go(n,float(t),os.path.abspath(f'st/{n}_{t}.jpg')),1),flush=True)
    else:
        for n,d,_ in SHOTS:
            if sys.argv[2:] and n not in sys.argv[2:]: continue
            for i in range(round(d*FPS)):
                p=os.path.abspath(f'frames/{n}/{i:04d}.jpg')
                if not os.path.exists(p): go(n,i/FPS,p)
            print('done',n,flush=True)
