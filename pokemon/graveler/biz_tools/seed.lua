-- replays the inputs from a state on several seeds. BZS cfg: {out,state,start,stop,seeds,inp}
local C=dofile(os.getenv("BZS")); memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local I={}; for l in io.lines(C.inp) do local b,x,y=l:match("^%d+|(.-)|(-?%d+)|(-?%d+)"); I[#I+1]={b,tonumber(x),tonumber(y)} end
local out=io.open(C.out,"w"); local ls=io.open(C.out..".ls","w")
if C.make then while emu.framecount()<C.start do emu.frameadvance() end savestate.save(C.state) end
movie.stop()
for _,sd in ipairs(C.seeds) do
  savestate.load(C.state); local s0=u32(0x80040F40); if sd~=0 then memory.write_u32_be(0x40F40,sd) end
  out:write(string.format("SEED,%d,orig=%08x\n",sd,s0)); local last=-1
  for f=(C.from or C.start),C.stop-1 do
    ls:write(sd," ",f," ",u32(0x80040CF4)," ",u32(0x80040CF8),"\n")
    local df=u32(0x80040CF8)
    if df~=last then last=df
      local c=u32(0x80382C30); local l={sd,f,df,string.format("%.5f",f32(0x80366BA4)),string.format("%x",u32(0x80366BAC)),string.format("%.4f",f32(0x80366BA8)),string.format("%08x",u32(0x80040F40))}
      for i=0,5 do l[#l+1]=(c>=0x80000000 and c<0x80800000) and string.format("%.4f",f32(c+0x3C+4*i)) or "0" end
      l[#l+1]=u32(0x802D2C08); l[#l+1]=string.format("%.5f",f32(0x802D2BF4)); local o=u32(0x8004A9F4); local k=0
      if f>1700 then while o>=0x80000000 and o<0x80800000 and k<40 do k=k+1
        local ud=u32(o+0x58); if ud>=0x80000000 and ud<0x80800000 and u32(ud)==75 then
          local dj=u32(o+0x48); local s=u32(dj+0x4c); local P={0,0,0}; if s>=0x80000000 then P={f32(s+8),f32(s+12),f32(s+16)} end
          l[#l+1]=string.format("%x:%.1f:%x:%.0f:%.0f:%.0f",o%0x100000,f32(o+0x4c),u32(ud+128)%0x100000,P[1],P[2],P[3]) end
        o=u32(o+4) end end
      out:write(table.concat(l,","),"\n") end
    local e=I[f+1]; local b={}; for k in e[1]:gmatch("%S+") do b[k:gsub("_"," ")]=true end
    joypad.set(b,1); joypad.setanalog({["X Axis"]=e[2],["Y Axis"]=e[3]},1); emu.frameadvance()
  end
  if C.keep then savestate.save("/srv/bz/w/k"..sd..".State") end
  local h={}; for i=0,0xE7 do h[#h+1]=string.format("%08x",u32(0x800B0598+4*i)) end
  out:write(sd,",PHOTO,",table.concat(h),"\n"); out:flush()
end
out:close(); client.exit()
