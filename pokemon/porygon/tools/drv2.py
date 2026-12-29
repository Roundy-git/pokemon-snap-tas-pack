def right(yw,T=None):
    "wait cheaply until about tick T, then be settled facing right (view yaw near yw)"
    settle()
    while T and T-tk()>40: hold(min(100,T-tk()-20))
    for k in range(5):
        if abs(wr(view()[0]-yw))<.45: return
        turns('C_Right',1); settle()
def thr(tx,tz,rs,rtol,at,mt=120):
    "aim+throw without changing facing"
    c=CD.t; CD.t=max(c,at-46); th(tx,tz,'A',20,mt=mt,rs=rs,rtol=rtol)
def fin(src,T0,Y,PT,lead=31,extra=0,Ts=(-4,-2,0,2,4,6,8),out='phr.p',s='k'):
    ld(src); settle(); right(-1.0); Tz=T0-lead
    while Tz-tk()>=34+extra: turns('C_Left',1); turns('C_Right',1)
    print('R',tk(),P(),'drift',Tz-tk())
    while tk()<Tz: stp()
    sv(s+'3'); print('Z',tk(),P()); zaim(Y,PT,lead-9,pr=0); sv(s+'4'); print(pk())
    shots(s+'4',[T0+t for t in Ts],Y,PT,out)
def fin2(src,T0,Y,PT,lead=31,d=0,Ts=(-4,-2,0,2,4,6),out='phr.p',s='k'):
    "hold as late as possible, end facing right at T0-lead-d, drift d, zoom and shoot"
    ld(src); settle(); Tz=T0-lead; E=Tz-d; best=None
    while E-tk()>75: hold(40)
    sv(s+"2"); print("h",tk(),P(),E)
    for A,B in(('C_Right','C_Left'),('C_Left','C_Right')):
        for k in (0,1):
          for n in range(max(2,E-tk()-42),E-tk()-8,3):
            ld(s+'2'); 
            if k: turns('C_Left',1); 
            for j in range(n-17*k): stp(A if j%2==0 else B)
            settle()
            if abs(wr(view()[0]+1.0))<.45 and tk()<=E and (best is None or tk()>best[0]): best=(tk(),P()); sv(s+'3')
    ld(s+'3'); print('R',best,'Tz',Tz)
    while tk()<Tz: stp()
    sv(s+'3'); print('Z',tk(),P()); zaim(Y,PT,lead-9,pr=0); sv(s+'4')
    shots(s+'4',[T0+t for t in Ts],Y,PT,out)
def fin3(src,T0,Y,PT,lead=31,idle=0,Ts=(-4,-2,0,2,4,6),out='phr.p',s='k',mode='B'):
    "exact: sequence of 17-tick turns that ends facing right at T0-lead; idle ticks spent in facing mode (R right, B back)"
    ld(src); settle(); Tz=T0-lead; N=(Tz-tk())//34*2; sp=Tz-tk()-17*N; print('start',tk(),P(),'turns',N,'spare',sp)
    # from right: C_Right -> back, C_Left -> right
    for j in range(N):
        turns('C_Right' if j%2==0 else 'C_Left',1)
        if mode=='B' and j==N-2: run(max(0,sp-3))
    print('R',tk(),P())
    while tk()<Tz: stp()
    sv(s+'3'); print('Z',tk(),P()); zaim(Y,PT,lead-9,pr=0); sv(s+'4')
    shots(s+'4',[T0+t for t in Ts],Y,PT,out)
def fin4(src,T0,Y,PT,lead=38,N=None,A='C_Right',Ts=(-4,-2,0,2,4),out='phr.p',s='k',pre=0):
    ld(src); settle(); Tz=T0-lead; N=N or (Tz-tk())//34*2; print('start',tk(),P(),'turns',N,'spare',Tz-tk()-17*N)
    B='C_Left' if A=='C_Right' else 'C_Right'; run(pre)
    for j in range(17*N-15): stp(A if j%2==0 else B)
    print('H',tk(),P()); settle(); print('R',tk(),P())
    while tk()<Tz: stp()
    sv(s+'3'); print('Z',tk(),P()); zaim(Y,PT,lead-9,pr=0); sv(s+'4')
    shots(s+'4',[T0+t for t in Ts],Y,PT,out)
def fin5(src,T0,Y,PT,lead=36,N=9,Ts=(-4,-2,0,2),out='phr.p',s='k',back=18):
    ld(src); settle(); Tz=T0-lead
    for j in range(17*N-15): stp('C_Right' if j%2==0 else 'C_Left')
    settle(); print('back',tk(),P())
    while tk()<Tz-back: stp()
    stp('C_Left')
    while abs(wr(view()[0]+1.02))>.02 and tk()<Tz+6: stp()
    sv(s+'3'); print('Z',tk(),P(),Tz); zaim(Y,PT,T0-6-tk(),pr=0); sv(s+'4')
    shots(s+'4',[T0+t for t in Ts],Y,PT,out)
