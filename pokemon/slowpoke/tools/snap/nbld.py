import pickle,sys,zipfile; sys.path[:0]=['/srv/bz','/srv/bz/s','/mnt/project-files/bizhawk']; import tr
W='/srv/bz/w/'; P=pickle.load(open('ne1.pk','rb')); L=list(P['pre'])+list(P['end'])+[('',0,0)]*90; print(len(L))
tr.make_bk2(W+'t.bk2',L); a=zipfile.ZipFile(W+'t.bk2'); o=zipfile.ZipFile(W+'Slowpoke4540.bk2','w',zipfile.ZIP_DEFLATED)
for m in a.namelist():
    d=a.read(m)
    if m=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'; print(d.decode())
    o.writestr(m,d)
o.close(); pickle.dump(L,open('dfull4540.p','wb'))
