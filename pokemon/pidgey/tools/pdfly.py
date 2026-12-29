import sys; src=open('/tmp/w/pd.py').read().replace('libpd.so','libpdf.so'); exec(src.split("if __name__=='__main__':")[0])
e=TAB['e']; k=1200; HV={}
for th in range(1113,1155,2):
    P0,Y,a0,h0=e[th]
    for el in range(0,96,2):
        s=th+el; al=e[min(s,1190)]; dip=-4.95*min(el,14-el) if el<14 else 0
        TAB['e'][k]=((P0[0],P0[1]+2.97*el+dip,P0[2]),Y,al[2],3); HV[k]=(th,el); P,Y2,a,h=TAB['e'][k]; L.setrow(2,k,*P,Y2,ID[(h,min(MX[h],max(0,round(2*a)/2)))],h); k+=1
L.setrg.argtypes=[dp,dp]
if __name__=='__main__':
    seed=int(sys.argv[1]); dy=float(sys.argv[3]); L.setcon(9,9,dy,.1,-1500,-500); L.setone(0); L.setal.argtypes=[ct.c_double]*2; L.setal(0,0)
    lo,hi=[np.array(eval(a),'f8') for a in sys.argv[4:6]]; L.setrg(D_(lo),D_(hi)); mi=int(sys.argv[6]) if len(sys.argv)>6 else 1
    r=search(seed,float(sys.argv[2]),mi,6000); n=len(r); r=r[np.argsort(-r[:,9])][:8]; R=prun([ph(x) for x in r]); pickle.dump([list(x) for x in r],open('fly_%d.p'%seed,'wb')); print('restarts',n)
    for x,q in zip(r,R): t=int(x[5]+.5); print(int(x[9]),q['score'],q['same'],'z',round(x[0]),[int(v+.5) for v in x[3:5]],HV.get(t,t),[round(v) for v in x[6:9]],'clr',q['clr'][:3],'tot',q['tot'][:3],flush=True)
