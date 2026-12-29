# Pokemon Snap 64 TAS
- Goal: TASes that beat the WR or the best TAS score. Started from Roundy's TAS pack of 29 December 2026.
- Everything is in /mnt/project-files. GUIDE.md is the main file (scoring, method, mechanics, tools, results, open ideas). Read pokemon/<name>/README.md before work on that Pokemon.
- Setup in a new container: `bash /mnt/project-files/install.sh`. It must print 4510. ROM sha1 edc7c49cc568c045fe48be0d18011c30f393cbaf at "/mnt/project-files/Pokemon Snap (USA).z64".
- Search with the fast BizHawk copy (`export BZAPP=/srv/bz/fast`) and the simulator (/srv/sim/s). Score photos with /srv/bz/score/score.py. Use normal BizHawk for pictures, video and the final playback.
- Finished runs: `python3 tases/make_bk2.py /tmp/bk2 [name]`.
- Keep one memory note per Pokemon: result, strategy, limits, dead ends, lessons useful elsewhere.

## Rules that save the most time
- Before any big search, test the simulator on that Pokemon against a recording or a short real ride. Otherwise the time goes into false high scores.
- Rebuild the target photo in the simulator first, then compute a ceiling, then check the spots can be reached. Only then ride.
- Read the game's code for the Pokemon (github.com/ethteck/pokemonsnap). Measure item effects in the game before building on them.
- Ride throw by throw and plan again from the real state. Fix luck, then cart, then aim.
- Only every 2nd step can be photographed.
- C turns stop the cart about 16 steps, which buys time. R uses 4 random draws per step, so R steps can choose luck.
- Simulated scores are not results. Results come from BizHawk with real inputs, on Oak's screen, with a photo that replays identically.

## Best scores so far (Roundy's projects)
- Beach: Butterfree 5010, Lapras 3580, Meowth 4520, Pidgey 5670, Scyther 4600, Snorlax 4080
- Tunnel: Diglett 3940, Dugtrio 4910, Electrode 5250 (tie), Kakuna 4730, Magnemite 5100
- Volcano: Charizard 4500 (tie), Charmander 6710, Rapidash 5840, Vulpix 5730
- River: Bulbasaur 6010, Cloyster 5310, Metapod 4880, Poliwag 5930, Porygon 6070, Shellder 5360, Slowbro 4970, Slowpoke 4540
- Cave: Ditto 6230, Grimer 4370, Jigglypuff 6590, Jynx 4490, Muk 4500, Zubat 5120
- Valley: Dratini 4800, Geodude 4640, Graveler 5980, Sandshrew 5810, Squirtle 6110, Starmie 5110, Staryu 4620
- Roundy was working on Growlithe, Charmander and Bulbasaur on 29 December 2026. Ask before starting those.
- Best open ideas: snap throws on more courses, Arcanine, Sandshrew pushed closer (GUIDE.md, section 3).

## To ask the person
- Author name for BK2 files, how smooth the camera should look, which Pokemon to start with.
