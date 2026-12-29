-- plays the movie, saves a jpg-able png every 2nd frame if $SHOTS is set, writes the photo records and a few screenshots
memory.usememorydomain("RDRAM"); client.speedmode(6400); local d=os.getenv("SHOTS"); local n=movie.length(); local a,b=tonumber(os.getenv("FROM") or 0),tonumber(os.getenv("TO") or 1e9)
local o=io.open(os.getenv("OUT"),"w"); o:write("len ",n,"\n")
while emu.framecount()<n and emu.framecount()<=b do
  local f=emu.framecount()
  if d and f>=a and f%2==0 then client.screenshot(string.format("%s/%05d.png",d,f//2)) end
  if f==tonumber(os.getenv("PH")) then local h={}; for i=0,0x3a0*8-4,4 do h[#h+1]=string.format("%08x",memory.read_u32_be(0xB0598+i)) end; o:write(table.concat(h),"\n"); o:flush() end
  emu.frameadvance() end
client.screenshot(os.getenv("OUT")..".png"); o:write("end ",emu.framecount(),"\n"); o:close(); client.exit()
