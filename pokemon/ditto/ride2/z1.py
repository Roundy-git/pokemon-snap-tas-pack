from sr2 import *
o=pickle.load(open(__import__('glob').glob('best/06170*')[0],'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0
L,z=steps(w,o[1],o[2],o[3]); print('old',geo(z),P(z),len(L),dsc(z), [round(v.x+OFFW[z.c.blk][0]-500) for v in z.v])
print('steps used by cart',P(w),P(z))
def job(a):
    n,s=a; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
    if n[0]=='b': r=anneal(w,None,6,0,25,s,800,2,0)
    else: r=anneal(w,None,5,0,25,s,500,1,0)
    L,z=steps(w,r[1],r[2],r[3]); return n,round(r[0]),r[4],len(r[1]),len(L),P(z),z.nrand,geo(z)
with mp.Pool(4) as p:
    for x in p.imap_unordered(job,[('b0end',1),('b0end',2),('c00',1),('c01',2)]): print(x)
