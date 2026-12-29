"""course terrain and Pokemon poses, cut out of the game's own drawing list and cached.
terrain(level,block,eye)   pose(id,anim,time)   compose(level,block,mons,eye)   pose_of(id,anim)"""
import os,struct,subprocess,pickle,threading,tempfile,numpy as np
from ext import extract
from ph import *
HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=os.environ.get('SNAPSIM_CACHE','/mnt/project-files/snapsim/cache')
# a Pokemon that lives on each course (models are only loaded on their own courses)
HOME={0:(12,0),1:(101,1),2:(4,3),3:(60,0),4:(41,0),5:(120,0),6:(151,0)}
LEVEL=dict(beach=0,tunnel=1,volcano=2,river=3,cave=4,valley=5,rainbow=6)
def record(level,block,eye,at,mons,lock=0,time=0.):
    """photo record; mons: dicts with id,anim,time,pos,yaw,pose,spec"""
    r=bytearray(0x3a0); r[0]=(level<<1)&0xff; r[1]=(block&15)|(0x20 if lock else 0); struct.pack_into('>7f',r,4,time,*eye,*at)
    for i in range(12):
        o=0x20+24*i
        if i<len(mons): q=mons[i]; struct.pack_into('>I5f',r,o,(q['id']<<19)|(q.get('anim',0)<<13)|(q.get('spec',0)<<8)|q.get('pose',0),q.get('time',0.),*q['pos'],q.get('yaw',0.))
        else: struct.pack_into('>I5f',r,o,0xffffffff,0,0,0,0,0)
    for i in range(6): r[0x140+16*i]=255
    for i in range(32): r[0x1a0+16*i]=255
    return bytes(r)
def grab(photos,out,secs=600):
    os.makedirs(out,exist_ok=True); open(out+'/ph','wb').write(b''.join(photos)); subprocess.run(f'cp {HERE}/grab.lua {out}/g.lua; chown -R ubuntu {out}',shell=True)
    subprocess.run(['su','ubuntu','-c',f'BZAPP=/srv/bz/fast SNAPDIR=/srv/bz/score PH={out}/ph OUT={out} /srv/bz/go.sh {out}/g.lua {secs} /srv/bz/w/orig.bk2'],stderr=subprocess.DEVNULL)
def grabs(photos,n=4,last=False):
    """-> list of scenes (extract()), up to 4 copies of BizHawk at once"""
    n=min(n,len(photos)); D=[tempfile.mkdtemp(dir='/srv/bz/w') for _ in range(n)]; T=[threading.Thread(target=grab,args=(photos[k::n],D[k])) for k in range(n)]
    [t.start() for t in T]; [t.join() for t in T]; o=[None]*len(photos)
    for k in range(n):
        for j in range(k,len(photos),n):
            seen={}                     # some dumps are half overwritten: keep the drawing that comes back unchanged
            for h in range(1,30):
                f=f'{D[k]}/{j//n}_{h}.ram'
                if not os.path.exists(f): break
                b=open(f,'rb').read()
                try: s=extract(b)
                except Exception: continue
                if not(abs(s['P'][:3,3]).max()>0 and s['P'][1,1]!=65536 and s['groups']): continue
                q=(s['mats'].tobytes(),s['verts'].tobytes(),len(s['tris'])); c=seen.setdefault(hash(q),[0,s]); c[0]+=1
                if c[0]==2: break
            if seen: z=max(seen.values(),key=lambda c:c[0]); o[j]=z[1] if z[0]>1 or last else None
        subprocess.run(['rm','-r',D[k]])
    if not last:
        M=[j for j,x in enumerate(o) if x is None]
        if M:
            for j,x in zip(M,grabs([photos[j] for j in M],4,True)): o[j]=x
    return o
def part(s,a,b):
    """cut triangles a..b out of a scene, with only what they use"""
    t=s['tris'][a:b].copy(); vu,vi=np.unique(t[:,:3],return_inverse=True); v=s['verts'][vu].copy(); mu,mi=np.unique(v[:,0],return_inverse=True); iu,ii=np.unique(t[:,3],return_inverse=True)
    t[:,:3]=vi.reshape(-1,3); t[:,3]=ii; v[:,0]=mi; info=[dict(s['info'][i]) for i in iu]; al=[]; mp={}
    for i in info:
        if i['tex']>=0:
            if i['tex'] not in mp: mp[i['tex']]=len(al); al.append(s['alpha'][i['tex']])
            i['tex']=mp[i['tex']]
    return dict(mats=s['mats'][mu],verts=v,tris=t,info=info,alpha=al)
_mem={}
def _load(k):
    if k in _mem: return _mem[k]
    f=f'{CACHE}/{k}.pkl'
    if os.path.exists(f): _mem[k]=pickle.load(open(f,'rb')); return _mem[k]
def _save(k,v): _mem[k]=v; t=f'{CACHE}/.{k}.{os.getpid()}'; pickle.dump(v,open(t,'wb')); os.replace(t,f'{CACHE}/{k}.pkl')
def lvl(l): return LEVEL[l] if isinstance(l,str) else l
def terrains(L):
    """[(level,block,eye),...]: scenery as the game draws it from near that eye (far parts change with distance, so it is kept per 100 units)"""
    L=[(lvl(l),b,*[int(round(x/100.)*100) for x in e]) for l,b,e in L]; nm=lambda q:'ter_%d_%d_%d_%d_%d'%q; M=[q for q in dict.fromkeys(L) if _load(nm(q)) is None]
    if M:
        for q,b in zip(M,grabs([record(q[0],q[1],q[2:],(q[2],q[3]-20,q[4]-400),[dict(id=HOME[q[0]][0],anim=HOME[q[0]][1],pos=(0,0,0))]) for q in M])):
            s=b; g=segs(s); _save(nm(q),part(s,g[0][1],g[0][2]))
    return [_load(nm(q)) for q in L]
def terrain(l,b,eye): return terrains([(l,b,eye)])[0]
def key(i,a,t): return 'pose_%d_%d_%g'%(i,a,round(t,3))
def poses(L,level):
    """[(id,anim,time),...] -> meshes standing at the origin, yaw 0 (12 per game picture)"""
    M=[q for q in dict.fromkeys(L) if _load(key(*q)) is None]; n=8
    while M:
        C_=[M[i:i+n] for i in range(0,len(M),n)]; bad=[]
        for c,b in zip(C_,grabs([record(lvl(level),0,(0,500,0),(0,400,-500),[dict(id=i,anim=a,time=t,pos=(0,300,-600)) for i,a,t in c+c[:1]]) for c in C_])):      # the first one twice: a lone Pokemon can be missing in the first drawing
            s=b; g=[x for x in segs(s) if x[0]>=0] if s else []
            if len(g)!=len(c)+1: bad+=c; continue          # too much for one picture: again with fewer
            for q,x in zip(c,g):      # drawn in front of the camera (the game skips what is out of view), then moved to the origin
                z=part(s,x[1],x[2]); m=z['mats'].reshape(-1,4,4); m[:,3,:3]-=np.array([0,300,-600])*65536; z['mats']=m.reshape(-1,16).astype(np.int32)
                if len(m) and abs(m[:,3,:3]).max()>3000*65536: print('strange pose',q,len(z['tris'])); bad.append(q); continue
                _save(key(*q),z)
        if bad and n==1 and M==bad: raise ValueError('the game does not draw %s on this course'%bad)
        M=bad; n=max(1,n//3)
    return [_load(key(*q)) for q in L]
def place(p,pos,yaw):   # the game's sine table only has 4096 directions
    yaw=int(yaw*651.8986)/651.8986; m=p["mats"].reshape(-1,4,4)/65536.; c,s=np.cos(yaw),np.sin(yaw); R=np.array([[c,0,-s,0],[0,1,0,0],[s,0,c,0],[*pos,1.]]); return np.trunc(m@R*65536).astype(np.int32).reshape(-1,16)
def compose(level,block,mons,eye):
    """scene for shoot(): terrain plus Pokemon in photo order. Returns (scene, meta)"""
    P=[terrain(level,block,eye)]+poses([(q['id'],q.get('anim',0),q.get('time',0.)) for q in mons],level); M=[P[0]['mats']]+[place(p,q['pos'],q.get('yaw',0.)) for p,q in zip(P[1:],mons)]
    V=[];T=[];I=[];A=[];S=[];nm=nv=nt=0; mr=[]
    for k,(p,m) in enumerate(zip(P,M)):
        v=p['verts'].copy(); v[:,0]+=nm; t=p['tris'].copy(); t[:,:3]+=nv; t[:,3]+=len(I); V.append(v);T.append(t); S.append((k-1,nt,nt+len(t))); mr.append((nm,nm+len(m)))
        for i in p['info']: i=dict(i); i['tex']+=len(A) if i['tex']>=0 else 0; I.append(i)
        A+=p['alpha']; nm+=len(m); nv+=len(v); nt+=len(t)
    s=dict(mats=np.concatenate(M).astype(np.int32),verts=np.concatenate(V),tris=np.concatenate(T),info=I,alpha=A,parts=P,mr=mr); s['seg']=np.array(S,np.int32)
    m=Meta(); m.n=len(mons)
    for i,q in enumerate(mons): m.id[i]=m.rid[i]=q['id']; m.pose[i]=q.get('pose',0); m.spec[i]=q.get('spec',0); m.yaw[i]=q.get('yaw',0.)
    return s,m
def move(s,m,k,pos,yaw): a,b=s['mr'][k+1]; s['mats'][a:b]=place(s['parts'][k+1],pos,yaw); m.yaw[k]=yaw
def mons_of(rec):
    o=[]
    for i in range(12):
        w,t,x,y,z,yaw=struct.unpack('>I5f',rec[0x20+24*i:0x38+24*i]); pid=w>>19
        if pid>>12: break
        if 0<pid<=151 or pid in(603,601,600,602): o.append(dict(id=pid,anim=(w>>13)&63,spec=(w>>8)&31,pose=w&255,time=t,pos=(x,y,z),yaw=yaw))
    return o
def view_of(rec): f=np.frombuffer(rec,'>f4',8); return f[2:5].copy(),f[5:8].copy(),rec[0]>>1,rec[1]&15,(rec[1]&0xe0)==0x20
