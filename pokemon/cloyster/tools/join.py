import pickle,sys,os
sys.path[:0]=['/mnt/project-files/bizhawk']; import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
def chain(n):
    o=[]; seg=[]
    while True:
        p='st/%s.p'%n
        if not os.path.exists(p): break
        x=pickle.load(open(p,'rb')); seg.append((n,x[1],len(x[0]))); o=list(x[0])+o; n=x[1]
    return n,o,seg
if __name__=='__main__':
    r,o,seg=chain('OAK3'); print('root',r,len(o),seg)
