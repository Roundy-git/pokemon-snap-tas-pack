from ns import *
T=[{},{},{4:(20,0)},{4:(0,20)},{4:(10,10),7:(15,-9)}]; out=[]; tag=sys.argv[1]
yp=lambda a:(math.atan2(a[1][0]-a[0][0],a[1][2]-a[0][2]),math.asin((a[1][1]-a[0][1])/20))
def done(k,r,a): out.append((yp(a),a,r)); return k+1<len(T)
NS(lambda k:T[k],done,st=f'near_{tag}.st')
y0,p0=out[1][0]; qx=(out[2][0][0]-y0)/20; qy=(out[3][0][1]-p0)/20
print(tag,'x',out[1][1][0],'t',out[1][1][2],'yaw0',y0,'p0',p0,'qx',qx,'qy',qy,'check',out[4][0][0]-y0-25*qx,out[4][0][1]-p0-1*qy,'px0',out[1][2])
pickle.dump(dict(tag=tag,E=out[1][1][0],y0=y0,p0=p0,qx=qx,qy=qy,px0=out[1][2]),open(f'/tmp/w/lin_{tag}.p','wb'))
