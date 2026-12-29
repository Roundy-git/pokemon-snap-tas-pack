RM=8
def push(x,y,n):
    m=max(abs(x),abs(y)); o=[]
    for i in range(n): k=min(1,(i+1)*RM/max(m,1),(n-i)*RM/max(m,1)); o.append((int(round(x*k)),int(round(y*k))))
    return o
def seq(p,T):
    w0,x1,y1,n1,gp,x2,y2,n2,zq=p; S=[(0,0,0)]*w0+[(0,*q) for q in push(x1,y1,n1)]+[(0,0,0)]*gp; Z=[(0x2000,0,0)]*zq+[(0x2000,*q) for q in push(x2,y2,n2)]; r=T-len(S)-len(Z)
    if r<2 or len(Z)+r<15: return None
    return S+Z+[(0x2000,0,0)]*r
