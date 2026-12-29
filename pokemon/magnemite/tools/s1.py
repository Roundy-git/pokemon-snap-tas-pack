from ph import *
L=(-954.,0.,-684.); Q=[];K=[]
def cam(d,az,h=113.,lift=113.): # camera at distance d from body, direction az
    return (L[0]+d*math.sin(az),L[1]+h,L[2]+d*math.cos(az)), az+math.pi, math.atan2(lift-h,d)
for a,t in (('hit',0.),('hit',.7),('hit',1.4),('idle',10.),('pulse',10.),('pulse',30.),('react',5.),('run',10.)):
    for d in (210,230,250,270,290,320,400,500):
        for y in (0,.8):
            az=-math.pi*.7; e,yw,p=cam(d,az); Q.append(photo(e,yw,p,[(a,t,*L,az+y)])); K.append((a,t,d,y))
import time; t0=time.time(); R=prun(Q); print(time.time()-t0,len(Q))
for k,r in zip(K,R): print(k,r['score'],'clr',r['clr'][0],'tot',r['tot'][0],'px',r['px'][0],'wide',r['wide'][0])
