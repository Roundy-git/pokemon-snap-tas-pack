def s1(s): return (s*0x343FD+0x269EC3)&0xffffffff
def rolls(s,n):
    r=[]
    for _ in range(n): s=s1(s); r.append(s>>16)
    return r,s
def find(yr=None,start=1):
    s=start
    while True:
        r,_=rolls(s,3)
        if 10<=r[0]*100//65536<20 and r[1]*100//65536<20 and (yr is None or yr[0]<=r[2]*360//65536<yr[1]): return s
        s=s1(s)
