from base import *
T={9:range(0,40,4),0:(0,10,20),1:range(0,52,6),2:range(0,48,6),3:(0,8,16,24),4:(0,4,8,12),5:range(0,60,8),7:(0,10,20),8:range(0,52,6),10:range(0,44,6)}
L=[(7,a,float(t)) for a in T for t in T[a]]+[(7,9,2.),(7,9,6.),(7,9,10.),(7,9,14.)]
if __name__=='__main__':
    t=time.time(); poses(L,'valley'); print(len(L),time.time()-t)
    E=np.load('road1.npy'); C_=[]
    for m0 in (.03,.05,.08,.11,.14,.18,.22,.26,.30): 
        q=E[(abs(E[:,3]-m0)<.002)&(abs(E[:,4]-.5)<.01)]; C_.append((round(m0,3),tuple(q[0,:3])))
    WRe=tuple(view_of(WR)[0]); terrains([('valley',1,c) for _,c in C_]+[('valley',1,WRe)]); print([(m,[int(v) for v in c]) for m,c in C_],time.time()-t); pickle.dump(C_,open('cells.p','wb'))
