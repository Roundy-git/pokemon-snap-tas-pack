import pickle,sys,zipfile; sys.path[:0]=['/srv/bz','/srv/bz/s','/mnt/project-files/bizhawk']; import tr
P=lambda f:pickle.load(open(f,'rb')); W='/srv/bz/w/'; N=('',0,0)
menu=[N]*6+([('',0,-100)]*4+[N]*16)*3+[N]*4+[('A',0,0)]*2+[N]*6+[('A',0,0)]*2+[N]*100+[N]*640
parts=[menu,[N]*2800,P('vb_90ff0.log'),P('end1.log'),P('end2.log')[:-3*82],[N]*90]
L=sum((list(q) for q in parts),[]); print([len(q) for q in parts],len(L)); assert len(menu)==820
tr.make_bk2(W+'t.bk2',L); a=zipfile.ZipFile(W+'t.bk2'); o=zipfile.ZipFile(W+'Slowpoke4400.bk2','w',zipfile.ZIP_DEFLATED)
for m in a.namelist():
    d=a.read(m)
    if m=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'; print(d.decode())
    o.writestr(m,d)
o.close(); pickle.dump(L,open('full.p','wb')); open(W+'slow.photo','wb').write(P('fin.sh')[3][3])
