from g import *; from fs import *
k=int(sys.argv[1]); mode=sys.argv[2]; e=Biz('c%d'%k)
for _ in range(10): e.step()
S0=find(); t0=time.time()
def wu(a,v): e.ev('memory.write_u32_be(%d,%d)'%(a&0x7fffff,v))
def run(tag,inp):
    e.load('/srv/bz/w/v6L.State'); e.step(); prev=None; thr=None; it=[]; hist=[]
    for i,(b,x,y) in enumerate(inp):
        if thr and not prev: wu(0x80040F40,S0)
        e.step(b,x,y)
        if b in('A','B','A R') and thr is None: thr=full(e)
        if thr and i%2==0 or prev:
            S=full(e); hist.append((S['T'],S['seed']))
            d=[q for q in S['dr'] if abs(q[2][0]+5568.9)>1]
            if d and prev is None: prev=(i,S,d); n0=len(hist)
            if prev and i>prev[0]+4: break
    if thr: print(k,tag,'throw T%d p%.4f v%s eye%s'%(thr['T'],thr['p'],[round(q,3) for q in thr['v']],[round(q) for q in thr['eye']]),'land',prev and (prev[1]['T']-thr['T'],round(prev[1]['p'],4),prev[2][0][1:4], 'cartd %.0f range %.0f'%(math.dist(prev[1]['eye'],prev[2][0][2]),math.dist(thr['eye'][::2],prev[2][0][2][::2]))),[ (t,hex(s)) for t,s in hist[-6:]],flush=True)
if mode=='f': TR=[('f%d_%d'%(tc,sy),P((tc,),(16,'',0,sy),(4,),(3,'A'),(170,))) for tc in(2,30,60) for sy in(0,40,80,-40)]
else: TR=[('s%d_%d_%d'%(tc,sx,sy),P((tc,),(30,'',sx,sy),(4,),(3,'A'),(170,))) for tc in(30,60,90) for sx in(-60,60) for sy in(0,30)]
for t in TR[k::3]:
    run(*t)
    if time.time()-t0>80: break
e.close()
