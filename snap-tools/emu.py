import ctypes as C, os, sys, numpy as np, struct, glob
E='/tmp/w/emu/'
CB=C.CFUNCTYPE(None,C.c_void_p,C.c_int,C.c_char_p); SCB=C.CFUNCTYPE(None,C.c_void_p,C.c_int,C.c_int); FCB=C.CFUNCTYPE(None,C.c_uint)
class Emu:
    def __init__(s,rom,tag='a',quiet=True,video=True):
        s.R=E+'run_'+tag+'/'
        for d in('save','state','shot','cfg'): os.makedirs(s.R+d,exist_ok=True)
        s.core=C.CDLL(E+'mupen64plus-core/projects/unix/libmupen64plus.so.2',mode=C.RTLD_GLOBAL)
        s.log=CB(lambda c,l,m: (None if (quiet and l>2) else print('LOG',l,m.decode(errors='replace'),flush=True)))
        s.scb=SCB(lambda c,p,v: s.onstate(p,v)); s.st={}
        r=s.core.CoreStartup(0x20001,(s.R+'cfg').encode(),(E+'run/data').encode(),None,s.log,None,s.scb); assert r==0,r
        s.h=C.c_void_p()
        def sec(n): h=C.c_void_p(); assert s.core.ConfigOpenSection(n,C.byref(h))==0; return h
        def setv(h,n,t,v):
            v=C.c_int(v) if t in(1,3) else v
            r=s.core.ConfigSetParameter(h,n,t,C.byref(v) if t in(1,3) else C.c_char_p(v)); assert r==0,(n,r)
        c=sec(b'Core'); setv(c,b'SaveSRAMPath',4,(s.R+'save/').encode()); setv(c,b'SaveStatePath',4,(s.R+'state/').encode()); setv(c,b'ScreenshotPath',4,(s.R+'shot/').encode()); setv(c,b'R4300Emulator',1,2); setv(c,b'SaveFilenameFormat',1,0); setv(c,b'OnScreenDisplay',3,0)
        d=open(rom,'rb').read(); assert s.core.CoreDoCommand(1,len(d),d)==0
        def plug(p,t):
            l=C.CDLL(p); r=l.PluginStartup(C.c_void_p(s.core._handle),None,s.log); assert r==0,r
            r=s.core.CoreAttachPlugin(t,C.c_void_p(l._handle)); assert r==0,(p,r); return l
        s.v=plug(E+('arp2' if os.environ.get('ARP_SKIP') else 'angrylion-rdp-plus')+'/b/mupen64plus-video-angrylion-plus.so',2)
        s.core.CoreAttachPlugin(3,None)
        s.i=plug(E+'inp.so',4); s.btn=C.c_uint.in_dll(s.i,'g_buttons')
        s.r=plug(E+'mupen64plus-rsp-cxd4/projects/unix/mupen64plus-rsp-cxd4-sse2.so',1)
        s.core.DebugMemGetPointer.restype=C.c_void_p
        s.f=0; s.mem=None
    def onstate(s,p,v): s.st[p]=v
    def run(s,cb):
        def f(i):
            try:
                if s.mem is None:
                    p=s.core.DebugMemGetPointer(1); s.mem=np.ctypeslib.as_array(C.cast(p,C.POINTER(C.c_uint32)),(0x200000,))
                s.f+=1; s.f in(2,4) and s.setspeed(); cb(s)
            except BaseException as e:
                import traceback; traceback.print_exc(); s.stop()
        s.fcb=FCB(f); s.core.CoreDoCommand(15,0,s.fcb); s.setspeed(); r=s.core.CoreDoCommand(5,0,None); print('exec',r)
    def setspeed(s):
        s.core.CoreDoCommand(9,1,C.byref(C.c_int(0))) if False else None
        v=C.c_int(0); s.core.CoreDoCommand(17,5,C.byref(v)) # speed limiter off (param 5)
    def stop(s): s.core.CoreDoCommand(6,0,None)
    def save(s,n): s.core.CoreDoCommand(11,1,(s.R+'state/'+n).encode())
    def load(s,n): s.core.CoreDoCommand(10,0,(s.R+'state/'+n).encode())
    # memory
    def w(s,a): return int(s.mem[(a&0x7fffff)>>2])
    def ww(s,a,v): s.mem[(a&0x7fffff)>>2]=v&0xffffffff
    def rd(s,a,n): 
        a&=0x7fffff; a0=a&~3; return s.mem[a0>>2:(a+n+3)>>2].astype('>u4').tobytes()[a-a0:a-a0+n]
    def wr(s,a,b): s.mem[(a&0x7fffff)>>2:((a&0x7fffff)+len(b))>>2]=np.frombuffer(b,'>u4')
    def rf(s,a): return struct.unpack('>f',s.rd(a,4))[0]
    def shot(s,fn):
        from PIL import Image
        org=s.w(0xA4400004) if 0 else None
        w=C.c_int();h=C.c_int(); s.v.ReadScreen2(None,C.byref(w),C.byref(h),0)
        b=(C.c_ubyte*(w.value*h.value*3))(); s.v.ReadScreen2(b,C.byref(w),C.byref(h),0)
        Image.frombytes('RGB',(w.value,h.value),bytes(b)).transpose(1).save(fn)

    def rec(s,fn):
        import subprocess
        w=C.c_int();h=C.c_int(); s.v.ReadScreen2(None,C.byref(w),C.byref(h),0); n=(w.value,h.value)
        if n[0]<=0: return
        if not hasattr(s,'_r'): s._n=n; s._r=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%n,'-r','30','-i','-','-vf','vflip','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',fn],stdin=subprocess.PIPE)
        if n!=s._n: return
        b=(C.c_ubyte*(n[0]*n[1]*3))(); s.v.ReadScreen2(b,C.byref(w),C.byref(h),0); s._r.stdin.write(bytes(b)); s.nr=getattr(s,'nr',0)+1
    def recend(s): s._r.stdin.close(); s._r.wait(); print('recorded',s.nr,s._n)
