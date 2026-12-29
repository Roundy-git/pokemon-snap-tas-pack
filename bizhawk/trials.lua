-- movie loaded -> optionally run to a frame and save a state -> stop movie -> run trials from the state with explicit per-frame inputs
local T=dofile(os.getenv("BZT") or "/srv/bz/w/tc.lua")
memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local out=io.open(T.out,"w")
if T.make then while emu.framecount()<T.make do emu.frameadvance() end savestate.save(T.state); out:write("made ",emu.framecount(),"\n") end
movie.stop()
for _,t in ipairs(T.trials) do
  savestate.load(T.state); local last=-1
  for n=1,#t.i do
    local e=t.i[n]; local s=u32(0x80040CF4)
    if s~=last then last=s; local c=u32(0x80382C30); local l={t.tag,emu.framecount(),s}
      for i=0,5 do l[#l+1]=string.format("%08x",u32(c+0x3C+4*i)) end
      l[#l+1]=u32(0x800AC0E0); out:write(table.concat(l,","),"\n") end
    if t.s and t.s[n] then client.screenshot(t.s[n]) end
    local b={}; for k in e[1]:gmatch("%S+") do b[k:gsub("_"," ")]=true end
    joypad.set(b,1); joypad.setanalog({["X Axis"]=e[2],["Y Axis"]=e[3]},1); emu.frameadvance()
  end
  local h={}; for i=0,0xE7 do h[#h+1]=string.format("%08x",u32(0x800B0598+4*i)) end
  out:write(t.tag,",PHOTO,",table.concat(h),"\n"); out:flush()
end
out:close(); client.exit()
