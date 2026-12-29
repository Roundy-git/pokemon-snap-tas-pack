from G import *
L=pickle.load(open('log6.p','rb'))
b=[(l['T'],[round(v) for v in i['p']],round(i['p'][1]-ground(i['p'][0],i['p'][2])[0])) for l in L[:80] for i in l['it'] if i['id']==162]
print(b[-12:])
g=P('t6'); e=g.e; g.load('G1'); g.on=None
def tr(f,**k):
    R=[]
    g.on=lambda s:R.append((s.T,s.inp[-1],round(aim(e)[1],3),round(aim(e)[2],3),round(view(e)[1],3),round(view(e)[2],3)))
    trk(g,f,**k); g.on=None
    for r in R[::5]: print(r)
tr(T_land(g,1700,-4400)); 
g.load('G1'); print('stick x'); 
for x,y,n in((70,0,40),(0,0,20),(0,-70,40),(0,0,20)):
    for i in range(n):
        g.step('',x,y)
        if i%5==4: print(x,y,i,[round(v,3) for v in aim(e)[1:]+view(e)[1:]])
e.close()
