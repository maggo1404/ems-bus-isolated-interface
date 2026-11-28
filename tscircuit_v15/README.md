# EMS-Bus Isolated Interface V1.5 (tscircuit)

Platine 78 x 70 mm, 2 Lagen, 1,6 mm, alle Bauteile Top, JLCPCB Economic PCBA. EMS-Bus links (P1 am linken Rand), externer MCU rechts (P2 am rechten Rand),
galvanische Trennung nur ueber die Optokoppler OC1/OC2. **V1.5 = V1-Schaltung (kein ESP32, kein USB) mit JLC-Basic/Preferred-Teilen**: 53 bestueckte Teile, 29 BOM-Zeilen,
davon nur **4 Extended-Typen** (V1 in `jlcpcb_v1/`: 12). `tscircuit/`, `tscircuit_devkit/`, `jlcpcb_v1/`, `enclosure*/` wurden nicht veraendert.

| Datei | Inhalt |
|---|---|
| `index.circuit.tsx`, `src/ems-side.tsx`, `src/mcu-side.tsx`, `lib/` | Design (tscircuit 0.0.3296) |
| `fab/EMSinterface_V1.5-gerbers.zip`, `-BOM_JLCPCB.csv`, `-CPL_JLCPCB.csv` | Fertigungsdaten (`scripts/export_fab.sh`); `-HANDSOLDER.csv` ist leer (nichts von Hand) |
| `docs/img/pcb.png`, `pcb_bottom.png`, `assembly.png`, `schematic.png/.svg` | Renderings |
| `docs/calc_v15.txt` (`scripts/calc_v15.py`) | alle Rechnungen unten, reproduzierbar |
| `FAB_CHECKLIST.md`, `docs/DESIGN_SPEC.md`, `docs/CPL_CHECK.md` | Checkliste, Spezifikation, CPL-Ursprung/Drehung je Teil |

## Funktion (wie V1)
EMS-Bus P1 -> Sicherungen F1/F2 -> Ferritperlen L1/L2 -> Schottky-Bruecke D1-D4 (+ C1, Klemme D5) -> D7 -> VIN -> **78L05** -> 5 V (V5_EMS, EMS-seitig).
RX: Komparator U1A (V1-Schaltung unveraendert) -> LED von OC1 (Kathode an U1.1, Anode ueber R10 an 5 V); OC1-Kollektor = `MCU_RX` (R13 nach 3V3, LD3), idle high, Pegel invertiert wie bei V1.
TX: `MCU_TX` (P2.2 ueber **JP1**) = Kathode der OC2-LED (Anode ueber R14 an 3V3); OC2-Kollektor `EMS_N15` (R11 nach 5 V, C5) -> U1B (IN-) -> Q1 -> Busbelastung ueber R2-R4. TX low = Senden, wie V1.
P2 (4-pol., 2,54 mm, vertikal am rechten Rand, Pin 1 oben): **1 = 3V3 (Eingang, der externe MCU versorgt die MCU-Seite), 2 = MCU_TX, 3 = MCU_RX, 4 = GND**.
Neu: **JP1** (offene Loetbruecke, keine Paste, "TX EN") in der TX-Leitung P2.2 <-> `MCU_TX`, **R27 100 k** `MCU_TX` -> 3V3, 8x8-mm-JLC-2D-Barcode-Feld (Silk) und das Black-Swan-Logo 10 x 10 mm (Silk).
**JP2 entfaellt**: es gibt keine 3V3-Quelle auf der Platine (wie V1 liefert der MCU 3V3 ueber P2.1), also gibt es nichts, was ueber P2.1 ausgegeben werden koennte.

### JP1 / Bus-Idle mit dem neuen Optokoppler (Pruefung)
JP1 offen: `MCU_TX` haengt nur an R27 (-> 3V3), OC2-LED und LD2 (beide Anode an 3V3). Beide Seiten der LED liegen auf 3V3: kein LED-Strom, OC2 sperrt, `EMS_N15` = 5 V (R11) > 0,6 V Referenz,
U1B-Ausgang low, Q1 aus = **Bus idle**. Ist 3V3 aus (0 V) gilt dasselbe. Der LTV-817 hat ICEO <= 100 nA bei 20 V -> 0,1 mV an R11, kein Fehlsignal. Reverse-Spannung an der LED <= 3,3 V (max. 6 V).
JP1 geschlossen und MCU-Pin hochohmig/Reset: R27 haelt `MCU_TX` auf high = idle (besser als V1, wo der Pin ohne Pull-up schwebte). Treiber low = Senden; R27 zieht dann nur 33 uA.
Nicht ergaenzen: Pull-down oder Verbindung nach GND (wuerde dauernd senden). Ab Werk ist JP1 offen: **die Platine kann nicht senden**, bis JP1 gebruecket wird.

## Aenderungen gegenueber V1 (Nutzerentscheidungen, mit Rechnung; Details/Zahlen `docs/calc_v15.txt`)

### a) JW5017S-Buck -> 78L05 (U2, UTC 78L05G-AB3-R, C71136, Basic, SOT-89, 30 V, Dropout 1,7 V @ 40 mA; Pinout 1 OUT / 2 GND (Tab) / 3 IN per EasyEDA)
Entfallen: U2 JW5017S, L3, R12, R15, R16, C9 (Extended: JW5017S, 4,7 uH 5x5, 1k3). Neu: 78L05, C10 10 uF + C30 100 nF am Eingang, C11 10 uF + C6/C8/C13 100 nF am Ausgang.
Busspannung: V1-Auslegung 15 V (C12 25 V, PTC 24 V); die Rechnung deckt bis 24 V ab. Hinter Bruecke (2 x ~0,35 V) und D7 (~0,25 V): VIN = Bus - 0,95 V.

| Groesse | Wert |
|---|---|
| Last 5 V (idle, Bus high) | LD1 2,6 + U1 1,0 + R9 1,0 = 4,6 mA + Iq 2 mA = **6,6 mA** (max. Iq 5,5 mA: 10,1 mA) |
| Last 5 V beim Empfangen/Senden | + R10 5,3 mA (nur Bus low) + R11 4,8 mA (nur TX low) = 16,7 mA typ., **21 mA worst case** |
| **Busstrom** (zusaetzlich R1/R5/D6-Referenz 1,0..2,2 mA) | **idle 7,6 mA @ 12 V, 7,9 mA @ 15 V, 8,8 mA @ 24 V**; worst case 22..23 mA. Senden: + Q1-Last V/204 R = 74 mA @ 15 V (118 mA @ 24 V), unveraendert gegenueber V1. V1 (Buck) zog idle ca. 4 mA: **ca. +4 mA**, nicht +15 mA, weil die 6N13x-Versorgung und die hohen Opto-Ströme entfallen. |
| **Verlustleistung 78L05** | 15 V idle 60 mW, 15 V beschaeftigt 137 mW, **24 V worst case (21 mA) 351 mW**: dTj = 42 K bei Theta_JA 120 K/W -> 102 degC bei 60 degC Umgebung, 127 degC bei 85 degC (Grenze 125 degC, Thermal Shutdown vorhanden). Kupfer: Tab-Pad (5,4 x 1,9 mm) im GND_EMS-Pour (oben + unten) mit 2 Via-Stitches. |
| Typisch 15 V / 40 degC | 137 mW -> Tj ca. 56 degC |

Das Eingangs-Abfangen (V1: 2200 uF) ist fuer den Regler unnoetig gross, siehe unten. Offen: Ausgangs-Stabilitaet mit Keramik-Cout (10 uF X5R, ESR ~ 5 mOhm) bei bipolarem 78L05: laut Familien-Datenblatt unkritisch, **am Prototyp mit Oszilloskop pruefen** (Testplan). Eingang kurzzeitig > 30 V (Hot-Plug/Burst) ist nicht abgefangen: bei Bedarf TVS (z. B. SMAJ24A, Extended) nachruesten.

#### Pufferkondensator C12/C14/C16 (hold-up)
Anforderung: Bus-Low-Phase ueberbruecken (Break ca. 1,15 ms = 11 Bit, laengste Datenphase 9 Bit = 0,94 ms; mit Reserve **2 ms**, Annahme Bus im Low-Zustand 0 V) bei Last 21 mA, Regler braucht VIN >= 5 V + 1,7 V + 0,2 V = 6,9 V. Bei Bus high 12 V: VIN = 11,05 V, dV = 4,2 V:
C_eff >= I t / dV = 21 mA x 2 ms / 4,2 V = **9,4 uF** (bei 15 V Bus nur 5,4 uF; fuer 5 ms: 23 uF). V1 (2200 uF) war fuer den Buck dimensioniert, der Linearregler braucht ca. 1 % davon.
MLCC mit DC-Bias-Derating (X5R 25 V, typische Kennlinie, Schaetzung): bei 11 V ca. 48 %, bei 23 V ca. 24 %. **3 x 22 uF 25 V X5R 1206 (C12891, Basic) + C10 10 uF** = 76 uF nominal = **37 uF effektiv @ 11 V -> 7,9 ms Haltezeit (Reserve 3,9x)**, 31 uF @ 14 V, 18 uF @ 23 V (dort ist dV gross, Reserve noch groesser). **Machbar mit Basic-MLCC: der extended Elko (C49256851) und die 2000 uF entfallen.** 25-V-Typen reichen fuer 15 V Bus (Reserve 10 V); bei Bus > 20 V auf 35/50 V (z. B. C13585 10 uF 50 V Basic) wechseln.
Hot-Plug: Ferritperle (0,3 Ohm) + PTC (ca. 1 Ohm) + Quellimpedanz daempfen den LC-Kreis aus L1/L2 (wenige uH) und 76 uF stark (Z0 ~ 0,2 Ohm << R): kein Ueberschwingen; am Prototyp beim Einstecken pruefen.

### b) 6N137/6N136 -> LTV-817S-TA1-C (C109227, Lite-On, Basic, SMD-4, 5 kV rms, Rang C: CTR 200..400 % bei IF = 5 mA, tr/tf typ. 4/3 us, max. 18/18 us bei RL = 100 Ohm)
Pinout (Datenblatt, EasyEDA-Pads 1:1): 1 Anode, 2 Kathode, 3 Emitter, 4 Kollektor. Es gibt keine VCC/VE/VB-Pins mehr; die Pull-up-Spannungen sind die Ausgangsnetze selbst.
Logik unveraendert (LED an -> Kollektor low, invertierend wie 6N137/6N136), also bleibt MCU_RX idle high und TX low = Senden. Der Phototransistor ist langsam (us statt ns), der Bit ist 104,2 us lang. Deshalb neu dimensioniert:

| Pfad | V1 | V1.5 | LED-Strom IF | Kollektorstrom / Reserve |
|---|---|---|---|---|
| OC1 (RX), LED aus 5 V | R10 470R | **R10 680R** (C17798) | 4,3 / 5,3 / 6,1 mA (min/typ/max: V5 4,75..5,25, Vf 1,4..1,0, U1 VOL 0,4..0,1 V) | RL = **R13 1k** (war 3k3): 3,3 mA + LD3 (R18 1k) 1,2 mA = 4,4 mA gegen IC verfuegbar 8,7..12 mA (CTR 200 %), 4,3 mA mit 50 % Alterung/Temperatur: gesaettigt, VOL <= 0,4 V < ESP32-VIL 0,82 V |
| OC2 (TX), LED aus 3V3 ueber den GPIO | R14 150R | **R14 270R** (C17590, Preferred) | 5,6 / 7,4 / 8,0 mA (V3V3 3,234..3,366 V, Vf 1,4..1,1, VOL 0,33..0,1 V) | RL = **R11 1k** (war 4k7) an 5 V: 4,8 mA gegen 11..16 mA (5,6 mA mit 50 % Derating): VOL < 0,6 V Komparator-Referenz |
| GPIO-Last (MCU_TX) | 12..18 mA | **IF(OC2) + LD2 (R19 1k, 1,2 mA) = 8,7 mA typ., 9,5 mA worst** (Grenze ~16 mA) | | MCU_RX-Senke 4,4 mA |

C5 4,7 nF -> **1 nF** (C46653): R11 C5 = 1 us, Anstieg von N15 bis 0,6 V ca. 0,1 us (V1: 56 % einer Bitzeit Verzoegerung durch 4k7/10n war ein bekannter Mangel). R18/R19 1k statt 330R (LED-Strom 1,2 mA statt 3,8 mA, damit die Stromlast von OC1/MCU klein bleibt; gelbe LED dann dunkler).

**Zeitrechnung** (Annahmen offen, `scripts/calc_v15.py`; die Datenblatt-PDFs waren aus der Build-Umgebung nicht abrufbar, Werte aus JLC-Katalog + 817-Familiendaten): tr/tf wachsen mit RL gegenueber dem Datenblattpunkt RL = 100 Ohm; angenommen Faktor 2,5 bei 1 k.
UART-Abtastung in Bitmitte: erlaubte Pulsbreitenverzerrung PWD = toff - ton < 0,5 T - Taktfehler (2 % x 9,5 Bit = 0,19 T) = **32 us (31 %)**.
- RX (MCU_RX, Schwelle VIH 2,5 V, toff ~ ts + 0,7 tr, ton ~ td + 0,25 tf): typ. ton 5 us, toff 10 us -> **PWD 5 us (5 %)**; worst (Datenblatt-Maxwerte x 2,5): 16 / 36 us -> **PWD 20 us (19 %)**.
- TX (Komparator-Schwelle 0,6 V: fallende Flanke wird spaet, steigende frueh erkannt): typ. ton 10 us, toff 4 us -> **5 us**; worst ton 46 us, toff 17 us -> **29 us (28 %)** bei 32 us Budget. Beim Senden werden die Low-Bits um diesen Betrag laenger (EMS-Master toleriert 9600-Bd-UART-Toleranz; Verzerrung ist die kritische Groesse).
**Fazit: typisch grosse Reserve (> 5x), im Worst-Case-Eckpunkt (Maximalwerte aller Zeiten gleichzeitig) knapp (TX Reserve nur ca. 10 %). Ein Test am echten EMS-Bus mit Oszilloskop ist zwingend** (Testplan). Stellschrauben ohne Layoutaenderung: R11 -> 680R (schneller, VOL-Reserve pruefen), R13 -> 680R/1k, R14 -> 220R (mehr IF), R10 -> 560R.
**Kriechstrecke**: Pad-zu-Pad (EMS/MCU) **7,0 mm** (Footprint C109227: Pads 3,0 mm lang bei +-5 mm, Innenkanten +-3,5 mm; vom Skript `check_isolation.py`), kleinster Kupferabstand der uebrigen Leiter/Pours EMS<->MCU **8,2 mm**; Schlitz 2 x 12 mm unter jedem Koppler (zwischen den Padreihen, Platine bleibt ganz). Die Gehaeuse-interne/externe Kriechstrecke laut Lite-On-Datenblatt (5 kV rms) konnte hier nicht verifiziert werden; die Platinenseite erreicht die geforderten >= 6 mm (Ziel >= 7 mm erfuellt). Keine Weitspur-/"M"-Variante noetig.

### c) L1/L2 4,7 uH -> Ferritperle GZ2012D601TF (C1017, Basic, 0805, 600 Ohm @ 100 MHz, 0,3 Ohm DC, 500 mA)
Busstrom 8..23 mA (Senden 75..120 mA) << 500 mA; Verlust 0,3 Ohm x (0,12 A)^2 = 4 mW. Bei den Bussignalen (Flanken ~ 10-100 kHz) ist die Impedanz der Perle ca. 0,5 Ohm gegen R1 10k: ohne Einfluss. Funktion = HF-/ESD-Filter wie die 4,7 uH, EMV-/Burst-Wirkung nicht gemessen (die Perle ist ein anderer Filtertyp als 4,7 uH: bei 100 MHz 600 Ohm, bei 1 MHz nur ca. 5-10 Ohm). Entfaellt: Extended C98021.

### d) Weitere Tausche
| Teil | V1 / V1.0-JLC | V1.5 | Grund |
|---|---|---|---|
| C1 | 68 pF C107120 (Extended) | **100 pF C0G C1790 (Basic)** | gleiche Funktion (EMV ueber die Bruecke); LC mit 2 Perlen unkritisch |
| D1-D5 | BAT42W | unveraendert (Preferred C22466362) | Schottky niedrige Kapazitaet bleibt |
| D7 | B5819W C8598 (Basic) | unveraendert | |
| R2-R4 68R 2010 (C53284030) | Extended | unveraendert | kein Basic 2010 (0,36 W je R bei 15 V, 0,95 W bei 24 V Dauerlast; 2010 = 0,75 W, TX-Last nur kurz); 8-10 x 1206 waere Layout-Aufwand > 3 USD. Verbleibender Extended-Typ |
| F1/F2 PTC C910822 | Extended | unveraendert | keine Basic/Preferred-PTC |
| R/C-Werte | | C5 1 nF = C3 (ein Typ weniger), R11/R13/R18/R19 1k = ein Typ, R27 = R8/R16-Typ 100k | |

## BOM (29 Zeilen, 53 Teile, `fab/EMSinterface_V1.5-BOM_JLCPCB.csv`)
Vorher V1 (`jlcpcb_v1`, 12 Extended): C107120 C1, C17384 R15, C53284030 R2-4, C98021 L1/L2, C43183 L3, C910822 F1/F2, C92651 OC1, C336082 OC2, C371172 U2, C441236 P1, C32713270 P2, C46550439 C12.
**Nachher: 4 Extended** (C441236 P1, C32713270 P2 beide THT/Wellenloeten; C910822 F1/F2; C53284030 R2-R4), **4 Preferred** (C22466362 D1-D5, C20069155 Q1, C1717 C4, C17590 R14), **21 Basic**.
Alle 29 Nummern: PCBA-Typ "Economic and Standard" (JLC-Katalog-Snapshot 2026-11-28 via pcbparts `jlc_get_parts`, `pcba_type: economic`); Lager >= 21k (BAT42W 21k, C441236 21k, andere >> 100k; LTV-817S 288k, 78L05 329k).
Bestellung: Economic PCBA, 2-50 Stueck, 1,6 mm, HASL/ENIG, Gerber-ZIP + BOM + CPL hochladen (`FAB_CHECKLIST.md`); in der JLC-Vorschau Polaritaet/Drehung von D1-D7, LD1-LD3, OC1/OC2, U2 pruefen; JP1 bleibt offen (ohne Paste, nicht in der BOM).

## Pruefergebnisse (`scripts/export_fab.sh`)
`check_netlist` ALL OK (30 Netze + jedes Pin, JP1 offen, nur OC1/OC2 verbinden die Seiten); `check_isolation` OK (Pour-Luecke 8,2 mm, Padreihen 7,0 mm, nichts im Schlitz); `check_fab` 0 FAIL / 0 WARN
(Rechteck 78 x 70 mm, vier M3-Eckloecher, Barcode/Logo, Paste 100 %, JP1 ohne Paste, Economic-Regeln); kein Autorouting-Fehler; `cpl_check` ok (`docs/CPL_CHECK.md`, U2-Tab-Pad nur ueber die Anschluesse gematcht).
Autorouter: nur der erste Lauf hatte 3 Fehler (eigene Via-Platzierung am R4); C13 wurde um 1,5 mm verschoben (0,198 mm Abstand). Danach alle Checks gruen.

## Testplan (Prototyp, vor Serie)
1. **Busstrom**: Netzteil/Master am P1 (12/15/24 V), Strommessung idle und waehrend Datenverkehr: erwartet 8 mA idle, <= 23 mA; 78L05-Gehaeuse nach 10 min bei 24 V (IR/Thermoelement): erwartet <= 40 K Uebertemperatur.
2. **5 V Rail**: V5_EMS 4,8..5,2 V, Oszi: kein Schwingen am Ausgang (Cout 10 uF Keramik), Brummen bei Bus-Low (Haltezeit: Bus 3 ms auf 0 V ziehen, V5_EMS darf nicht unter 4,7 V fallen).
3. **LTV-817 Zeitverhalten am echten EMS-Bus (zwingend)**: Oszi auf MCU_RX (P2.3), Bus (P1), N15 (R11/OC2-Kollektor) und Q1-Kollektor (EMS_N13); 9600 Bd. RX: Bitbreiten Bus-low vs. MCU_RX low auf PWD <= 30 us pruefen, Telegramme fehlerfrei (Framing-Errors zaehlen). TX (JP1 schliessen, MCU sendet): Low-Bitbreite am Bus gegen 104 us, Master quittiert/antwortet. Streuung: 5 Platinen, Raumtemp. und 60 degC.
4. JP1-Test: offen -> Bus idle, keine Aktivitaet an Q1; geschlossen + Dauer-Low am MCU_TX -> Bus-Last (nur kurz!).
5. Isolation: Hochspannungs-/Isolationsmessung EMS-GND gegen MCU-GND (z. B. 500 V DC, > 100 MOhm); Sichtpruefung der Schlitze.
6. Hot-Plug P1 an 24 V: VIN-Ueberschwingen mit Oszi (< 28 V erwartet, kein Ueberschwingen).

## Offene Punkte / Risiken
- LTV-817-Zeiten sind abgeschaetzt (Datenblatt nicht abrufbar); TX-Reserve im Worst Case nur ca. 10 %.
- Kriech-/Luftstrecke im Gehaeuse laut Lite-On-Datenblatt nicht verifiziert (Platinenseite 7,0 mm).
- Bus-Spannung > 24 V / Spikes > 30 V: 78L05 (30 V) und 25-V-MLCC nicht abgesichert.
- LM393DR2G (C7955) ist "0..70 degC" spezifiziert (wie V1).
- P2-Pinbeschriftung nicht auf der Platine (kein Platz fuer lesbare 1-mm-Schrift zwischen den Pins): Pin 1 (quadratisch) = 3V3 oben, siehe oben.
- 78L05-Tab-Pad ist als Rechteck modelliert (EasyEDA: Polygon); CPL-Nullpunkt aus den Anschlusspads berechnet.
