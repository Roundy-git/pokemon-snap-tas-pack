from run4 import *
# step.py TAG I [k] [NEWTAG]: throw the next apple of the k-th best plan found for real state TAG_I
tag,i=sys.argv[1],int(sys.argv[2]); k=int(sys.argv[3]) if len(sys.argv)>3 else 0; nt=sys.argv[4] if len(sys.argv)>4 else tag
R=distinct(pickle.load(open('%s_%d.pool'%(tag,i),'rb')),k+1); r=R[k]; inp,lt,_,_,_=pickle.load(open('%s_%d.p'%(tag,i),'rb')); print(desc(r))
if nt!=tag:
    import shutil
go(nt,'/srv/bz/w/%s_%d.State'%(tag,i),inp,list(r[1]),r[0]-8,lt,i,tries=12,lim=95)
