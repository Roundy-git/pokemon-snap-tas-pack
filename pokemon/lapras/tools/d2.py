exec(open('/srv/lp/dump.py').read().split("a=0x802CBEE4")[0])
for x in range(0x802CCDE8,0x802CCF78,20): pass
print([ (hex(x),f(x),f(x+4),hex(w(x+8)),hex(w(x+16))) for x in (0x802CCE08,0x802CCDE8)])
for x in range(0x802CCDA4,0x802CCEB0,4): print(hex(x),hex(w(x)),f(x))
