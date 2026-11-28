# CPL-Pruefung V1 (generiert von make_jlc.py)

Datei: `EMSinterface_V1.0-CPL_JLCPCB.csv`. Alle Koordinaten in mm im **Gerber-Koordinatensystem** (= .brd-Koordinaten + (6.4209, 0.2540) mm), Layer Top, Drehung gegen den Uhrzeigersinn (CCW, y nach oben, wie Eagle/KiCad).

## Methode
JLCPCB platziert mit Ursprung und Drehung des EasyEDA-Footprints der LCSC-Nummer. Fuer jedes Teil wurden die EasyEDA-Pads (`easyeda_cache/<LCSC>.json`, 10 mil, y gespiegelt) auf die Eagle-Pads des V1-Packages gelegt (`p_eda = R(theta)*p_eagle + t`). CPL-Drehung = Eagle-Drehung - theta; Mid X/Y = Position des EasyEDA-Ursprungs auf der Platine. Danach Gegenprobe: EasyEDA-Pads mit (Mid, Drehung) platziert muessen auf den Eagle-Pads liegen (Spalte 'Gegenprobe').
Polaritaetsteile (Dioden, LEDs, Elko, Q1, ICs) wurden ueber die Pin-Namen des EasyEDA-Symbols auf die Eagle-Pads (A/C, +/-, 1..n) abgebildet; die Gegenprobe zeigt, dass Anode/Kathode/Pin 1 auf dem richtigen Eagle-Pad landen.
Annahme `Mid = EasyEDA-Ursprung` (so platziert JLCPCB). 'dC' = Abstand EasyEDA-Ursprung zum Pad-Schwerpunkt der Eagle-Pads (bei symmetrischen Teilen ~0).

| Ref | LCSC | Eagle-Package | Eagle rot | theta | **CPL rot** | Mid X | Mid Y | dC mm | Pad-Restfehler mm | Gegenprobe mm | Pin-1 / Polaritaet | Hinweis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | C107120 | C0805K | 90 | 0 | **90** | 21.183 | 9.793 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C2 | C15850 | C0805K | 0 | 0 | **0** | 34.996 | 8.509 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C3 | C46653 | C0805K | 0 | 0 | **0** | 34.996 | 11.684 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C4 | C1717 | C0805K | 180 | 0 | **180** | 49.021 | 20.574 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C5 | C1744 | C0805K | 90 | 0 | **90** | 50.236 | 4.648 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C6 | C49678 | C0805K | 0 | 0 | **0** | 42.235 | 5.969 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C7 | C49678 | C0805K | 90 | 0 | **90** | 65.793 | 19.463 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C8 | C49678 | C0805K | 0 | 0 | **0** | 48.648 | 26.607 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C9 | C49678 | C0805K | 90 | 0 | **90** | 38.488 | 24.702 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C10 | C15850 | C0805K | 270 | 0 | **270** | 38.488 | 28.829 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C11 | C12891 | C1206 | 180 | 0 | **180** | 28.328 | 31.687 | 0.00 | 0.193 | 0.193 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| C12 | C46550439 | E5-10,5 | 90 | 0 | **90** | 21.026 | 27.877 | 0.00 | 0.040 | 0.040 | EDA 1(1)->Eagle +; EDA 2(2)->Eagle - | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| C13 | C49678 | C0805K | 90 | 0 | **90** | 54.046 | 3.429 | 0.00 | 0.000 | 0.000 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| D1 | C22466362 | SOD123 | 180 | 180 | **0** | 22.931 | 5.969 | 0.00 | 0.200 | 0.200 | EDA 1(A)->Eagle A; EDA 2(K)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D2 | C22466362 | SOD123 | 0 | 180 | **180** | 22.931 | 2.159 | 0.00 | 0.200 | 0.200 | EDA 1(A)->Eagle A; EDA 2(K)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D3 | C22466362 | SOD123 | 180 | 180 | **0** | 22.931 | 13.589 | 0.00 | 0.200 | 0.200 | EDA 1(A)->Eagle A; EDA 2(K)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D4 | C22466362 | SOD123 | 0 | 180 | **180** | 22.931 | 17.399 | 0.00 | 0.200 | 0.200 | EDA 1(A)->Eagle A; EDA 2(K)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D5 | C22466362 | SOD123 | 270 | 180 | **90** | 28.011 | 4.064 | 0.00 | 0.200 | 0.200 | EDA 1(A)->Eagle A; EDA 2(K)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D6 | C81598 | SOD123 | 90 | 0 | **90** | 31.186 | 4.064 | 0.00 | 0.165 | 0.165 | EDA 1(K)->Eagle C; EDA 2(A)->Eagle A | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| D7 | C8598 | SOD123 | 0 | 0 | **0** | 22.931 | 20.574 | 0.00 | 0.200 | 0.200 | EDA 1(-)->Eagle C; EDA 2(+)->Eagle A | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| F1 | C910822 | R0805 | 90 | 0 | **90** | 14.041 | 19.622 | 0.00 | 0.150 | 0.150 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| F2 | C910822 | R0805 | 270 | 0 | **270** | 14.041 | 14.541 | 0.00 | 0.150 | 0.150 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| L1 | C98021 | L3225M | 270 | 0 | **270** | 17.216 | 20.257 | 0.00 | 0.255 | 0.255 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| L2 | C98021 | L3225M | 270 | 0 | **270** | 17.216 | 12.637 | 0.00 | 0.255 | 0.255 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| L3 | C43183 | INDUCTOR_0520 | 270 | 0 | **270** | 33.408 | 27.877 | 0.00 | 0.500 | 0.500 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| LD1 | C84256 | CHIP-LED0805 | 0 | 90 | **270** | 53.093 | 31.051 | 0.00 | 0.050 | 0.050 | EDA 1(-)->Eagle C; EDA 2(+)->Eagle A | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| LD2 | C2296 | CHIP-LED0805 | 0 | 90 | **270** | 61.031 | 31.052 | 0.00 | 0.000 | 0.000 | EDA 1(+)->Eagle A; EDA 2(-)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| LD3 | C2296 | CHIP-LED0805 | 0 | 90 | **270** | 66.428 | 31.052 | 0.00 | 0.000 | 0.000 | EDA 1(+)->Eagle A; EDA 2(-)->Eagle C | Pad-Nummern-Abgleich mit Polaritaets-Mapping |
| OC1 | C92651 | SO8-GW300 | 0 | 90 | **270** | 58.491 | 23.114 | 0.00 | 0.193 | 0.193 | Pin 1 = 1 | Pad-Nummern-Abgleich |
| OC2 | C336082 | SO8-GW300 | 180 | 90 | **90** | 58.491 | 10.414 | 0.00 | 0.193 | 0.193 | Pin 1 = NC | Pad-Nummern-Abgleich |
| P1 | C441236 | MSTBA2 | 270 | 0 | **270** | 10.363 | 17.091 | 0.00 | 0.000 | 0.000 | - | Pad-Nummern-Abgleich |
| P2 | C32713270 | CON-LSTB_04 | 90 | 0 | **90** | 72.461 | 17.082 | 0.00 | 0.000 | 0.000 | Pin 1 = 1 | Pad-Nummern-Abgleich |
| Q1 | C20069155 | SOT23 | 90 | 90 | **0** | 49.157 | 17.104 | 0.33 | 0.146 | 0.146 | Pin 1 = B | Pad-Nummern-Abgleich |
| R1 | C17414 | R0805 | 0 | 0 | **0** | 28.963 | 13.589 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R2 | C53284030 | R2010 | 90 | 0 | **90** | 28.011 | 19.304 | 0.00 | - | - | - | kein EasyEDA-Footprint abrufbar (404): symmetrisches 2010-Chip-Bauteil, theta=0 angenommen |
| R3 | C53284030 | R2010 | 270 | 0 | **270** | 31.821 | 19.304 | 0.00 | - | - | - | kein EasyEDA-Footprint abrufbar (404): symmetrisches 2010-Chip-Bauteil, theta=0 angenommen |
| R4 | C53284030 | R2010 | 270 | 0 | **270** | 35.631 | 19.304 | 0.00 | - | - | - | kein EasyEDA-Footprint abrufbar (404): symmetrisches 2010-Chip-Bauteil, theta=0 angenommen |
| R5 | C17655 | R0805 | 90 | 0 | **90** | 31.186 | 10.731 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R6 | C17713 | R0805 | 0 | 0 | **0** | 34.996 | 5.969 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R7 | C17414 | R0805 | 0 | 0 | **0** | 34.996 | 2.159 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R8 | C149504 | R0805 | 0 | 0 | **0** | 34.996 | 14.224 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R9 | C17673 | R0805 | 270 | 0 | **270** | 50.236 | 12.954 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R10 | C17710 | R0805 | 180 | 0 | **180** | 48.648 | 24.384 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R11 | C17673 | R0805 | 90 | 0 | **90** | 50.236 | 8.509 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R12 | C17772 | R0805 | 90 | 0 | **90** | 43.886 | 24.702 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R13 | C26010 | R0805 | 180 | 0 | **180** | 69.286 | 23.749 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R14 | C17471 | R0805 | 180 | 0 | **180** | 68.651 | 9.938 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R15 | C17384 | R0805 | 90 | 0 | **90** | 43.886 | 21.209 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R16 | C149504 | R0805 | 0 | 0 | **0** | 41.663 | 29.146 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R17 | C17379 | R0805 | 180 | 0 | **180** | 48.648 | 29.146 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R18 | C17630 | R0805 | 270 | 0 | **270** | 66.270 | 26.607 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| R19 | C17630 | R0805 | 90 | 0 | **90** | 62.936 | 29.782 | 0.00 | 0.050 | 0.050 | - | geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei) |
| U1 | C7955 | LM393 | 270 | 0 | **270** | 43.251 | 9.779 | 0.00 | 0.165 | 0.165 | Pin 1 = OUT/A | Pad-Nummern-Abgleich |
| U2 | C371172 | SOT23-6 | 90 | 180 | **270** | 41.346 | 25.019 | 0.00 | 0.000 | 0.000 | Pin 1 = BST | Pad-Nummern-Abgleich |

Groesste Gegenprobe-Abweichung: 0.500 mm (0 = Pad-Mittelpunkte EasyEDA und Eagle decken sich; Werte > 0 stammen nur von abweichenden Pad-Abmessungen/Raster, z. B. Opto 9.38 vs 9.09 mm Reihenabstand, L3 +-2.5 vs +-2.0 mm).

## Hinweise / manuell in der JLC-Vorschau pruefen
- **Eagle V1-Footprints weichen bei einigen Teilen von den EasyEDA-Footprints ab** (siehe 'Pad-Restfehler'): OC1/OC2 (Reihenabstand 9.38 statt 9.09 mm, Pad 1.0 mm statt 1.78 mm lang: Beine liegen auf dem Pad, aber nur ca. 1 mm Auflage), L3 (Pads +-2.5 mm statt +-2.0 mm, 2.5 mm statt 4.2 mm lang), LM393 (Pad 0.635 x 1.65 statt 0.57 x 1.95 mm). Lotbarkeit mit JLC-DFM pruefen.
- Polaritaet in der JLC-Bestueckungsvorschau bei **D1-D7, LD1-LD3, C12, Q1, U1, U2, OC1, OC2** kontrollieren (3D-/2D-Ansicht: Kathodenstrich, Pin-1-Punkt, +-Zeichen).
- 90/270-Grad-Teile (Pruefung der Drehrichtung): C12, D5, D6, LD1, LD2, LD3, OC1, OC2, P1, P2, U1, U2.
