"""Makes a fast copy of BizHawk's Ares64 core (2.10, .wbx unpacked with zstd).
While the game draws to the 320 wide screen (or its depth buffer), only the small patch in the middle is really drawn.
The game reads 8x8 pixels there (x 156-163, y 116-123) to tell which Pokemon is in focus, so skipping them changes its timing.
Every other target (photo scoring, thumbnails) is drawn in full.
usage: patch.py in.wbx out.wbx     needs gcc and objcopy"""
import sys,struct,subprocess,tempfile,os
d=bytearray(open(sys.argv[1],'rb').read())
shoff=struct.unpack_from('<Q',d,0x28)[0]; n=struct.unpack_from('<H',d,0x3c)[0]
S=[struct.unpack_from('<IIQQQQIIQQ',d,shoff+64*i) for i in range(n)]
sy=next(s for s in S if s[1]==2); st=S[sy[6]]; sym={}
for i in range(sy[5]//24):
    nm,_,_,_,v,sz=struct.unpack_from('<IBBHQQ',d,sy[4]+24*i); e=d.index(0,st[4]+nm); sym[bytes(d[st[4]+nm:e]).decode()]=(v,sz)
def find(s): r=[v for k,v in sym.items() if s in k]; assert len(r)==1,(s,r); return r[0]
def off(a): s=next(s for s in S if s[1]==1 and s[3]<=a<s[3]+s[5]); return a-s[3]+s[4]
draw=find('edgewalker_for_prims')[0]; cave,size=find('9angrylionL10fatalerror')   # error printer, never used in a normal run: room for the new code
c=[find('9angrylionL4clipE.%d'%i)[0] for i in range(4)]; assert c[1]==c[0]+2 and c[3]==c[2]+2
o=off(draw); assert d[o:o+5]==bytes.fromhex('5541574156')
X0,Y0,X1,Y1=[4*v for v in (152,112,168,128)]
asm=f'''
 movabs ${find('9angrylionL8fb_widthE')[0]},%rax
 cmpl $320,(%rax)
 jne orig
 movabs ${c[0]},%rax      # scissor lower right (x,y)
 movabs ${c[2]},%rcx      # scissor upper left (x,y)
 sub $8,%rsp
 mov (%rax),%edx
 mov %edx,(%rsp)
 mov (%rcx),%edx
 mov %edx,4(%rsp)
 movd (%rax),%xmm0
 mov ${X1|Y1<<16},%edx
 movd %edx,%xmm1
 pminsw %xmm1,%xmm0
 movd (%rcx),%xmm2
 mov ${X0|Y0<<16},%edx
 movd %edx,%xmm1
 pmaxsw %xmm1,%xmm2
 movdqa %xmm0,%xmm1
 pcmpgtw %xmm2,%xmm1
 movd %xmm1,%edx
 cmp $-1,%edx
 jne out
 movd %xmm0,(%rax)
 movd %xmm2,(%rcx)
 call orig
 movabs ${c[0]},%rax
 movabs ${c[2]},%rcx
 mov (%rsp),%edx
 mov %edx,(%rax)
 mov 4(%rsp),%edx
 mov %edx,(%rcx)
out: add $8,%rsp
 ret
orig: push %rbp
 push %r15
 push %r14
 jmp .+{0x7fffff00}
'''
t=tempfile.mkdtemp(); open(t+'/a.s','w').write(asm.replace('jmp .+%d'%0x7fffff00,'.byte 0xe9'))
subprocess.run(f'gcc -c -o {t}/a.o {t}/a.s && objcopy -O binary -j .text {t}/a.o {t}/a.bin',shell=True,check=True)
b=open(t+'/a.bin','rb').read(); b+=struct.pack('<i',draw+5-(cave+len(b)+4)); print('code',len(b),'of',size); assert len(b)<=size
d[off(cave):off(cave)+len(b)]=b; d[o:o+5]=b'\xe9'+struct.pack('<i',cave-(draw+5)); open(sys.argv[2],'wb').write(d)
