import pickle,re
def adv(a,n):
    for _ in range(n): a=(a*0x343FD+0x269EC3)&0xffffffff
    return a
r100=lambda s:(s>>16)*100>>16
if __name__=='__main__':
    for L,o2,o3 in((95,1,0),(99,0,None),(107,0,None)):
        S,D,EV,T=pickle.load(open('seed%d.p'%L,'rb')); print(L,EV,'k12 draws',sum(D[1:EV[2]]),'k23 draws',sum(D[EV[2]:EV[3]]) if 3 in EV else None)
        for k,o in((2,o2),(3,o3)):
            if k in EV:
                i=EV[k]; print('  spawn',k,'is',o,'draws in step',D[i-3:i+1],[r100(adv(S[i-1],n)) for n in range(-0,12)],'prev',[r100(adv(S[i-2],n)) for n in range(0,9)])
