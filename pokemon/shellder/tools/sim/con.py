import pickle,numpy as np,math
q0,dq,RL=pickle.load(open('rail.p','rb')); SP=np.array([[4840,0,-3473],[4553,0,-3205],[4678,0,-3444],[4919,0,-2884]])
def pos(q,l):
    f=(q-q0)/dq;i=int(f);f-=i;a=RL[i]*(1-f)+RL[i+1]*f;return a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l
print('lat   S1    S2    S3    S4 first q within 1000')
for l in np.arange(0,1.01,.1):
    r=[]
    for s in SP:
        for q in np.arange(1.7,2.6,.002):
            x,z=pos(q,l)
            if (x-s[0])**2+(z-s[2])**2+1e4<1e6: r.append('%.3f'%q);break
        else: r.append('  -  ')
    print('%.1f'%l,r)
