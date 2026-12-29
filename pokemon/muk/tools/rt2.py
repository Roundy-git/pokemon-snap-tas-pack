from p5 import *
c=C3('rt',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('b2.p','rb'))); f=lambda a:(c.e.w(a)+2**31)%2**32-2**31
S=c.save('x')
def run(name,fn):
    c.load(S); L=[]
    for i in range(34):
        b,x=fn(i); c.step(b,x,0,raw=True); L.append((i,c.T(),round(view(c.e)[1],2),f(0x80382C14),round(c.p(),4)))
    print(name,L[1::3])
R='C_Right'
run('stick in turn',lambda i:(R if i<2 else '',78 if i>=2 else 0))
run('stick from start',lambda i:(R if i<2 else '',78))
run('stick neg',lambda i:(R if i<2 else '',-78))
run('Z at 4',lambda i:(R if i<2 else 'Z' if i>=4 else '',0))
run('Z tap 4-6',lambda i:(R if i<2 else 'Z' if 4<=i<7 else '',0))
run('C_Left at 4',lambda i:(R if i<2 else 'C_Left' if i in(4,5) else '',0))
run('C_Down',lambda i:(R if i<2 else 'C_Down' if i in(4,5) else '',0))
c.e.close()
