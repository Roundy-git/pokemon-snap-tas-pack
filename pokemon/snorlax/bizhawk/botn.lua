local T=dofile(os.getenv("BZT")); memory.usememorydomain("RDRAM"); client.speedmode(6400)
local u32=function(a) return memory.read_u32_be(a%0x800000) end
local f32=function(a) return memory.readfloat(a%0x800000,true) end
local out=io.open(T.out,"w"); local pi=math.pi
if T.make then while emu.framecount()<T.make do emu.frameadvance() end savestate.save(T.state) end
movie.stop()
local function wrap(a) while a>pi do a=a-2*pi end while a<-pi do a=a+2*pi end return a end
for _,t in ipairs(T.trials) do
  savestate.load(T.state); if t.seed then memory.write_u32_be(0x40F40,t.seed) end
  local F,xF,rel,sx,sy,done,ph=nil,nil,nil,0,0,nil,nil; local n0=u32(0x800AC0E0)
  while true do
    local f=emu.framecount(); local c=u32(0x80382C30); local E={}; for i=0,5 do E[i]=f32(c+0x3C+4*i) end
    local b={}; local x,y=0,0; local near=(f>t.c1+30 and E[2]<-400 and E[2]>-520)
    if t.c1x and f>700 and E[0]>=t.c1x and E[0]<t.c1x+60 and E[2]>-720 and E[2]<-560 then out:write(t.tag,",C1,",f,",",E[0],",",E[2],"\n"); t.c1=f; t.c2=f+t.gap; t.c1x=nil end
    if near and not F and E[0]>=t.xf then F=f; xF=E[0] end
    if near and not rel and E[0]>=t.xf-t.dr then rel=f end
    if not rel and not t.nor then b["R"]=true end
    for k=1,3 do if f>=t.fl[k] and f<t.fl[k]+3 then b["C Down"]=true end end
    if f>=t.ap and f<t.ap+3 then b["A"]=true end
    if f>=t.c1 and f<t.c1+3 or f>=t.c2 and f<t.c2+3 then b["C Right"]=true end
    if F then local r=f-F
      if r<3 then b["C Down"]=true end
      if r>=t.z then b["Z"]=true end
      if r>=t.z+14 and r<t.s-3 then
        local yaw=math.atan(E[3]-E[0],E[5]-E[2]); local pit=math.asin((E[4]-E[1])/20)
        local ty=math.rad(t.y0+t.y1*(E[0]-t.x0)) ; local ey=wrap(yaw-ty); local ep=math.rad(t.q)-pit
        local left=math.max(1,(t.s-10-r)); local w=math.min(30,left)
        local wx=ey/0.0003125/w*1.6; local wy=ep/0.0001875/w*1.6
        local function lim(v,s) if v>s+1.5 then v=s+1.5 elseif v<s-1.5 then v=s-1.5 end return math.max(-60,math.min(60,v)) end
        sx=lim(wx,sx); sy=lim(wy,sy); x=math.floor(sx+.5); y=math.floor(sy+.5)
      end
      if t.snap then t.snap=nil end
      if r==t.s then b["A"]=true; out:write(string.format("%s,SHOT,F=%d,xF=%.2f,rel=%d,x=%.3f\n",t.tag,F,xF,rel or 0,E[0])) end
      if t.shots and t.shots[r] then client.screenshot(t.shots[r]) end
      if r>=t.s+20 then break end
    end
    if t.pics and t.pics[f] then client.screenshot(t.pics[f]) end
    if f>(t.lim or 2300) then out:write(t.tag,",LOST,",E[0],",",E[2],"\n"); break end
    if t.rec then local q={}; for k in pairs(b) do q[#q+1]=k:gsub(" ","_") end; out:write(t.tag,",IN,",f,",",table.concat(q," "),",",x,",",y,"\n") end
    joypad.set(b,1); joypad.setanalog({["X Axis"]=x,["Y Axis"]=y},1); emu.frameadvance()
  end
  local h={}; for i=0,0xE7 do h[#h+1]=string.format("%08x",u32(0x800B0598+4*i)) end
  out:write(t.tag,",PHOTO,",table.concat(h),"\n"); out:flush()
end
out:close(); client.exit()
