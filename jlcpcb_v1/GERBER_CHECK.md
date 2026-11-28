# Gerber-Pruefung V1 (generiert von make_jlc.py)

## Dateien im Original-ZIP

| Datei | Rolle | Bytes |
|---|---|---|
| EMSinterface_V1.0.GBL | Bottom Copper | 45809 |
| EMSinterface_V1.0.GBO | Bottom Silkscreen | 14288 |
| EMSinterface_V1.0.GBP | Bottom Paste | 105 |
| EMSinterface_V1.0.GBS | Bottom Soldermask | 538 |
| EMSinterface_V1.0.GKO | Board Outline | 21624 |
| EMSinterface_V1.0.GTL | Top Copper | 110184 |
| EMSinterface_V1.0.GTO | Top Silkscreen | 99497 |
| EMSinterface_V1.0.GTP | Top Paste | 3317 |
| EMSinterface_V1.0.GTS | Top Soldermask | 3681 |
| EMSinterface_V1.0.XLN | Excellon Drill (PTH+NPTH) | 762 |

Fehlende Pflicht-Layer: keine
Einheiten/Format: %MOIN*% (inch, FSLAX25Y25 = 2.5); Bohrdatei: Excellon M72 = inch, Format 2.4

## Ursprung / Kontur
- Kontur im Gerber (GKO): x 6.421..75.306, y 0.254..33.899 mm => 68.885 x 33.645 mm
- Dimension im .brd: x 0.000..68.885, y 0.000..33.645 mm => 68.885 x 33.645 mm
- **Gerber-Ursprung = .brd-Ursprung + (6.4209, 0.2540) mm** (Eagle schreibt das Gitter-Offset in die Koordinaten). Alle CPL-Koordinaten werden um diesen Versatz verschoben, damit sie im Koordinatensystem der Gerber-Dateien liegen.
- Kontur-Abmessungen identisch: ja

## Pad-/Paste-/Maske-Abgleich gegen das .brd (SMD-Pads: 125)

| Layer | Flashes | Pads ohne Flash | Flashes ohne Pad |
|---|---|---|---|
| GTP Top Paste (Stencil) | 125 | 0 | 0 |
| GTS Top Soldermask-Oeffnungen | 137 | 0 | (THT/Vias/Fuellung, n/a) |
| GTL Top Copper (SMD-Flashes) | 171 | 0 | (THT/Vias/Fuellung, n/a) |

- Paste-Oeffnungsgroesse = Padgroesse 1:1 (Eagle-Standard, keine Reduktion): ja, alle
- Bottom Paste (GBP): 0 Flashes (kein SMD-Teil auf der Unterseite => leer ist korrekt)
- Elemente auf der Unterseite (mirrored): keine

## Bohrdatei
- 52 Bohrungen: 44 x 0.800 mm, 2 x 1.016 mm, 2 x 1.397 mm, 4 x 3.000 mm
- Erwartet aus .brd (THT-Pads + Montagebohrungen + Vias): 52; nicht gefunden/abweichend: keine; ueberzaehlige Bohrungen: 0
- Eine einzige Excellon-Datei fuer PTH und NPTH (Eagle-Standard). JLCPCB trennt selbst: Bohrung mit Pad = PTH, die vier 3.0-mm-Montagebohrungen ohne Kupferpad = NPTH. Beim Upload in der JLC-Vorschau kontrollieren.
- Die vier 3.0-mm-Montagebohrungen sind zusaetzlich als Kreis auf dem Kontur-Layer (GKO) gezeichnet (Eagle-Standardverhalten); JLCPCB fraest/bohrt sie nur einmal.

## Ergebnis
- `EMSinterface_V1.0-gerbers_JLC.zip` = alle 10 Dateien byte-identisch aus `gerber/EMSinterface_V1.0-GERBER.zip` uebernommen: ja
- Top-Paste vorhanden und deckt alle 125 SMD-Pads: JA
- Renderings: render/top_composite.png, render/bottom_composite.png, render/top_paste.png (Top-Ansicht; Bottom gespiegelt wie von unten gesehen)

## Abstand der Pads zur Platinenkante (JLC: Bauteilkoerper >= 2.5 mm Abstand zum Rand)

| Ref | Pad-Abstand zur naechsten Kante mm |
|---|---|
| R7 | 1.15 |
| LD1 | 1.20 |
| LD2 | 1.20 |
| LD3 | 1.20 |
| D2 | 1.20 |
| D5 | 1.21 |
| D6 | 1.21 |
| C11 | 1.31 |
| C13 | 1.52 |
| P2 | 1.64 |
| C12 | 2.28 |

11 von 54 Bauteilen haben Pad-Aussenkanten naeher als 2.5 mm an der Platinenkante (Koerper meist 0.3-0.6 mm weiter innen als die Pad-Kante, bei P1/P2/C12 ist der Koerper groesser als die Pads). JLCPCB fuegt bei Unterschreitung ggf. Prozessraender hinzu oder meldet es in der DFM-Pruefung; das Layout ist fix (V1) und wird nicht geaendert.
