from rl2 import *
for f in sorted(glob.glob('/srv/v/pool/'+sys.argv[1]),reverse=True)[:int(sys.argv[2])]:
    o=pickle.load(open(f,'rb')); w=ldw(o[3]); w.nrand=0; z=replay(w,o[1],o[2]); kn=max(i for i,x in enumerate(o[1]) if x[4]==0x4000) if any(x[4]==0x4000 for x in o[1]) else -1
    print(o[0],o[3],'n',len(o[1]),'ball at',kn+1,'bt',o[2],desc(z))
