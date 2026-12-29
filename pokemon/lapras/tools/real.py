# real menus: lab -> River x2 -> quit -> Tunnel x4 -> quit -> Beach
import json,subprocess,sys
A=128;ST=16;D=0xB0<<24
s=[];f=60
def p(b,w,n=4): 
    global f
    s.append([f,n,b]); f+=w
U=0x50<<24
def course(c):
    p(A,80);p(A,60)
    for i in range(abs(c)): p(D if c>0 else U,30)
    p(A,80);p(A,0)
def retry(): p(ST,40,3);p(D,20);p(D,30);p(A,0)
def quit(): p(ST,40,3);p(D,30);p(A,250)
course(3); f+=254; retry(); f+=205; quit()
B=[f]
course(-2); f+=254+30
for i in range(3): retry(); f+=215+(i*37)
quit(); B.append(f)
course(-1); f+=150
json.dump(s,open('real.json','w')); print(B,f)
a=dict(tag='real',load='lab.st',sched=s,end=f+300,gfx='g' in sys.argv,shots=[x+d for x in B for d in(-10,60,130,200,350,440)])
o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
print(o[-2500:])
