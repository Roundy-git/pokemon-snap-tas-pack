from sr import *
def job(a): b,s,T=a; return anneal(wb(b),None,3,0,8,s,T,0,1)
if __name__=='__main__':
    for n in ('b0end','b1_10'):
        w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
        with mp.Pool(4) as p: R=p.map(job,[(bytes(w),s,200) for s in range(12)])
        R.sort(key=lambda r:-r[0]); print(n)
        for r in R[:4]: L,z=steps(w,r[1],0,r[3]); print(round(r[0]),r[1],r[3],r[4],z.step,P(z),z.nrand,dsc(z))
        pickle.dump(R,open('a1_%s.p'%n,'wb'))
