import sys; sys.path[:0]=['/mnt/project-files/pokemon/poliwag/tools','/mnt/project-files/bizhawk']
from rl import *
KEY=['DU','DD','DL','DR','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
def inputs():
    out=[]
    for l in open('/tmp/cl/orig/Input Log.txt',encoding='utf-8-sig'):
        if l.startswith('|'):
            a=l.strip().split('|')[2]; x,y,b=a.split(','); out.append((' '.join(k for k,c in zip(KEY,b) if c!='.'),int(x),int(y)))
    return out
