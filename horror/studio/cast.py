"""Reusable cast. cast.Actor('bikash') / cast.Actor('thapa') always builds the same face.
Actors face -Y at the root's origin; call pose(...) for every frame."""
import bpy, math
from mathutils import Vector as V, Matrix as M, Euler
from mathutils.bvhtree import BVHTree

def mat(name,col,rough=.55,**k):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def emit(name,col,s):
    return mat(name,(0,0,0),1,Emission_Color=(*col,1),Emission_Strength=s)
def link(o,parent=None,m=None,smooth=True):
    bpy.context.scene.collection.objects.link(o); o.parent=parent
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth and o.type=='MESH': o.data.shade_smooth()
    return o
def mesh(name,vs,fs,parent=None,m=None,smooth=True):
    d=bpy.data.meshes.new(name); d.from_pydata([tuple(v) for v in vs],[],fs); d.update()
    return link(bpy.data.objects.new(name,d),parent,m,smooth)
def sph(seg=40,ring=24):
    vs=[];fs=[]
    for i in range(ring+1):
        a=math.pi*i/ring
        for j in range(seg):
            b=2*math.pi*j/seg; vs.append(V((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))))
    for i in range(ring):
        for j in range(seg):
            n=(j+1)%seg; fs.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+n,i*seg+n))
    return vs,fs
def ell(name,c,r,parent=None,m=None,rot=None,seg=40):
    vs,fs=sph(seg,seg//2); R=Euler(rot or (0,0,0)).to_matrix(); c=V(c)
    return mesh(name,[R@V((v.x*r[0],v.y*r[1],v.z*r[2]))+c for v in vs],fs,parent,m)
def lathe(name,prof,parent=None,m=None,sy=1,seg=48,c=(0,0,0)):
    vs=[(c[0]+r*math.cos(2*math.pi*j/seg),c[1]+sy*r*math.sin(2*math.pi*j/seg),c[2]+z) for r,z in prof for j in range(seg)]
    fs=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(prof)-1) for j in range(seg)]
    return mesh(name,vs,fs,parent,m)
def box(name,c,s,parent=None,m=None,bev=.008,rot=None):
    x,y,z=[a/2 for a in s]
    o=mesh(name,[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],parent,m,False)
    o.location=c
    if rot:o.rotation_euler=rot
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def blob(name,parts,parent,m,vox=.012,it=10):
    """clay: overlapping ellipsoids fused into one smooth surface"""
    vs=[];fs=[]
    for p in parts:
        a,f=sph(32,18); R=Euler(p[2] if len(p)>2 else (0,0,0)).to_matrix(); n=len(vs)
        vs+=[R@V((v.x*p[1][0],v.y*p[1][1],v.z*p[1][2]))+V(p[0]) for v in a]; fs+=[tuple(i+n for i in q) for q in f]
    o=mesh(name,vs,fs,None,m)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.iterations=it; s.factor=.5
    d=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.clear(); o.data=d; o.data.materials.clear(); o.data.materials.append(m); d.shade_smooth(); o.parent=parent
    return o
def eye_mat(name,iris):
    m=bpy.data.materials.get(name)
    if m: return m
    m=mat(name,(1,1,1),.08); t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=.6
    tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeVectorMath'); n.operation='NORMALIZE'
    d=t.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=(0,-1,0)
    c=t.nodes.new('ShaderNodeValToRGB'); e=c.color_ramp.elements
    e[0].position=0; e[0].color=(.86,.84,.80,1); e[1].position=.835; e[1].color=(.86,.84,.80,1)
    for p,q in((.85,[x*.25 for x in iris]),(.89,iris),(.935,[x*1.7 for x in iris]),(.945,(.003,.003,.003))):
        x=e.new(p); x.color=(*q,1)
    L=t.links; L.new(tc.outputs['Object'],n.inputs[0]); L.new(n.outputs[0],d.inputs[0]); L.new(d.outputs['Value'],c.inputs[0]); L.new(c.outputs[0],b.inputs['Base Color'])
    return m
def empty(name,parent=None,loc=(0,0,0)):
    o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; return o

LOOK={
 'bikash':dict(skin=(.47,.235,.125),lip=(.33,.12,.075),hair=(.012,.009,.008),iris=(.10,.038,.012),shirt=(.035,.075,.16),pants=(.018,.022,.035),
    jaw=(.165,.17,.15),eye=.066,lid=(.47,.235,.125)),
 'thapa':dict(skin=(.56,.32,.19),lip=(.42,.07,.07),hair=(.02,.016,.016),iris=(.07,.035,.018),shirt=(.23,.022,.045),pants=(.03,.02,.03),
    jaw=(.142,.155,.150),eye=.066,lid=(.36,.15,.12)),
}
N,Rw=25,6
class Actor:
    def __init__(s,who,tag=''):
        L=LOOK[who]; s.who=who; f=who=='thapa'; T=who+tag
        skin=mat(who+'_skin',L['skin'],.5,Subsurface_Weight=.15,Subsurface_Scale=.03); hair=mat(who+'_hair',L['hair'],.42); shirt=mat(who+'_shirt',L['shirt'],.75)
        pants=mat(who+'_pants',L['pants'],.8); black=mat('black',(.012,.012,.014),.3); gold=mat('gold',(.8,.52,.14),.28,Metallic=1.)
        s.root=empty(T); s.body=empty(T+'_body',s.root); s.neck=empty(T+'_neck',s.body,(0,0,1.16)); H=s.H=empty(T+'_head',s.neck,(0,0,.27))
        # ---- head
        s.head=blob(T+'_face',[((0,.02,.06),(.22,.225,.21)),((0,-.02,-.11),L['jaw']),((.10,-.09,-.06),(.09,.09,.085)),((-.10,-.09,-.06),(.09,.09,.085)),
            ((0,-.238,-.03),(.034,.04,.030) if f else (.043,.046,.036)),((0,-.205,.02),(.022,.03,.06)),((.028,-.215,-.036),(.022,.025,.02)),((-.028,-.215,-.036),(.022,.025,.02)),
            ((.222,.02,0),(.022,.045,.06),(0,.15,.35)),((-.222,.02,0),(.022,.045,.06),(0,-.15,-.35)),((0,.02,-.25),(.066 if f else .08,.07 if f else .08,.13))],H,skin,.010,8)
        s.bvh=BVHTree.FromPolygons([v.co.copy() for v in s.head.data.vertices],[tuple(p.vertices) for p in s.head.data.polygons])
        # ---- hair: a shell that sinks under the skin at the hairline
        vs,fs=sph(96,60); out=[]
        for v in vs:
            fr=max(0,-v.y); zl=(.155+.0*v.x)*fr+(-.035 if not f else -.10)*(1-fr)-(.13 if v.y>.35 else .13*max(0,v.y)/.35)
            z=.06+v.z*.21; k=max(0,min(1,(z-zl)/.05)); k=k*k*(3-2*k); g=.90+(.155 if f else .135)*k
            out.append(V((v.x*.22*g,.02+v.y*.225*g,.06+v.z*.21*g)))
        mesh(T+'_hair',out,fs,H,hair)
        if f:
            ell(T+'_bun',(0,.235,.13),(.095,.085,.09),H,hair)
            for x in(-1,1): ell(T+'_ear%d'%x,(x*.236,.0,-.075),(.012,.012,.016),H,gold)
            for x in(-1,1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.082,minor_radius=.0055,major_segments=48,rotation=(math.pi/2,0,0),location=(x*.092,-.238,.022))
                o=bpy.context.object; o.parent=H; o.data.materials.append(black); o.data.shade_smooth(); o.scale=(1,.88,1)
                box(T+'_arm%d'%x,(x*.197,-.115,.035),(.006,.25,.01),H,black,.002,(0,0,-x*.24))
            box(T+'_bridge',(0,-.243,.035),(.03,.006,.008),H,black,.002)
        else:
            c=.02; H=empty(T+'_capr',s.H,(0,.012,.030)); H.rotation_euler=(-.10,0,0)
            lathe(T+'_cap',[(.200,.128),(.232,.130),(.234,.178),(.243,.186),(.292,.245),(.297,.262),(.280,.282),(.18,.305),(.0,.312)],H,mat('cap',(.022,.045,.10),.7),1.02,c=(0,c,0))
            lathe(T+'_band',[(.2345,.140),(.238,.142),(.239,.168),(.2355,.172)],H,black,1.02,c=(0,c,0))
            ell(T+'_visor',(0,-.215,.137),(.165,.115,.012),H,black,(.30,0,0)); ell(T+'_badge',(0,-.252,.212),(.032,.012,.036),H,gold,(.5,0,0))
            H=s.H
            blob(T+'_tache',[((x*(.008+.008*i),-.222+.0035*i,-.079-.0018*i),(.013,.011,.0125*(1-.09*i))) for x in(-1,1) for i in range(7)],H,hair,.0035,5)
        # ---- eyes
        r=L['eye']; s.eyes=[];s.lids=[];s.brows=[]
        em=eye_mat(who+'_eye',L['iris']); lm=mat(who+'_lid',L['lid'],.5)
        for x in(-1,1):
            p=(x*.088,-.150,.03)
            e=ell(T+'_eye%d'%x,(0,0,0),(r,r,r),H,em); e.location=p; s.eyes.append(e)
            pair=[]
            for up in(1,-1):
                vs,fs=sph(40,24); vs=[v*(r*1.07) for v in vs]; vs=[V((v.x,v.y,max(v.z,0)*up)) if v.z>0 else V((v.x*(1+v.z/r*.0),v.y,0)) if v.z>-1e-6 else V((v.x*.97,v.y*.97,0)) for v in vs]
                keep=[q for q in fs if max(q)<40*13]; o=mesh(T+'_lid',vs[:40*13],keep,H,lm if up>0 else skin); o.location=p; pair.append(o)
                so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.004
            s.lids.append(pair)
            b=blob(T+'_brow%d'%x,[((x*(-.048+.008*i),.0014*i,.012*math.sin(i/12*math.pi)),(.013,.009,(.0085 if f else .0125)*(1-.035*i))) for i in range(13)],H,hair,.003,6); s.brows.append(b)
        # ---- mouth
        s.lipm=mat(who+'_lip',L['lip'],.4)
        n=N*Rw; q=[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(Rw-1) for i in range(N-1)]
        s.mi=mesh(T+'_mouth',[(0,0,0)]*n,q,H,mat('mouth_in',(.035,.004,.004),.6)); s.te=mesh(T+'_teeth',[(0,0,0)]*(N*3),[f_ for f_ in q if max(f_)<N*3],H,mat('teeth',(.82,.78,.68),.25))
        K=2*N; s.lp=mesh(T+'_lips',[(0,0,0)]*(K*8),[(i*8+j,i*8+(j+1)%8,((i+1)%K)*8+(j+1)%8,((i+1)%K)*8+j) for i in range(K) for j in range(8)],H,s.lipm)
        # ---- body
        w=.88 if f else 1
        s.torso=blob(T+'_torso',[((0,.01,1.0),(.2*w,.135,.17)),((0,-.01,.82),(.178*w,.142,.17)),((.165*w,.015,1.075),(.075,.078,.068)),((-.165*w,.015,1.075),(.075,.078,.068)),((0,.02,1.13),(.105,.095,.06)),((0,0,.7),(.182*w,.142,.09))],s.body,shirt)
        tb=BVHTree.FromPolygons([v.co.copy() for v in s.torso.data.vertices],[tuple(p.vertices) for p in s.torso.data.polygons])
        def front(x,z):
            h=tb.ray_cast(V((x,-1,z)),V((0,1,0)))[0]; return h.y if h else -.12
        s.front=front
        if f:
            cream=mat('cream',(.75,.68,.56),.8)
            mesh(T+'_blouse',[(x,front(x,z)-.007,z) for z in(1.085,1.05,1.00,.95,.90) for x in[(i/8-.5)*2*(z-.89)*.34 for i in range(9)]],[(j*9+i,j*9+i+1,j*9+i+10,j*9+i+9) for j in range(4) for i in range(8)],s.body,cream)
            for z in(.86,.78): ell(T+'_btn',(0,front(0,z)-.003,z),(.013,.006,.013),s.body,gold)
            ell(T+'_brooch',(.10,front(.10,1.04)-.004,1.04),(.02,.008,.02),s.body,gold)
        else:
            lathe(T+'_belt',[(.186,.655),(.191,.66),(.191,.70),(.186,.705)],s.body,black,.78); box(T+'_buckle',(0,-.152,.68),(.06,.014,.045),s.body,gold,.006)
            lathe(T+'_collar',[(.098,1.20),(.112,1.195),(.128,1.145),(.118,1.14)],s.body,mat('collar',(.028,.06,.13),.75),.95,c=(0,.012,0))
            for z in(1.06,.98,.90,.82): ell(T+'_btn',(0,front(0,z)-.002,z),(.010,.005,.010),s.body,black)
            ell(T+'_star',(.095,front(.095,1.02)-.004,1.02),(.026,.008,.030),s.body,gold)
            box(T+'_name',(-.095,front(-.095,1.02)-.004,1.02),(.075,.008,.022),s.body,gold,.003,(0,0,-.32))
            for x in(-1,1): box(T+'_epa%d'%x,(x*.165,.015,1.144),(.10,.055,.014),s.body,black,.005,(0,x*.25,0))
        s.sh=.215*w
        def limb(n_,r0,r1,m_): return lathe(T+n_,[(r0*(1-t)+r1*t+.004*math.sin(math.pi*t),t) for t in[i/8 for i in range(9)]],s.body,m_,seg=24)
        s.arms=[]
        for x in(-1,1):
            hand=blob(T+'_hand%d'%x,[((0,0,.045),(.040,.028,.048)),((-x*.036,-.012,.040),(.015,.017,.032),(0,x*.5,0))]+[((x*(-.026+.0175*i),-.022,.088-.004*abs(i-1.5)),(.0115,.024,.021)) for i in range(4)],s.body,skin,.006,4)
            s.arms.append(dict(x=x,u=limb('_ua%d'%x,.062,.050,shirt),l=limb('_la%d'%x,.050,.042,shirt),e=ell(T+'_el',(0,0,0),(.051,)*3,s.body,shirt,seg=24),s=ell(T+'_so',(0,0,0),(.066,)*3,s.body,shirt,seg=24),
                cuff=lathe(T+'_cu',[(.030,-.012),(.046,-.012),(.047,.008),(.030,.010)],s.body,shirt,seg=24),h=hand))
        s.legs=[dict(x=x,u=limb('_ul%d'%x,.088,.066,pants),l=limb('_ll%d'%x,.066,.056,pants),k=ell(T+'_kn',(0,0,0),(.067,)*3,s.body,pants,seg=24),h=ell(T+'_hp',(0,0,0),(.093,)*3,s.body,pants,seg=24),
            f=blob(T+'_shoe%d'%x,[((0,.01,.04),(.055,.075,.045)),((0,-.075,.032),(.052,.085,.036))],s.body,black,.009,5)) for x in(-1,1)]
        s.pose()
    def bone(s,o,a,b):
        a,b=V(a),V(b); d=b-a; o.matrix_basis=M.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@M.Diagonal((1,1,d.length,1))
    @staticmethod
    def ik(a,c,l1,l2,pole):
        a,c=V(a),V(c); d=c-a; L=min(d.length,(l1+l2)*.999); d.normalize(); c=a+d*L
        k=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-k*k)); p=V(pole); p=(p-d*p.dot(d)).normalized(); return a+d*k+p*h,c
    def surf(s,x,z,off):
        h=s.bvh.ray_cast(V((x,-1,z)),V((0,1,0)))[0]; return V((x,(h.y if h else -.1)-off,z))
    def mouth(s,op=0,smile=0,w=.068,grin=0):
        """op 0..1 open, smile -1..1, grin shows teeth"""
        w=w*(1+.32*max(smile,0)-.16*op); zc=-.128 if s.who=='bikash' else -.122
        U=[];D=[]
        for i in range(N):
            t=2*i/(N-1)-1; b=(1-t*t); z=zc+.034*smile*(t*t)-.004*max(smile,0); U.append((t*w,z+(.012*op+.006*grin)*b+.0025*b)); D.append((t*w,z-(.050*op+.030*grin)*b**.75-.0025*b))
        I=[];Te=[]
        for j in range(Rw):
            a=j/(Rw-1); I+=[s.surf(U[i][0],U[i][1]*(1-a)+D[i][1]*a,.0015) for i in range(N)]
        ex=max(0,min(1,op*1.5+grin)); fr=.42 if grin<.3 else .80
        for j in range(3):
            a=j/2*fr*(1 if ex>.05 else 0); Te+=[s.surf(U[i][0]*.93,U[i][1]*(1-a)+D[i][1]*a,.003) for i in range(N)]
        loop=[s.surf(*p,.0) for p in U]+[s.surf(*p,.0) for p in reversed(D)]; Lp=[]; K=len(loop); r=.0075 if s.who=='bikash' else .0085
        for i,p in enumerate(loop):
            q=loop[(i+1)%K]-loop[i-1]; q=q.normalized() if q.length>1e-6 else V((0,0,1)); n=V((0,-1,0)); b=q.cross(n).normalized(); t=abs(p.x)/w; rr=r*(1-.45*t*t)
            Lp+=[p+n*(rr*.8*math.sin(k*math.pi/4))+b*(rr*math.cos(k*math.pi/4)) for k in range(8)]
        for o,vs in((s.mi,I),(s.te,Te),(s.lp,Lp)):
            o.data.vertices.foreach_set('co',[c for v in vs for c in v]); o.data.update()
    def pose(s,loc=(0,0,0),rz=0,lean=(0,0),bob=0,head=(0,0,0),look=(0,0),lid=.0,brow=(0,0),op=0,smile=0,grin=0,rh=None,lh=None,rhr=None,lhr=None,walk=None,step=.30,rp=None,lp=None):
        """head=(nod,tilt,turn) deg; look=(right,up) deg; lid -1 wide..1 shut; brow=(raise,worry); rh/lh hand targets in body space (character's right = -x)"""
        D=math.radians; s.root.location=loc; s.root.rotation_euler=(0,0,D(rz)); s.body.location=(0,0,bob); s.body.rotation_euler=(D(lean[0]),D(lean[1]),0)
        s.neck.rotation_euler=(D(head[0]),D(head[1]),D(head[2]))
        for i,x in enumerate((-1,1)):
            s.eyes[i].rotation_euler=(D(-look[1]),0,D(look[0]))
            a=(-34+ -14*min(0,-lid)*-1 if lid<0 else -34+100*lid); a=-34+14*lid if lid<0 else -34+100*lid
            s.lids[i][0].rotation_euler=(D(a),0,D(x*-4)); s.lids[i][1].rotation_euler=(D(44-14*max(0,lid)-8*max(0,smile)+(-6*min(0,lid)*-1)),0,0)
            z=.118+.022*brow[0]; p=s.surf(x*.088,z,.004); s.brows[i].location=p; s.brows[i].rotation_euler=(0,D(x*(20*brow[1]-4)),D(x*22))
        s.mouth(op,smile,grin=grin)
        sw=[0,0]; ft=[(-.088,0,0,0),(.088,0,0,0)]
        if walk is not None:
            ft=[]
            for i,x in enumerate((-1,1)):
                ph=(walk+(.5 if i else 0))%1
                if ph<.5: y=-step+step*4*ph; z=0; r=0
                else: u=(ph-.5)*2; y=step-step*2*(u*u*(3-2*u)); z=.10*math.sin(math.pi*u); r=-25*math.sin(math.pi*u)
                ft.append((x*.075,y,z,r)); sw[i]=y
            s.body.location.z=bob+.018*math.cos(walk*4*math.pi)-.02
        for i,g in enumerate(s.legs):
            x,y,z,r=ft[i]; hp=V((g['x']*.09,0,.62)); an=V((x,y+.01,z+.085-s.body.location.z)); k,an=s.ik(hp,an,.28,.275,(0,-1,0))
            s.bone(g['u'],hp,k); s.bone(g['l'],k,an); g['k'].location=k; g['h'].location=hp; g['f'].location=(x,y,z-s.body.location.z); g['f'].rotation_euler=(D(-r),0,0)
        for i,g in enumerate(s.arms):
            tgt=(rh,lh)[i]; rot=(rhr,lhr)[i]; pole=(rp,lp)[i] or (g['x']*.45,.7,-.5); sh=V((g['x']*s.sh,.015,1.075))
            if tgt is None: tgt=(g['x']*(.285),-.03-(sw[1-i]*.45 if walk is not None else 0),.60)
            e,h=s.ik(sh,tgt,.25,.235,pole); s.bone(g['u'],sh,e); s.bone(g['l'],e,h); g['e'].location=e; g['s'].location=sh
            q=(h-e).to_track_quat('Z','Y').to_matrix().to_4x4(); g['cuff'].matrix_basis=M.Translation(h)@q
            g['h'].matrix_basis=M.Translation(h)@(Euler([D(a) for a in rot]).to_matrix().to_4x4() if rot else q); g['wrist']=h
    def hand(s,i): return s.arms[i]['h'].matrix_basis
