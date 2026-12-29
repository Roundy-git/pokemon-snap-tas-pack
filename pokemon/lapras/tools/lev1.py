from sim import *
CR,CL,CU=0x100,0x200,0x800
A=[]
for R,h in (('R',4096),('N',0)):
    for d,k in (('F',None),('S',CR),('B',CU),('L',CL)): A.append(dict(tag='v'+R+d,hold=h,mp=[[3.5082,20,2,k]] if k else []))
if __name__=='__main__':
    for a,(L,ev) in zip(A,many(A)):
        b,r=summ(L,ev); print(a['tag'],{k:v[0] for k,v in b.items()},[x[1:] if 0 else (x[0],x[1][0],x[2],x[4]) for x in r if x[0]>=2])
