import pickle,sys,zipfile; sys.path.insert(0,'/srv/bz'); import tr
L=pickle.load(open('/tmp/w/fin.p','rb'))[0]+pickle.load(open('/tmp/w/endlog.p','rb'))
tr.make_bk2('/srv/bz/w/t.bk2',L); a=zipfile.ZipFile('/srv/bz/w/t.bk2'); o=zipfile.ZipFile('/srv/bz/w/Pidgey5670.bk2','w',zipfile.ZIP_DEFLATED)
for n in a.namelist():
    d=a.read(n)
    if n=='Header.txt': d='\n'.join('Author Roundy' if l.startswith('Author') else l for l in d.decode('utf-8-sig').splitlines()).encode()+b'\n'; print(d.decode())
    o.writestr(n,d)
o.close(); print(len(L))
