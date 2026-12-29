-- logs game state for each drawn frame while a movie plays; env-free config in /srv/bz/w/cfg.lua
local C=dofile("/srv/bz/w/cfg.lua")
memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local out=io.open(C.out,"w")
local last=-1
while true do
  local fr=emu.framecount(); local s=u32(0x80040CF8)
  if s~=last then last=s
    local c=u32(0x80382C30); local l={fr,u32(0x80040CF4),s,emu.lagcount()}
    if c>=0x80000000 and c<0x80800000 then for i=0,5 do l[#l+1]=string.format("%.5f",f32(c+0x3C+4*i)) end else for i=1,6 do l[#l+1]="0" end end
    l[#l+1]=string.format("%.3f",f32(0x8020C884)); l[#l+1]=string.format("%08x",u32(0x8020D840)); l[#l+1]=u32(0x800AC0E0)
    out:write(table.concat(l,","),"\n")
  end
  for _,k in ipairs(C.save or {}) do if fr==k then savestate.save("/srv/bz/w/st_"..k..".State") end end
  if C.shots and C.shots[fr] then client.screenshot("/srv/bz/w/shot_"..fr..".png") end
  if fr>=C.stop then
    local p=io.open(C.out..".photos","wb"); for i=0,0x3a0*4-1 do p:write(string.char(memory.read_u8(0xB0598+i))) end p:close(); out:close(); client.exit() end
  emu.frameadvance()
end
