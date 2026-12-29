from pl import *
L={l[0]:l for l in pickle.load(open('h3_%s.p'%sys.argv[1],'rb'))}
def f3(a): return a,cons((L[a[0]][0],L[a[0]][1],L[a[0]][2]),a[1],a[2])
def c2(C,lo):
    for s,x,z in C:
        if s>=lo and math.hypot(1617-x,1770-z)<590: return s
if __name__=='__main__':
    J=[(k,y,p) for k in range(200,248) for y in np.arange(-.6,2.2,.04) for p in np.arange(-.7,.6,.03)]; G=[]
    for a,C in Pool(4).imap_unordered(f3,J,chunksize=200):
        c1=catch(C,0); c3=catch(C,2)
        if c1 and c3 and 245<=c1[0]<=255 and c1[1]<580 and c3[1]<580 and 43<=c3[0]-c1[0]<=51:
            q=c2(C,c3[0]+1)
            if q and q-c3[0]<=10: G.append((a,c1,c3,q,[tuple(int(v) for v in c) for c in C[:6]]))
    G.sort(key=lambda g:(g[3]-g[2][0],g[0])); print(len(G)); D={}
    for g in G: D.setdefault((g[1][0],g[2][0],g[3]),[]).append(g)
    for k in sorted(D,key=lambda k:-len(D[k]))[:25]: g=D[k][len(D[k])//2]; print(k,'n',len(D[k]),[round(float(v),2) for v in g[0]],g[1][1],g[2][1],g[4])
    pickle.dump(G,open('pl3.p','wb'))
