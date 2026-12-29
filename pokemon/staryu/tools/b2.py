from A import *
# approach azimuth of each star at each spot, by pursuit along the normal ride
L=pickle.load(open('ride0.p','rb')); TR=[(c['T'],c['blk']+c['p']) for c,_,_ in L if c['blk']>=3]
Ta=np.array([t for t,_ in TR]); Ma=np.array([m for _,m in TR]); HOV={1:(13443,13178),2:(10916,12307),3:(5336,12136)}
def rl(m): b=int(m); return rail(b,min(m-b,.99999),.5)
EY=np.array([rl(m) for m in np.interp(np.arange(Ta[0],Ta[-1]),Ta,Ma)])
def arrive(beh,q,slow=1.):
    """returns star position when it reaches dist ~500 at step index q (relative), cart slowed by factor"""
    k1=int(q)
    for back in range(5,900,3):
        x,z=HOV[beh]; ok=False
        for s in range(back,-1,-1):
            i=max(0,k1-int(s*slow)); c=EY[i]; d=math.hypot(c[0]-x,c[2]-z)
            if d<500: return (x,z,s,back) if s<=3 else (None if back<=8 else 'early')if s>3 else 0
            x+=19.8*(c[0]-x)/d; z+=19.8*(c[2]-z)/d
    return None
def azs(blk,m):
    q=np.searchsorted(Ma,blk+m); q=Ta[q]-Ta[0]; out={}
    for b_ in (1,2,3):
        for back in range(2,1500,2):
            x,z=HOV[b_]; hit=None
            for s in range(back,-1,-1):
                c=EY[max(0,int(q-s*.8))]; d=math.hypot(c[0]-x,c[2]-z)
                if d<510: hit=s; break
                x+=19.8*(c[0]-x)/d; z+=19.8*(c[2]-z)/d
            if hit is not None:
                if hit<=4: c=EY[q]; out[b_]=(math.atan2(x-c[0],z-c[2]),back)
                break
    return out
if __name__=='__main__':
    for b_ in (4,5):
        for s in spots(b_):
            if s[5]>90 and (b_==4 and s[0]>.5 or b_==5 and s[0]<.5): 
                h=math.atan2(s[3][0]-s[4][0],s[3][2]-s[4][2]); print(b_,'m%.4f j%d lv%d J%.0f back-az %.2f'%(s[0],s[1],s[2],s[5],h),{k:(round(v[0],2),v[1]) for k,v in azs(b_,s[0]).items()})
