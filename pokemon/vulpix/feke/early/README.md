# Knock one over FIRST, then lead the other two over (Roundy's idea, 2026-12-28)
Simulator only, no ride in the game. Best with the camera turn counted: 5733 (pool/DR_05733*), exact simulator. Too little gain, so not ridden.
- Start state N2 (q 3.011). Three throws: apple, Pester Ball, apple. Photo at q 3.095, 66 steps after the last throw. Down one 228 from the cart, runners 278 and 320, facing the camera.
- Fast copy without the real camera turn read up to 5760 (EH_05760); the exact one gives that ride 5722.
- Other families: 5620 (N2, APAA), 5550 (K1). Made up starts (pert.py: the lured pair turned, V2 shifted) were all worse than the real N2.
- Order: e/pre1.py (starts with one down, others not startled) -> e/lead.py (SD= seeds, TS= temperatures, QN= earliest place) -> e3/deep.py (exact, camera turn). an4.c = an2.c plus DOWN (photo only while one is down): liban4 with -DFASTC, liban5 without.
