# dense real-scorer map of aims around the 4,620 spots
import sys; FF,NN,SS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
q=pickle.load(open('/srv/bz/j/%s.p'%FF,'rb'))[NN]; ph=q[1]; E=photo_info(ph)['E']; ph0=slot0(ph); J=[];K=[]
for y in np.arange(2.789+SS*.00025,2.8045,.00075):
    for p in np.arange(-.0045,.0032,.0005)+SS*.00025: J.append(aim(ph0,E,y,p)); K.append((round(y,4),round(p,4)))
R=prun(J); o=sorted(zip([s['score'] for s in R],K,[tuple(s['clr']) for s in R]),reverse=True)
from collections import Counter
print(FF,NN,E,sorted(Counter(z[0] for z in o).items(),reverse=True)[:8]); print(*o[:10],sep='\n')
