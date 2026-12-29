from p5 import *
c=C3('acc'+sys.argv[1],{}); c.pair=True; c.load(pickle.load(open(sys.argv[1]+'.p','rb'))); p=P5(c); p.tend={}; T0=c.T(); n0=len(c.ev); t=time.time(); pred=[]
ok=[0,0]; L=p.L
while time.time()-t<40:
    tt,ps=p.dittos(); a={o:(x) for o,x in zip(c.DP,tt)}; s0={o:tuple(c.DS[o][:2]) for o in c.DP}; T=c.T(); p.turn(0)
    for o in c.DP:
        if o in a and tuple(c.DS[o][:2])!=s0[o]: print(hex(o)[-5:],'pred',a[o],'got',c.DS[o][1],'kind',s0[o][0],'->',c.DS[o][0],'late' if abs(a[o]-c.DS[o][1])>2 else '')
c.e.close()
