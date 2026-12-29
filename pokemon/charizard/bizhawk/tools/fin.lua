memory.usememorydomain("RDRAM"); client.speedmode(6400)
while emu.framecount()<10700 do emu.frameadvance() if emu.framecount()==8360 then local f=io.open("/srv/bz/w/fin.photo","wb") for i=0,0x39c,4 do f:write(string.pack(">I4",memory.read_u32_be(0x0B0598+i))) end f:close() end end
