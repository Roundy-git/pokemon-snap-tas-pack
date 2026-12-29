from sr import *
w=wb(open('st/w_%s.wb'%sys.argv[1],'rb').read()); w.nrand=0; b=bytes(w); S=float(sys.argv[2])
def j(s):
    r=anneal(wb(b),None,3+s%3,0,S*.6,s,500,1,0,5.42); return anneal(wb(b),r[1],3,r[2],S*.4,s+99,120,1,0,5.42)
if __name__=='__main__':
    with mp.Pool(4) as p: R=p.map(j,range(int(sys.argv[3]),int(sys.argv[3])+4*int(sys.argv[4])),1)
    R.sort(key=lambda r:-r[0]); pickle.dump(R,open('s0.p','wb'))
    for r in R[:6]: L,z=steps(w,r[1],r[2],r[3]); print(round(6600+r[0]),r[1],r[2],r[3],r[4],z.step,P(z),z.nrand,geo(z),dsc(z))
