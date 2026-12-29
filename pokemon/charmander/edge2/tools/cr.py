import ctypes as ct,numpy as np,math
from thr import _b
X=ct.CDLL('/tmp/r/libann.so'); X.init(_b,ct.c_uint32(0x802fba88)); _c=np.load('/tmp/r/cart.npz'); _e=np.zeros((1041,3)); _e[:len(_c['E'])]=_c['E'][:1041]; _rt=np.zeros((6,26)); _g=_c['tab']; _rt[:,:_g.shape[1]]=_g; _rt[:,_g.shape[1]:]=_g[:,-1:]; _yn=np.array(_c['YN'],'f8'); _P=[a.ctypes.data_as(ct.c_void_p) for a in(_e,_yn,_rt)]; X.setcart(*_P); _r=np.zeros(1041); _r[:len(_c['rho'])]=_c['rho'][:1041]; _s=np.zeros(1041); _s[:len(_c['sc'])]=_c['sc'][:1041]; _r[len(_c['rho']):]=_c['rho'][-1]; _s[len(_c['sc']):]=_c['sc'][-1]; X.setcart2(_r.ctypes.data_as(ct.c_void_p),_s.ctypes.data_as(ct.c_void_p)); X.mkgrid(); SZ=X.smsize(); dp=ct.POINTER(ct.c_double)
CH=np.dtype([('x','f8'),('y','f8'),('z','f8'),('yaw','f8'),('st','i4'),('_','i4'),('at','f8'),('tgt','i4'),('app','i4'),('hit','i4'),('tm','i4')]); AP=np.dtype([('on','i4'),('fly','i4'),('bn','i4'),('_','i4'),('p','f8',3),('v','f8',3),('pr','f8',3),('rest','f8'),('hitany','i4'),('__','i4')])
SM=np.dtype([('c',CH,6),('n','i4'),('idl','i4'),('a',AP,40),('na','i4'),('T','i4'),('p','f8'),('yw','f8'),('ty','f8'),('vr','f8'),('cf','i4'),('dl','i4'),('k','i4'),('k_','i4')]); assert SM.itemsize==SZ,(SM.itemsize,SZ)
def new(): s=np.zeros(1,SM); s['c']['tgt']=-1; s['c']['app']=-1; return s
def run(s,n): X.run(s.ctypes.data_as(ct.c_void_p),n)
def add(s,p,v): a=(ct.c_double*3)(*p); b=(ct.c_double*3)(*v); return X.add(s.ctypes.data_as(ct.c_void_p),a,b)
ANM={0:0,1:3,2:8,3:4,4:0,5:9,7:3,8:9}
ST={'77600':0,'76030':1,'79ed0':2,'79210':3,'76500':5}
DIRI=0
BOUNCED=set()  # objects of flying apples that have bounced already (kept by lp.L.look)
def capture(e,pokes,items):
    """crowd state from the running game"""
    e.cap_roar=getattr(e,'cap_roar',True); s=new(); it=items(e); S=s[0]; S['T']=e.w(0x80040CF4)-(1 if getattr(e,'clean',False) else 0)
    ad={}
    for k,q in enumerate(it):
        a=S['a'][k]; u=e.w(q['o']+0x58); a['on']=1; a['fly']=0 if q['hdr'][2:4]=='02' or q['hdr'][3]=='2' else 1; a['p']=q['p']; a['v']=q['v']; a['pr']=q['p']; a['rest']=e.rf(u+4); ad[q['o']]=k
    S['na']=len(it); P=[q for q in pokes(e,(4,)) if not q['fl']&1 and q['beh']!=5]
    for i,q in enumerate(P[:6]):
        c=S['c'][i]; c['x'],c['y'],c['z'],c['yaw'],c['at']=q['x'],q['y'],q['z'],q['yaw'],q['at']; c['st']=ST.get(hex(q['anim'])[-5:],4)
        if c['st']==5 and e.w(q['u']+0x88)!=99 and e.cap_roar: c['st']=8
        c['tgt']=c['app']=-1
        ap=e.w(q['u']+0x64)
        if c['st'] in(1,2) and ap in ad and e.w(q['u']+0x70)==ap: c['tgt']=c['app']=ad[ap]
        elif ap in ad: c['app']=ad[ap]
        it_=e.w(q['u']+0x70); pf=e.w(q['u']+0x8c)
        if c['st']==1 and c['tgt']<0 and it_ in ad and not pf&2: c['tgt']=ad[it_]
        if c['st']==1 and c['tgt']<0: c['st']=7
        if c['st']==1 and pf&0x12==0x10 and c['tgt']>=0:
            a_=S['a'][c['tgt']]['p']; c['_']=int((math.atan2(a_[0]-c['x'],a_[2]-c['z'])%(2*math.pi))*1e6)+1
        if c['st']==1 and pf&2: c['st'],c['at']=(2,0) if pf&0x10 else (0,0)
    from rl import cart; from thr import aim; from cl import view
    c_=cart(e); S['p']=c_['blk']+c_['p']; S['yw']=S['ty']=aim(e)[1]; r_=(view(e)[1]-e.rf(0x80366BC0)+math.pi)%(2*math.pi)-math.pi; h_=getattr(e,'vrh',[]); r_=h_[-2] if len(h_)==3 and abs(h_[-1]-h_[-2])>.06 and abs(h_[-2]-h_[-3])<.045 else r_; S['vr']=r_; S['k']=(lambda i:{2:0,1:1,0:2,3:-1}.get(i,int(round(r_/(math.pi/2)))))(e.w(0x80382BFC))
    S['n']=min(6,len(P)); return s
