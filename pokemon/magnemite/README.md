# Magnemite (Tunnel) 5100, 2026-12-26
Beats the WR 4620. 5100 = (850 size + 1200 pose) x2 + 1000, on Oak's screen with real inputs. There was no Magnemite TAS before.
- `Magnemite5100.bk2`: BizHawk 2.10, Ares64, 7887 inputs, author Roundy, photo at input 5375. `Magnemite5100.mp4`: video with sound.

## Strategy
All three Magnemites in one photo, at the 250 unit limit where they run away.
1. Hold R and look forward to the room. Magnemite 2 gets scared, flies to Magnemite 1 and sits on top of it, no items needed.
2. Apple 1 brings Magnemite 3 over. Apple 2 (input 5057) leads the pair and Magnemite 3 to each other. The camera direction steers the cart sideways, so everyone stays just over 250 away.
3. When Magnemite 3 gets within 300 of the leader it flies straight at it, close past the camera (+930 or so).
4. A Pester Ball straight at the right edge of the leader, zoom 3 inputs later. The ball hits just as the photo is taken: 1200 pose instead of 1000. Zoomed in, the hit pose lasts exactly one step.

## Mechanics
- Photo record = 8 steps after the first Z step, A at Z+10. Only every second step can be photographed.
- Direct ball hit shows about 10 to 11 steps after the throw, smoke from a ball on the ground about 17.
- They flee under 250 (feet to cart), but not while hit, flying or stacked. Fleeing ones ignore apples.
- Cart sideways speed = 0.005 * sin(heading - view yaw) per step.

## Limits
- Size stays near 850 because of the 250 rule. For this throw the best aim gives 5100 (checked over a full grid). My simulator topped out near 5140 on paper, and it reads about 20 to 50 high.

## Files
tools/ (s3.c simulator, p9f.py planner, j1t.py apple throws, w2.py replay, k14.py ball and photo search, k13.py aim grid in the game's scorer, oak*.py), states/ (savestates plus full input logs from the menu).

## More notes
- Two flying in at once was checked in the simulator only: whole routes stop at 5136 on paper. Placed by hand, the best photo is about 5350.
- The crosshair can lead the view by about 0.215 rad before the view turns.
