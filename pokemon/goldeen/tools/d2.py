import struct
R=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
B=0x802C5C20;S=0x79F1B0
W=lambda a:struct.unpack('>I',R[a-B+S:a-B+S+4])[0]
def tab(n,a,k):
    print(n,[(hex(W(a+16*i)),hex(W(a+16*i+4)),hex(W(a+16*i+8)),hex(W(a+16*i+12))) for i in range(k)])
tab('5E28',0x802EC898,2);tab('5E48',0x802EC8B8,2);tab('5E74',0x802EC8E4,3)
T=[0x802D2980,0x802CA270,0x802CA2BC,0x802CA2F4,0x802CA32C,0x802CA364,0x802D1200,0x802D129C,0x802D12D4,0x802D130C,0x802D1344,0x802D1454,0x802D22A0,0x802D2230,0x802D22D4,0x802D230C,0x802D2344,0x802D237C,0x802C5E68,0x802C5F70,0x802C606C,0x802C6168,0x802D30C0,0x802EC870]
end=0x7F9000
ws=struct.unpack('>%dI'%((end-S)//4),R[S:end])
for t in T:
    r=[]
    for i,w in enumerate(ws):
        a=B+4*i
        if w==t: r.append('data '+hex(a))
        if w==(0x0C000000|((t>>2)&0x3ffffff)): r.append('jal '+hex(a))
        if (w&0xffff)==(t&0xffff) and (w>>26) in(9,0x23,0x2b) :
            hi=(t+0x8000)>>16; rs=(w>>21)&31
            for j in range(i-1,max(0,i-14),-1):
                if ws[j]>>26==0xf and ((ws[j]>>16)&31)==rs:
                    if ws[j]&0xffff==hi: r.append('code '+hex(a)+(' W' if w>>26==0x2b else ''))
                    break
    print(hex(t),r)
