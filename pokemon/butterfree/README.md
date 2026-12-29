# Butterfree (Beach) triple: 5010
Beats the 4940 BK2 (CoolHandMike, KM) and the 4920 in https://www.youtube.com/watch?v=3u6IIZgEJXI.

## 5010 triple (finished 2026-12-25)
Butterfree5010.bk2 (BizHawk 2.10, author Roundy, all own inputs) + mp4. Oak: 1000 + 1000, x2, +1010 for the other two. BK2 playback gives a byte-identical photo.
Route: R held; hover picks steered with short R releases (st3/st4.py); C_Right at block 4; pester balls at steps 216, 262, 308 after S0=2230 (solve2.py/t7.py/t8.py); 31-input pause (pau.py); 25-step dash, cursor swing, zoom, A (fin.py/lock.py); ending end2.py.
- Unzoomed, the stick moves the cursor 1 px per 16 units per step (~0.005 rad); the camera turns only past 50 px. Balls go to the cursor.
- Photos and draws land only on even logic steps. A pause with an ODD gap (min 31 inputs) shifts Pokemon by one step against that.
- Each finished dodge leaves a 3/step sink, so three stacked lifts top out near +830 to +860.
- mkbk2.line() wants CR/CL/CU/CD, not C_Right etc. Wrong names are dropped silently.
- Simulated ceiling at this photo moment is about 5030-5040; other hover starts reached 5050 in simulation only.

## Scripts
Scripts ran in /srv/bz/bfw (copy tools/ there; needs bizhawk/setup.sh and snap-tools/setup_rig.sh first).
- ride2.py: ride with R, save states at each block (bfR_b4.State = start of block 4), log Butterfrees
- pth.py, syn.py, geo.py: flight paths decoded from RAM (exact), cart track
- hv4.py k 4 (k=0..3): extracts wing meshes (mesh0-3.p, needed by fast.py). fast.py: fast scorer; pixels x0.74 (wing textures are see-through)
- ga.py seed seconds lat out.p: search with lift heights free, confirms with the real scorer
- dodge2.py: throws a ball at C and corrects the aim until it dodges (works)

## More notes
- Dodge trick: a Butterfree dodges when a thrown item's flight line passes within 64 units, at any distance. It rises 9.9 a step for 41 steps, then sinks 3 a step.
- A pair can never pass 5000, because there is no bonus pose. A triple can.
- Hover picks can be steered with short R releases before the pick.
