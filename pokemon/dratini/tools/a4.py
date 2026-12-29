from g import *
k=int(sys.argv[1]); e=Biz('m%d'%k)
for _ in range(10): e.step()
def run(tag,inp):
    e.load('/srv/bz/w/v6L.State'); L=play(e,inp,2); 
    print(k,tag,[(S['T'],round(S['p'],4),round(S['v'][0],3),round(S['v'][1],3),[round(x) for x in S['eye'][::2]]) for S in L[::6]],flush=True)
TR=[('fwd',P((250,))),('right',P((60,),(3,'C_Right'),(190,))),('stickL',P((60,),(60,'',40,0),(60,))),('stickR',P((60,),(60,'',-40,0),(60,))),('stickL20',P((60,),(60,'',20,0),(60,))),('sideL',P((40,),(3,'C_Right'),(25,),(60,'',40,0),(60,))),('zoom',P((60,),(3,'C_Right'),(30,),(100,'Z')))]
for t in TR[k::3]: run(*t)
e.close()
