import sys
AA,BB=int(sys.argv[3]),int(sys.argv[4]); s=open('/srv/v/dv10.py').read(); i=s.index('print(note); last'); sys.argv=sys.argv[:3]; exec(s[:i])
for k in range(AA-1,BB+1): print('S',k,[(v.cmd,SN[v.st]) for v in ZE[k].v],[(x,ZE[k].it[x].kind,ZE[k].it[x].state,[round(y,1) for y in ZE[k].it[x].pos]) for x in range(8) if ZE[k].it[x].state==1])
for q_ in sorted(LOG):
    t,M,I=LOG[q_]; k=T.get(t)
    if k is not None and AA<=k<=BB: print('G',q_,k,ST[q_],[m[2]+' %.1f %.1f'%(m[3],m[0]) for m in M],[(a_,b_,[round(x,1) for x in p]) for a_,b_,p in I if b_==1])
