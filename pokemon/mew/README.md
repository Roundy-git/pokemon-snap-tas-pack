# Mew barrier (Rainbow Cloud), 2026-12-25, US ROM, BizHawk
- Accept/reject is a per-animation table (0x800AD3C8, 8 entries): Mew animations 0-3 = -100 (rejected), 4-7 = accepted. Barrier itself is never checked.
- 0-3 are every animation used while a barrier is up or Mew is fleeing. 4-7 are used only after the second barrier breaks, and in the end-of-course cutscene (camera disabled).
- Counters: 0x8034AE48 (first barrier hits left, 3), 0x8034AE4C (second barrier, 3). Mew object 0x8034AB94, barrier object 0x8034AB98.
- tools/lib.py: aiming and Mew state reader on top of bizhawk/biz.py. a.py enters the course, d.py throws until both barriers break, f.py takes one photo per phase, k.py opens Camera Check (also adds a RAM-edited copy of photo 1 with a valid animation), gate.py + h.py + s2.py test the ending, q.py/r.py/s1.py try to make the barrier miss the last hit.

## Japanese version, 2026-12-25
- Same accept/reject table (ROM 0x58878) and same 3+3 hit counters. Scoring, Pokemon state, item and detector code match the US ROM apart from addresses; Mew's code differs only in where it reappears after the second barrier and a music volume.
- jp1.py/jp2.py: boot the Japanese ROM, unlock courses by RAM edit, reach Rainbow Cloud. libj.py maps US addresses to Japanese ones. fj.py/kj.py repeat the photo test. A US save does not load (different layout).
- The course ending was not run on the Japanese ROM.
