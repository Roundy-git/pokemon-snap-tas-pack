from s3 import *; import s3
W={}
def one(f):
    n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,r[1],r[2],r[3]); geo(z); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value
    t=time.time(); b=val(z,y,p); t=time.time()-t; return round(6600+r[0]),[round(q,2) for q in b],[round(q,2) for q in val(z,y,p,True)],round(t,2),z.nrand,len(r[1]),r[2:4],P(z),dsc(z)
if __name__=='__main__':
    F=sorted(glob.glob(sys.argv[1]))[:int(sys.argv[2])]
    with mp.Pool(4) as p:
        for r in p.imap(one,F): print(*r)
