from s1 import *
import numpy as np
E=struct.unpack('>3f',base[8:20]); at=struct.unpack('>3f',base[20:32]); f=np.array(at)-E; f/=np.linalg.norm(f)
r=np.cross(f,(0,1,0)); r/=np.linalg.norm(r); u=np.cross(r,f)
P=np.array(getpk(base,0)[1:4])+(0,66,0)-E; z=P@f; print('roundy px',32+fl*(P@r)/z,24-fl*(P@u)/z)
