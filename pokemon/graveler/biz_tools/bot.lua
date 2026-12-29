-- closed-loop bot. cfg (env BZB): out, state(optional), pre={...inputs list {btn,x,y}} , plan(fn)
local C=dofile(os.getenv("BZB")); memory.usememorydomain("RDRAM"); client.speedmode(6400)
u32=function(a) return memory.read_u32_be(a%0x800000) end
f32=function(a) return memory.readfloat(a%0x800000,true) end
local out=io.open(C.out,"w")
function snap()
  local c=u32(0x80382C30); local S={df=u32(0x80040CF8),ls=u32(0x80040CF4),p=f32(0x80366BA4),cp=f32(0x80366BA8),blk=u32(0x80366BAC),cam=c}
  S.v={}; for i=0,5 do S.v[i+1]=(c>=0x80000000 and c<0x80800000) and f32(c+0x3C+4*i) or 0 end
  S.ring=f32(0x802D2BF4); S.n=u32(0x802D2C08); S.g={}
  local o=u32(0x8004A9F4); local k=0
  while o>=0x80000000 and o<0x80800000 and k<40 do k=k+1
    local ud=u32(o+0x58); if ud>=0x80000000 and ud<0x80800000 and u32(ud)==75 then S.g[#S.g+1]={o,f32(o+0x4c),f32(u32(o+0x48)+0x1c) } end
    o=u32(o+4) end
  local d={S.v[4]-S.v[1],S.v[5]-S.v[2],S.v[6]-S.v[3]}; S.yaw=math.atan2 and math.atan2(d[1],d[3]) or math.atan(d[1],d[3]); S.pit=math.asin(math.max(-1,math.min(1,d[2]/20)))
  return S end
if C.state then movie.stop(); savestate.load(C.state) else movie.stop() end
local f0=emu.framecount(); local last=-1; local f=emu.framecount(); local rec={}
while true do
  f=emu.framecount(); local S=snap(); local fresh=S.df~=last; last=S.df
  if fresh then local g={}; for _,q in ipairs(S.g) do g[#g+1]=string.format("%.1f",q[2]) end
    out:write(string.format("%d,%d,%d,%.5f,%.4f,%x,%.3f,%.3f,%.3f,%.5f,%.5f,%.5f,%d,%s\n",f,S.df,S.ls,S.p,S.cp,S.blk,S.v[1],S.v[2],S.v[3],S.yaw,S.pit,S.ring,S.n,table.concat(g," "))) end
  if C.shots and C.shots[f] then client.screenshot(C.shots[f]) end
  if C.save and C.save[f] then savestate.save(C.save[f]) end
  if f>=C.stop then break end
  local bs,x,y=C.plan(f,S,fresh); bs=bs or ""; x=math.floor(x or 0); y=math.floor(y or 0)
  rec[#rec+1]=string.format("%d|%s|%d|%d",f,bs,x,y)
  local b={}; for k in bs:gmatch("%S+") do b[k:gsub("_"," ")]=true end
  joypad.set(b,1); joypad.setanalog({["X Axis"]=x,["Y Axis"]=y},1); emu.frameadvance()
end
local p=io.open(C.out..".photos","wb"); for i=0,0x3a0*2-1 do p:write(string.char(memory.read_u8(0xB0598+i))) end p:close()
local r=io.open(C.out..".in","w"); r:write(table.concat(rec,"\n"),"\n"); r:close(); out:close(); client.exit()
