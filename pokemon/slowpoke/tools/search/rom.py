import struct
R=open('/tmp/w/snap.z64','rb').read(); D=0x802D8800-0x6C05E0
w=lambda v:struct.unpack('>I',R[v-D:v-D+4])[0]
