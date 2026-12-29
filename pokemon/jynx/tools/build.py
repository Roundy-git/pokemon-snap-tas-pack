import pickle,sys,zipfile; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk']; import tr
P=lambda f:pickle.load(open(f,'rb')); W='/srv/bz/w/'
n,S,A,p=P('endA.p'); parts=[P(W+'cv900.p'),P(W+'cvA.State.p')[0],P(W+'cvB.State.p')[0],[('',0,0)]*n,P(W+'zt7288.State.p'),S,A,P('endB.p'),P('endC.p'),[('',0,0)]*150]
print([len(q) for q in parts]); L=sum((list(q) for q in parts),[]); print(len(L),'shot at',sum(len(q) for q in parts[:5])+196)
tr.make_bk2(W+'t.bk2',L); a=zipfile.ZipFile(W+'t.bk2'); o=zipfile.ZipFile(W+'Jynx4490.bk2','w',zipfile.ZIP_DEFLATED)
for m in a.namelist():
    d=a.read(m)
    if m=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'
    o.writestr(m,d)
o.close(); open(W+'jynx.photo','wb').write(p); pickle.dump(L,open('full.p','wb'))
