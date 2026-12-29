from vis import *
for nm,pts in(('G1',[(1300,-450),(1000,-200),(1100,-600)]),('G2',[(970,1370),(770,1560),(900,1560)])):
    print(nm,pts)
    for i in range(0,len(pr)-1,6):
        t,p,c=pr[i]; vy=(pr[i+1][2][1]-c[1])/2
        if p<.3: continue
        r=[]
        for x,z in pts:
            y,a=aims(c[:3],(0,vy,0),(x,1090,z),R=90); r.append('%s%d %.2f %s'%('V' if los(c[:3],(x,1120,z)) else '-',len(a),y,(a[0][0],a[-1][0]) if a else ''))
        print('p%.3f T%d y%.0f'%(p,t,c[1]),r)
