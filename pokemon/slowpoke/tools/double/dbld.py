import pickle,sys,zipfile; sys.path[:0]=['/srv/bz','/srv/bz/s','/mnt/project-files/bizhawk']; import tr
P=lambda f:pickle.load(open(f,'rb')); W='/srv/bz/w/'; N=('',0,0)
menu=[N]*6+([('',0,-100)]*4+[N]*16)*3+[N]*4+[('A',0,0)]*2+[N]*6+[('A',0,0)]*2+[N]*100+[N]*640
parts=[menu,[N]*2800,P('te60.pk')['log'],P('dend1.log'),P('dend2.log'),[N]*90]
L=sum((list(q) for q in parts),[]); print([len(q) for q in parts],len(L)); assert len(menu)==820
tr.make_bk2(W+'t.bk2',L); a=zipfile.ZipFile(W+'t.bk2'); o=zipfile.ZipFile(W+'Slowpoke4430.bk2','w',zipfile.ZIP_DEFLATED)
for m in a.namelist():
    d=a.read(m)
    if m=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'; print(d.decode())
    o.writestr(m,d)
o.close(); pickle.dump(L,open('dfull.p','wb')); O=[q for q in P('ea60.sh') if q[0]==6058][0]; open(W+'dslow.photo','wb').write(O[3])
