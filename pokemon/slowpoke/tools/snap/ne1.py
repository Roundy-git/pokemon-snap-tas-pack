from sh import *
O=pickle.load(open('ga.sh','rb')); o=[q for q in O if abs(q[2][0]-2.59756)<2e-5 and abs(q[2][1]+.01798)<2e-5][0]; lg=o[4]; z=pickle.load(open('qa_z.log','rb'))[0]; assert lg[:len(z)]==z; S=lg[len(z):]
D=pickle.load(open('dfull.p','rb')); print(len(lg),len(z),len(S),'prefix same as old movie',lg[:2401]==list(D[:2401]))
e=Biz('ne1',secs=300); e.step(); e.load('/srv/bz/w/qa_z.State'); e.c={}; e.log=[]; p0=e.rd(PH,8*0x3a0)
for q in S: e.step(*q)
print('same photo',newp(e,p0)==o[3]); k=0; open('/srv/bz/w/n4540.photo','wb').write(o[3])
def sh():
    global k; e.shot('/srv/bz/w/ne%02d.png'%k); k+=1
def pr(b='',x=0,y=0,g=40,h=2):
    for _ in range(h): e.step(b,x,y)
    for _ in range(g): e.step()
    sh()
def wait(n): [e.step() for _ in range(n)]
wait(30); sh(); pr('Start',g=30); pr('',0,-80,10); pr('A',g=50)
for i in range(5): wait(50); sh()
for i in range(4): pr('A')
print('n1',k)
pr('A',g=130); pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120)
for i in range(17): pr('A',g=80)
pickle.dump(dict(pre=list(z),end=list(e.log)),open('ne1.pk','wb')); print('shots',k,len(e.log)); e.close()
