from ctl import *
k=int(sys.argv[1]); e=Biz('p%d'%k); f='/srv/bz/w/c1s.State'
for _ in range(10): e.step()
exec('def pl'+open('q2.py').read().split('def pl')[1].split('t0=')[0])
HD=int(os.popen("grep -h 'Items_AllocatedObjectListHead ' /srv/dc/pokemonsnap/tools/symbol_addrs.txt").read().split('=')[1].split(';')[0],16)
import ctl
_l=ctl.lite
def lite2(e):
    d=_l(e); r=[]; o=e.w(HD); n=0
    while o>>24==0x80 and n<8:
        w=struct.unpack('>4I',e.rd(o,16)); g=[x for x in w if x>>24==0x80]
        for x in w[:3]:
            if x>>24==0x80:
                do=e.w(x+0x48)
                if do>>24==0x80: r.append([round(z,1) for z in struct.unpack('>3f',e.rd(do+0x1c,12))])
        o=w[0]; n+=1
    d['it']=r; o=e.w(0x80382C04); q=e.w(o+0x4c); d['pl']=[round(z,1) for z in struct.unpack('>3f',e.rd(q+8,12))]; return d
ctl.lite=lite2
for TT,yt,pt in eval(sys.argv[2])[k::3]:
    P0=pl(TT,3056,yt,pt,-.28); e.load(f); e.step(); L=drive(e,P0['ev'],3176,P0['yaw'],P0['pit'],logfull=(TT,3176),cap=60)
    print(k,(TT,yt,pt))
    for S in L:
        if S['T']>=3154: print('  ',S['T'],S['it'],S['pl'],hex(S['s']),flush=True)
e.close()
