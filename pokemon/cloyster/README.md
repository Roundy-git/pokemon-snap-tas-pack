# Cloyster (River) 5310
(980 size + 1000 pose) x2 + 1350 same Pokemon. On Oak's screen with real inputs; playing the BK2 file gives a byte-identical photo.
Beats the WR 5240 and the 5260 TAS. Files: Cloyster5310.bk2 (BizHawk 2.10, author Roundy), .mp4, _photo.jpg, _oak.jpg.

## Route
- C_Right look moves the cart to the right edge (lat 1), dash released for 161 steps before Cloyster 1 and 116 steps between 1 and 2 (this sets luck, spacing and cart height), then R held.
- Spawns at steps T 2774 / 2944 / 3060 (gaps 170 and 116), all three Cloysters. Photo 110 steps after the third.
- One apple hits the middle Cloyster (thrown 23 steps after spawn 3). It spins 360 extra degrees over 60 steps; the photo catches it turned about 300 degrees, facing the camera.

## Mechanics
- 4 spawn spots, each triggers with the cart within 1000 units: 70% Shellder, 30% Cloyster. Luck depends on the number of R steps.
- Fixed flight paths (486, 433, 429, 459 steps). Items do not change the flight (tested early, late and repeated); a direct hit only adds the 360 spin. The hit sphere is centred 133 above the body.
- Real throw delay is 45 steps.
- The centre pixels must be on the middle Cloyster, otherwise the score drops to about 4600 or 1900.
- Looking sideways moves the cart sideways, also with the stick. C turns stop the cart 16 steps.

## Limits (search, not proof)
- This lineup about 5320. A second hit on the rear Cloyster is worth +30 but cannot land in time. Each step gained on the Cloysters is worth 15 to 25; no way found.

## Files
best/st = input chain (A1.root, then B1_106_161, D3, Zy1, OAK1-3), best/F5310_* = photos. tools: s4.py ride scan, sm.py / sm2.py camera, rt*.py scorer search, s/ simulator, join.py + fin.py BK2, chk3.py movie check.

## More notes
- Hits do not keep Cloysters in the air longer. Early, late and repeated hits were measured: same path, same end.
