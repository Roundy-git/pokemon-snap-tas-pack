-- score photos with the game's own code inside BizHawk, no Oak needed.
--   local score=dofile("snapscore.lua"); local r=score({photo1,photo2,...}, "score.State")
-- photo = 0x3A0-byte string (score.grab(i) reads photo record i of the running course).
-- returns one table of 96 numbers per photo: total score = r[i][87]. Loads its own state, so load yours again afterwards.
local M={}
function M.grab(i)
  local a=0xB0598+(i or 0)*0x3A0; local t={}
  for k=0,0x39C,4 do t[#t+1]=string.pack(">I4",memory.read_u32_be(a+k,"RDRAM")) end return table.concat(t)
end
function M.score(ph,state)
  local D="RDRAM"; local res={}; savestate.load(state)
  for p=1,#ph,1200 do
    local n=math.min(1200,#ph-p+1)
    for i=0,n-1 do local s=ph[p+i]; assert(#s==0x3A0,"photo must be 0x3A0 bytes")
      for k=0,0x39C,4 do memory.write_u32_be(0x510000+i*0x3A0+k,(string.unpack(">I4",s,k+1)),D) end end
    memory.write_u32_be(0x500008,0,D); memory.write_u32_be(0x500010,0,D); memory.write_u32_be(0x500004,n,D)
    local idle,last=0,0
    while memory.read_u32_be(0x500008,D)~=n do emu.frameadvance()
      local k=memory.read_u32_be(0x500010,D); if k~=last then idle,last=0,k else idle=idle+1 end
      assert(idle<600,"scoring got stuck at photo "..(p+k)) end
    memory.write_u32_be(0x500004,0,D); memory.write_u32_be(0x500008,0,D)
    for i=0,n-1 do local r={}; for k=0,95 do r[k+1]=memory.read_s32_be(0x680000+i*0x180+4*k,D) end res[#res+1]=r end
  end
  return res
end
return setmetatable(M,{__call=function(_,...) return M.score(...) end})
