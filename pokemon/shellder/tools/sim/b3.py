import os,sys; os.environ.update(LIB='./simB2.so',SP='3',FR='0')
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); from score import prun; w=int(sys.argv[1]); C.setfb(1); opt(1,7); I=[]
for f in ('B2_3_0_1.p','BS_2_0_1.p','B2_3_1_1.p'):
    try: I+=[v for s,v in pickle.load(open(f,'rb'))[:6]]
    except Exception as e: pass
R=[]
for j,v in enumerate(I[w::3]):
    _,x,b=run(((1,7,0),50*w+j,9,v)); R.append((x,b))
R+= [run(((1,7,0),900+w,14,None))[1:]]; R.sort(key=lambda a:-a[0]); v=R[0][1]; r=sc(v); z=prun([photo(v,r)],n=1)[0]; print(w,[round(a) for a,_ in R],'game',z['score'],z['same'],z['clr'][:5],'main',r['ids'][r['mi']],r['parts'].round().tolist(),r['k'],'q %.3f'%r['q'],'view %.2f %.2f'%(v[6],v[7]))
