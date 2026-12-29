import sys; from emu import *
e=Emu('/tmp/w/snap.z64','cue'); import shutil; shutil.copy('/tmp/w/v25.st',e.R+'state/')
def cb(e):
    if e.f==2: e.load('v25.st')
    if e.f in (224,228,232,236,240,244,248,252,256,260,262,264): e.shot(f'/tmp/w/sh/cue_{e.f:04d}.png')
    e.btn.value=0
    if e.f>266: e.stop()
e.run(cb)
