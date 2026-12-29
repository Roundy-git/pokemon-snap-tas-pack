import sys
st,z,AA,BB=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); sys.argv=['x',st,z]
s=open('/srv/v/dv8.py').read(); i=s.index('for q_ in sorted(LOG)'); exec(s[:i])
for q_ in sorted(LOG):
    t,M,I=LOG[q_]; k=T.get(t)
    if k is None or not (AA<=k<=BB): continue
    print(q_,k,' | '.join('%.1f %.1f %s %.1f // %.1f %.1f %s %.1f'%(m[0],m[1],m[2],m[3],v.x,v.z,SN[v.st],v.at) for m,v in zip(M,ZE[k].v)), 'G',[(a,b,[round(x) for x in p]) for a,b,p in I if b>=0],'S',[(ZE[k].it[x].kind,ZE[k].it[x].state,[round(y) for y in ZE[k].it[x].pos]) for x in range(8) if ZE[k].it[x].state>0])
