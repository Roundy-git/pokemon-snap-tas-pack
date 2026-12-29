from oracle import *
import numpy as np
from PIL import Image
d=pickle.load(open(sys.argv[1],'rb'));r=prun(d['photos'],True)
print(type(r[0]),[ (type(x),len(x) if hasattr(x,'__len__') else x) for x in (r[0] if isinstance(r[0],tuple) else [r[0]])]); pickle.dump(r,open('/tmp/w/dmp.p','wb'))
