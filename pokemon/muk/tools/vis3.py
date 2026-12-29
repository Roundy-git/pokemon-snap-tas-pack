from vis import *
PP=[(p[2]+p[3],p[1],p[4]) for p in P if (p[2]==0 and p[3]>.75) or p[2]==1]
print(len(PP),PP[-1])
for i in range(0,len(PP)-1,10):
    p,t,c=PP[i]; vy=(PP[i+1][2][1]-c[1])/2; r=[]
    for x,y,z in ((-300,710,2890),(-500,710,2950),(873,1090,1400),(1000,1090,-300)):
        yy,a=aims(c[:3],(0,vy,0),(x,y,z),R=90); r.append('%s%d d%.0f %.2f %s'%('V' if los(c[:3],(x,y+30,z)) else '-',len(a),math.dist((x,y,z),c[:3]),yy,(a[0][0],a[-1][0]) if a else ''))
    print('p%.3f T%d'%(p,t),[round(v) for v in c[:3]],r)
