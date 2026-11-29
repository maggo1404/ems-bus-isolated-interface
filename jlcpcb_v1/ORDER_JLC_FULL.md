# Bestellung komplett bei JLCPCB (PCB + PCBA, alles bestueckt) - V1.0

Stand 2026-11-29 (Live-Check Lager/Preise ueber pcbparts.dev/JLC). Mouser-Split-Dateien (`mouser/`, `*_rest.csv`) bleiben unveraendert und werden hier NICHT verwendet.

## 1. Hochzuladende Dateien (alle in `jlcpcb_v1/`)
| Zweck | Datei |
|---|---|
| Gerber/Bohr | `EMSinterface_V1.0-gerbers_JLC.zip` (10 Dateien, inkl. Top-Paste) |
| BOM | `EMSinterface_V1.0-BOM_JLCPCB.csv` (36 Zeilen, 54 Bauteile) |
| CPL | `EMSinterface_V1.0-CPL_JLCPCB.csv` (54 Zeilen, Gerber-Koordinaten, CCW) |

## 2. Aenderungen gegenueber vorherigem Stand
- **P1** C441236 (KF2EDGRC) -> **C90074 Phoenix 1757242 = MSTBA 2,5/2-G-5,08**, das V1-Originalteil: Stifte 1,0 mm quadratisch, V1-Bohrung 1,397 mm = Phoenix-Empfehlung; Pads/Reihenversatz/Steckrichtung wie Eagle (Restfehler 0). Lager 4468, aktiv, 0,27 USD.
- **P2** C32713270 (Vierkant 0,64 mm, Diagonale 0,9 mm) -> **C2883430 XKB X5511WV-04-C35D35-1000**, Rundstift 1x4, 2,54 mm. Eagle-Package `CON-LSTB_04` = 1x4-Stiftleiste (Layer-51-Stifte 0,5 mm, Pad Ø2,0, Bohrung 0,8). Lager 862, 0,17 USD. Stiftdurchmesser (Ø0,5 erwartet) ist **nicht per Datenblatt verifiziert** (Datenblatt-Hosts blockiert); EasyEDA-Footprint empfiehlt 0,91 mm Bohrung. Alternative C509261 (XFCN MH254V, Rundstift, 39k Lager, EasyEDA-Bohrung 1,1 mm - Stiftmass ebenfalls unverifiziert).
- **C12** C46550439 bleibt: Draht Ø0,6 in 1,016-mm-Loch, Raster 5,0 vs 5,08 ok, D10 x 17 mm, ESR 16 mOhm, Ripple 4,7 A@100 kHz (Bedarf ca. 1 A), Lager 12880, Wave-Soldering, Economic. Hinweis: 25 V Nennspannung am 24-V-Bus = wenig Reserve (Polymer vertraegt Ueberspannung schlecht).
- **L3** C43183 bleibt (kein besser passendes 5x5-Teil; Auflage ca. 1,0 mm + 1 mm Aussen-Hohlkehle, loetbar). **OC1/OC2**: Fuss liegt voll auf dem Pad, kaum Spitzen-Hohlkehle, reflowtauglich -> DFM in JLC-Preview pruefen.
- CPL unveraendert (P1/P2 Drehung/Position identisch zu vorher: 270 bzw. 90); BOM, `PARTS_CHECK.csv`, `CPL_CHECK.md` neu erzeugt (`make_jlc.py`).

## 3. Bestellformular
**PCB:** 2 Lagen, 68,9 x 33,6 mm, Single, 1,6 mm, HASL bleifrei, gruen, 1 oz, Menge 5, sonst Standard. Bohrungen: 4 x 3,0 mm NPTH.
**PCBA:** aktivieren, **Economic**, Seite **Top**, Menge 5 (oder 2), Werkzeugloecher "Added by JLCPCB", "Confirm Parts Placement" **ja**. Nach dem BOM-Schritt: alle 36 Zeilen "matched", nichts "Standard Only" (alle 36 sind "Economic and Standard"). Falls THT (C12, P1, P2) in Economic abgelehnt wird: dort DNP und von Hand loeten.

## 4. Lager fuer 5 Boards (live 2026-11-29)
Bedarf je Typ = 5 x Anzahl (+ JLC-Ausschuss/Mindestmenge). Alle Zeilen weit ueber Bedarf. Knappste: **P2 862**, **L3 1631** (Bedarf 5), L1/L2 5885, OC2 8635, C12 12880, P1 4468. Kein Teil niedrig. Preise fuer Rollenteile ggf. mit Mindestmengenaufschlag.

## 5. Kostenschaetzung (nicht verbindlich, JLC-Preisstaffeln 1+ fuer 5 Boards)
| Posten | USD |
|---|---|
| Bauteile (36 Typen, 5 Boards, Staffel 1+) | ca. 16 (+ ca. 1-2 Ausschuss) |
| Extended-Gebuehr: 12 Typen x 3 USD (C107120, C17384, C53284030, C98021, C43183, C910822, C92651, C336082, C371172, C90074, C2883430, C46550439); Preferred/Basic 0 | 36 |
| PCB 5 Stk. (2 Lagen, 69 x 34 mm) | ca. 2-5 |
| Economic-Setup + Schablone + Loetstellen | ca. 10-15 (nicht verifiziert) |
| **Summe ohne Versand** | **ca. 65-75 USD (ca. 56-65 EUR)** |
| Versand (DHL etc.) | ca. 15-25 USD, + deutsche EUSt/Zoll-Gebuehr 19 % auf Warenwert+Versand |
Vergleich: Split (Mouser+JLC-Rest) war lt. `mouser/MOUSER_ORDER.md` ca. 11 EUR teurer; dort stehen P1/P2 jetzt nur noch fuer Handbestueckung.

## 6. Manuelle Pruefung in der JLC-Bestueckungsvorschau
- Alle Teile auf ihren Pads (Gerber-Ursprung-Offset 6,4209/0,2540 ist in der CPL).
- Drehrichtung CCW; 90/270-Teile: C12, D5, D6, LD1-LD3, OC1, OC2, P1, P2, U1, U2.
- Polaritaet/Pin 1: D1-D7 (Kathode = Eagle `C`), LD1-LD3 (Kathode `C`; Pin-Reihenfolge rot/gelb unterschiedlich), C12 (+ links bei Rot. 0), Q1 (B-E-C), U1 Pin 1, U2 Pin 1 = BST, OC1/OC2 Pin 1.
- P1: Steckseite zur linken Platinenkante; P2: Pin 1 links (Footprint: Pin 1 bei -3,81).
- L3 und OC1/OC2: Loetflaeche in DFM ansehen; Randabstand (11 Teile < 2,5 mm: R7, D2, LD1-3, D5, D6, C11, C13, P2, C12).

## 7. Restrisiken
1. P2-Stiftdurchmesser unverifiziert -> Muster/Datenblatt pruefen, sonst P2 DNP.
2. THT in Economic (Wave-Soldering) nur laut FAQ; P1 ragt ueber die Platinenkante (V1-Layout).
3. L3/OC1/OC2 kleine Auflageflaeche, ggf. Nacharbeit.
4. CPL-Drehrichtung CCW und Polaritaetsmapping nicht gegen JLC getestet.
5. C12 25 V bei Bus bis 24 V; LM393 C7955 nur 0..70 C.
6. Kosten (Setup, Schablone, Versand) nicht live von JLC bestaetigt.
