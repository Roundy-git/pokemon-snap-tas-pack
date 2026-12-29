import sys
s=open('/srv/v/dv8.py').read(); i=s.index('for q_ in sorted(LOG)'); s=s[:i].replace("LOG[len(g.inp)]=(g.z.t","ST[len(g.inp)]=(n,round(g.last,3)); LOG[len(g.inp)]=(g.z.t").replace("LOG={}","LOG={}; ST={}"); exec(s)
print(note); last={}
for q_ in sorted(LOG):
    t,M,I=LOG[q_]; k=T.get(t)
    if k is None or k<2 or k+2>=len(ZE): continue
    out=[]
    for a_,b_,p in I:
        if b_!=1: continue
        for dk in (0,1,-1,2,-2):
            for x in range(8):
                it=ZE[k+dk].it[x]
                if it.state==1 and abs(it.pos[0]-p[0])+abs(it.pos[1]-p[1])+abs(it.pos[2]-p[2])<1.5: out.append(dk); break
            else: continue
            break
        else: out.append('?')
    d=[min((abs(m[0]-ZE[k+dk].v[j].x)+abs(m[1]-ZE[k+dk].v[j].z)+abs(m[3]-ZE[k+dk].v[j].at)*.1,abs(dk),dk) for dk in (0,-1,1,-2,2))[2] for j,m in enumerate(M)]
    key=(tuple(out),tuple(d),ST[q_])
    if key!=last.get('k'): print(q_,k,'items',out,'mons',d,'n,err',ST[q_], 'u',[hex(L[k+a][0]) for a in(-2,-1,0,1)])
    last['k']=key
