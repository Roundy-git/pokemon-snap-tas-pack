import gzip,struct
r=gzip.open('/srv/sim/s/courses/river.ram.gz').read(); w=lambda a:struct.unpack('>I',r[a&0x7fffff:(a&0x7fffff)+4])[0]; f=lambda a:struct.unpack('>f',r[a&0x7fffff:(a&0x7fffff)+4])[0]
N={0x802E0A48:'idle',0x802E0AB8:'idl2',0x802E0B28:'idl3',0x802E0B98:'walk',0x802E0C98:'BALLHIT',0x802E0D44:'pest5',0x802E0DAC:'flee',0x802E0E7C:'runapple',0x802E0F9C:'eat',0x802E109C:'look',0x802E1094:'nop',0x802E171C:'dugout',0x802E1678:'bur_pest',0x802E11D4:'comeout',0x802E14F4:'p5'}
print('anims'); 
for i in range(10): a=0x802E46D0+20*i; print(i,'speed',f(a),[hex(w(a+4*k)) for k in range(1,5)])
for nm,a,b in (('idle graph',0x802E4838,0x802E48B8),('eat graph',0x802E48B8,0x802E4908),('look',0x802E4908,0x802E4938),('flee',0x802E4938,0x802E4978),('random',0x802E4978,0x802E49A0),('hidden',0x802E49A0,0x802E49E0),('49E0',0x802E49E0,0x802E4A10),('buried',0x802E4A10,0x802E4A40),('4A40',0x802E4A40,0x802E4A60),('4a60',0x802E4A60,0x802E4AA8),('init',0x802E4AA8,0x802E4B00)):
    print(nm)
    for q in range(a,b,16): print('  ',[N.get(w(q+4*k)) or (hex(w(q+4*k)) if k!=2 else round(f(q+4*k),2)) for k in range(4)],f(q+4))
