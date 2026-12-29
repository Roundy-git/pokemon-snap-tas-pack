memory.usememorydomain("RDRAM"); client.speedmode(6400)
while true do
  local fr=emu.framecount()
  if fr==5500 then local p=io.open("/srv/bz/w/slow.photos","wb"); for i=0,0x3a0*8-1 do p:write(string.char(memory.read_u8(0xB0598+i))) end p:close() end
  if fr>=7512 then local p=io.open("/srv/bz/w/finv.done","w"); p:write("x"); p:close() end
  emu.frameadvance()
end
