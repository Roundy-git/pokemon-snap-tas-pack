from f1 import *
import zipfile
L=full()
for i in range(4700,4888): 
    if L[i][1] or L[i][2]: print('clear',i,L[i]); L[i]=(L[i][0],0,0)
yb=bell(-436,26); print(yb,sum(yb))
for k,v in enumerate(yb): L[4834+k]=(L[4834+k][0],0,v if abs(v)>=7 else 0)
d=-436-sum(L[4834+k][2] for k in range(26)); print('lost',d)
# give what the dead zone eats back to the middle
j=0
while d: L[4834+8+j%10]=(L[4834+8+j%10][0],0,L[4834+8+j%10][2]+(1 if d>0 else -1)); d-=1 if d>0 else -1; j+=1
for k,v in enumerate((-8,-9,-9,-8)): L[4845+k]=(L[4845+k][0],v,L[4845+k][2])
print([L[4834+k][1:] for k in range(26)],sum(L[i][1] for i in range(4700,4888)),sum(L[i][2] for i in range(4700,4888)))
N=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']; CH='UDLRSZBAudlrLR'
z=zipfile.ZipFile('/srv/bz/w/r49.bk2'); t=z.read('Input Log.txt').decode('utf-8-sig').splitlines(); body=[l for l in t if l[:1]=='|']; i0=t.index(body[0]); i1=len(t)-1-t[::-1].index(body[-1])
CC={}
for l in body:
    for n,c in zip(N,l.split('|')[2].split(',')[2]):
        if c!='.': CC[n]=c
print(CC,len(body),len(L))
def ln(q,src): 
    b,x,y=q; s=set(b.split()); return '|%s|%5d,%5d,%s|'%(src,x,y,''.join(CC.get(n,'?') if n in s else '.' for n in N))
assert ln(inputs('/srv/bz/w/r49.bk2')[4908],'..')==body[4908],(ln(inputs('/srv/bz/w/r49.bk2')[4908],'..'),body[4908])
new=[body[i] if i<4200 else ln(L[i],'..') for i in range(len(L))]
T=t[:i0]+new+t[i1+1:]
o=zipfile.ZipFile('/srv/bz/w/n49.bk2','w',zipfile.ZIP_DEFLATED)
for n in z.namelist():
    d=z.read(n)
    if n=='Input Log.txt': d='\r\n'.join(T).encode()+b'\r\n'
    if n=='Header.txt': d='\r\n'.join('Author Icy, Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\r\n'
    o.writestr(n,d)
o.close(); pickle.dump(L,open('/tmp/w/L.p','wb')); chk=inputs('/srv/bz/w/n49.bk2'); print(len(chk),all(chk[i]==tuple(L[i]) for i in range(len(L))))
