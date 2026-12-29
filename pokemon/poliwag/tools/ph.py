from lib import *; import sv
AI={'a0':0,'a1':1,'a2':2}
def yp(c): A,E=c['at'],c['eye']; return math.atan2(A[0]-E[0],A[2]-E[2]),math.asin(max(-1,min(1,(A[1]-E[1])/20)))
def ml(e):
    m=mons(e); return [(AI[AN[m[b]['anim']]],m[b]['at'],m[b]['x'],m[b]['y'],m[b]['z'],m[b]['yaw']) for b in (0,4,5,6)]
if __name__=='__main__':
  nm=sys.argv[1]; offs=eval(sys.argv[2]); TZ=int(sys.argv[3]); y0,p0=eval(sys.argv[4]); tag=sys.argv[5]
  e=open_('ph'+tag); t0=time.time()
  for o in offs:   # o = (first,last) steps with no R
      e.load(W+nm+'.State'); L=[]; px=py=0; best=(0,); S=[]
      def st(*a): e.step(*a); L.append(a)
      while T(e)<1537:
          t=T(e); r='' if o[0]<=t<o[1] else ' R'
          if t<TZ: st(r.strip())
          elif t<TZ+9: st('Z'+r)
          else:
              y,p=yp(cart(e)); ex=-((y0-y+math.pi)%(2*math.pi)-math.pi)/.0003125; ey=(p0-p)/.0001875
              x=max(-70,min(70,ex*.5)); v=max(-70,min(70,ey*.5)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
              st('Z'+r,int(x) if abs(x)>=7 else 0,int(v) if abs(v)>=7 else 0)
          if T(e)>=1532 and T(e)%2==0 and (not S or S[-1][0]!=T(e)):
              c=cart(e)
              try: m=ml(e)
              except Exception as x: print('x',repr(x)); continue
              S.append((T(e),c,m)); b=sv.opt(c['eye'],m,w=.16,n=3); print(tag,o,T(e),'p %.4f lat %.3f eye'%(c['p'],c['lat']),[round(v,1) for v in c['eye']],'aim %.3f %.3f'%yp(c),'at',[round(a[1],1) for a in m],'best',round(b[0]),[round(v,3) for v in b[1:3]],b[3],round(time.time()-t0),flush=True)
      pickle.dump((L,S),open('ph_%s_%d.p'%(tag,o[0]),'wb'))
      print([ (a,round(b[5],2)) for a,b in zip('MABC',S[0][2])], S[0][2][0][:5])
  e.close()
