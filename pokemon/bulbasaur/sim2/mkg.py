from sr import *
i=0
for f in sorted(glob.glob('gat/*.p')):
    n,r=pickle.load(open(f,'rb')); 
    if int(os.path.basename(f)[:5])>640: break
    w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],r[2],r[3]); nm='g'+f.split('_')[-1][:-2]; z.nrand=0; z.ev[4]=0; open('st/w_%s.wb'%nm,'wb').write(bytes(z)); pickle.dump((n,r,L),open('st/gp_%s.p'%nm,'wb')); i+=1; print(nm,end=' ')
