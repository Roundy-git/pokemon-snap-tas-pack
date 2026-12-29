"""root: builds /srv/bz/fast from /srv/bz/app = BizHawk that only draws the few screen pixels the game itself reads."""
import re,shutil,os,subprocess
A,F,H='/srv/bz/app','/srv/bz/fast',os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(A+'/config.ini'): shutil.copy(H+'/config.ini',A+'/config.ini')
shutil.rmtree(F,ignore_errors=True); shutil.copytree(A,F,symlinks=True)
for k in('recompiler','interpreter'): shutil.copy(f'{H}/ares64_{k}.wbx.zst',F+'/dll/')
# accept savestates made by the normal core (they carry its checksum)
p=F+'/dll/libwaterboxhost.so'; d=bytearray(open(p,'rb').read()); s=bytes.fromhex('85c07432488d05e6140100'); assert d.count(s)==1; d[d.find(s)+2]=0xeb; open(p,'wb').write(d)
p=F+'/config.ini'; s=open(p,encoding='utf-8-sig').read()
for k,v in {'DispSpeedupFeatures':'0','SoundEnabled':'false','Unthrottled':'true','ClockThrottle':'false','DispMethod':'1','DisplayMessages':'false'}.items():
    s,n=re.subn(r'("%s": )[^,\n]*'%k,r'\g<1>'+v,s,count=1); assert n==1,k
s=re.sub(r'("Rewind": \{[^}]*?"Enabled": )true',r'\1false',s,count=1); open(p,'w').write(s)
