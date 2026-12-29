import zipfile
N=['','','','','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
def inputs(p):
    L=[l for l in zipfile.ZipFile(p).read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
    o=[]
    for l in L:
        x,y,b=l.split('|')[2].split(','); o.append((' '.join(n for n,c in zip(N,b) if c!='.' and n),int(x),int(y)))
    return o
