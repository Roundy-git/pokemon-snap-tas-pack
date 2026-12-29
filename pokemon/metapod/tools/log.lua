local OUT="/srv/work/mv/"..os.getenv("TAGX")
memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local shots=os.getenv("SHOTS")=="1"
local out=io.open(OUT..".csv","w"); local last=-1; local lp=""
while true do
 local fr=emu.framecount(); local s=u32(0x80040CF4)
 if s~=last then last=s
  local l={fr,s}
  local c=u32(0x80382C30); if c>=0x80000000 and c<0x80800000 then for i=0,5 do l[#l+1]=string.format("%.3f",f32(c+0x3C+4*i)) end else for i=1,6 do l[#l+1]="0" end end
  l[#l+1]=string.format("%.5f",f32(0x80366BA4)); l[#l+1]=string.format("%08x",u32(0x80366BAC)); l[#l+1]=string.format("%08x",u32(0x80040F40))
  out:write(table.concat(l,","),"\n")
 end
 if fr%30==0 then local t={} for i=0,0x3a0-1 do t[#t+1]=string.format("%02x",memory.read_u8(0xB0598+i)) end local h=table.concat(t) if h~=lp then lp=h local p=io.open(OUT..".ph","a") p:write(fr," ",h,"\n") p:close() end end
 if shots and fr%60==0 then client.screenshot(OUT.."_"..fr..".png") end
 if fr>=5530 then out:close() client.exit() end
 emu.frameadvance()
end
