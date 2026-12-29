from ss import *
i,z,u=pickle.load(open('st/b1.p','rb')) ; q=St(); C.memmove(C.byref(q),z,C.sizeof(q)); w=world(q); L=[]
def go(l):
    for u in l: wstep(w,*u); L.append(u)
go(lst(w,[(1,0,0,0,0,1,60),(2,0,0,0,0,1,95)])[0])
while w.c.m<float(sys.argv[1]): go([(0x10 if w.c.m<.25 else 0,0,0)])
if w.c.di==2: go(lst(w,[(1,0,0,0,0,0,0)])[0])
print(w.c.m,w.c.di,w.c.cp); n1=len(L); go(lst(w,[(0,0,0,0,0,0,-int(sys.argv[2]))])[0]); print(w.c.m,w.c.di,w.c.cp,len(L)-n1,3000-math.hypot(w.c.pos[0]-2885,w.c.pos[2]-558))
pickle.dump(L,open('r0.p','wb'))
