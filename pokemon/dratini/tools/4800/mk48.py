import pickle,sys,zipfile; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk']; import tr
P=lambda f:pickle.load(open(f,'rb')); W='/srv/bz/w/'; L=P('L48.p')+[('',0,0)]*30+P('endA.p')+P('endB.p')[0]+[('',0,0)]*120; print(len(L))
tr.make_bk2(W+'t.bk2',L); a=zipfile.ZipFile(W+'t.bk2'); o=zipfile.ZipFile(W+'Dratini4800.bk2','w',zipfile.ZIP_DEFLATED)
for m in a.namelist():
    d=a.read(m)
    if m=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'
    o.writestr(m,d)
o.close(); pickle.dump(L,open('full48.p','wb'))
