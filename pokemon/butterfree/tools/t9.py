from solve2 import *
w,nr=int(sys.argv[1]),int(sys.argv[2]); r=Thr('l%d'%w,60); s0=2230; r.load('/srv/bz/w/L3_0.State'); out=[]
n=0
while r.steps()-s0<372:
    st=r.steps()-s0; sstep(r,'R' if n<nr else ''); n+=1; a=r.abc(); c=cam(r.e)
    out.append((r.steps()-s0,cart(r.e)[0],tuple(c[:3]),{k:(v['q'],v['hov'],v['y'],v['t'],tuple(v['p'])) for k,v in a.items()}))
pickle.dump(out,open('ride_%d.p'%nr,'wb'))
for o in out[::4]: print(nr,o[0],'%.4f'%o[1],[round(x) for x in o[2]],{k:(round(v[0],3),'H' if v[1] else 'f',round(v[2]),round(v[3],1)) for k,v in o[3].items()})
r.e.close()
