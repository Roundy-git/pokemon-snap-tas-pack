import pickle,sys,zipfile; sys.path.insert(0,'/srv/bz'); import tr
P=lambda f:pickle.load(open(f,'rb'))
ph=[q for q in P('j/f1Y1.p') if q[0]==4637][0]; lg=ph[2]; n=[j for j,l in enumerate(lg) if 'A' in l[0]][-1]; lg=list(lg[:n+1])+[('Z',0,0)]*4
en=P('j/en.p')[0]; m=[j for j,l in enumerate(en) if l[0]=='Start'][0]-34
parts=[P('w/V60.log'),P('w/W0.log'),P('j/Ga.p')[1],P('j/Hb.p')[1],P('j/Nd150.p')[0],P('j/QY1.p')[2],lg,en[m:]]; L=sum((list(q) for q in parts),[]); shot=sum(len(q) for q in parts[:6])+n
for _ in range(7): L+=[('A',0,0)]*2+[('',0,0)]*100
L+=[('',0,0)]*200; print([len(q) for q in parts],len(L),'shot',shot); pickle.dump((L,ph[1],shot),open('j/full2.p','wb'))
tr.make_bk2('w/t2.bk2',L); a=zipfile.ZipFile('w/t2.bk2'); z=zipfile.ZipFile('w/GeodudeSlide4600.bk2','w',zipfile.ZIP_DEFLATED)
for q in a.namelist():
    d=a.read(q)
    if q=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'
    z.writestr(q,d)
z.close()
