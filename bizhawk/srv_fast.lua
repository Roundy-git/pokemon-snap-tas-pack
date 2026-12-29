-- remote control bridge: python sends commands over a fifo in $BRDIR
local D=os.getenv("BRDIR"); memory.usememorydomain("RDRAM"); client.speedmode(6400)
if os.getenv("BRSTOP") then movie.stop() end
local fi=io.open(D.."/cmd","r"); local fo=io.open(D.."/rsp","wb")
local function ok(s) fo:write(s or "K"); fo:flush() end
while true do
  local l=fi:read("*l")
  if not l then client.exit(); break end
  local t={}; for x in l:gmatch("%S+") do t[#t+1]=x end
  local c=t[1]
  if c=="R" then
    local a,n=tonumber(t[2]),tonumber(t[3]); local r=memory.read_bytes_as_array(a,n)
    if r[0]~=nil then ok(string.char(r[0],table.unpack(r,1,n-1))) else ok(string.char(table.unpack(r,1,n))) end
  elseif c=="J" then
    local b={}; for n in (t[4] or ""):gmatch("[^,]+") do b[(n:gsub("_"," "))]=true end
    joypad.set(b,1); joypad.setanalog({["X Axis"]=tonumber(t[2]),["Y Axis"]=tonumber(t[3])},1); emu.frameadvance(); ok()
  elseif c=="A" then emu.frameadvance(); ok()
  elseif c=="S" then savestate.save(l:sub(3)); ok()
  elseif c=="O" then savestate.load(l:sub(3)); ok()
  elseif c=="P" then client.screenshot(l:sub(3)); ok()
  elseif c=="E" then local f,e=load(l:sub(3)); local r; if f then local a,b=pcall(f); r=tostring(b) else r="ERR "..tostring(e) end; fo:write((r:gsub("\n"," ")).."\n"); fo:flush()
  elseif c=="Q" then ok(); client.exit(); break end
end
