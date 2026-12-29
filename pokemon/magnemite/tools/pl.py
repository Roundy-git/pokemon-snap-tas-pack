from sg import *
def plan(tag,state,lead,na,seed,secs,T0,TW,rate=None,keep=12):
    f='pl_%s.sc'%state.replace('.','_')
    if not os.path.exists(f):
        e=Biz('pl'+tag); e.load(S+state); e.step(); sc,S0,s=scene(e,lead); e.close(); pickle.dump((s['p'],S0),open(f,'wb'))
    p,S0=pickle.load(open(f,'rb')); sc=Scene(p,S0,lead,rate=rate or o7.RT)
    if seed==0: print(p,S0)
    B=go7(sc,na,seed,secs,T0=T0,TW=TW); print('##',tag,na,len(B)); pickle.dump((state,lead,na,T0,TW,rate,B[:keep]),open('pl_%s.p'%tag,'wb'))
    for v,q in B[:3]: show(sc,q,na,T0=T0,TW=TW)
if __name__=='__main__':
    a=sys.argv; plan(a[1],a[2],int(a[3]),int(a[4]),int(a[5]),float(a[6]),int(a[7]),int(a[8]),float(a[9]) if len(a)>9 else None)
