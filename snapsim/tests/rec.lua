-- replay a movie, log cart, camera, item and Pokemon state every input frame (binary)
memory.usememorydomain("RDRAM"); client.speedmode(6400)
local OUT=os.getenv("OUT"); local LAST=tonumber(os.getenv("LAST") or "99999")
local f=io.open(OUT..".bin","wb")
local function rd(a,n) a=a%0x800000; local t={}; local i=0
  while i<n do local k=math.min(128,n-i); local r=memory.read_bytes_as_array(a+i,k)
    if r[0]~=nil then t[#t+1]=string.char(r[0],table.unpack(r,1,k-1)) else t[#t+1]=string.char(table.unpack(r,1,k)) end i=i+k end
  return table.concat(t) end
local u=function(a) return memory.read_u32_be(a%0x800000) end
local function ok(p) return p>=0x80000000 and p<0x80800000 end
local function dump(n) local o=io.open(OUT.."."..n..".ram","wb"); for a=0,0x3fffff,0x4000 do o:write(rd(a,0x4000)) end o:close() end
local lastT,phase,blk,np,last_photo=-1,0,-1,0,0
while true do
  local fr=emu.framecount(); local T=u(0x40CF4); local cam=u(0x382C30); local b=u(0x366BAC)
  local live=ok(cam) and ok(b) and ok(u(0x382C00)) and u(b)<14 and ok(u(b+4))
  if live then
    if phase==0 then phase=1 end
    local h={rd(0x40CF4,8),rd(0x40F40,4),rd(0x366BA4,0x2C),rd(0x382C00,0x110),rd(0x3AE410,0x118),rd(0x49750,12),rd(cam+0x3C,24),rd(b,0x1C),rd(cam+0x18,0x20)}
    local it={}; local fly=false
    for i=0,19 do local o=u(0x3AEF68+16*i+8); if ok(o) then local d,q=u(o+0x48),u(o+0x58)
      if ok(d) and ok(q) then it[#it+1]=string.pack(">I4",i)..rd(d+0x1C,12)..rd(q,0x2C); if memory.read_u8(q%0x800000+1)==1 then fly=true end end end end
    local pk={}; if true then local o=u(0x4A9F4); local n=0
      while ok(o) and n<40 do local d,q=u(o+0x48),u(o+0x58)
        if ok(q) and ok(d) then local s=u(d+0x4C); pk[#pk+1]=string.pack(">I4I4I4",o,u(o+0x4C),u(o+0x50))..rd(d+0x18,0x3C)..rd(q,0x60)..rd(q+0x100,0x10)..(ok(s) and rd(s,0x38) or string.rep("\0",0x38)) end
        o=u(o+4); n=n+1 end end
    local s=table.concat(h)..string.pack(">I4I4",#it,#pk)..table.concat(it)..table.concat(pk)
    f:write(string.pack(">I4I4",#s,fr),s)
    if phase==1 and u(0x382C2C)>=0 and fr%300==0 and blk==-1 then blk=0 end
    if blk==0 and fr>=600 then dump("start"); blk=1 end
    local ph=0; while ph<60 do local w=u(0xB0598+ph*0x3A0); if w==0xFE000000 or w==0 then break end ph=ph+1 end
    if ph>np then np=ph; last_photo=fr; local p=io.open(OUT..".photos","wb"); p:write(rd(0xB0598,0x3A0*np)); p:close() end
  end
  if (np>0 and fr>last_photo+400 and not live) or fr>=LAST or (movie.mode()=="FINISHED" ) then break end
  emu.frameadvance()
end
f:close(); local o=io.open(OUT..".done","w"); o:write(np," ",last_photo," ",emu.framecount(),"\n"); o:close(); client.exit()
