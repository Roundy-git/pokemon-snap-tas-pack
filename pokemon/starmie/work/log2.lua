memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local ok=function(a) return a>=0x80000000 and a<0x80800000 end
local out=io.open("/srv/bz/w/log2.csv","w"); local last=-1
local SV={[5000]=1,[5900]=1,[6600]=1,[7300]=1,[7700]=1,[8000]=1,[8400]=1,[8600]=1}
while true do
  local fr=emu.framecount(); local s=u32(0x80040CF8)
  if SV[fr] then savestate.save("/srv/bz/w/M"..fr..".State") end
  if s~=last and fr>5000 then last=s
    local b=u32(0x80366BAC); local d=u32(b+4)
    local O={100*f32(d+4),100*f32(d+8),100*f32(d+12)}
    local c=u32(0x80382C30); local l={fr,u32(0x80040CF4),u32(b),string.format("%.6f",f32(0x80366BA4)),string.format("%.4f",f32(0x80366BA8))}
    for i=0,5 do l[#l+1]=string.format("%.3f",f32(c+0x3C+4*i)+O[i%3+1]) end
    l[#l+1]=string.format("%.4f",f32(0x802D2828));l[#l+1]=u32(0x802D3848);l[#l+1]=string.format("%.2f",f32(0x802D3844));l[#l+1]=u32(0x802D39CC)
    local o=u32(0x8004A9F4); local n=0
    while ok(o) and n<60 do n=n+1; local u=u32(o+0x58)
      if ok(u) then local id=u32(u)
        if id==120 or id==121 then local t=u32(u32(o+0x48)+0x4c)
          l[#l+1]=string.format("%d %d %.2f %.2f %.2f %.4f %.2f %.4f %x %x",id,u32(u+0x88),f32(t+8)+O[1],f32(t+12)+O[2],f32(t+16)+O[3],f32(t+0x20),f32(o+0x4c),f32(u+0x6c),u32(u+0x94),u32(o+0x50)) end end
      o=u32(o+4) end
    out:write(table.concat(l,","),"\n")
  end
  if fr>=8780 then out:close()
    local p=io.open("/srv/bz/w/log2.photos","wb"); for i=0,0x3a0*60-1 do p:write(string.char(memory.read_u8(0xB0598+i))) end p:close(); client.exit() end
  emu.frameadvance()
end
