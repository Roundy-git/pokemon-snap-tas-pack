import sys; sys.path[:0]=['/srv/ga','/mnt/project-files/bizhawk']
from b import *; import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
p=pickle.load(open('PH_E1_0.p','rb'))[0]; P,q=p; print(q['score'])
RAW=[l.rstrip('\r\n') for l in open('/tmp/arcbk/Input Log.txt',encoding='utf-8-sig') if l.startswith('|')][:760]
src=open('/srv/ga/fin.py').read(); a=src.index('def O()'); b=src.index('o,mk=O()'); root=[]; exec(src[a:b])
o,mk=O(); base=760+len(P[1]); 
Y=RAW+[mkbk2.line(' '.join(M.get(z,z) for z in x[0].split()),x[1],x[2]) for x in list(P[1])+o]
mkbk2.write('/srv/bz/w/arc.bk2',Y,author='Icy, Roundy'); pickle.dump(dict(base=base,mk=mk,n=len(Y),b=P[0]),open('/srv/bz/w/arc.p','wb')); print('base',base,'n',len(Y))
