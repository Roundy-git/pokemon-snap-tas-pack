import sys; fs=sys.argv[1:]; sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
J=[];K=[]
for f in fs:
    for i,o in enumerate(pickle.load(open('/srv/bz/j/%s.p'%f,'rb'))):
        for n,p in (('raw',o[1]),): J.append(p); K.append((f,i,n))
for k,s in zip(K,prun(J)): print('rs',k,s['score'],s['clr'][:3],s['tot'][:3],s.get('pic'))
