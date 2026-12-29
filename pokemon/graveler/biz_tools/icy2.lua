-- P.b={{f,"name",len}}, P.savf,P.sav, st, shoot
function mk2(P) return function(f,S)
  if P.savf and f==P.savf then savestate.save(P.sav) end
  local b="";local x,y=0,0
  for _,k in ipairs(P.b or {}) do if f>=k[1] and f<k[1]+k[3] then b=b.." "..k[2] end end
  for _,s in ipairs(P.st or {}) do if f>=s[1] and f<s[1]+s[4] then x,y=s[2],s[3] end end
  return b,x,y end end
