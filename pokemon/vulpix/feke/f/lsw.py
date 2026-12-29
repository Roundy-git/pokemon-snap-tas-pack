from an import *
import glob
for f in sorted(glob.glob('w_*.wb')+glob.glob('/tmp/L*_s*.wb')+glob.glob('/mnt/project-files/pokemon/vulpix/states/*.wb')+glob.glob('st/[A-Z]*[0-9].p')+glob.glob('st/N*.p')+glob.glob('w_*.p')):
    try: w=ldw(f)
    except Exception as e: print(f,'x',str(e)[:40]); continue
    print(f,'step',w.step,'q %.3f'%q(w),[(SN[v.st],round(v.x),round(v.z),round(v.pd)) for v in w.v])
