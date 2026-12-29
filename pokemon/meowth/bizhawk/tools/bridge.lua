-- FIFO bridge: python drives BizHawk. config: file named by env BZT -> {i=,o=,every=}
local C=dofile(os.getenv("BZT"))
memory.usememorydomain("RDRAM"); client.speedmode(6400); if C.nomovie then movie.stop() end
local o=io.open(C.o,"wb"); local i=io.open(C.i,"rb")
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local rb=memory.read_bytes_as_binary_string
local last=-1; local b={}; local x,y=0,0
while true do
  local s=u32(C.draw and 0x80040CF8 or 0x80040CF4)
  if C.every or s~=last or b._force then last=s; b._force=nil
    o:write(string.format("F %d %d\n",emu.framecount(),s)); o:flush()
    while true do
      local l=i:read("*l"); if not l then client.exit() return end
      local c,r=l:match("^(%S+)%s*(.*)$")
      if c=="R" then local a,n=r:match("(%d+) (%d+)"); a=tonumber(a);n=tonumber(n)
        if rb then local d=rb(a,n); o:write("B ",#d,"\n",d) else local h={}; for k=0,n/4-1 do h[#h+1]=string.format("%08x",memory.read_u32_be(a+4*k)) end; o:write("H ",table.concat(h),"\n") end o:flush()
      elseif c=="G" then local bt; x,y,bt=r:match("(%S+) (%S+) ?(.*)"); x=tonumber(x);y=tonumber(y); b={}; for k in bt:gmatch("%S+") do b[k:gsub("_"," ")]=true end break
      elseif c=="S" then savestate.save(r) elseif c=="L" then savestate.load(r); last=-1; b={_force=true}; x,y=0,0; o:write(string.format("F %d %d\n",emu.framecount(),u32(0x80040CF4))); o:flush()
      elseif c=="W" then local a,v=r:match("(%d+) (%d+)"); memory.write_u32_be(tonumber(a),tonumber(v))
      elseif c=="I" then client.invisibleemulation(r=="1")
      elseif c=="P" then client.screenshot(r) elseif c=="X" then o:close(); client.exit() return end
    end
  end
  if not C.passive then local bb={}; for k,v in pairs(b) do if k~="_force" then bb[k]=v end end; joypad.set(bb,1); joypad.setanalog({["X Axis"]=x,["Y Axis"]=y},1) end
  emu.frameadvance()
end
