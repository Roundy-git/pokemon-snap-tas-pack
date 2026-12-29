# which aim, measured from the big left Rapidash, works over many noisy runs (main = left one)
from hm import *
RR=[]
for f in sys.argv[1:]: RR+=pickle.load(open('hm_%s.p'%f,'rb'))[1]
def parts(b):
    E=np.array(struct.unpack('>6f',b[8:32]))[:3]; return E,[(b[0x20+24*k:0x38+24*k],)+struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]) for k in range(3)]
D=np.arange(-.24,-.12,.01); J=[];M=[]
for i,r in enumerate(RR):
    e=evs(r); E,L=parts(r['rec']); L=[l for l in L if l[1]>>19==78]
    if len(L)<3 or not e['p1'] or not e['p3']: print('skip',i); continue
    # left one = largest bearing among the three
    be=[math.atan2(l[3]-E[0],l[5]-E[2]) for l in L]; o=sorted(range(3),key=lambda k:-be[k])
    lst=b''.join(L[k][0] for k in o); b=r['rec'][:0x20]+lst+r['rec'][0x20+72:]; 
    for d in D:
        y=be[o[0]]+d; p=-.03; A=E+20*np.array([math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)]); J.append(setf(b,8,*E,*A)); M.append((i,d,be[o[0]],be[o[1]],be[o[2]]))
O=prun(J,n=4); n=len(D); T=[]
print('offset',np.round(D,2))
for a in range(0,len(J),n):
    v=[o['score'] if o['pic'][0]>=o['pic'][1] and o['pic'][0]>0 and o['ctr'][0]>0 else 0 for o in O[a:a+n]]; T.append(v); i=M[a][0]; print(i,v,'pic',[o['pic'][:2] for o in O[a:a+n]][3:6],'bear %.2f %.2f %.2f'%M[a][2:],evs(RR[i])['p2'],RR[i]['nz'].get('tA'))
T=np.array(T); print('median',np.median(T,0)); print('best per run',np.sort(T.max(1)))
