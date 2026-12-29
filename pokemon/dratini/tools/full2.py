from g import *; from PIL import Image
e=Biz('p1'); e.load('/srv/bz/w/pk2.State'); k=0; N=[]
def pr(b='',x=0,y=0,g=40,n=2):
    global k
    for _ in range(n): e.step(b,x,y)
    for _ in range(g): e.step()
    e.shot('/srv/bz/w/f%d.png'%k); k+=1; N.append(len(e.log))
pr('A',g=130); pr('A',g=100); pr('B'); pr('',0,-80,24); pr('',0,-80,24); pr('A'); pr('A',g=80); pr('A',g=80); pr('A',g=120)
for i in range(15): pr('A',g=80)
pickle.dump((e.log,N),open('endB.p','wb')); e.close()
ims=[Image.open('/srv/bz/w/f%d.png'%i).convert('RGB').resize((256,192)) for i in range(k)]; W=Image.new('RGB',(1536,768)); [W.paste(m,(256*(i%6),192*(i//6))) for i,m in enumerate(ims)]; W.save('/srv/me/fc.png')
