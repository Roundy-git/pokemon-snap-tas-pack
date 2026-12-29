from o4 import *
P0={1:(-1063.,-1115.,3.76),2:(-954.,-684.,1.3),3:(-499.,-437.,0.)}
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
def run(A,P=P0,N=260,delay=1):
    """apple A lands at step 0. returns log per step {id:(x,z,yaw,anim,t)}, leader, joins"""
    S={i:dict(x=p[0],z=p[1],y=p[2],st='turn' if math.hypot(p[0]-A[0],p[1]-A[1])<600 else 'idle',t=0.,a='move' if math.hypot(p[0]-A[0],p[1]-A[1])<600 else 'idle') for i,p in P.items()}
    lead=None; J={}; log=[]; arr={}
    for n in range(N):
        for i in (1,2,3):
            s=S[i]
            if lead is None:
                for j in(1,2,3):
                    if j!=i and math.hypot(s['x']-S[j]['x'],s['z']-S[j]['z'])<300:
                        if lead is None: lead=i; J.setdefault(j,n)
                        else: J.setdefault(j,n)   # both at once
            elif i!=lead and i not in J and math.hypot(s['x']-S[lead]['x'],s['z']-S[lead]['z'])<300: J[i]=n
        for i in(1,2,3):
            s=S[i]; s['t']+=1
            if i in J and s['st'] not in('fly','up'): s['st']='fly'; s['a']='pulse'; s['t']=0.; continue
            if s['st'] in('turn','run'):
                w=math.atan2(A[0]-s['x'],A[1]-s['z']); d=wrap(w-s['y']); s['y']+=max(-.1,min(.1,d))
                if s['st']=='turn':
                    if abs(d)<=.1: s['st']='run'; s['a']='run'; s['t']=0.
                else:
                    s['x']+=2.64*math.sin(s['y']); s['z']+=2.64*math.cos(s['y'])
                    if gnd(s['x'],s['z']) is None: s['st']='idle'; s['a']='idle'
                    elif math.hypot(A[0]-s['x'],A[1]-s['z'])<=50: s['st']='with'; s['a']='react'; s['t']=0.
            elif s['st']=='fly':
                l=S[lead]; w=math.atan2(l['x']-s['x'],l['z']-s['z']); d=wrap(w-s['y']); s['y']+=max(-.1,min(.1,d))
                h=math.hypot(l['x']-s['x'],l['z']-s['z'])
                if h<=11: s['st']='up'; arr[i]=n; s['x'],s['z']=l['x'],l['z']
                else: s['x']+=10.56*math.sin(s['y']); s['z']+=10.56*math.cos(s['y'])
            elif s['st']=='up': s['x'],s['z']=S[lead]['x'],S[lead]['z']
        log.append({i:(s['x'],s['z'],s['y'],s['a'],s['t'],s['st']) for i,s in S.items()})
        if len(arr)==2: break
    return log,lead,J,arr
if __name__=='__main__':
    l,ld,J,ar=run((-643,-830)); print(ld,J,ar)
    R=[]
    for x in range(-1200,-200,20):
        for zz in range(-1300,-300,20):
            if gnd(x,zz) is None: continue
            l,ld,J,ar=run((x,zz))
            if len(J)==2:
                v=sorted(J.values()); R.append((v[1]-v[0],v[0],x,zz,ld,l[-1][ld][5]))
    R.sort(); print(len(R)); print(R[:40]); print(sum(r[0]<=12 for r in R),sum(r[0]<=30 for r in R)); pickle.dump(R,open('sim.p','wb'))
