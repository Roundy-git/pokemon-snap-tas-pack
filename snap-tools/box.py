import pickle,glob,sys,struct
def face(r): 
    f=[struct.unpack('>5f',r['ph'][0][0x24+24*i:0x38+24*i]) for i in range(5)] if r['ph'] else []
    f=[x[4] for x in f if 690<x[3]<800 and x[1]<-1800]; return f[0] if f else 0
def ok(r):
    if not r['shots']: return (0,0,0,0)
    s=r['shots'][0]; return (736<=s[4][2]<=752,1<=s[3]<=9,-2122.5<=s[2]<=-2111,face(r)>4.85)
if __name__=='__main__':
    for o in sys.argv[1:]:
        R=sum((pickle.load(open(f,'rb')) for f in glob.glob(f'/tmp/w/{o}_*.p')),[]); print(o,len(R),'all ok',sum(all(ok(r)) for r in R),'each',[sum(ok(r)[i] for r in R) for i in range(4)])
        for r in sorted(R,key=lambda r:r['q']['rel']):
            s=r['shots']; print('  rel %.0f apw %.0f ap %s'%(r['q']['rel'],r['q']['apw'],r['ap']),'OK' if all(ok(r)) else '--',(s[0][4][2],s[0][3],s[0][2],round(face(r),2)) if s else [e[1] for e in r['ev']])
