from sr import *
import ex
AL.useex(1); fs=[f for n in ('g2006','m2400') for f in sorted(glob.glob('pool[23]/*_%s_*'%n))[10:13]]
for f in fs:
    n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=anneal(w,o[1],3,o[2],5,7,60); L,z=steps(w,r[1],r[2],r[3]); print(f,round(o[0]),round(r[0]),r[4],'real',C.c_int.in_dll(AL,'NREAL').value,'full',ex.exact(z)[0])
