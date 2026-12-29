# BizHawk 2.10 in the cloud container (N64, Ares64 core)

Working 2026-12-24. Used to make a Snorlax 4080 BK2. BizHawk on Linux has no Mupen64Plus core, only Ares64.

## Install
`bash /mnt/project-files/bizhawk/setup.sh` as root. Puts BizHawk in /srv/bz/app and work files in /srv/bz/w. It must run as a normal user (`ubuntu`): as root it stops on a warning window that nobody can click.

## Run
`su ubuntu -c "/srv/bz/go.sh /srv/bz/w/probe.lua 115 /srv/bz/w/orig.bk2"` = script, time limit in seconds, movie. Log: `<script>.log`. "Killed" at the end is normal. Start-up takes ~8 s, then about 40 movie frames a second. Three copies at once is about the limit on 4 cores.

- `probe.lua`: plays a movie and logs the camera for each drawn frame, plus screenshots and savestates at chosen frames. Reads `/srv/bz/w/cfg.lua`, for example `return {out="/srv/bz/w/p1.csv",stop=2230,shots={[1568]=true},save={1500}}`. Writes the first 4 photo records to `<out>.photos` (0x3a0 bytes each).
- `trials.lua` with `tr.py`: loads a savestate and runs many input lists from it. `run(state, startframe, {name:[(buttons,x,y),...]}, tag, make=startframe)` returns photo records and camera logs. `make` plays the movie to that frame and saves the state first (once). `shots={name:{n:"file.png"}}` takes screenshots. Buttons look like `"Z A"`, `"C_Down"`, `"R"`.
- `mkbk2.py` / `tr.make_bk2(dst, inputs)`: writes a new BK2 that keeps the header, sync settings and savestate of NewSnorlax4060.bk2 and replaces the inputs.

## FAST MODE and direct scoring (2026-12-28) - use these for all searching
`setup.sh` now also builds `/srv/bz/fast` (a fast copy) and `/srv/bz/score` (photo scoring).

- **Fast copy:** `export BZAPP=/srv/bz/fast` before `go.sh`, `tr.run(...)` or `Biz(...)`. About 100 frames a second instead of 48, and four copies at once each still run at 93-105. Four 600-frame trials with `tr.run`: 27 s instead of 76 s. The settings alone (no display, sound, speed limit or rewind) give about 67.
- **Checked:** Snorlax 4080, Dugtrio 4910, Porygon 6070, Kakuna 4730, Graveler 5980, Charizard 4500 and Jynx 4490 played to the end in both copies. Camera, step counters, drawn-frame counter, photo records and Oak score matched at every 10th frame. Lapras was only compared for its first 1,800 frames, and Rainbow Cloud was not tried.
- **No pictures:** screenshots and videos from the fast copy are blank. Use the normal copy for those, and for the final playback of a BK2.
- **Savestates:** states from the normal copy load in the fast one. The other way round is refused, so make states that both need with the normal copy.
- **How:** `fast/patch_core.py` changes the Ares64 core so that, on the 320 wide screen, only x 152-168, y 112-128 is drawn. Do not skip that patch too: the game reads 8x8 pixels there (x 156-163, y 116-123) to tell which Pokemon is in focus, and without them its timing drifts by a frame on Tunnel, Valley and Volcano (Kakuna scored 4420 instead of 4730). Other drawing (photo scoring, thumbnails) is complete.
- **Direct scoring:** `sys.path.insert(0,'/srv/bz/score'); from score import prun; prun([photo bytes, ...])` gives the same dicts as snap-tools/oracle.py, with no mupen64plus rig to build. About 5 s for a few photos, about 30 a second for big batches. Or `python3 /srv/bz/score/score.py x_photodata.bin`. All 16 saved photodata files (Beach, Tunnel, Valley, River, Cave) gave their known score.
- **In a Lua script:** `snapscore.lua` scores photos in the running BizHawk (load your own state again afterwards). `score_my_photos.lua` is the version for a normal PC.
- `score/make_state.lua` + `stub.c` rebuild `score.State`.
- **Against the mupen64plus rig (2026-12-28, same machine, one copy each, one course ride):** BizHawk fast ~100 game steps a second, rig 82, rig with ARP_SKIP 147, rig with no video plugin (NULLV) ~960. Scoring is equal: ~32 photos a second each. Use NULLV only for rough ride or RNG searches: it draws nothing, so the game's focus check gets no picture and timing can drift. Confirm in BizHawk.
- What is left is CPU emulation. Sending inputs in batches gave 5% and was dropped. The remaining gain is running four copies at once.

## Facts
- NewSnorlax4060.bk2 (by CoolHandMike and KM) starts from a savestate inside the file, at the menu before the Beach course, and has 2,239 frames. For another course, use the savestate and add your own menu inputs. That a different course can be picked from it has not been tried.
- Inputs are 60 per second. The game draws every 2nd one (no lag seen around Snorlax). Pressing one frame earlier or later flips which dance frames can be photographed (24.8 / 25.2 against 25.0).
- While zoomed, the stick turns the camera per 60th: 0.0003125 rad per unit of x (+x = yaw down) and 0.0001875 rad per unit of y (+y = pitch up). Below 7 does nothing. Only the total matters.
- Playback is exact: the same inputs give a byte-identical photo.
- A BizHawk photo record can be scored with the scoring rig (snap-tools/oracle.py `prun`). It agreed with Oak's screen (4080).
- Aims from a simulated search land one pixel off about 1 time in 12, so replay every candidate.
- Object addresses such as Snorlax's animation time differ from the mupen64plus rig here. The camera pointer 0x80382C30 and photo array 0x800B0598 work.

## Starting another course (Graveler thread, 2026-12-24)
- Works from the same savestate: all courses are open in it. The menu ignores the D-pad; use the stick. Hold Y=-100 for 4 frames, starting at frames 6, 26, 46, 66, 86, moves down one course each time (1 = Tunnel, 2 = Volcano, 3 = River, 4 = Cave, 5 = Valley). Then A at frames 110 and 118. For Valley, A taps at frame 230 to 290 skip the intro (later taps throw an apple).

## Other courses (tested 2026-12-24 by the Dugtrio thread)
- The savestate is on the course menu with every course unlocked. The D-pad does nothing there. Stick down (y=-80 for 2 frames, then 4 neutral frames) moves one course down: Tunnel is 1 down, Valley 5 down. Then A, one empty frame, A. Tunnel starts moving about 200 frames later.
- `srv.lua` + `biz.py`: live remote control. A Python script steps BizHawk frame by frame, reads RAM (`e.w`, `e.rf`, `e.rd`), saves/loads states and takes screenshots, so a rig bot can be ported almost directly. About 55 steps a second. `e.log` holds every input for `mkbk2`.
- Heavy scenes lag: the logic counter 0x80040CF4 then moves less than once per input frame. Index inputs by that counter, not by frame.
- Camera movement (Roundy, 2026-12-24): a real N64 controller can't move the cursor as fast as an emulator can. Avoid jerky camera moves: ramp the stick up and down, keep it well under full tilt (about 60 or less), and spread a turn over many frames. While zoomed only the total stick units matter, so a smooth curve reaches the same aim as a jerk.
- Sound: add `--dump-type=wave --dump-name=/srv/bz/w/snd.wav` to the EmuHawk command in go.sh.

## Graveler (Valley) notes, 2026-12-24
- Files: /mnt/project-files/pokemon/graveler/biz_tools/. `bot.lua` runs a closed-loop plan (a Lua function that picks each frame's input from game state) and records the inputs; `plan2.lua` has a slew-limited stick for smooth camera moves; `base.py` and `fin.py` join the recorded parts into a BK2.
- 0x80040CF8 counts drawn frames, 0x80040CF4 counts logic steps. Cart progress 0x80366BA4, left/right 0x80366BA8, block pointer 0x80366BAC: same addresses as the mupen64plus rig, and so are the Pokemon object list (0x8004A9F4) and animation time (object+0x4C).
- If the photo always lands half a frame off the wanted pose, pressing A one input earlier or later did not fix it for the Gravelers. Moving to the neighbouring dance loop (39.5 drawn frames away) did.
- Ending from the course: Start, stick down, A, then A every 60 frames through Camera Check, B, stick down twice, A, then A every 70 frames for Oak's scoring.
- Video with sound: copy a static ffmpeg to app/dll/ffmpeg, then add `--dump-type=ffmpeg --dump-name=x.mkv --dump-length=N` to the EmuHawk command. Lossless, about 25 frames a second.
- Smooth stick curves: `bell(total, frames)` in ../snorlax/bizhawk/smooth.py.
- Video: a Lua loop that calls `client.screenshot()` every 2nd frame, plus the wave dump, joined by ffmpeg at 30 fps. About 25 frames a second with three copies running, so split long films into parts and allow ~3 minutes. With the wave dump BizHawk may not close by itself: stop it once the output file is there.
- RNG and throws change the run: on Beach, changing only the seed (or dropping the pester ball) moved the cart by up to 32 units at Snorlax with the same inputs. Fix everything before the photo first, then aim last.

## Dugtrio (Tunnel) notes, 2026-12-24
- Finished 4910 BK2, scripts and README: /mnt/project-files/pokemon/dugtrio/bizhawk/.
- Cart position at the photo can be predicted right after zooming (speed is locked), so many spots can be tried in ~2.5 s each, then every reachable aim scored with the rig before replaying it (`gen3.py`, `sscan.py`, `land.py`).
- In laggy scenes one drawn frame takes 2 or 3 input frames and one of them can be ignored, so correct the last few stick units by replaying and measuring the photo.
- Seeds: another RNG seed changes the lag, so a plain replay drifts by a frame or two. Waiting until the logic step counter 0x80040CF4 matches the original run, then replaying, gave the identical Graveler photo on 5 of 5 seeds (graveler/biz_tools/sync.lua).
