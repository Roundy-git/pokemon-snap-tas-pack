import sys,pickle,struct; sys.path.insert(0,'/tmp/w/emu'); from oracle import *
P=[];N=[]
for f in sys.argv[1:]:
    for r in pickle.load(open(f,'rb')):
        ph=r[-1]
        for j in range(3):
            p=ph[0x3a0*j:0x3a0*(j+1)]
            if struct.unpack('>I',p[0x20:0x24])[0]>>19==123: P.append(p); N.append(r[:-2])
for n,p,o in zip(N,P,prun(P)): v=struct.unpack('>5f',p[0x24:0x38]); print(n[:1] if type(n[0]) is tuple else n[:3],'score',o['score'],'px',o['px'][0],o['clr'][0],o['tot'][0],'wide',o['wide'][0],'y %.1f anim %.2f'%(v[2],v[0]))
