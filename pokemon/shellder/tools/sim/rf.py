import os,sys,glob; w=int(sys.argv[1]); U,FB=((0,15),(0,15),(1,31),(1,31))[w]; os.environ.update(LIB='./simC.so' if w%2 else './simD.so',SP='3',FR='0')
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); from score import prun; C.setfb(FB); opt(U,15); I=[]
for f in glob.glob('D%d*_3_0_*.p'%FB)+glob.glob('D15*_3_0_*.p')*(FB==31): I+=[v for s,v in pickle.load(open(f,'rb'))]
v5=[v for s,v in pickle.load(open('B2_3_0_1.p','rb'))[:2]]; I+=v5
I.sort(key=lambda v:-sc(v)['s']); X=[run(((U,15,0),w*31+j,16,I[j]))[1:] for j in range(4)]; X.sort(key=lambda a:-a[0]); r=sc(X[0][1]); g=prun([photo(X[0][1],r)],n=1)[0]
print(FB,[round(a) for a,_ in X],'GAME',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']],r['parts'].round().tolist(),r['k'],'q %.3f'%r['q'],'view %.2f %.2f'%(X[0][1][6],X[0][1][7]))
