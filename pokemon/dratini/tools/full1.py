from g import *; from PIL import Image
e=Biz('p1'); L=pickle.load(open('flog.p','rb'))
def B(i,ev):
    for a,b in ev:
        if a<=i<a+3: return b
    return ''
ev=[(18,'B'),(175,'B'),(225,'C_Right'),(252,'C_Left')]
L=L+[(B(i,ev),0,0) for i in range(335)]+pickle.load(open('hlog_H2.p','rb'))+[('Z',0,0)]*9+[('Z A',0,0)]*3+[('Z',0,0)]*6+[('',0,0)]*30
# start from the matching state to save time
e.load('/srv/bz/w/fM.State'); 
for x in L[3014:]: e.step(*x)
ph=e.rd(0x800B0598,0x3a0); open('ph.bin','wb').write(ph); print(len(L),ph==pickle.load(open('q8_H2.p','rb'))[1][0]); pickle.dump(L,open('L1.p','wb')); e.save('/srv/bz/w/pk.State'); e.shot('/srv/bz/w/e0.png')
e.log=[]; k=1
def pr(b='',x=0,y=0,g=40,n=2):
    global k
    for _ in range(n): e.step(b,x,y)
    for _ in range(g): e.step()
    e.shot('/srv/bz/w/e%d.png'%k); k+=1
pr('Start'); pr('',0,-80,24); pr('A',g=130)
for i in range(4): pr('A',g=80)
pickle.dump(e.log,open('endA.p','wb')); e.save('/srv/bz/w/pk2.State'); e.close()
ims=[Image.open('/srv/bz/w/e%d.png'%i).convert('RGB').resize((320,240)) for i in range(k)]; W=Image.new('RGB',(1280,480)); [W.paste(m,(320*(i%4),240*(i//4))) for i,m in enumerate(ims)]; W.save('/srv/me/ec.png')
