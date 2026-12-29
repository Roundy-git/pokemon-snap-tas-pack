from vis import *
PP=[(1+p[3],p[1],[p[4][0]+500,p[4][1],p[4][2]+4000]) for p in P if p[2]==1 and p[3]<.45]
for i in range(0,len(PP)-1,5):
    p,t,c=PP[i]; vy=(PP[i+1][2][1]-c[1])/2; vz=(PP[i+1][2][2]-c[2])/2; vx=(PP[i+1][2][0]-c[0])/2; r=[]
    for x,y,z in ((-300,710,2890),(-500,710,2950),(-200,710,2950),(873,1090,1400),(1000,1090,-300)):
        yy,a=aims(c[:3],(vx*0,vy,vz*0),(x,y,z),R=90); r.append('%s%d d%.0f %.2f %s'%('V' if los(c[:3],(x,y+30,z)) else '-',len(a),math.dist((x,y,z),c[:3]),yy,(a[0][0],a[-1][0]) if a else ''))
    print('p%.3f T%d'%(p,t),[round(v) for v in c[:3]],r)
