from real import *
from B import ndraw,nth
from t5 import spin
import glob
BB={}
for f in glob.glob('t11_*.p'):
    for P,l in pickle.load(open(f,'rb')).items():
        ex={}; pr=None
        for i,c,s in l:
            for k in(1,2,3):
                v=s.get((121,k))
                if v and v['fl']==0 and k not in ex:
                    h=[q for q in range(0,8) if abs((spin(pr['seed'],q)[1]+spin(pr['seed'],q)[0]-v['yaw']+3.14159)%6.28318-3.14159)<.002 or abs((spin(pr['seed'],q)[1]-v['yaw']+3.14159)%6.28318-3.14159)<.002]; ex[k]=(c['T'],pr['seed'],h,round(c['m'],3),i)
            pr=c
        BB[P]=(ex,[(c['T'],c['eye'],c['blk'],c['m']) for i,c,s in l])
if __name__=='__main__':
    for P,(ex,cl) in sorted(BB.items()):
        if len(ex)<3: print(P,'exits',list(ex)); continue
        T1=ex[1][0]; print(P,'g',ex[2][0]-T1,ex[3][0]-ex[2][0],[x[2] for x in ex.values()],'draws',ndraw(ex[1][1],ex[2][1]),ndraw(ex[2][1],ex[3][1]),'x at S1=317:',[np.round(np.array(e),0) for t,e,b,m in cl if t>=T1+316][:1])
