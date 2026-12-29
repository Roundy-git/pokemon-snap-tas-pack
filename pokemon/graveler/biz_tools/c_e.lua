local s={}; for i=1,30 do s[3390+i*62]="/srv/bz/w/e_"..(3390+i*62)..".png" end
return {out="/srv/bz/w/e.csv",state="/srv/bz/w/st_2690.State",stop=5250,shots=s,plan=function(f,S)
 local r=f-2690
 if r>=2 and r<6 then return "Start" end
 if r>=70 and r<74 then return "",0,-100 end
 if r>=100 and r<104 then return "A" end
 if r>=300 and r<=604 and (r%60)<4 then return "A" end
 if r>=720 and r<724 then return "B" end
 if r>=780 and r<784 or r>=812 and r<816 then return "",0,-100 end
 if r>=850 and (r-850)%70<4 then return "A" end
 return "" end}
