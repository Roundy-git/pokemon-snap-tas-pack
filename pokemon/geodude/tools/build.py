import pickle,sys,zipfile; sys.path.insert(0,'/srv/bz'); import tr
k,i=3,3; o=pickle.load(open('j/c2%d.p'%k,'rb'))[i]; lg=o[1]; n=[j for j,l in enumerate(lg) if 'A' in l[0]][-1]; lg=list(lg[:n+1])+[('Z',0,0)]*4
en=pickle.load(open('j/en.p','rb'))[0]; m=[j for j,l in enumerate(en) if l[0]=='Start'][0]-34
P=lambda f:pickle.load(open(f,'rb')); parts=[P('w/V60.log'),P('w/V80.log'),P('j/b52.p')[2],lg,en[m:]]; L=sum((list(q) for q in parts),[]); 
for _ in range(7): L+=[('A',0,0)]*2+[('',0,0)]*100
L+=[('',0,0)]*200; print([len(q) for q in parts],len(L)); pickle.dump((L,o[2]),open('j/full.p','wb'))
tr.make_bk2('w/t.bk2',L); a=zipfile.ZipFile('w/t.bk2'); z=zipfile.ZipFile('w/Geodude4470.bk2','w',zipfile.ZIP_DEFLATED)
for q in a.namelist():
    d=a.read(q)
    if q=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'
    z.writestr(q,d)
z.close()
