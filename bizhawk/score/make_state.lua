-- builds score.State: plays the 4080 movie to the photo check, swaps in the stub, saves once it is waiting
memory.usememorydomain("RDRAM"); client.speedmode(6400); local u=memory.read_u32_be
local o=io.open("/srv/bz/score/mk.txt","w"); local s=io.open("/srv/bz/score/stub.bin","rb"):read("*a")
local done=false
while emu.framecount()<2900 do emu.frameadvance()
 if not done and u(0x1e22e0)==0x0c0dbae0 then done=true
  for i=0,63 do memory.write_u32_be(0x500000+4*i,0) end
  for i=1,#s do memory.write_u8(0x480000+i-1,s:byte(i)) end
  memory.write_u32_be(0x1e22e0,0x0c120000); o:write("patched ",emu.framecount(),"\n") end
 if done and u(0x500000)==0x1234 and u(0x3A6C10)~=0 then o:write("parked ",emu.framecount(),"\n"); for i=1,10 do emu.frameadvance() end
  movie.stop(); savestate.save("/srv/bz/score/score.State"); o:write("saved\n"); break end end
o:write("end ",emu.framecount()," ",string.format("%08x",u(0x500000)),"\n"); o:close(); client.exit()
