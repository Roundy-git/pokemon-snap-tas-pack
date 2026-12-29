import struct,difflib,capstone
exec(open('/root/w/cmp.py').read().split('import array')[0])
md=capstone.Cs(capstone.CS_ARCH_MIPS,capstone.CS_MODE_MIPS64+capstone.CS_MODE_BIG_ENDIAN)
def dis(b,o):
    r=[]
    for i in range(0,len(b),4):
        x=next(md.disasm(b[i:i+4],0),None); r.append(hex(o+i)+' '+(x.mnemonic+' '+x.op_str if x else b[i:i+4].hex()))
    return r
def go(n,s,e,off,pad=0x200):
    U=mask(u[s:e]); a=max(0,s+off-pad if False else s+off); Jx=mask(j[a:a+(e-s)+pad])
    sm=difflib.SequenceMatcher(None,U,Jx,False)
    print('=====',n)
    for t,i1,i2,j1,j2 in sm.get_opcodes():
        if t=='equal': continue
        if i1>=len(U)-1: continue
        print(t,'US',hex(s+4*i1),i2-i1,'JP',hex(a+4*j1),j2-j1)
        for l in dis(u[s+4*i1:s+4*min(i2,i1+14)],s+4*i1): print('   U',l)
        for l in dis(j[a+4*j1:a+4*min(j2,j1+14)],a+4*j1): print('   J',l)

go('grimer',0x642CC0,0x6438E0,0x650bf0-0x642CC0)
go('503C10',0x503C10,0x504770,0x5032b0-0x503C10)
go('ground',0x61E00,0x62600,0x614c0-0x61E00)
go('block',0x5F0A0,0x60860,0x5e760-0x5F0A0)
