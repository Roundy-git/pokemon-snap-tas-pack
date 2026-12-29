from G import *
g=P('t5'); e=g.e; g.load('Ar60')
def one(tx,tz,hold):
    cv=cvel(g); E=cart(e)['eye']; b=solve(E,tx,tz,cv,[],lo=-.35)[0]; g.turn(b[1],b[2])
    x,y=g.inp[-1][1:] if hold else (0,0); rows=[]
    for i in range(6):
        E,ya,pa=aim(e); rows.append((g.T,[round(v,1) for v in E],round(ya,4),round(pa,4),[([round(v,1) for v in t['p']],[round(v,2) for v in t['v']]) for t in items(e)]))
        g.step('A' if i==0 else '',x if i<3 else 0,y if i<3 else 0)
    print('want',tx,tz,'cv',cv,'aim',b,'hold',hold,x,y)
    for r in rows: print('  ',r)
    for i in range(60): g.step()
    print('  end',items(e)[-1]['p'] if items(e) else None)
one(860,-2960,0); g.load('Ar60'); one(860,-2960,1); one(700,-2700,0); one(300,-2700,1)
e.close()
