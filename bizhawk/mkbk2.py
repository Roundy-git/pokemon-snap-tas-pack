"""new bk2 = NewSnorlax4060.bk2 (same header, sync settings, savestate) with a new input log. log: list of lines"""
import zipfile
import os; SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'NewSnorlax4060.bk2') if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'NewSnorlax4060.bk2')) else '/mnt/project-files/bizhawk/NewSnorlax4060.bk2'
def lines(): return [l for l in zipfile.ZipFile(SRC).read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
KEYS=['U','D','L','R','S','Z','B','A','u','d','l','r','l_sh','r_sh']
def line(btn='',x=0,y=0):
    s=''.join(c if k in btn.split() else '.' for k,c in zip(('DU','DD','DL','DR','Start','Z','B','A','CU','CD','CL','CR','L','R'),'UDLRSZBAudlrlr'))
    return '|..|%5d,%5d,%s|'%(x,y,s)
def write(dst,log,author=None):
    a=zipfile.ZipFile(SRC); o=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
    for n in a.namelist():
        d=a.read(n)
        if n=='Input Log.txt':
            t=d.decode('utf-8-sig'); nl='\r\n' if '\r\n' in t else '\n'; h=[l for l in t.splitlines() if not l.startswith('|')]
            i=next(i for i,l in enumerate(h) if l.startswith('LogKey'))+1; d=nl.join(h[:i]+log+h[i:]+['']).encode()
        if n=='Header.txt' and author: d=b''.join(b'Author '+author.encode()+l[len(l.rstrip(b'\r\n')):] if l.startswith(b'Author') else l for l in d.splitlines(True))
        o.writestr(n,d)
    o.close()
if __name__=='__main__':
    L=lines(); write('/tmp/same.bk2',L); a=zipfile.ZipFile('/tmp/same.bk2').read('Input Log.txt'); b=zipfile.ZipFile(SRC).read('Input Log.txt'); print(a==b,len(a),len(b)); print(line('Z A',-82,5)); print(L[1131],L[474],L[1568],sep='\n')
