client.speedmode(6400)
while emu.framecount()<(tonumber(os.getenv("RSTOP"))or 99999) do emu.frameadvance() end
client.exit()
