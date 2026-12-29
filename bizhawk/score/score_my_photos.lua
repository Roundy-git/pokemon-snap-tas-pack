-- For BizHawk on a PC. During a course, take photos, then run this script (Tools > Lua Console > Open Script).
-- It prints the score of your last 5 photos, then puts the game back exactly where it was. Needs snapscore.lua and score.State beside it.
local dir=(debug.getinfo(1,"S").source:match("^@(.*[/\\])")) or "./"
local S=dofile(dir.."snapscore.lua"); local here=dir.."before_scoring.State"; local speed=client.getconfig().SpeedPercent
local n=0; while n<60 do local w=memory.read_u32_be(0xB0598+n*0x3A0,"RDRAM"); if w==0xFE000000 or w==0 then break end n=n+1 end   -- 0xFE000000 marks an unused photo
if n==0 then print("No photos taken yet.") return end
savestate.save(here); local L,first={},math.max(0,n-5); for i=first,n-1 do L[#L+1]=S.grab(i) end
client.speedmode(6400); local ok,r=pcall(S.score,L,dir.."score.State"); client.speedmode(speed); savestate.load(here)
if ok then for i,x in ipairs(r) do print(string.format("Photo %d: %d points (same-Pokemon bonus %d)",first+i,x[87],x[88]>>16)) end else print("Scoring failed: "..tostring(r)) end
