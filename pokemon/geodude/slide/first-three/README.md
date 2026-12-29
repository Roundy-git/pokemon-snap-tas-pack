# The first three Geodudes (Valley), Icy's Sandshrew slide

Icy's video (https://www.youtube.com/watch?v=lz1uwRN7Xr0) shows this set. The Geodude lands on two standing Sandshrews and slides to the river, in front of the cart.

## Result
No photo from this set beats the WR (4,450) or TAS (4,460) so far. This is a search result, not a proof.

- Alone at the river, the 2nd or 3rd Geodude scores 4,000 at most (real scoring code, simulated positions). That is also the most a single Geodude can score.
- 4,450+ needs a second Geodude in frame worth 450+, so roughly 250 clear pixels, within about 28 degrees of the first.
- The others stand too far to the side. Best simulated with them on their walls: about 4,050. With another one moved in close behind: about 4,600 to 4,790 (positions forced, not played).
- Moving one there: herding the 1st Geodude with a Sandshrew walking to apples. In BizHawk, 5 apples moved it only about 150 of the roughly 900 units needed, and the cart was at the photo spot by then. Only one Sandshrew was used.
- Sliding two Geodudes into one photo without herding: about 4,300 at most (simulated slides, approximate score formula).
- Two Sandshrews herding the 3rd Geodude (simulated only): gets to the edge of 4,450 in the best case. It would take about 14 throws, and by estimate the cart passes the photo spot first. Not tried in BizHawk.

## The slide in BizHawk
- 1st ball knocks down the 2nd Geodude, and its landing wakes its Sandshrew. Geodude climbs back up.
- One apple makes the Sandshrew stop at about (1577, 1101). 2nd ball at the Geodude 72 to 82 steps (1/60 s) into shrew_placed.State.
- It then slides 370 to 400 units toward the river, to about (1390, 910), with one Sandshrew. It stopped roughly 150 to 200 units short of the river spot that scores 4,000. No photo was taken.
- The Sandshrew hops after eating. A hop lifts its collision sphere and ends the slide, so ball timing matters.
- Sandshrews don't react to touch (Sandslash do, they leap).

## Two Sandshrews in BizHawk (like the clip)
- Ball at the 1st and 2nd Geodude (course position 0.27 to 0.28), apple at (1193, 1200), apple at about (1572, 1083). Both Sandshrews end up side by side at the landing spot (two_shrews_placed.State).
- 28 tries over 4 placements and different ball timings: most slide under 50 units, the best about 390, to (1404, 900). Not farther than with one Sandshrew. Icy's gets farther, so a better placement or timing exists.

Files: ap2.py (place both), ap.py (place the Sandshrew), bl.py (ball timings), sl.py (step log), h.py / beam.py / herd_sim.c (herding). They need the rig in /srv/bz of the thread that made them.
