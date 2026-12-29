from rs2 import *
base=np.array(SEED:=pickle.load(open('s4.p','rb'))[0][4]); L.setshp.argtypes=[ct.c_double]; L.setshp(0.); L.setmind(0.)
def vis(x,z,an=1,yaws=(1.7,),lat=-1,p=1.775,cy=-3.08,hide=True):
    q=base.copy(); q[0]=np.argmin(abs(PR-p)); q[1]=lat; q[3]=cy; q[5]=269; q[9]=58 if 0 else 60; q[13]=290
    if not hide: q[8]=-1; q[12]=-1
    b=[]
    for y in yaws: q[17:21]=[x,z,y,A0[an]+3]; v,s,w=score(2,q); b.append((w[3][3],w[3][0]*w[3][2]//max(w[3][1],1),w[3][2]))
    return max(b)
if __name__=='__main__':
    for h in (False,True):
        print('others' if h else 'terrain only'); print('z\\x  '+' '.join('%4d'%x for x in range(1500,2700,60)))
        for z in range(20,1300,60): print('%4d '%z+' '.join('%4d'%vis(x,z,hide=h)[0] if OK[int(round((z-zs[0])/20)),int(round((x-xs[0])/20))] else '   .' for x in range(1500,2700,60)))
