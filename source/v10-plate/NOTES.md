# M2 F87 v10 - the game's own rear plate (prepared 2026-12-25, NOT installed, not tested in game)

Cause: the M2 skeleton OASIS built has no `plate_r` joint (204 joints, stock Cypher 377), so the
game had nowhere to hang its plate. The white "M Power" plate is model geometry standing 3-9 mm proud
of a smooth boot lid (there is no separate frame or recess).

Files here (same sizes as v9): cypher.zft, cypher_mid.zft, cypher_hi.zft. To install, copy the three
over `mods/stream/m2_cypher/` (switch.py / manifest do not know v10 yet).

Changes
* fake plate triangles collapsed: cypher 28, cypher_mid 36 + 36 (two levels), cypher_hi 172.
* unused passenger seat-back joint `seat_back_rf` (no geometry) renamed `plate_r` (name, tag, both
  name indexes) and moved under `boot` with OASIS's own routine (`plateSockets.relink`). That renumbers
  joints 152-162 (windows, windscreen, exhaust, bonnet, boot), so their vertex, collision and crash-damage
  numbers change too; by joint name, geometry and rest places are identical to v9.
* plate_r: (0, -2.1807, 0.457), top leaning 14.7 degrees into the car (stock-like 180 degree turn).

Rebuild: `python build.py` (needs v9), then `node relink.cjs` (needs Desktop/Output/OASIS-Easy/source),
then `python check.py` (draws plate.png).
