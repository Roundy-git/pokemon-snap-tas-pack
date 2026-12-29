import sys; sys.path.insert(0,'/mnt/project-files/bizhawk'); import pickle,mkbk2
M=dict(C_Up='CU',C_Down='CD',C_Left='CL',C_Right='CR')
nm=lambda b: ' '.join(k for k,v in dict(A=0x8000,B=0x4000,Z=0x2000,R=0x10,C_Up=8,C_Down=4,C_Left=2,C_Right=1).items() if b&v)
src=open('/mnt/project-files/pokemon/shellder/tools/rides/fin2.py').read(); exec(src[src.index('def O():'):src.index('o,mk=O()')])
log,r=pickle.load(open('Z0.r','rb')); L,I,od=pickle.load(open('/srv/st/Z0.p','rb')); assert not od and L==log[:len(L)]
k,B=r[3][1][:2]; assert k==1 and r[3][0]==4880
ride=I+[(nm(b),x,y) for b,x,y in log[len(L):]]+[('Z',0,0)]*k+[('Z A',0,0)]*2+[('Z',0,0)]*6
root=pickle.load(open('B3.p','rb'))[0]; print(len(root),len(I),len(ride),root[-1]); allin=list(root)+ride; o,mk=O(); base=len(allin)
for l in (0,1):
    Y=[('',0,0)]*l+allin+o; mkbk2.write('/srv/bz/w/met%d.bk2'%l,[mkbk2.line(' '.join(M.get(q,q) for q in x[0].split()),x[1],x[2]) for x in Y],author='Roundy')
pickle.dump(dict(base=base,mk=mk,n=base+len(o),b=B,sc=r[3][0]),open('/srv/bz/w/met.p','wb')); print(base,len(o),mk[-1])
