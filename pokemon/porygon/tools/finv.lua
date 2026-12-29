client.speedmode(6400); client.unpause()
while true do emu.frameadvance(); local f=emu.framecount(); if f%300==0 then local h=io.open('/srv/bz/w/prog.txt','w'); h:write(f..' '..movie.mode()); h:close() end
 if f==7820 then client.screenshot('/srv/bz/w/bk2_last.png') end end
