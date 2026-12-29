import sys,pickle,zipfile,re; sys.path[:0]=['/srv/bz']
import mkbk2
m,_=pickle.load(open('menu.p','rb')); a,_=pickle.load(open('ride1.p','rb')); b,_=pickle.load(open('ride2.p','rb')); b=b[len(a):]
z0=pickle.load(open('fin5.p','rb'))[1][2]; SC=sys.argv[3]; z=pickle.load(open('play_%s.p'%sys.argv[1],'rb'))[int(sys.argv[2])][2]; en=pickle.load(open('end7.p','rb'))
print(en[:len(z0)]==[tuple(t) for t in z0]); en=en[len(z0):]
A=[]
for _ in range(16): A+=[('A',0,0)]*4+[('',0,0)]*66
L=m+a+[('Z',0,0)]+b+z+en+A
print(len(m),len(a),len(b),len(z),len(en),len(L)); mp={'C_Up':'CU'}
N=set(t[0] for t in L); print(N)
mkbk2.write('/tmp/l.bk2',[mkbk2.line(t[0],t[1],t[2]) for t in L])
s=zipfile.ZipFile('/tmp/l.bk2'); d='/mnt/project-files/pokemon/lapras/Lapras%s.bk2'%SC; o=zipfile.ZipFile(d,'w',zipfile.ZIP_DEFLATED)
for n in s.namelist():
    t=s.read(n)
    if n.startswith('Header'): t=re.sub(rb'(?m)^Author .*?(\r?)$',rb'Author Roundy\1',t); print(t.decode()[:400])
    o.writestr(n,t)
o.close(); pickle.dump(dict(L=L,shot=len(m)+len(a)+1+len(b)+len(z)),open('final.p','wb'))
