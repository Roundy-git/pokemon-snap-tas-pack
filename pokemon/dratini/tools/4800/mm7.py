from mm3 import *
if __name__=='__main__':
    P=mp.Pool(4)
    for sh in(1,2.65,4):
      R={}
      J=[(T,sh,x,z) for T in range(7732,7737) for x in range(-5258,-5243,2) for z in range(-390,-371,3)]
      for a,r in P.map(job,J,chunksize=4): R.setdefault(a[2:],[]).append((int(r[0]),a[0]))
      print(sh,'x',list(range(-5258,-5243,2)))
      for z in range(-390,-371,3): print(z,[ '%d@%d'%max(R[x,z]) for x in range(-5258,-5243,2)])
