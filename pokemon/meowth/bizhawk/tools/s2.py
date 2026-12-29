from mk import *
r=pickle.load(open('/tmp/w/sw1_2.p','rb'))[1]; I=full(r)+[('',0,0)]*30
Zf=next(f for f in range(1700,len(I)) if all('Z' in I[f+j][0].split() for j in range(6)))
for f in range(1700,Zf):
    if 'Z' in I[f][0]: print('stray Z removed at',f); I[f]=('',)+I[f][1:]; A=next(f for f in range(Zf,len(I)) if 'A' in I[f][0].split()); S=Zf-14
print(Zf,A,S,len(I),[(I[f]) for f in range(S-6,Zf+2)])
def pulse(p):
    J=[I[f] for f in range(S,A+14)]
    for f,x,y in p: J[f-S]=(J[f-S][0],x,y)
    return J
E=lambda p:struct.unpack('>6f',p[8:32])
if __name__=='__main__':
    tr.make_bk2('/srv/bz/w/m2.bk2',I); __import__('os').system('chown ubuntu /srv/bz/w/m2.bk2')
    T={'base':pulse([])}
    for x in (8,12,16,20,24,28,-8,-12,-16,-20): 
        for d in(3,6): T[f'x{x}_d{d}']=pulse([(f,x,0) for f in range(Zf-d,Zf-d+3)])
    ph,lg=tr.run('/srv/bz/w/m2.State',S,T,'s2',make=S,t=150,movie='/srv/bz/w/m2.bk2')
    b0=tr.view(E(ph['base'])); print(ph['base'][:len(r['ph'][0])]==r['ph'][0])
    for k in T:
        if k in ph: v=tr.view(E(ph[k])); print(k,'%.3f %.3f'%((v[0]-b0[0])/-.0003125,(v[1]-b0[1])/.0001875),E(ph[k])[:3]==E(ph['base'])[:3])
    pickle.dump(ph,open('/tmp/bk/s2.p','wb'))
