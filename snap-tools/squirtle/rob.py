from geo2 import *
def solid(l,r=80):
    q=region(l)
    if not q: return None
    for dx,dz in((r,0),(-r,0),(0,r),(0,-r)):
        if g((l[0]+dx)/100,(l[2]+dz)/100)[1] in BAD: return None
    return q[-1]
if __name__=='__main__':
    t=T['f5d8']; f0=min(t)
    print('E: rows sqframe(from spawn), cols cp; entries = rail t range valid (dist>210)')
    for f in range(f0,f0+330,20):
        p=t[f]; row=[]
        for cp in(0,.25,.5,.75,1):
            v=[]
            for k in range(60,300,4):
                c=cart(k/200,cp); d=math.hypot(p[0]-c[0],p[2]-c[2])
                if 230<d<1700 and solid(launch(*p,math.atan2(p[0]-c[0],p[2]-c[2])))=='L': v.append(k/200)
            row.append(f'{min(v):.2f}-{max(v):.2f}' if v else '    -    ')
        print(f-f0,[round(x) for x in p],row)
