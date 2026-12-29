# Bulbasaur 6120 (2026-12-29) - exact River simulator
Photo 6120 = (1000 + 1200) x2 + 1720. Finals in ../6120/. Winning plan top/03897_g2006_744742.p, photos PH_6120.p (first entry). A second plan (PH_tC.p) also gave 6120.
Build: setup.sh of bizhawk, snapsim in /srv/sim, this folder as /srv/rv, pa.*/pe.c/cm.py/c1.py/pos*.py/pol.py/lay.py in /srv/bu, then mk.sh.
- rv.c exact cart + 3 Bulbasaurs + apples + Pester Balls (positions and animation times match real rides of 400 and 750 steps). an.c throw search, sr.py wrapper.
- ga.py gathers all three early (start states m1600/m1800 from the 6010 ride), mkg.py saves those as starts, s3.py search, s5.py polish, ex.py full score.
- r5.py ride a plan, a2.py aim, ph2.py real photos, fin.py chkm.py BK2 and check, record.sh video (run as user ubuntu with its own --config).
Reaction rules: see rv.c and the memory note.
