from rng import *
e=Biz('rt'); e.step(); e.load('/srv/bz/w/n1100.State'); e.step(); 
def run(seq,n=60):
    e.load('/srv/bz/w/n1100.State'); e.step(); s=e.w(SEED); D=[]; p0=e.rf(0x80366BA4)
    for i in range(n):
        e.step(*(seq(i))); s2=e.w(SEED); D.append(draws(s,s2)); s=s2
    return D,e.rf(0x80366BA4)-p0,e.w(0x80040CF4)
print('none',run(lambda i:('',)))
print('R1',run(lambda i:('R',) if i==5 else ('',)))
print('R2',run(lambda i:('R',) if 5<=i<7 else ('',)))
print('R5',run(lambda i:('R',) if 5<=i<10 else ('',)))
print('C',run(lambda i:('C_Left',) if 5<=i<8 else ('',)))
print('Cup',run(lambda i:('C_Up',) if 5<=i<8 else ('',)))
print('Z',run(lambda i:('Z',) if 5<=i<30 else ('',)))
print('ZA',run(lambda i:('Z A' if i==25 else 'Z',) if 5<=i<40 else ('',)))
print('A apple',run(lambda i:('A',) if 5<=i<8 else ('',),100))
print('B ball',run(lambda i:('B',) if 5<=i<8 else ('',),140))
print('fl',run(lambda i:('C_Down',) if 5<=i<8 else ('',),100))
e.close()
