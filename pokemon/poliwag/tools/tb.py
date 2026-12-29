import pickle,struct
L,ram=pickle.load(open('tr.p','rb')); R=ram[960]
w=lambda a:struct.unpack('>I',R[a&0x7fffff:(a&0x7fffff)+4])[0]; f=lambda a:struct.unpack('>f',R[a&0x7fffff:(a&0x7fffff)+4])[0]
print('table',[(R[(0x2E2908+8*i)],hex(w(0x802E2908+8*i+4))) for i in range(4)])
for a in range(0x802E3340,0x802E3680,16): print(hex(a),*[('%08x'%w(a+4*i)) for i in range(4)],'%.2f %.2f'%(f(a+8),f(a+12)))
