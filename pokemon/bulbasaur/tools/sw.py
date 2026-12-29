from shot import *
i=sys.argv[1]; P0="L 12 R L R L R L R L R L R"; g=P('sw'+i)
for tag in sys.argv[2:]:
    fl=pickle.load(open('fl_%s.p'%tag,'rb')) if os.path.exists('fl_%s.p'%tag) else None
    for y,p in ((-1.752,.2422),):
        b,er,q,Ts,k=shoot(g,tag,P0,2590,y,p,2628,None); s=oracle.prun([b],n=1)[0]['score']; t=tune(b,w=.03,rounds=3)
        print(tag,Ts,'T0',fl and fl[3],'q%.4f'%q[0],np.round(rec_view(b)[1:],4),s,'tuned',t[0],np.round(t[1],4),recs(b)[0][1],recs(b)[1][1],flush=True)
g.e.close()
