from ev import *
w=ldw('w_M1.p'); w.nrand=0
R=[r for s in (1,2,3,4) for r in pickle.load(open('an_M1_%d.p'%s,'rb'))]; R.sort(key=lambda r:-r[0])
for r in R[int(sys.argv[1])::4]:
    for d in (0,8):
        t=time.time(); z=replay(w,r[1],r[2]+d); b=shot(z); print(round(r[0]),d,'REAL',b[0],sd(b[3]),'|',desc(z),round(time.time()-t,2),flush=True)
