import sys,pickle,glob; exec(open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0])
Q=[]
for f in glob.glob(PAT if 'PAT' in globals() else '/srv/v/wrfit2_*.p'): Q+=pickle.load(open(f,'rb'))
Q.sort(key=lambda q:-q[0]); S=Image.new('RGB',(1300,740)); w=Image.open('/tmp/wr.png').resize((420,315)); S.paste(w,(0,0)); col=[(255,120,90),(90,200,120),(90,130,255)]
def pic(o): 
    a=np.zeros((48,64,3),np.uint8)+40
    for k in range(3): a[o[k]]=col[k]
    return Image.fromarray(a).resize((420,315),0)
S.paste(pic(M),(430,0))
for i in range(4): s,m=build(Q[i][1]); o,r=masks(Q[i][1],s,m); S.paste(pic(o),((i%3)*430,325) if i<3 else (860,0))
S.save('/tmp/wrfit.png')
