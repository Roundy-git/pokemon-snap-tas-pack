from n1 import *
tag=sys.argv[1]; J=eval(sys.argv[2]); g=H('t'+tag); e=g.e; t0=time.time(); R=[]; FS=eval(sys.argv[3])
B=dict(pre=12,dT=1,wait=46,mn=(0,-100,24),dM=1,k1=1,a2=(-128,-8))
for la in J:
    if time.time()-t0>50: print('skip',la); continue
    L,s=mkn(last=la,**B); r4.IN[:]=L; e.load('/srv/bz/w/md2_4_4640.st')
    for i in range(4641,4876): e.step(*L[i])
    nm='/srv/bz/w/g5_%d_%d_%d.st'%la; e.save(nm); m=near(g); y=e.rf(m[3]+4+28)%6.2832; print(la,round(y,2),e.rf(m[1]+0x4c),struct.unpack('>3f',e.rd(m[3]+8,12)))
    if 3<y<5.95 or .6<y<3: continue
    for F in FS:
        e.load(nm)
        for i in range(4876,F+6): b=L[i][0].replace('A','').replace('Start','').strip(); e.step(b+(' A' if i==F else ''),*L[i][1:])
        R.append((la,F,g.photo(),e.rf(0x80366BA4)))
    pickle.dump(R,open('g5_%s.p'%tag,'wb'))
g.e.close()
