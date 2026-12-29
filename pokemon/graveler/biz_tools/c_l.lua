dofile("/srv/bz/w/lead.lua"); local sv=false
return {out="/srv/bz/w/l.csv",stop=2600,plan=function(f,S)
 if S.blk==0x800f5a94 and S.p>0.12 and not sv then sv=true; savestate.save("/srv/bz/w/b3.State"); local h=io.open("/srv/bz/w/b3.txt","w"); h:write(f); h:close() end
 if S.blk==0x800f5a94 and S.p>0.12 then return "" end
 return lead(f) end}
