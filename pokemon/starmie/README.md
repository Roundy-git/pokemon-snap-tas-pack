# Starmie (Valley) TAS: 5110, beats Icy's TAS 5020 (2026-12-29)
5110 = (990 size + 1000 pose) x2 + 1130, on Oak's screen; the photo plays back byte-identical. Built on Icy's file (same until line 8066), author Icy, Roundy. Main one is Starmie 3, right behind it Starmie 2, the 1st is far away.
Starmie5110.bk2, Starmie5110.mp4 (sound), Starmie5110_photo.jpg, Starmie5110_oak.jpg.
## How the ride works
1. Pause 43 frames (the Staryus' circle angle keeps turning), then start R (dash) only 91 frames after unpausing. Both together set the vortex arrivals: 2nd Starmie comes out 116 to 117 steps after the 1st, the 3rd 6 steps after the 2nd (Icy: 117 and 13). Pause alone could not get under 12.
2. R held or not changes the random numbers by 4 a step, so the number of steps without R before each exit picks the spin of Starmie 2 and 3 (planned spins came out exact).
3. C_Right (moves the cart sideways) only after all three are in the vortex, otherwise it changes the arrivals.
4. After the exits R only sets the cart position. Zoom does not change the random numbers. Turning toward the Starmie adds a few lag steps, so fix the camera turn first.
5. Tilt past the zoomed limit: aim up before zooming.
Room left: about 20. With free facing of all three, 17 vortex timings and only swim timings that occur in real photos (offset 0 or +.8, 731 photos), the search tops out at 5130. The older 5180 used swim timings that do not occur (placed, or half-updated reads from the recorder: use photo records, not live reads). Real photos of 4 more rides with the 1st facing away: 5110 again.
Icy's photo: 1000 size + 1000 pose, x2, + 1020 (2nd Starmie 554 of 579 px clear, 1st one far away 68 px). The simulator gives exactly 5020.
## Rules (src/valley/7A5F10.c Staryu, 7A6D50.c Starmie)
- From cart position 5.5 each Staryu leaves its circle when it lines up with the vortex, flies in, sinks. The k-th one to arrive always calls Starmie k.
- A called Starmie waits 60 steps x (number of Starmies waiting, itself included), then flies a fixed path at 15 units a step.
- So: 2nd comes out 60+ steps after the 1st. 3rd can come out right with the 2nd only if the 2nd arrived just before the 1st came out and the 3rd just after. 1st to 3rd is never under 120 steps (about 1800 units along the path). Start pause changes none of this.
- Start pause freezes cart and Staryus but the circle angle keeps turning: free choice of when each Staryu leaves (Icy used it, frames 8072 to 8128).
- Animation time = steps x .8 mod 80, which animation is a 50/50 pick, spin 2 to 4 degrees a step from a random angle. A direct Pester Ball hit turns it 6 degrees a step for 60 steps ON TOP of its spin (one full extra turn, then the old spin goes on; path speed unchanged; apples and near misses do nothing). So a photo less than 60 steps after the hit sees it turned by 6 x steps: a way to pick the facing without random numbers. Tested in the game 2026-12-29 (work/t46.py): hits turned Starmie 3 by 6, 12, 18, 24, 30, 42 degrees, path unchanged. Roundy: the burst stays out of the way. In the 5110 ride free facing of 2 and 3 simulates at 5120 only (work/t43.py).
- Paths: work/pth.py, gl.py (exact, checked in the game). No glitch steps on them.
## Searches (simulated)
- Real rules: 5180 best (confirmed 5180 by the game's scorer), camera about (11411,-7089,19609), steps 1st 317, 2nd 206, 3rd 194. Placed animations and angles.
- Random spins as in the game: 1637 random draws, best 5080, 6 at 5060 or more.
- Camera allowed off the road up to 300 units (stand-in for the cart glitch): 5210, so not worth it.
- Without the waiting rule (not possible): 5460 in a short search.
Files: ride tools work/t9 to t42.py (t33 = search over spins with exact animation times, t37 = ride states, t38/t39 = ride to the spot and score, t40 to t42 = real photos), mk.py (BK2), st/T15.State; earlier: work/real.py (optimizer), run1-4.py, draw.py (random spins), fin.py (game scorer), pic.py; needs /srv/sim/s, /srv/star, /tmp/sp.py. st/: states of Icy's ride at frames 7700, 8000, 8400.
