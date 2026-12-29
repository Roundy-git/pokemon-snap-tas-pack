-- scores every photo in $PH (0x3A0-byte records), writes one line of 96 numbers each to $OUT
client.speedmode(6400); local S=dofile(os.getenv("SNAPDIR").."/snapscore.lua")
local f=io.open(os.getenv("PH"),"rb"); local d=f:read("*a"); f:close(); local L={}; for i=1,#d-0x39F,0x3A0 do L[#L+1]=d:sub(i,i+0x39F) end
movie.stop(); local ok,r=pcall(S.score,L,os.getenv("SNAPDIR").."/score.State")
local o=io.open(os.getenv("OUT"),"w"); if ok then for _,x in ipairs(r) do o:write(table.concat(x," "),"\n") end else o:write("ERR ",tostring(r),"\n") end o:close(); client.exit()
