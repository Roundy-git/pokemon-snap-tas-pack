-- score photos one at a time ($PH). $OUT/<i>.ram = 8 MB RDRAM while the normal view is drawn, $OUT/<i>.z = its buffers when done, $OUT/res = result words
memory.usememorydomain("RDRAM"); client.speedmode(6400); local D=os.getenv("SNAPDIR"); local OUT=os.getenv("OUT")
local f=io.open(os.getenv("PH"),"rb"); local d=f:read("*a"); f:close(); local res=io.open(OUT.."/res","w")
movie.stop(); savestate.load(D.."/score.State"); local u=memory.read_u32_be; local w=memory.write_u32_be; local c=0
local function dump(n,a0,a1) local o=io.open(n,"wb"); for a=a0,a1-1,4096 do local t=memory.read_bytes_as_array(a,4096); if t[0]~=nil then o:write(string.char(t[0],table.unpack(t,1,4095))) else o:write(string.char(table.unpack(t,1,4096))) end end o:close() end
for p=1,#d-0x39F,0x3A0 do
  for k=0,0x39C,4 do w(0x510000+k,(string.unpack(">I4",d,p+k))) end
  w(0x500008,0); w(0x500010,0); w(0x500004,1); local n,ph=0,0
  while u(0x500008)~=1 and n<900 do emu.frameadvance(); n=n+1
    if u(0x280614)==0x800ae8f8 and ph<5 then ph=ph+1; dump(OUT.."/"..c.."_"..ph..".ram",0,0x400000) end end
  local r={}; for k=0,95 do r[k+1]=memory.read_s32_be(0x680000+4*k) end res:write(ph," ",table.concat(r," "),"\n"); res:flush()
  local z=u(0x3A6C14)%0x800000; dump(OUT.."/"..c..".z",z,z+0x27000); c=c+1
  w(0x500004,0); w(0x500008,0); for i=1,3 do emu.frameadvance() end
end
res:close(); client.exit()
