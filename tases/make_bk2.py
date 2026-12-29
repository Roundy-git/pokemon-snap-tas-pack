"""Rebuild the finished TASes: python3 make_bk2.py [outdir] [name part]
A BK2 is a starting savestate plus an input log and a header, so only the last two are stored for each TAS.
Starting states: NewSnorlax4060.bk2 (by CoolHandMike and KM), and icy_start.Core.bin (by Icy) for the files named .icy."""
import zipfile,glob,os,sys
H=os.path.dirname(os.path.abspath(__file__)); SRC=H+'/../bizhawk/NewSnorlax4060.bk2'
out=sys.argv[1] if len(sys.argv)>1 else H+'/bk2'; want=sys.argv[2] if len(sys.argv)>2 else ''
os.makedirs(out,exist_ok=True); a=zipfile.ZipFile(SRC)
for f in sorted(glob.glob(H+'/*.inputs.txt')):
    n=os.path.basename(f)[:-len('.inputs.txt')]; icy=n.endswith('.icy'); n=n[:-4] if icy else n
    if want.lower() not in n.lower(): continue
    new={'Input Log.txt':open(f,'rb').read(),'Header.txt':open(f.replace('.inputs.','.header.'),'rb').read()}
    if icy: new['Core.bin']=open(H+'/icy_start.Core.bin','rb').read()
    with zipfile.ZipFile(out+'/'+n+'.bk2','w',zipfile.ZIP_DEFLATED) as o:
        for k in a.namelist(): o.writestr(k,new.get(k) or a.read(k))
    print(n)
