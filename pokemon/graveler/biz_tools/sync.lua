-- from k<seed>.State: hold R until the game clock matches the reference, then replay reference inputs. BZS cfg {out,seeds,inp,mode}
local C=dofile(os.getenv("BZS")); memory.usememorydomain("RDRAM"); client.speedmode(6400); movie.stop()
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local I={}; for l in io.lines(C.inp) do local b,x,y=l:match("^%d+|(.-)|(-?%d+)|(-?%d+)"); I[#I+1]={b,tonumber(x),tonumber(y)} end
local out=io.open(C.out,"w")
for _,sd in ipairs(C.seeds) do
  savestate.load("/srv/bz/w/k"..sd..".State"); local ref=1961; local n=0; local last=-1
  -- state k is at frame 1961
  while u32(0x80040CF4)<C.ls and n<12 do joypad.set({R=true},1); joypad.setanalog({["X Axis"]=0,["Y Axis"]=0},1); emu.frameadvance(); n=n+1 end
  out:write(string.format("%s,WAIT,%d,%d,%d,%.5f\n",sd,n,u32(0x80040CF4),u32(0x80040CF8),f32(0x80366BA4)))
  for f=ref,2649 do
    local df=u32(0x80040CF8); if df~=last then last=df; out:write(string.format("%s,L,%d,%d,%d,%.5f\n",sd,f,df,u32(0x80040CF4),f32(0x80366BA4))) end
    local e=I[f+1]; local b={}; for k in e[1]:gmatch("%S+") do b[k:gsub("_"," ")]=true end
    joypad.set(b,1); joypad.setanalog({["X Axis"]=e[2],["Y Axis"]=e[3]},1); emu.frameadvance()
  end
  local h={}; for i=0,0xE7 do h[#h+1]=string.format("%08x",u32(0x800B0598+4*i)) end
  out:write(sd,",PHOTO,",table.concat(h),"\n"); out:flush()
end
out:close(); client.exit()
