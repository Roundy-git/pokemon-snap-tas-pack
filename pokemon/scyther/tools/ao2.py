import io,contextlib,sys
b=io.StringIO()
with contextlib.redirect_stdout(b): exec(open('/tmp/sy/aimopt.py').read().split("g=[(i,j)")[0])
print(b.getvalue().strip())
g=np.array([(i,j) for i in np.arange(-.05,.051,.004) for j in np.arange(-.12,.07,.004)]); s,o=E(b0+g)
i=np.argsort(-s*10000-o[:,3]); print(np.unique(s[s>=4540],return_counts=True)); print([(round(float(g[j][0]),3),round(float(g[j][1]),3),int(s[j]),int(o[j,3])) for j in i[:14]])
