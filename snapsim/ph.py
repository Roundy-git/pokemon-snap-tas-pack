"""score one photo record against a scene (extract() output)"""
from rd import *
import struct
class Meta(C.Structure): _fields_=[('n',C.c_int),('lock',C.c_int),('id',C.c_int*12),('pose',C.c_int*12),('spec',C.c_int*12),('rid',C.c_int*12),('yaw',C.c_float*12)]
K='wide wctr px clr ctr tot'.split()
class Res(C.Structure): _fields_=[(k,C.c_int) for k in 'total focus idx size part special posepts framed same nsame'.split()]+[(k,C.c_int*12) for k in K]
def meta(rec):
    m=Meta(); m.lock=int((rec[1]&0xe0)==0x20)
    n=0
    for i in range(12):
        w,at,x,y,z,yaw=struct.unpack('>I5f',rec[0x20+24*i:0x38+24*i]); pid=w>>19; pid-=8192*(pid>>12)
        if pid<0: break
        m.rid[i]=pid
        if not(0<pid<=151 or pid in(603,601,600,602)): continue      # flames, smoke, signs and so on are drawn but not judged
        m.id[n]=pid; m.spec[n]=(w>>8)&31; m.pose[n]=w&255; m.yaw[n]=yaw; n+=1
    m.n=n
    return m
def segs(s):
    o=[];k=-1;gs=s['groups'];sk=False
    for g,a,b in gs:
        if g==10: k+=1; o.append((k,a,b)); sk=True
        elif sk: 
            n=o[-1][2]-o[-1][1]; sk=False
            if b-a!=n: o.append((-1,a+n,b))     # own part first, then whatever follows
        else: o.append((-1,a,b))
    return np.array(o,np.int32)
def shoot(s,eye,at,m,seg=None,out=None):
    if '_m' not in s: s['_m']=modes(s['info']); s['_t']=texs(s['alpha']); s['_a']=[np.ascontiguousarray(s[k]) for k in('mats','verts','tris')]; s['_s']=segs(s) if seg is None else seg
    a,b,c=s['_a']; r=Res(); e=np.asarray(eye,np.float32); t=np.asarray(at,np.float32); sg=s['_s']
    L.photo(p(a),len(a),p(b),len(b),p(c),p(sg),len(sg),s['_m'],s['_t'],p(e),p(t),C.byref(m),C.byref(r),out); return r
class Chunk(C.Structure): _fields_=[('t0',C.c_int),('t1',C.c_int)]+[(k,C.c_float) for k in 'xyzr']
def prep(s,sz=24):
    s['_m']=modes(s['info']); s['_t']=texs(s['alpha']); s['_a']=[np.ascontiguousarray(s[k]) for k in('mats','verts','tris')]; s['_s']=s['seg'] if 'seg' in s else segs(s); a,b,c=s['_a']
    s['mats'],s['verts'],s['tris']=a,b,c; q=s['_s'][0]; s['_c']=(Chunk*((q[2]-q[1])//sz+2))(); s['_n']=L.chunks(p(a),p(b),p(c),int(q[1]),int(q[2]),sz,s['_c'])
def fast(s,eye,at,m,cut=-1):
    if '_c' not in s: prep(s)
    a,b,c=s['_a']; r=Res(); e=np.asarray(eye,np.float32); t=np.asarray(at,np.float32); g=s['_s']
    L.photof(p(a),len(a),p(b),len(b),p(c),p(g),len(g),s['_m'],s['_t'],s['_c'],s['_n'],p(e),p(t),C.byref(m),int(cut),C.byref(r)); return r
if __name__=='__main__':
    import sys,time,json
    ds=sys.argv[1:] or ['/srv/bz/w/gr1']
    for D in ds:
        rec=open(D+'/ph','rb').read()
        for i,l in enumerate(open(D+'/res')):
            v=list(map(int,l.split()))[1:]; T=dict(wide=v[2:14],wctr=v[14:26],px=v[26:38],clr=v[38:50],ctr=v[74:86],tot=v[62:74],score=v[86])
            try: b=open(f'{D}/{i}.ram','rb').read(); s=extract(b)
            except Exception as e: print(D,i,'ERR',e); continue
            R=rec[0x3a0*i:0x3a0*(i+1)]; f=np.frombuffer(R,'>f4',8); m=meta(R); t0=time.time(); r=shoot(s,f[2:5],f[5:8],m); dt=time.time()-t0; n=m.n
            bad=[k for k in K if list(getattr(r,k))[:n]!=T[k][:n]]; print(D[-3:],i,'game',T['score'],'mine',r.total,f'{dt*1000:.1f}ms lock{m.lock} tris{len(s["tris"])}',' '.join(f'{k}:{T[k][:n]}/{list(getattr(r,k))[:n]}' for k in bad))
