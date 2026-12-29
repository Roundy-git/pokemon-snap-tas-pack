function mkc(c1,P2) local g; return function(f,S)
 local b=""; if f>=4830 and f<4834 then b="C_Right" elseif f>=c1 and f<c1+4 then b="C_Left" end
 if f>c1+20 and not g and S.p>=P2 then g=f end
 if g and f>=g and f<g+4 then b="C_Left" end
 if f>=5600 then b=b.." Z" end
 return b,0,0 end end
