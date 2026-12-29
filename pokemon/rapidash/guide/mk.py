# mk.py tag s a : intro is shown, A pressed at frame s skips it (course step 0 = frame s), stick held from s-25 to step 5, apple 1 at step a, rest as in the 5840 TAS
import zipfile,sys
tag,s,a=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); off=int(sys.argv[4]) if len(sys.argv)>4 else 0
z=zipfile.ZipFile('/mnt/project-files/pokemon/rapidash/Rapidash5840.bk2'); L=z.read('Input Log.txt').decode().split('\n'); o=2; R=L[o+270]; A=L[o+299]; r=L[o+304]
S=lambda l:l.replace('    0,    0,','    0,   70,')
body=list(L[o+292:]); 
for k in range(12+a-7): body[k]=R
for k in range(6): body[k]=S(R)
body[0]=body[1]=S(A)
body[a]=body[a+1]=A
for j in range(3): body[a+2+j]=L[o+301+j]
for k in range(a+5,14): body[k]=r
pre=L[:o+286]+[R]*(s-25-286)+[S(R)]*25
M=pre+[R]*off+body; assert len(pre)==o+s
with zipfile.ZipFile('/srv/bz/w/%s.bk2'%tag,'w',zipfile.ZIP_DEFLATED) as w:
    for n in z.namelist(): w.writestr(n,'\n'.join(M) if n=='Input Log.txt' else z.read(n))
n=len(M)-o-2
open('/srv/bz/w/%s.lua'%tag,'w').write('client.speedmode(6400)\nwhile emu.framecount()<%d do emu.frameadvance(); local f=emu.framecount(); if f==%d or f==%d or f==%d then client.screenshot("/srv/bz/w/%s_"..(f-%d)..".png") end end\nclient.exit()\n'%(n-1,s+65,s+300,s+316,tag,s)); print(tag,n)
