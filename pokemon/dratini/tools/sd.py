from g import *
k=int(sys.argv[1]); e=Biz('p%d'%k)
def go(nm,wait,cp):
    e.load('/srv/bz/w/v0.State'); s0=None; i=0; out=[]
    marks=[60,300,900,1500,1900,2241,2600,2764]
    while marks:
        T=e.w(0x80040CF4) if i%4==0 else 0
        if T>=marks[0] and T<1e7: out.append((T,hex(e.w(0x80040F40)))); marks.pop(0)
        b='R' if i>=wait else ''
        if cp and cp<=i<cp+3: b='R C_Right'
        e.step(b); i+=1
        if i>4200: break
    print(nm,out,flush=True)
for a in [[('base',0,0),('wait2',2,0)],[('wait9',9,0),('wait30',30,0)],[('C500',0,500),('C1200',0,1200)]][k]: go(*a)
e.close()
