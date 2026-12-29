# Charizard scoring tools
Need the rig in ../../snap-tools (built in /tmp/w/emu). stub.st scores Volcano photos as is.
- z3.py: shows which Charizard pixels are clear (#) or hidden (X). A, B = Roundy's 4480 and 4460 photos from the .fla (0xc60, 0x14c00).
- z5.py: records the cart track end of Volcano to rail.p (needs q109.st).
- rail.py: builds a photo from cart frame, aim offset and flame time. Cart frames after ~1057 are past the end of the course: ignore them.
- mc*.py: random photos around the best window.
