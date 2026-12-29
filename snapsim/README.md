# snapsim: one simulator for all courses

Cart, camera, throws and photo score in one place. Checked 2026-12-28 against our own TASes.

## Setup
Needs the BizHawk kit first (`bash bizhawk/setup.sh`), only for fetching new Pokemon poses and scenery.
    mkdir -p /srv/sim && cp -r /mnt/project-files/snapsim /srv/sim/s && cd /srv/sim/s && bash setup.sh
Poses and scenery are kept in /mnt/project-files/snapsim/cache and reused by every thread.

## Use (Python, from /srv/sim/s)
    from cart import *; from lib import *; from search import *
    co=course('river'); q=co.start()          # beach tunnel volcano river cave valley
    kind=co.step(q, 0x10, 0, 0)               # one game step: buttons, stick x, stick y. q.eye q.at q.pos q.blk q.m q.cp
    if kind in(0xA3,0xA2): it=co.throw(q,kind); ev=co.itstep(q.blk,it)   # call itstep in the same step, then once per step
    table=co.landings(q)                      # where every crosshair spot lands (13,431 throws, 0.05 s)
    E=co.road(1, lines=5, every=4)            # camera places along block 1
    s,m=compose(level,block,mons,eye)         # mons: dicts id anim time pos yaw pose spec, best photo Pokemon first
    fast(s,eye,at,m).total                    # score of one photo, about 1 ms
    best_aim(s,m,eye)                         # best aim from one place, under a second
    best_spot(s,m,[e[:3] for e in E])         # rough over all places, then fine on the best 12
    move(s,m,k,pos,yaw)                       # move Pokemon k without rebuilding
    record(level,block,eye,at,mons)           # photo record for /srv/bz/score/score.py
Buttons: A 8000, B 4000, Z 2000, R 10, C up 8, down 4, left 2, right 1. step returns 1 when a photo is taken.
itstep events: 1 ground, 2 ceiling, 3 scenery, 4+k hit Pokemon k. Pass Pokemon as (x,y,z,radius) in sph.
When q.blk changes, call co.shift(old block, item) before itstep.

## Accuracy
| part | checked on | result |
|---|---|---|
| cart and camera | 12 TAS recordings, 6 courses, about 68,000 frames | 92% of the frames compared, all within 0.001 units on position. In the other 8% the recorder mostly caught a half finished step or a pause; I looked at samples only and picked up again after them |
| throws | 66 throws in 11 recordings | start identical in 60 (in the other 6 the throw frame did not line up, probably caught half way); flights and bounces identical apart from half caught frames; whole chain from course start lands within 0.01 (5 throws) |
| photo, placed poses | 36 TAS photos | 31 within 20 points, rest 30 to 120 too LOW |
| aim search | 36 TAS photos, starting from nothing | 34 of 36 end within 20 points of the TAS's own aim or above it, worst 60 below; under a second each |
| photo, random aims | 288 views | 95% within 20 points |

## Limits
- Reads too low (up to 120): Pokemon on thin threads (Kakuna) and tiny far same-Pokemon in the background (Meowth, Butterfree).
- Items, smoke, flames and signs are not drawn in composed photos.
- The Pokemon's own behaviour (walking, reactions, random numbers) is NOT in here; put their paths in from recordings.
- Cart stops (cart held by a Pokemon) have to be set by you: q.stop=1. Camera shake effects and the pause menu are not included.
- Lag: the game sometimes does two steps in one frame. Compare cart positions, not frames.
- Rainbow Cloud has no course file yet (Course(bytes) takes a 4 MB dump). Bobbing depends on how long the intro ran: co.start(wait=steps).
- Always confirm the final photo with /srv/bz/score/score.py.

## Tests
tcart.py (cart), titem.py and tthrow.py (items), tend.py (whole chain), tlib.py (photos), tsearch.py and tspot.py (search). The cart and item tests need the recordings made by tests/rec.lua.
