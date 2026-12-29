from s3 import *
# guess against picture for the photo moment of every plan in pool/, for several half widths of the picture
P=[]
def one(f):
    n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); o=(fl*3)()
    G_=[]
    for h in (.355,.34,.33,.32,.31): C.c_float.in_dll(AL,'HF').value=h; G_.append(round(6600-AL.geo(C.byref(z),o)))
    C.c_float.in_dll(AL,'HF').value=.33; AL.geo(C.byref(z),o); b=val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value); return G_,b[0]
if __name__=='__main__':
    F=sorted(glob.glob('pool/*.p'))[:24]
    with mp.Pool(4) as p: R=p.map(one,F,1)
    g=np.array([r[0] for r in R],float); v=np.array([r[1] for r in R]); print(np.round(g.mean(0)-v.mean()),np.round((g-v[:,None]).std(0))); print([(r[0][2],r[1]) for r in R])
