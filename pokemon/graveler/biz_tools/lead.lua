function lead(f)
 for i=0,4 do local a=6+i*20; if f>=a and f<a+4 then return "",0,-100 end end
 if f>=110 and f<112 or f>=118 and f<120 then return "A" end
 if f>=230 and f<290 and f%8<2 then return "A R" end
 if f>200 then return "R" end return "" end
