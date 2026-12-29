# Lapras (Beach): 3580 TAS and repeatable lineup

Lapras3580.bk2 / lapras_3580_bizhawk.mp4 (BizHawk 2.10, author Roundy): Oak shows 3580 (size 530, pose 1000, x2, same Pokemon 520). Old TAS 3570, WR 3560.
Same setup as below, plus R held for 12 frames (about 3.6 s before photo 3) so the cart rolls slightly further. The final aim must be exact to one stick step: one step sideways scored 3500. TAS only.

Lapras3530.bk2 (BizHawk 2.10, author Roundy): full setup from the course menu, Oak shows 3530 (size 510, pose 1000, x2, same Pokemon 510).

## Setup
1. Reset the console.
2. River: press Start as soon as you get control (within 1.3 s), Retry. Same again, but Quit.
3. Tunnel: pause any time in the first 20 s and pick Retry. Do that 3 times (4 starts in total). On the 4th, Quit.
4. Beach: no R, no C buttons, no items. Don't touch the stick until you hold Z facing forward, then keep holding Z to the end.
5. Photo 1 (RNG steps 1168-1400 after the course loads, about 4 s): just right of the far palm tree, red dot.
6. Photo 2 (steps 4334-4636, about 5 s): the Lapras in open water, slightly right, red dot.
7. Photo 3 (steps about 6760-6790): the big one, with the two others left and right.

RNG draws after each step from reset: 377, 763, 785, 801, 829, 857. Beach then loads the last two blocks at 7765 and 10557.
60 steps = 1 second. Emulator only, not tested on console.

tools/: search scripts (sw6.py = all course sequences, rank.py), bz1.py (menus in BizHawk), ridea.py + bz3.py + bz5.py (ride), build.py (BK2). They expect the rigs from ../bizhawk and ../snap-tools.

3580 tools: rt2.py (records real cart positions), act3.py / grid.py (aim search on the stick's own steps, real scoring code), play.py (plays an aim in BizHawk), build3.py + film3.py (BK2, video).
