import sys,os; sys.path.insert(0,'/root/w/t'); os.environ['ROM']='/srv/bz/w/jp.z64'; from lib import *
e=B('jp2',movie='',stop=False,secs=200); e.step(); e.load(O+'jp1.st'); n=0
def sh():
    global n; e.shot(O+'jq_%02d.png'%n); n+=1
def wait(k):
    for _ in range(k): e.step()
for i in range(14): e.step('B'); wait(45); (i%2 and sh())
e.step('A'); wait(200); sh()
for k in range(6):
    for i in range(4): e.step('',0,-100)
    wait(16)
sh(); e.step('A'); wait(60); sh(); e.step('A'); wait(250); sh(); print(hex(e.w(0x80335BB4))); wait(150); sh(); e.save(O+'jp2.st'); e.close()
