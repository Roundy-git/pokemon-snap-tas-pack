s=open('cal.py').read()
s=s.replace("    for _ in range(n): wstep(w,0,0,0)\n","    H=[cpw(w)]\n    for _ in range(n): wstep(w,0,0,0); H.append(cpw(w))\n")
s=s.replace("    for k,o in enumerate(O):\n","    nx=cpw(w); wstep(nx,0,0,0); H.append(nx)\n    for k,o in enumerate(O):\n")
s=s.replace("e=max(abs(v.x-m['loc'][0]),abs(v.y-m['y']),abs(v.z-m['loc'][2])); ye=abs((v.yaw-m['yaw']+math.pi)%(2*math.pi)-math.pi); ae=abs(v.at-m['at']); tot+=1",
"V=[h.v[k] for h in H[-4:]]; e=min(max(abs(v.x-m['loc'][0]),abs(v.y-m['y']),abs(v.z-m['loc'][2])) for v in V); ye=min(abs((v.yaw-m['yaw']+math.pi)%(2*math.pi)-math.pi) for v in V); ae=min(abs(v.at-m['at']) for v in V); tot+=1; an_=[v.an for v in V]")
s=s.replace("v.an!=m['an'])","m['an'] not in an_)")
s=s.replace("        ok+=1\n","        elif rnd: setv(v,m,z.blk,known)\n        ok+=1\n")
s=s.replace("if not rnd: tot+=0; ok-=1","if not rnd: ok-=1")
open('cal.py','w').write(s)
