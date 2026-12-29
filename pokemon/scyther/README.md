# Scyther (Beach), BizHawk 2.10 / Ares64, 2026-12-25
- Scyther4580.bk2 / .mp4: scripted run, Oak shows 4,580 (size 990, pose 1300, x2). Never presses R.
- Scyther4460_low_input.bk2 / Scyther_low_input_cues.mp4: low-input example, 4,460.

## 4,580 run, input frames
C-left 4748, pester ball (flush) 4831, apple onto its head, bounces three times, second pester ball lands with the third bounce, Z, A at 5073 (0-based). The two dips overlap and put Scyther about 59 units lower.

## tools
s1.py flush, s7.py apple aim sweep, s8.py last ball + photo, fin.py joins it all into a BK2, h2.py low-input version, mc.py / mc3.py guessed human odds.

## 4,600 run (the cap), 2026-12-25
Scyther4600.bk2 / .mp4. Same run as 4,580 with a small camera swing between the apple and the last ball (moves the cart by ~2 steps) and an exact final aim. Found with tools/s9.py (cart nudges), rf4.py (aim search with the real scoring code), hit.py (hits the aim in BizHawk). The aim is one stick step wide.
