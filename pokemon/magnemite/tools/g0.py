from lib import *
import zipfile
L=[l for l in zipfile.ZipFile('/tmp/bk2/Dugtrio4910.bk2').read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
N=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
def dec(l):
    p=l.split('|')[2].split(','); return ' '.join(n for n,c in zip(N,p[2]) if c!='.'),int(p[0]),int(p[1])
I=[dec(l) for l in L]
if __name__=='__main__':
    e=Biz('g0'); out=[]; last=-1
    for i,(b,x,y) in enumerate(I[:6200]):
        e.step(b,x,y)
        if i%50==0 and i>150:
            s=st(e); P=poks(e,(81,)); out.append((i,s,P)); 
            if i%200==0: print(i,s['ls'],s['k'],round(s['p'],4),round(s['c'],3),[round(q) for q in s['eye']],hex(s['seed']),[(p[0],[round(q) for q in p[1]]) for p in P],flush=True)
            k=(s['k'],int(s['p']*5))
            if k!=last and s['k']>=0 and e.w(0x80366BAC): last=k; e.save('/srv/bz/w/mag/d_%d_%d.State'%k); print('saved',k,i)
        if i>6000: pass
    pickle.dump(out,open('g0.p','wb')); e.close()
