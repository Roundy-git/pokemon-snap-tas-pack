from oracle import *; import pickle,math,time
t0=time.time()
L=pickle.load(open('/tmp/w/log3.p','rb'))
pts=[s for s in L if 178<=s['f']<=480][::12]
def mk(eye,yawmain,R,aimd,pitch,ydrop=92,m2=(-450,323.2,160),b=base):
    # bearings: angle a => dir (sin a, cos a) in (x,z)
    mx=eye[0]+R*math.sin(yawmain); mz=eye[2]+R*math.cos(yawmain); my=eye[1]-ydrop
    p=setpk(b,0,mx,my,mz,math.atan2(eye[0]-mx,eye[2]-mz)+.22)
    a=yawmain+aimd
    at=(eye[0]+20*math.cos(pitch)*math.sin(a),eye[1]+20*math.sin(pitch),eye[2]+20*math.cos(pitch)*math.cos(a))
    return setf(p,8,*eye,*at),(mx,my,mz)
P0=math.asin((351.6178-355.263)/20)
if __name__=='__main__':
    ph=[];meta=[]
    for s in pts:
        E=s['eye']; b2=math.atan2(-450-E[0],160-E[2])
        for d in(-26,-22,-18,-14,14,18,22,26):
            for ad in(-6,0,6):
                for R in(230,245):
                    for pi in(0,.06):
                        p,m=mk(E,b2+math.radians(d),R,math.radians(ad),P0+pi); ph.append(p); meta.append((s['f'],[round(x) for x in E],d,ad,R,pi,[round(x) for x in m]))
    r=prun(ph); print(len(ph),time.time()-t0)
    best={}
    for m,a in zip(meta,r):
        if a['score']>best.get(m[0],((),dict(score=-1)))[1]['score']: best[m[0]]=(m,a)
    for f in best:
        m,a=best[f]; print(m,'| score',a['score'],'same',a['same'],'M1',a['px'][0],a['clr'][0],a['tot'][0],'M2',a['px'][1],a['clr'][1],a['tot'][1],'M3',a['px'][6],a['clr'][6],a['tot'][6])
    pickle.dump((meta,r),open('/tmp/w/ub.p','wb'))
