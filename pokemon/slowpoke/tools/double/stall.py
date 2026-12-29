from snipe import *
b=SB('st','r1N_2800.State',secs=100); L=pickle.load(open('rb_s2.pk','rb'))
for per in (17,18,19,20):
    b.load('rb_s2.State',L['log']); s=b.st(); T0,m0=s['T'],s['m']; b.press('C_Left',2); b.wait(per-2); n=1; r=[]
    while s['T']<T0+200:
        b.press('C_Right' if n%2 else 'C_Left',2); b.wait(per-2); n+=1; s=b.st(); r.append((s['T'],round(s['yaw'],2)))
    print(per,n,'rate',round((s['m']-m0)/(s['T']-T0),6),'yaws',r[-4:],s['m'])
b.e.close()
