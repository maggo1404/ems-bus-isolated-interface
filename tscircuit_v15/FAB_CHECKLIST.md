# FAB_CHECKLIST V1.5 (JLCPCB, Economic PCBA)

Stand: Ergebnis von `scripts/export_fab.sh` (tscircuit 0.0.3296). Alle Pruefungen laufen aus `dist/index/circuit.json` und den Gerber-Dateien im ZIP.

## Automatische Pruefungen (alle gruen)
| Pruefung | Ergebnis |
|---|---|
| `scripts/check_netlist.py` | ALL OK: 30 Netze gegen die unabhaengig geschriebene Soll-Netzliste (V1 + V1.5-Aenderungen), jedes Pin gelistet, JP1 offen, nur OC1/OC2 auf beiden Seiten |
| `scripts/check_isolation.py` | OK: Kupfer EMS<->MCU >= 8,2 mm (Pours/Leiter), Opto-Padreihen 7,0 mm, nichts in den Schlitzen/keepouts, kein Kupfer quert x = 0 |
| `scripts/check_fab.py` | 0 FAIL, 0 WARN: Via 0,3/0,6, Ring >= 0,13, Leiterbreite (Power 0,5 / Bus 0,4 / Signal 0,25), Abstand >= 0,2, Randabstand, Pour-Slivers, Silk-Hoehe/Strich (gemessen im Gerber), Pin-1-/Polaritaetsmarken, **Barcode 8x8 + Logo 10x10 mm**, Paste 100 % (JP1 ohne Paste, gemeinsame Maskenoeffnung), Economic-Regeln, **Rechteck 78 x 70 mm (alle Seiten >= 70), 4 x M3 in den Ecken** |
| `scripts/cpl_check.py` / `docs/CPL_CHECK.md` | CPL-Ursprung/Drehung je Teil aus den EasyEDA-Footprints (OC1/OC2: Rest 0,000 mm; U2 nur ueber Pads 1/3) |
| `scripts/jlc_economic.py` | alle 29 BOM-Nummern "Economic and Standard" |
| tscircuit | kein Autorouting-Fehler (`dist/index/errors.json` existiert nicht) |

## Bestellformular
2 Lagen, 1,6 mm, FR4, Oberflaeche HASL oder ENIG, Gruen/Schwarz (Economic), Stueckzahl 2-50, PCBA Economic, Top-Bestueckung. Dateien: `fab/EMSinterface_V1.5-gerbers.zip`, `-BOM_JLCPCB.csv`, `-CPL_JLCPCB.csv`.
Der "2D-Barcode"-Platz (8x8 mm, Silk-Quadrat bei x 9..17, y -27..-19) in JLCs Optionsschritt auswaehlen ("Specify Position"). Panelisierung/Mausebisse macht JLC (Economic).

## Manuell in der JLC-Vorschau pruefen
- Drehung/Polaritaet: OC1/OC2 (Pin 1 = Punkt neben dem Pad, Anode), U2 (78L05, Tab links vom Pinfeld), D1-D7 (Kathodenstrich), LD1-LD3, Q1.
- Barcode-/Logo-Bereich frei; JP1 ohne Paste und mit gemeinsamer Maskenoeffnung; P1/P2 (Wellenloeten) bestueckt.
- DFM: Pad-Randabstand einiger 0805 < 2,5 mm vom Rand? (Bauteilkoerper >= 2,5 mm: alle Teile liegen weit innen, `check_fab` OK).
- Schlitze 2 x 12 mm unter OC1/OC2 als Fraeskontur (im Edge-Cuts-Layer als Ausschnitt) erkannt.
