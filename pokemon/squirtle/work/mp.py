from base import *
import numpy as np
# map of ground around block 1; c cart lat 1 path, S sandshrews
try: R1=np.load('road1.npy'); print(R1.shape)
except Exception as e: print(e)
from ss import *
bad={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
q=[int(x) for x in sys.argv[1:]] 
gr=__import__('base').gt
for z in range(200,2000,60):
    print('%5d '%z+''.join(next((c for c,(a,b) in dict(S=(684,1529),T=(1934,865),U=(2661,601)).items() if abs(a-x)<20 and abs(b-z)<30),'.' if gr(x,z,1)[0] not in bad else ('~' if gr(x,z,1)[0]==0x337fb2 else '#')) for x in range(0,3400,40)))
