# Dugtrio 4910, BizHawk TAS

Dugtrio4910.bk2: BizHawk 2.10, Ares64 core, Pokemon Snap (USA). 8,240 input frames (2:17). It starts from the savestate inside NewSnorlax4060.bk2 (the course menu), so nothing else is needed besides the ROM. Author line: Roundy. The starting savestate comes from CoolHandMike and KM's BK2.

Played from the start in BizHawk 2.10 for Linux: the photo came out byte-identical to the one found in the search and Oak's screen shows 990 size, 1000 pose, x2, 930 same Pokemon = 4910 (oak_4910.png). Not played on Windows.

## Route
1. Stick down, A, A: Tunnel. Hold turbo.
2. Photograph Diglett 1 and Diglett 2 as they pop up, then hit Pikachu with a pester ball before it walks off.
3. Photograph Diglett 3, the single Dugtrio and the pair.
4. Turbo, C-right, C-right again 18 drawn frames later (sets the left/right position), short stretch without turbo.
5. Look right a little, zoom about 1.4 s before the photo, slow swing onto the trio, shoot at look-around animation time 5.85.
6. Pause, Quit Course, pick the sixth photo, show Oak.

## Camera movement
Stick is at most 53 of 127 in the ride and at most 31 in the final aim, ramped up and down. The remaining quick turns are C-button turns, which the game does by itself. Final aim is still exact to about 0.0001 radians, so this is a TAS shot, not a human strategy.

## Numbers for the photo
Camera x 812.85, y 480.41, z 1742.52 (block 4). First Dugtrio 766 clear of 777 px, second 366 of 404, third 191 of 193.

tools/ has the scripts (they use ../../bizhawk/ and the scoring rig).
