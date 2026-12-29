# Sandshrew (Valley): 5810, 2026-12-28 (replaces the 5760 below)

5810 = (570 size + 1350 pose) x2 + 1970 same Pokemon, on Oak's screen with real inputs from power-on.
- Sandshrew5810.bk2 (BizHawk 2.10, author Roundy): photo record byte-identical on playback, also with one extra frame at the start. Sandshrew5810.mp4, _photo.jpg, _oak.jpg.
- Same ride as the 5760 up to the 4th lure apple. Then new last throws: apple, Pester Ball at the 1st Geodude, apple, one extra apple. 8 apples and 3 Pester Balls in all. Both other Sandshrews are in the hit pose in the photo, and almost fully visible.
- Found by searching from the saved ride (work/5810/, L2_3) with the aim and zoom checked for each candidate. Best simulated aim 5860, that ride simulated 5840, real 5810.

Tried and dropped in the same round:
- Photo from closer (cart .352-.356, about 490 units) by stalling the cart more: reachable, but the other two then cover the main one or stand badly. Best full plan 5520.
- Pushing the 1st Sandshrew with the others: allowed by the game's code while it pops out (both flags are set, each moves half the overlap). Simulated pictures up to about 5990 with a push of 35, not built into a ride.
- Mains compared in simulated pictures (short runs, fixed spots): 1st 5790, 2nd 5690, eating 5570, 3rd 5520. All searches, not proofs.

# Earlier: 5760, 2026-12-28

5760 = (590 size + 1350 pose) x2 + 1880 same Pokemon, on Oak's screen with real inputs from power-on.
Beats WR 5480 (https://www.nicovideo.jp/watch/sm36287782). No TAS existed.

- Sandshrew5760.bk2: BizHawk 2.10, author Roundy. Played back from power-on, the photo record is byte-identical to the scored one. It needs exact timing: with one extra frame at the very start the photo changes.
- Sandshrew5760.mp4: video with sound through Oak. Sandshrew5760_photo.jpg, Sandshrew5760_oak.jpg.

## Strategy (7 apples, 3 Pester Balls, 3 of the 10 are snap throws)
The FIRST Sandshrew is the main one, caught popping out of the ground (pose 1350). The 2nd and 3rd are brought back to it, close to shore.
1. Snap throw a Pester Ball at the Geodude on the wall by the 3rd Sandshrew (cart .2714 of block 1). It falls and the 3rd pops out.
2. Snap throw an apple for it (.2821).
3. Snap throw a Pester Ball at the 2nd Geodude (.2931). The 2nd Sandshrew pops out.
4. Apples lead both along the shore back to the 1st one. C turns hold the cart still meanwhile (about 1 move per 17 steps).
5. Normal Pester Ball at the 1st Geodude, last apple, turn front, zoom, photo as the 1st Sandshrew is at pop-out time 29.
Roundy's idea of the 2nd one as the main one was compared in simulated pictures; the 1st as main came out higher.

## Mechanics
- A Geodude landing within 600 of an underground Sandshrew makes it pop out: 74 steps, best photo at animation time 28-29 (each later drawn picture loses about 300 points).
- Sandshrews run 2.64 a step to apples, stop about 50 short, and push apart to 136.
- A landing Geodude shakes the camera (15*cos, .3 a step, 59 steps): it also moves throws.
- The centre of the photo must be on the Sandshrew. If it is on the Geodude behind, the photo is a Geodude photo.

## Simulator lessons (work/)
- ss.c/ss.py cart, throws, crowd; ra.py/drv.py search with the photo score; live.py rides throw by throw and replans; aimt.py aim and zoom; fins.py real photo and score; fin2.py BK2; chkm.py playback check.
- Three things made the first photos 200-250 lower than planned: crosshair x differing from the game (read it at 0x80382C14), body shapes too coarse in time, and a wrong hit-ball offset while running. After fixing them: planned 5770, real 5760.

## Limit
Simulated pictures of this setup reach about 5850-5960 without the time to lead, aim and zoom. Best full plan found was 5830 before aiming. That is a search, not a proof.

## More notes
- Read the crosshair x from the game (0x80382C14) after the last throw, before planning the aim. The view alone does not show it.
