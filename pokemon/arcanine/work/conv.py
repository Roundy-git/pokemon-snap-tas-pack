import zipfile,sys
s,d=sys.argv[1:3]; a=zipfile.ZipFile(s); o=zipfile.ZipFile(d,'w',zipfile.ZIP_DEFLATED)
for n in a.namelist():
    b=a.read(n)
    if n=='Header.txt': b=b.replace(b'v2.0.0',b'v2.0').replace(b'emuVersion Version 2.11',b'emuVersion Version 2.10')
    if n=='BizVersion.txt': b=b.replace(b'2.11',b'2.10')
    if n=='BizState 1.0': b=b.replace(b'3',b'2')
    if n=='Core.bin.zst': n='Core.bin'
    o.writestr(n,b)
o.close()
