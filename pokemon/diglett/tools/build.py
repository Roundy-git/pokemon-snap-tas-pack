import pickle,sys,zipfile; sys.path.insert(0,'/srv/bz'); import tr
L,p,S=pickle.load(open('full.p','rb')); print('shot part ends at',len(L))
for n in('A','B0','C'): L+=pickle.load(open('/srv/bz/end%s.p'%n,'rb'))
for i in range(7): L+=[('A',0,0)]*2+[('',0,0)]*100
L+=[('',0,0)]*200
tr.make_bk2('/srv/bz/w/t.bk2',L); a=zipfile.ZipFile('/srv/bz/w/t.bk2'); o=zipfile.ZipFile('/srv/bz/w/Diglett3940.bk2','w',zipfile.ZIP_DEFLATED)
for n in a.namelist():
    d=a.read(n)
    if n=='Header.txt': t=d.decode('utf-8-sig'); print([l for l in t.splitlines() if l.startswith('Author')]); d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in t.splitlines()).encode()+b'\n'
    o.writestr(n,d)
o.close(); print(len(L))
