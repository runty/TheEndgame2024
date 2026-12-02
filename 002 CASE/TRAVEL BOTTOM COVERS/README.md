# Endgame travel bottom covers

Choose the STL that matches the assembled keyboard. The smooth face goes against the bag. Two flexible clips catch the outer case ends, and four small seats carry the keyboard on its case rim. The closed 0.8 mm floor covers the sockets, solder joints and battery tray. Two shallow ribs stiffen the floor.

| Keyboard | Print file | Bed footprint | Estimated PETG |
| --- | --- | --- | --- |
| Wired RP2040-Zero, original or Rev A aluminum case | [RP2040-Zero STL](Endgame_Travel_Cover_RP2040_Zero.stl) | 230.4 × 105.4 mm | 29.2 g |
| Standard wireless nice!nano | [nice!nano STL](Endgame_Travel_Cover_NiceNano.stl) | 234.4 × 105.4 mm | 29.6 g |
| Wireless nice!nano with Cirque | [nice!nano Cirque STL](Endgame_Travel_Cover_NiceNano_Cirque.stl) | 250.4 × 105.4 mm | 31.6 g |

![Inside of the standard nice!nano travel cover, with end clips and shallow ribs](travel-cover-preview.png)

## Print and fit

Print at 100% in the supplied orientation, smooth side down and clips up. All three sliced on a 256 mm Bambu X1 Carbon bed with generic PETG, a 0.4 mm nozzle, 0.20 mm layers, two walls, and supports and brim off. The Cirque version leaves little room for a brim. Masses are slicer estimates.

Unplug the keyboard. Match the angled front of the cover to the thumb row. Hook one end over the case, then ease the opposite clip outward and lower the case onto the four seats. To remove it, flex one clip outward with your thumb and lift that end of the case. The cover is intended for snag protection during transport.

For the first fit, check that the case rests on all four seats and the clips engage with light finger pressure. Feet attached directly to the case rim should clear the four seats on the outermost 1.65 mm of the two side edges. Each seat is 8 mm long, centred about 38 and 78 mm behind the frontmost tip. If a foot sits on a seat or a clip takes force, lift the keyboard out and check the obstruction.

In CAD, the interior clears the entire PCB footprint for items projecting up to 4.5 mm below the board, with at least 0.5 mm to the floor ribs at that depth. Taller feet, untrimmed pins, unusually tall screw heads or a loose cable loop need checking on the assembled keyboard. The two clips and four seats bear on the housing. The three case meshes, both wireless trays, and the keycap envelopes clear the covers in their seated positions. Clip retention, repeated flexing and floor deflection under a packed bag still need a physical print test.

[Cover generator](../../tools/build_travel_covers.py)
