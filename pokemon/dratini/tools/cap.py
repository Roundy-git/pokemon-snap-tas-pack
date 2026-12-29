import re
s=open('q8.py').read()
s=s.replace("e.load(f); e.step()","e.load(f); n0=len(e.log); e.step()").replace("range(6,11)","(9,)")
s=s.replace("e.save(sv)","e.save(sv); pickle.dump(e.log[n0:],open('hlog_%s.p'%sys.argv[3+k],'wb'))",1)
exec(compile(s,'q8x','exec'))
