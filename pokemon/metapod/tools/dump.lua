local O="/srv/work/mv/d_"
memory.usememorydomain("RDRAM"); client.speedmode(6400)
local want={}; for _,f in ipairs{2500,2700,3000,3200,3400,3700,4000,4300,4450,4552,4586} do want[f]=true end
while true do local f=emu.framecount()
 if want[f] then local h=io.open(O..f..".ram","wb") local t=memory.read_bytes_as_array(0,0x400000) local s={} for i=1,#t,4096 do s[#s+1]=string.char(table.unpack(t,i,math.min(i+4095,#t))) end h:write(table.concat(s)) h:close() end
 if want[f] then savestate.save(O..f..".State") end
 if f>4600 then client.exit() end
 emu.frameadvance() end
