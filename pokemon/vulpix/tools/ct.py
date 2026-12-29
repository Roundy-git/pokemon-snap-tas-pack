from g import *
# game against simulator after a C press, with several ways of pressing
g=G('ct'); 
for nm,seq in dict(alone=[('',5),('C_Left',1),('',20)],one=[('A',1),('',1),('C_Left',1),('',20)],hold=[('A',1),('',1),('C_Left',3),('',18)]).items():
    g.load('B1n'); z=cpy(g.z); r=[]
    for b,n in seq:
        for _ in range(n):
            m=g.step(b); c=g.cart(); 
            for _ in range(1): co.step(z,bits(b),0,0)
            yg=math.atan2(c['at'][0]-c['eye'][0],c['at'][2]-c['eye'][2]); ys=math.atan2(z.at[0]-z.eye[0],z.at[2]-z.eye[2]); r.append((round(yg,3),round(ys,3),m,round(g.last,3)))
    print(nm,r)
g.e.close()
