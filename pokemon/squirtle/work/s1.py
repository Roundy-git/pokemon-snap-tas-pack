from ss import *
i,z,u=pickle.load(open('st/b1.p','rb')) ; q=St(); C.memmove(C.byref(q),z,C.sizeof(q)); w=world(q)
doact(w,(1,0,0,0,0,1,60)); doact(w,(2,0,0,0,0,1,95))
while w.c.m<.262: wstep(w,0x10 if w.c.m<.25 else 0,0,0)
print(show(w)); sd=int(sys.argv[1])
t=time.time(); L,i=snapb(w,1,.29315,40,secs=20,seed=sd); print(len(L),i,round(time.time()-t,1))
if L:
    seq(w,L); print(show(w)); t=time.time(); L2,i=snapb(w,2,.31552,70,secs=30,seed=sd); print(len(L2),i,round(time.time()-t,1)); seq(w,L2); 
    for k in range(260): 
        s=[v.st for v in w.v]; run(w,1)
        if [v.st for v in w.v]!=s: print(k,show(w))
    pickle.dump((L,L2),open('s1_%d.p'%sd,'wb'))
