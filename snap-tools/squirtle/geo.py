from sqm import *; import pickle,collections
exec(open('/mnt/project-files/snap-tools/squirtle/q.py').read().split("for a in (0x40dfe4")[0].replace("exec(open('/tmp/o.py')","exec(open('/mnt/project-files/snap-tools/squirtle/o.py')").replace("sys.path.insert(0,'/tmp')","")) if 0 else None
L=pickle.load(open('/tmp/w/sq0.p','rb')); L=[S for S in L if S['f']>=700]
off=0;prev=None;C=[];T={}
for S in L:
    z=S['eye'][2]
    if prev and z+off<prev-1000: off+=4000
    prev=z+off; C.append((S['f'],S['eye'][0],S['eye'][1],prev))
    for q in S['p']:
        if q['flags']==0: T.setdefault(hex(q['obj'])[-4:],{})[S['f']]=(q['P'][0],q['P'][1],q['P'][2]+off)
def region(l):
    if l[3] in BAD: return None
    x,z=l[0]/100,l[2]/100
    return ('rock' if l[3]=='7f6633' else 'bank')+('L' if x>-11+ (0) and z<46 and x>-10 else 'F')
def main():
  for o,t in T.items():
    H=collections.defaultdict(list)
    for f,p in list(t.items())[::5]:
        for c in C[::8]:
            d=math.hypot(p[0]-c[1],p[2]-c[3])
            if not 200<d<1900: continue
            l=launch(*p,math.atan2(p[0]-c[1],p[2]-c[3])); r=region(l)
            if r: H[r].append((f-min(t),c[0],c[0]-f,round(d),[round(l[0]),round(l[2])]))
    print(o,{k:len(v) for k,v in H.items()},'spawn f',min(t))
    for k in('bankL','rockL'):
        v=H[k]
        if v: print('  ',k,'sqtime',min(x[0] for x in v),max(x[0] for x in v),'cart phase f',min(x[1] for x in v),max(x[1] for x in v),'cart lead',min(x[2] for x in v),max(x[2] for x in v),'min |lead|',sorted(v,key=lambda x:abs(x[2]))[:3])
if __name__=='__main__': main()
