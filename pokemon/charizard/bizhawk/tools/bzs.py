from odds import *
rf,out=sys.argv[1],sys.argv[2]; Lg,lg=pickle.load(open(rf,'rb')); J=[];K=[]
q=[l for l in Lg if l[8]=='83c0' and 35.5<l[9]<38 and l[4][0]<2000]; ns=int(sys.argv[3]) if len(sys.argv)>3 else 5
for l in q[::1]:
    e=np.array(l[4]); y0=np.arctan2(CZ[0]-e[0],CZ[2]-e[2]); d=np.hypot(CZ[0]-e[0],CZ[2]-e[2]); el=np.arctan2(CZ[1]-e[1],d)
    for row in np.arange(43.85,46.4,.06):
        for dy in np.linspace(-1.2,1.2,ns):
            pit=el-np.arctan((24-row)/24*np.tan(np.radians(15))); J.append(ph(e,y0+np.radians(dy),pit,l[9],0.0 if False else None)); K.append((l[0],l[9],row,np.degrees(y0)+dy,np.degrees(pit),*l[4]))
r=O.prun(J); S=np.array([o['score'] for o in r]); K=np.array(K); pickle.dump((K,S),open(out,'wb'))
for n in np.unique(K[:,0]): m=K[:,0]==n; print(int(n),K[m][0,1].round(2),'n',m.sum(),'4500:',(S[m]>=4500).sum(),'4480+ %.0f%%'%((S[m]>=4480).mean()*100),K[m&(S>=4500)][:6,2:5].round(3).tolist())
