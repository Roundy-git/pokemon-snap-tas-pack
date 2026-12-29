-- smooth plan: slew-limited stick. P{RR,F1,F2,LOOK,ZOOM,DONE,YAW,PIT,SF,LIM,ZL,adj={{f,x,y},...}}
function mkplan(P)
 local ax,ay=0,0; local hist={}
 local function go(want,cur,s) if want>cur+s then return cur+s elseif want<cur-s then return cur-s end return want end
 return function(f,S,fresh)
  if f>=P.RR and not P.F1 and S.p>=P.FP and S.p<.9 then P.F1=S.df; P.F2=S.df+28 end
  if f<P.RR then return "R",0,0 end
  local d=S.df; local b=""
  if P.F1 and ((d>=P.F1 and d<P.F1+3) or (d>=P.F2 and d<P.F2+3)) then b="C_Down" end
  local wx,wy=0,0; local z=d>=P.ZOOM
  if d>=P.LOOK and d<P.DONE then
    local ey=(P.YAW-S.yaw+math.pi)%(2*math.pi)-math.pi; local ep=P.PIT-S.pit
    if ey<-2 then ey=ey+2*math.pi end
    local K=z and P.KZ or 90; local L=z and P.ZL or P.LIM; local dz=z and .0015 or .012
    local h=function(e) if math.abs(e)<dz then return 0 end local v=math.min(L,7+math.abs(e)*K); return e<0 and -v or v end
    wx=-h(ey); wy=h(ep)
  end
  if P.DONE<=d then ax,ay=0,0 else ax=go(wx,ax,P.SL); ay=go(wy,ay,P.SL) end
  if z then b=b.." Z" end
  local x,y=ax,ay
  for _,a in ipairs(P.adj or {}) do if f==a[1] then x,y=a[2],a[3] end end
  if P.SF and f>=P.SF and f<P.SF+4 then b=b.." A" end
  return b,x,y end end
