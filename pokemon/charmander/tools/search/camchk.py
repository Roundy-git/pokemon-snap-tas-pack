import subprocess,numpy as np
W,H=160,120
p=subprocess.run(['ffmpeg','-v','error','-ss','71','-t','53','-i','/tmp/r/Charmander6650.mp4','-vf','fps=30,scale=%d:%d,format=gray'%(W,H),'-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(p,'u1').reshape(-1,H,W)[:,10:80,:125].astype('f4'); w=np.hanning(70)[:,None]*np.hanning(125); S=[]
for a,b in zip(F,F[1:]):
    A=np.fft.fft2((a-a.mean())*w); B=np.fft.fft2((b-b.mean())*w); R=A*np.conj(B); R/=np.abs(R)+1e-6; c=np.fft.ifft2(R).real; y,x=np.unravel_index(c.argmax(),c.shape); S.append((int(x-125 if x>62 else x),int(y-70 if y>35 else y)))
S=np.array(S); d=np.abs(np.diff(S,axis=0)).max(1); print(len(F),'frames; jumps >6px:',[(round(float(71+i/30),1),S[i].tolist(),S[i+1].tolist()) for i in np.where(d>6)[0]][:20])
