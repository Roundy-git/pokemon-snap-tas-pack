from po import *
HW=None
def wide():
    global HW
    if not os.path.exists('/tmp/w/hgw.npy'):
        H=np.full((400,400),-999,'f4')
        for j in range(400):
            for i in range(400):
                g=gmap.ground(1700+4*i,1190+4*j)
                if g and g[1] not in BAD: H[j,i]=g[0]
        np.save('/tmp/w/hgw.npy',H)
    HW=np.load('/tmp/w/hgw.npy'); L.setg(HW.ctypes.data_as(fp),1700,1190,4)
    return HW
