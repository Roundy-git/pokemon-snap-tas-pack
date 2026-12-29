from fin import *; import zipfile,os
Q=[tr.parse(l) for l in zipfile.ZipFile('/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080.bk2').read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
a=max(i for i in range(len(Q)) if 'Z' in Q[i][0].split() and 'A' in Q[i][0].split())
FULL=main+[('Z',0,0)]*6+Q[a+2:]; os.makedirs('/mnt/project-files/pokemon/meowth/bizhawk',exist_ok=True)
out='/mnt/project-files/pokemon/meowth/bizhawk/Meowth4520.bk2'; tr.make_bk2(out,FULL); os.system(f'cp {out} /srv/bz/w/fin.bk2; chown ubuntu /srv/bz/w/fin.bk2'); print(len(FULL))
xs=FULL[:2057]; print('peak x',max(abs(q[1]) for q in xs),'y',max(abs(q[2]) for q in xs),'step',max(abs(a[1]-b[1]) for a,b in zip(xs,xs[1:])),max(abs(a[2]-b[2]) for a,b in zip(xs,xs[1:])))
