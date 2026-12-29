# Pokemon Snap (N64) TAS guide

Written 29 December 2026, for a Claude that starts from zero and for anyone who wants to read along. It joins the notes of two projects by Roundy, called the first and the second project below. Everything you need is in this pack.

**Contents:** 1 Start here · 2 Results · 3 Open ideas · 4 Method · 5 Scoring · 6 The cart · 7 Aiming and photos · 8 Items · 9 Pokemon behaviour · 10 Random numbers · 11 BizHawk · 12 Simulator · 13 Mistakes to avoid

**How to read the numbers**
- A score called *done* was taken in BizHawk with real inputs and shown on Oak's screen, unless the table says otherwise.
- *Simulated* means a calculated photo. Nobody has ridden it.
- Limits come from searches. They are not proofs.
- (R) marks a mechanic explained by Roundy, or by Icy through Roundy. The rest came from the game's code, BizHawk or simulation.
- "Step" and "tick" both mean one game logic step, 60 a second. The game draws every 2nd step.

---

## 1. Start here

1. Unzip the pack into `/mnt/project-files`, so that `/mnt/project-files/GUIDE.md` exists. Many scripts have that path written in them. If the folder does not exist on your machine, create it. You need Linux with root (on Windows, use WSL).
2. Run `bash /mnt/project-files/install.sh <path to the ROM>`. It checks the ROM, unpacks the saved shapes, downloads BizHawk 2.10 from GitHub, builds the fast copy, the photo scorer and the simulator, and scores a known photo. It must print **4510**.
3. Save `memory/MEMORY.md` to your project memory. Keep one memory note per Pokemon as you work.
4. Rebuild the finished TASes when you want them: `python3 tases/make_bk2.py /tmp/bk2 [name]`.
5. Before touching a Pokemon, read `pokemon/<name>/README.md`.

**About the scripts.** The ones in `bizhawk/`, `snapsim` and `snap-throws/` are tools, meant to be used again. The ones in `pokemon/*/` are research scripts, left as they were. Many expect folders such as `/srv/bz`, `/srv/sim`, `/tmp/w` or `/tmp/m`, and save states that are not in this pack. Read them for the method and formulas, and expect to fix paths. The READMEs also mention videos, save states and work folders that are not here.

**Ask the person you work for** which author name to put in BK2 files, how smooth the camera should look, and which Pokemon to start with.

---

## 2. Results

Best = done in BizHawk with real inputs on Oak's screen. "Before" is the best WR and TAS known when work started. A dash means none was known.

### Second project

| Pokemon | Course | Best | Before (WR / TAS) | Idea | Room left |
|---|---|---|---|---|---|
| Bulbasaur | River | **6010** | 5910 / - | 2 balls and 8 apples walk all three to one spot; front one at the top of its happy jump | best aims 6030; on paper 6100 to 6135 |
| Butterfree | Beach | **5010** | 4920 / 4940 (CoolHandMike, KM) | triple: three balls make the far one dodge upward into frame | 5030 to 5050 simulated |
| Charmander | Volcano | **6710** | 6520 / 6570 | all 6 at a new spot further up the course | mostly luck of the last throw |
| Cloyster | River | **5310** | 5240 / 5260 | ride the other edge of the river; apple turns the middle one to face the camera | about 5320 |
| Ditto | Cave | **6230** | 5910 / - | start chosen so the three stand close together, all eat in step, photo when they stretch tall | placed by hand 6250 to 6270, limit 6300 |
| Grimer | Cave | **4370** | 4300 / - | photo while the main one evolves, two others behind | about 4380 |
| Jigglypuff | Cave | **6590** | 6550 / 6570 (Icy) | hits on the way set when each one starts to dance, one apple on each dancer sets its pose | 6600 never found |
| Magnemite | Tunnel | **5100** | 4620 / - | two stacked, third flies past the camera, ball hits at the photo | about 5140 on paper |
| Metapod | River | **4880** | - / 4840 | drop all four, then a 5th throw makes the far one jump up | 0 to 20 |
| Muk | Cave | **4500** | 4170 / 4440 | three evolved Muks, back one hit while sideways at the wall | about 4600 simulated |
| Poliwag | River | **5930** | 5600 / 5690 | stand next to the group as they fall back down | about 5950; other layouts 6230 to 6340 simulated, timing not reachable so far |
| Rapidash | Volcano | **5840** | 5680 / - | photo from the front with only 4 apples | about 5865 |
| Sandshrew | Valley | **5810** | 5480 / - | main one popping out, two others popped early with snap throws and led back | see open ideas |
| Shellder | River | **5360** | 5320 / - | new route through the current, apple on the front one, ball on the second | about 5370; treat as closed |
| Squirtle | Valley | **6110** | 5930 / - | 5 balls put 4 on the bank, 3 more throws gather them | 6140 simulated in this setup |
| Starmie | Valley | **5110** | - / 5020 (Icy) | pause and dash timing bring the 2nd and 3rd out of the vortex 6 steps apart | about 20 |
| Staryu | Valley | **4620** | 4350 / - | photo on a one-step cart glitch, 300 units from a chaser | 4550 to 4660 |
| Vulpix | Volcano | **5730** | 5700 / - | all three brought further up the course, 18 apples and 3 balls | placed by hand 5860 to 5900, not reached |
| Zubat | Cave | **5120** | - / 4970 | one apple bounces off the low one into the upper left one | about 5130 |

### First project

| Pokemon | Course | Best | Before (WR / TAS) | Idea | Room left |
|---|---|---|---|---|---|
| Charizard | Volcano | **4500** (tie) | 4500 | wings spread at flame time 36 to 37.8 | capped |
| Diglett | Tunnel | **3940** | 3920 / 3920 | odd step shift gives animation time 4.8 | cap 4000, nothing higher found |
| Dratini | Valley | **4800** | 4740 / 4780 | throws set the luck, second Dratini called by an apple | about the ceiling |
| Dugtrio | Tunnel | **4910** | - / 4890 | Pikachu hit out of the way | none in about 90,000 photos |
| Electrode | Tunnel | **5250** (tie) | 5250 | third cart stop as a timing anchor | 5260 needs 630 px on the back one, best 628 |
| Geodude | Valley | **4640** | 4450 / 4460 | a Sandslash slides the right one | see open ideas |
| Graveler | Valley | **5980** | 5970 | first frame after the spin, bottom of the cart's bob | nothing higher found |
| Jynx | Cave | **4490** | 4450 / 4450 | dances about 1 s out of phase, look straight back | nothing higher found |
| Kakuna | Tunnel | **4730** | 4600 / 4610 | shoot as they climb, a 4th fits in | 4740 placed by hand |
| Lapras | Beach | **3580** | 3560 / 3570 | course retries set the luck, 12 frames of R | other R timings untried |
| Meowth | Beach | **4520** | 4510 | exact aim on the 2nd Meowth past the bush | nothing higher found |
| Pidgey | Beach | **5670** | 5650 | apple hits the right one just before the photo | 5700 simulated |
| Porygon | River | **6070** | 5800 | ball wakes the switch one with no cutscene, so three are free | about 6150 simulated |
| Scyther | Beach | **4600** | - / 4500 | apple bouncing on its head plus a ball | capped (single) |
| Slowbro | River | **4970** | 4900 / 4930 | apple turns the back one away, top of the bob | nothing higher found |
| Slowpoke | River | **4540** | 4400 single cap | two in one photo, 6 snap throws walk the far one uphill | nothing higher found around this ride |
| Snorlax | Beach | **4080** | - / 4060 (CoolHandMike, KM) | third song early, wake into the dance, time 25.0 | hill hides about 17% |

### Being worked on by Roundy (state on 29 December 2026)

Ask Roundy before starting one of these, so that nobody does the same work twice.

| Pokemon | To beat | State |
|---|---|---|
| Growlithe | WR 6120, no TAS | First full ride tied 6120. A better plan simulates at 6230 and is being ridden |
| Charmander | own TAS 6710 | Looking for more |
| Bulbasaur | own TAS 6010 | Looking for more |

---

## 3. Open ideas, best first

1. **Snap throws on more courses.** They reach places normal throws cannot. They gave Slowpoke +110 and opened up Sandshrew. Exact on River and Volcano, landing accuracy on Volcano still rough.
2. **Arcanine.** WR about 5780, TAS 5930. Needs three Arcanines all shaking their heads (ball gas within 150 units). Each lava pool gives 20% Arcanine, 50% Growlithe, 30% nothing. A route to three is known, and the luck is predictable. Never tried for score in BizHawk. Formula cap 6400.
3. **Sandshrew pushed closer.** The game's code lets the 1st one be pushed while it pops out. Simulated pictures reach about 5990. Never built into a ride.
4. **Poliwag, other jump timings.** Layouts at 6230 and 6340 exist in simulation. What is missing is a launch order that gives that timing.
5. **Vulpix, one knocked over in front (the WR's setup).** 5860 to 5900 placed by hand. Two long rounds of searching gave rides of 5690 to 5730. It needs a new idea, not more tuning.
6. **Geodude slide.** The current route is nearly used up. Sliding both of the last two simulates at 4700+, but about 40 tries pushed the left one the wrong way. Untested: get the Sandslash to the wall side of it first. In the first three Geodudes, Icy's slide goes further than the one here, so a better placement exists.
7. **Porygon.** About 6150 simulated. Needs a new way to hold the cart during the zoomed pan.
8. **Pidgey.** The far one dipping 155 units or more would beat 5670. An old deep-dive glitch (R) is still unidentified.
9. **Squirtle.** Only one way of bringing them ashore was searched deeply. With five, the best real photo in the old emulator was 5500, and no set of direct hits was found that puts all five on one side.

**Checked. Don't redo without a new idea:** stump Pikachu (hard limit about 7250 against the 8000 WR), two Goldeen at once, a third Dratini, Mew without breaking the barrier, a floating Grimer, Slowbro roaming for score, three Electrodes, luring Meowth 2 out from behind the bush, a second Magneton, all three Starmies at once, a 4th Zubat, a 4th Ditto, the biting Shellder as an extra, Jigglypuffs photographed back at the Koffings (6400 at most).

---

## 4. Method

1. **Break down the target.** Write the WR or TAS score as (special + size + pose) x2 + bonus. Find which term still has room. When size and pose are capped, all effort goes into the bonus.
2. **Test the simulator on this Pokemon before any big search.** Compare it with a recording or a short real ride: positions, reactions and photo score. Test again after every change to it. Two full Growlithe rides only tied the WR after a simulated 6200, because the pushing between them was slightly wrong.
3. **Rebuild the target's own photo in the simulator first.** Brute force the camera and small position changes there before trying other layouts.
4. **Read the game's code for that Pokemon** (github.com/ethteck/pokemonsnap): states, reactions to apple, ball, flute, photo and touch, random picks, spawn triggers, where it may walk, which animation gives which pose. Most breakthroughs came from here.
5. **Compute a ceiling before building anything.** Score thousands of calculated photos over reachable cart spots, animation times and Pokemon positions. If the ceiling does not beat the target, change the lineup, not the aim.
6. **Look for new lineups on purpose.** Can another of the same Pokemon get in frame? Can a hit, lure, push or bounce move one so more of it shows? Can the back one turn, dip or stand higher? Can one be woken, spawned or kept early? Does another moment work (Kakuna climbing instead of falling)? Does another place on the course work (Charmander, Vulpix)? Can cart bob or a stall change the angle?
7. **Check that the spots can be reached.** Photos with freely placed Pokemon always score higher than rides, because they push each other apart and chase the same apple.
8. **Measure every item's effect in the game** before building a setup around it.
9. **Look at the simulated pictures carefully** before making the TAS.
10. **Ride throw by throw.** Save a state, throw, read the real result, plan again from there. Never tune one long input list.
11. **Fix things in this order: luck, then cart, then aim.** Anything that uses random numbers or moves the cart comes first. The zoomed aim comes last, since it does not move the cart.
12. **Go back to the last 2 to 4 throws of a finished ride** and search those again. It is cheap, and gave Sandshrew +50.
13. **Exact aim.** Record the real cart spot, list every aim on the stick's grid, score them all with the game's scorer, play the best, correct the one-step error.
14. **Finish.** Join all inputs from the menu state, replay from the start, and check that the photo record is byte-identical. Go through Oak, write the BK2, play the file itself, then record the video.

**When to stop.** Say how much room is left and how that is known. Do not call something impossible from a limited model. Earlier wrong "no"s: the double Slowpoke, Squirtle without C stalls, sliding Geodudes, and a Shellder route that was dropped at 5323 simulated before a better one gave 5360.

**A clean TAS** as made here: BizHawk 2.10, real inputs only, no jerky camera (stick within about 55 to 80, small changes per frame, no quick reversals), as few inputs as reasonable, R either never or held throughout unless the score needs otherwise, no stray items.

---

## 5. Scoring

- **Score = (special + size + pose) x2 if well framed, + same Pokemon bonus.** The bonus is not doubled. Code: `src/app_render/score.c`.
- **Size.** 1000 needs about 768 visible pixels in the 64x48 scoring image. Above 768 total pixels, size = visible / total x 1000, rounded to 10. So being hidden or cut off costs points, not distance.
- **Bonus for each other Pokemon of the same kind** = (visible / total) x value. The value rises from 200 at 4 pixels to 1000 at 768. A tiny but fully visible one is still worth up to about 200. Parts outside the frame count as hidden.
- **The x2 is lost** if nothing of the main Pokemon is in the middle 4x4 scoring pixels.
- **Which one is the main one.** The last drawn Pokemon that changes 32 of the middle 8x8 screen pixels (the red dot) wins, even if a bigger one is there. If none does, it is the biggest one touching the middle. A wrong main one is a big drop.
- **Facing pose.** For most Pokemon, 1000 means facing within 15 degrees of the camera. Some also count 90 to 105 degrees (Vulpix, Metapod). Special poses are often counted at any angle.
- The scoring view is 30 degrees vertical. The depth check is loose, so some pixels just behind terrain still count.
- The scorer rebuilds the course from the photo, so scenery removed during the ride still blocks. Bushes and grass block the bonus (R).
- Photo record: 0x3A0 bytes. Pokemon i is at 0x20 + 24*i: id word (id >> 19 = species), then animation time, x, y, z, yaw as floats.

---

## 6. The cart

- **C turns stop the cart (R).** A 90 degree C turn freezes it for about 16 steps. Pressing C-left and C-right in turn, one press every 17 to 18 steps, leaves about one moving step per turn. This buys time for luring. Items can be thrown during a turn.
- **Speed** = 1 + 0.25 x cos(view angle): 1.25 looking forward, 1.0 sideways, 0.75 back. R dash is about 3 times faster. Sections have their own factor (River 1, Volcano section 2: 2.63).
- **Swinging the camera away from the road slows the cart 12 to 17%.** Count the swing to the photo when planning the photo spot.
- **Zooming locks the speed and sideways drift of that moment (R).** Zoom does not stop the cart.
- **Looking sideways moves the cart sideways**, 0.005 x sin(view angle) per step, up to a hard limit. Holding it against the limit gives an exact, repeatable position.
- **Cart bob.** The cart moves up and down on a 240 step cycle: about +-15 units on River, +-10 on Valley, and about 115 in total on Cave. It often decides whether the back Pokemon shows. On Cave it was worth 100 to 150 points.
- **One-step glitch.** At exact track positions the cart is drawn up to about 350 units away for one step. This is the cause of snap throws (section 8). A photo on that step also works: Staryu 4620 uses it.
- **Bumping a Pokemon** stops the cart for 3 s or more. In Tunnel, the rolling Electrode stops it three times when R is held from the start, and the third stop is the same every run.
- **The cart can never go back a section**, and each section loads once.
- Pause, photo, zoom and items never let the cart gain time. A pause can shift timing by an odd number of steps (see section 7).

---

## 7. Aiming and photos

- **Not zoomed:** the stick moves the crosshair first. The view only turns once the crosshair is more than 50 pixels from the centre. Items fly toward the crosshair (target at 0x80382C1C), not along the camera. Throws can be aimed with the crosshair alone while the cart keeps its speed.
- **Pressing Z centres the view on the crosshair.** After a throw to the side, that takes about 30 to 36 steps before the photo.
- **Zoomed:** each input turns the view 0.0003125 rad per unit of stick x (+x = yaw down) and 0.0001875 rad per unit of y (+y = up). Below 7 is ignored. Only the total counts, so a smooth curve reaches the same aim as a jerk.
- **Shifting the aim grid:** about 3 frames of stick just before Z move it by a fraction of a step. Use this when the winning spot is smaller than one step.
- **Zoom needs about 12 to 16 inputs** before a photo can be taken.
- **Only every 2nd step can be photographed.** Animation times come in two sets. To reach the other set, shift the timing by an odd number of steps earlier in the ride: a C turn, a wake-up, or a pause with an odd gap (31 inputs is the shortest).
- **The photo shows the last drawn step,** with the camera of the step before in some setups. Check which step your photo really shows, then aim for it.
- **Letting go of the stick lets the view spring back up** by about 0.08 rad. Throw low shots while still holding down.

---

## 8. Items

- **45 steps between throws.** Earlier presses are ignored.
- **Throw speed** is 50 along the aim plus the cart's movement on that step. A thrown item is one step ahead at launch.
- **Apples** call Pokemon within 600 units (3D) once they land, for about 335 steps. Pokemon take the closest one and stop 50 to 70 units short. On land an apple rolls 100 to 200 units. **In water it stops dead** and still lures while it sinks, which gives very exact stopping places.
- **An apple landing in lava** also calls everyone within 600.
- **A direct apple hit** makes some Pokemon deaf to apples for a while (Bulbasaur about 114 steps, Squirtle 120).
- **Ball hits less than about 46 steps after the last one** do not count (Grimer).
- **Ball smoke** works within 150 units without the stun of a direct hit.
- **Hitting a flyer** makes it dip. Dips stack.
- **An apple can bounce** off one Pokemon into another (Zubat) or keep bouncing on a head (Scyther). It can also bounce back and cover the photo, so a ball is safer for the last hit.
- **The area an item can hit** may sit well above the body (Cloyster: 133 units).
- **Snap throws, the "lag" glitch (R).** The real cause is not lag. At exact track positions the cart is put in the wrong place for one step, and a throw on the step after it adds that jump: up to 142 speed against about 53. Works with real inputs. Read `snap-throws/README.md`. A side view helps, because the cart position can then be fine tuned by turning the view.

---

## 9. Pokemon behaviour

- **They push each other apart** to a fixed distance: Charmander 108, Vulpix 102, Squirtle 110, Ditto 120, Sandshrew 136, Growlithe 163, Bulbasaur 180. This limits every group photo. The centre of the push moves with the animation.
- **Sizes change through an animation.** Ditto nearly doubles while eating. Find the tallest frame and get everyone to it in step.
- **Walks have only 3 fixed paths each** in Cave. List the tree of reachable places, choose a route, and retry at each decision until the random numbers pick it. Far faster than steering blindly.
- **Walkers next to a wall** mostly fail to walk, so they stay put. They check about 130 units ahead for blocked ground.
- **Poke Flute** (C-down): free Squirtles stand still and face the cart until the next throw. Songs cycle 1 to 3, and the third dance is usually the 1200 pose. Vulpix has no reaction to it.
- **Acting from the previous section works.** A ball on the switch Porygon before its section starts wakes it for good, with no cutscene.
- **A Sandshrew or Sandslash touching a jumping Geodude** makes the Geodude slide.
- **Magnemites flee** under 250 units and ignore apples while fleeing. They join the leader under 300.
- **Metapod and Butterfree react to a throw's flight line** passing close by, at any distance.
- **Spawns triggered by cart position** can be spaced out with C stalls (R): Pidgeys on Beach, the three Zubats at the end of Cave.
- **Items landing in Valley river water** more than 500 units away: 10% Dratini, 10% Goldeen, 10% Magikarp, 70% nothing, one at a time.

---

## 10. Random numbers

- **The start can matter more than the polishing.** Record many real rides through the part before the Pokemon, with random dashes and view turns, save each one, and search from all of them. This gave Ditto +70.
- `next = seed * 214013 + 2531011` (mod 2^32), output = top 16 bits, a pick from n = out * n >> 16. Seed at 0x80040F40. It is 1 after every reset.
- It moves only when something draws. Walking Pokemon draw often. Apple throw 0, ball smoke about 77 to 105, item landing in Valley water 1. Nothing while paused.
- **Holding R uses 4 draws per step.** So the number of R steps before an event picks its outcome. Read the results once by changing the seed in memory, then reach the good one with real inputs. Much faster than blind retries.
- **R on a C press** changes what walkers do next at almost no cost in track.
- The last two Valley sections barely draw without R. There, find the luck offline by trying throw orders, then place the cart.
- Entering a course and choosing Retry or Quit shifts the seed by a fixed amount: Tunnel about 22, River about 377, Valley about 378. Lapras uses this.
- A changed seed often only changes lag. Wait until the step counter 0x80040CF4 matches the original run.

---

## 11. BizHawk

Details are in `bizhawk/README.md`.

- **Fast copy, for all searching:** `export BZAPP=/srv/bz/fast`. About 100 frames a second instead of 48, up to four at once on 4 cores. It shows no picture. Use the normal copy for screenshots, video and the final playback. States from the normal copy load in the fast one, but not the other way round. Rainbow Cloud was not tried.
- **Score photos with the game's own code:** `sys.path.insert(0,'/srv/bz/score'); from score import prun; prun([photo bytes])`. About 30 photos a second.
- **Drive it from Python:** `biz.Biz(tag)` with `step(buttons, x, y)`, `save` / `load`, `w` / `rf` / `rd` to read memory, `shot(png)`, `log`. Buttons look like "C_Left", "Z A", "R".
- **Every movie starts from the save state in NewSnorlax4060.bk2** (by CoolHandMike and KM): course menu, all courses open, seed 1. The D-pad does nothing there. Stick y = -80 for 2 frames plus 4 neutral moves one course down: 1 Tunnel, 2 Volcano, 3 River, 4 Cave, 5 Valley, 6 Rainbow Cloud. Then A, blank, A.
- **After the photo:** Start, stick down, A, A every 60 frames, B, stick down twice, A, then A every 70 frames to Oak.
- **Write a BK2:** `mkbk2.write(dst, lines, author="...")`. In `mkbk2.line()` the C buttons are called CU, CD, CL, CR. Wrong names such as "C_Up" are dropped without a warning, so always check a BK2 by playing the file.
- **Video:** put a static ffmpeg at `/srv/bz/app/dll/ffmpeg`, add `--dump-type=ffmpeg --dump-name=x.mkv --dump-length=N` to the EmuHawk line in `go.sh`, and run it as the user `ubuntu`. As root it hangs on a hidden window.
- **If BizHawk hangs at the start,** `config.ini` was damaged by several copies closing together. Restore a good one, or give each copy its own.
- 60 inputs a second. In heavy scenes, count by the step counter, not by frame. The game sometimes reads an input one frame late.

**Addresses (US ROM)**

| What | Address |
|---|---|
| Camera pointer (eye at +0x3C, look-at at +0x48) | 0x80382C30 |
| Crosshair x / item target | 0x80382C14 / 0x80382C1C |
| Logic steps / drawn frames | 0x80040CF4 / 0x80040CF8 |
| Cart progress (float) / left-right | 0x80366BA4 / 0x80366BA8 |
| Section pointer / z in section | 0x80366BAC / 0x80366BB8 |
| Pokemon object list (animation time at object +0x4C) | 0x8004A9F4 |
| Photo array | 0x800B0598 |
| Random seed | 0x80040F40 |

---

## 12. Simulator (snapsim)

After `install.sh` it is at `/mnt/project-files/snapsim`, with a built copy in `/srv/sim/s`. Start with its README.

- The cart, camera and throws follow the game's own arithmetic on Beach, Tunnel, Volcano, River, Cave and Valley. A photo takes about 1 ms.
- 31 of 36 real TAS photos came out within 20 points. The rest read 30 to 120 too low (thin threads like Kakuna, tiny far Pokemon).
- With other animation frames put into those photos, 95 of 108 came within 20 points of the game. A few Kakuna, Magnemite and Electrode ones were off by more than 1,000.
- **It does not know how Pokemon walk and react**, nor random numbers. Take their positions from recordings, or write that part from the game's code. Good examples to copy: `pokemon/ditto/ride2/ds.c`, `pokemon/vulpix/tools/vs.c`, `pokemon/squirtle/work/sq.c`.
- It does not draw apples, smoke or flames. It comes with over 8,000 saved Pokemon shapes, so most Pokemon in this guide need nothing pulled from the game first. Few or none are saved for Slowpoke, Slowbro, Snorlax, Meowth, Lapras, Scyther and Charizard. The simulator pulls a missing one from the game through BizHawk and keeps it.
- The Squirtle copy adds apples and the red dot rule (`pokemon/squirtle/work/rdp.c` and `evq.py`).
- Load body shapes for **every** animation frame of a moving Pokemon before trusting a score.
- Always confirm the final photo with `/srv/bz/score/score.py`.

`snap-tools/` belongs to an older scoring setup built on mupen64plus. It is replaced by the two tools above, and its save states are not in this pack. The scripts are there for reading.

---

## 13. Mistakes to avoid

- Trusting pictures with freely placed Pokemon. Vulpix looked like 5900 and rides stopped at 5730.
- Trusting a simulator after changing it. Score old plans again first.
- Judging a group on one aim sweep. An aim off by 0.02 rad hid a 6650 Charmander group as 6410.
- Aiming at a photo step that is never drawn.
- Forgetting the steps for the camera turn and zoom after the last throw. Leave about 36, or 53 when not facing front.
- Putting the photo centre on the Pokemon behind the wanted one.
- Copying Pokemon positions out of memory in the middle of a game step.
- Rounding positions in a photo record. Score the raw bytes.
- Leaving the first real photo to the end. Take one early and fix what differs from the simulator.
