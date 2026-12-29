from ss import *
i,z,u=pickle.load(open('st/b1.p','rb')) ; q=St(); C.memmove(C.byref(q),z,C.sizeof(q)); w=world(q); print(show(w))
A=[]
def ap(a): 
    A.append(a); doact(w,a); print(a,show(w))
# go right side: face right early (cart slides to line 2), dash
ap((1,0,0,0,0,1,60)); ap((2,0,0,0,0,1,95)); 
while w.c.m<.27: 
    ap((0,0,0,0,0,1,10))
d=thr(w,0xA2,mon=0,wmin=0,wmax=160,cm=1,secs=6); print(d); ap(d[1]); pickle.dump((A,),open('p1.p','wb'))
z=cpw(w)
for k in range(260):
    s=[v.st for v in z.v]; run(z,1); 
    if [v.st for v in z.v]!=s: print(k,show(z))
