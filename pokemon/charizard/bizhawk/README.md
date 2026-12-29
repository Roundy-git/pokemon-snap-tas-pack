# Charizard 4500 in BizHawk 2.10 (Ares64), 2026-12-24
Charizard4500.bk2: starts from the savestate inside NewSnorlax4060.bk2, picks Volcano, whole course with real inputs, no R, stick never above 45 of 80. Ends on Oak's 4500.
Input frames (60 a second):
- 4770 A: apple at the Moltres egg, no aiming
- 7204 C-left, small stick move, 7280 B: pester ball knocks Charmeleon into the lava
- 7449 and 7487 C-right: face right until the cart is hard against the right side
- 7704 C-left: face forward; 7741 hold Z
- 8083 C-left while zoomed (did nothing visible the first time), 8106 again; slow stick pan onto Charizard
- 8217 let go of Z, 8230 A: apple, 8241 hold Z, flame starts 8267
- 8329 A: photo (flame time 37.2). Course ends at 8338.
tools/: closed-loop bot (b8.py), stick-exact landing (land.py), search of reachable aims with the real scorer (lat2.py).
