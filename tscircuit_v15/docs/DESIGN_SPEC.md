# EMS-Bus Isolated Interface V1.5 - Design Spec (tscircuit)

Quelle der V1-Schaltung: `docs/netlist_v1.json` / `netlist_v1.md` (unveraendert uebernommen, nur V1-Referenz). Rechnungen und Begruendungen: `README.md`, `docs/calc_v15.txt`.
Toolchain/API: `docs/TOOLCHAIN.md`, `docs/TSCIRCUIT_API.md` (Autorouter fragil: einzeln um 0,3..1 mm verschieben, `scripts/export_fab.sh` auswerten; kritische Busleitungen mit `<trace pcbPath>`).

## Ziele
1. V1-Schaltung 1:1 (EMS-Eingang, Gleichrichter, 5-V-Versorgung, RX-Pfad -> OC1, TX-Pfad OC2 -> Komparator -> Q1, P2 4-pol. 1 = 3V3, 2 = MCU_TX, 3 = MCU_RX, 4 = GND fuer einen EXTERNEN MCU, MCU-Helfer R13/R14/R18/R19/LD2/LD3/C7). Kein ESP32, kein USB.
2. Neu: JP1 (offen, ohne Paste) zwischen P2.2 und `MCU_TX`, R27 100 k `MCU_TX` -> 3V3; JP2 entfaellt (P2.1 ist 3V3-Eingang); JLC-2D-Barcode-Feld 8x8 mm + Logo 10x10 mm (Silk).
3. JLC-Basic/Preferred statt Extended: 78L05 statt Buck, LTV-817S statt 6N137/6N136, Ferritperlen statt 4,7 uH, MLCC statt Elko, 100 pF statt 68 pF (siehe README).
4. Galvanische Trennung: nur OC1/OC2 verbinden EMS und MCU; Kupfer-Abstand >= 6 mm (erreicht: Padreihen 7,0 mm, uebrige 8,2 mm).

## Netze (gemeinsamer Vertrag zwischen den Dateien)
| Netz | Seite | Bedeutung |
|---|---|---|
| `GND_EMS` | EMS | Bus-Masse (V1 GND) |
| `V5_EMS` | EMS | 5 V vom 78L05 (U2.1), V1 +5V |
| `EMS_VIN` | EMS | gleichgerichteter Bus hinter D7: C10/C30/C12/C14/C16, U2.3 (V1 VIN) |
| `EMS_N1..N27` | EMS | sonstige V1-Netze (N$xx); entfallen: N23, N25, N26, N29 (Buck) |
| `GND` | MCU | MCU-Masse = P2.4 (V1 MCUGND) |
| `V3V3` | MCU | 3V3 vom externen MCU ueber P2.1 (V1 MCUVCC): C7, R13, R14, R18, R19, R27 |
| `MCU_RX` | MCU | OC1.4 (Kollektor), R13, LD3, P2.3 |
| `MCU_TX` | MCU | OC2.2 (LED-Kathode), LD2, R27.1, JP1.2 (Schnittstellenseite) |
| `P2_TX` | MCU | P2.2 + JP1.1 (Anschlussseite); mit `MCU_TX` nur ueber die offene Loetbruecke verbunden |

## Teile (jeweils `supplierPartNumbers`)
Siehe `fab/EMSinterface_V1.5-BOM_JLCPCB.csv`. 4 Extended (P1, P2, F1/F2, R2-R4), 4 Preferred (D1-D5, Q1, C4, R14), 21 Basic.
- OC1/OC2 LTV-817S-TA1-C C109227: Pad 1 Anode, 2 Kathode, 3 Emitter, 4 Kollektor; OC1 Drehung 270 (LED EMS-Seite), OC2 Drehung 90 (LED MCU-Seite); Schlitz 2 x 12 mm je Koppler.
- U2 78L05G-AB3-R C71136, SOT-89 (1 OUT, 2 GND/Tab, 3 IN), Tab im GND_EMS-Pour + 2 Via.
- L1/L2 Ferritperle GZ2012D601TF C1017 0805; C12/C14/C16 22 uF 25 V X5R 1206 C12891; C10 10 uF C15850; C11 10 uF; C5 1 nF C46653; C1 100 pF C0G C1790.
- Werte: R10 680R C17798, R11 1k C17513, R13/R18/R19 1k C17513, R14 270R C17590, R27 100k C149504, R17 1k2, R9 4k7 (V1), Rest wie V1/V2 (R1 10k, R5 390R, R6 47k, R7 10k, R8 100k).
- JP1: `lib/jumper.tsx` (Pads 1,2 x 1,6 mm, Spalt 0,4 mm, `noSolderPaste`), offen; Silk "TX EN".

## Platine
78 x 70 mm Rechteck (x -55..23, y -35..35), 2 Lagen, 1,6 mm, alles Top. Barriere bei x = 0: EMS links (P1 am linken Rand, Klemme zeigt nach aussen), MCU rechts (P2 vertikal am rechten Rand).
4 x M3 (3,2 mm NPTH) in den Ecken, 4 mm Kupfer-/Bauteil-Keepout. Pours: GND_EMS (x < -3,6) und GND (x > 3,6), beide Lagen, Abstand 7,2 mm (Rand 8,2 mm nach Clearance). Silk: Barcode-Quadrat 8x8 mm bei (13, -23), Logo 10x10 mm bei (11, 23) (`scripts/silk_extras.py`, Gerber-Nachbearbeitung `scripts/postprocess_gerbers.py`).

## Fertigungsregeln (`scripts/check_fab.py`)
Via 0,3/0,6 mm, Ring >= 0,13, Breite >= 0,5 mm Power (V5_EMS, EMS_VIN, V3V3) / 0,4 mm Bus / 0,25 mm Signal, Kupferabstand >= 0,2 mm, Silk >= 1,0 mm Glyphe / 0,16 mm Strich, Paste 100 %, Barriere >= 6 mm (`check_isolation.py`), Rechteck >= 70 mm je Seite.
tscircuit-Einstellungen: `docs/TSCIRCUIT_API.md` "Fab settings".

## Dateien
`index.circuit.tsx` (Umriss, Loecher, Pours, Schlitze, Silk), `src/ems-side.tsx` (EMS-Seite inkl. OC1/OC2 und MCU-Helfer), `src/mcu-side.tsx` (P2, JP1, R27), `lib/` (opto817, sot89, jumper, silk, diodes, thtparts, soic8_lm393, netclass/netdefs, schlayout/schannot),
`scripts/` (export_fab.sh, check_netlist, check_isolation, check_fab, jlc_bom_cpl, cpl_check, calc_v15, postprocess_gerbers, silk_extras, inject_svg, render_png.cjs).
