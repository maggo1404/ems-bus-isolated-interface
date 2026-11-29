# JLCPCB-Produktionsdaten fuer das ORIGINAL-Eagle-Design V1.0 (PCB + PCBA)

Platine: `hardware/EMSinterface_V1.0.brd/.sch` (EMS-Bus-Interface mit galvanischer Trennung, 68,885 x 33,645 mm, 2 Lagen, alle Bauteile Top).
Dieser Ordner enthaelt Fertigungsdaten fuer **jlcpcb.com** inkl. Bestueckung (BOM + CPL). Die Originaldateien (`hardware/`, `gerber/`, `bom/`, `assets/`),
`tscircuit*/` und `enclosure*/` wurden **nicht veraendert**. Das Layout ist unveraendert V1: es wurden nur Bauteilwerte/-typen getauscht (keine neuen Teile, keine Pad-Aenderung).

## Dateien

| Datei | Inhalt |
|---|---|
| `EMSinterface_V1.0-gerbers_JLC.zip` | Gerber + Bohrdatei fuer den JLC-Upload (10 Dateien, **inkl. Top-Paste `.GTP`** fuer die Schablone) |
| `EMSinterface_V1.0-BOM_JLCPCB.csv` | BOM im JLC-Format (`Comment, Designator, Footprint, LCSC Part #`), 36 Zeilen, 54 Bauteile |
| `EMSinterface_V1.0-CPL_JLCPCB.csv` | Pick&Place (`Designator, Mid X, Mid Y, Layer, Rotation`), mm, Gerber-Ursprung, Rotation CCW |
| `CPL_CHECK.md` | Je Bauteil: Eagle-Drehung, EasyEDA-Offset, CPL-Drehung, Pin-1/Polaritaet, Gegenprobe |
| `GERBER_CHECK.md` | Ergebnis der Gerber-/Bohrdatei-Pruefung (Paste, Maske, Bohrungen, Ursprung, Randabstaende) |
| `PARTS_CHECK.csv` | Je LCSC-Nr.: Klasse (Basic/Preferred/Extended), Lager, Assembly Type, PCBA Type |
| `FAB_CHECKLIST.md` | Bestellformular-Einstellungen, Economic-PCBA-Check, manuelle Pruefungen in der JLC-Vorschau |
| `render/` | PNG-Renderings aus den Gerber-Dateien (`top_composite.png`, `bottom_composite.png`, `top_paste.png`) |
| `make_jlc.py`, `easyeda_cache/` | Script, das alles neu erzeugt, und die EasyEDA-Footprint-Daten (Cache, damit es offline laeuft) |

Neu erzeugen: `python3 jlcpcb_v1/make_jlc.py` (Optionen `--fetch` EasyEDA-Daten neu laden, `--live` PCBA-Type live von jlcpcb.com/partdetail lesen).
Benoetigt `lxml`, `gerbonara`, `cairosvg`, `pillow`.

## Gerber-Status

- Das vorhandene V1-Gerber-ZIP (Eagle-CAM) ist **vollstaendig und JLC-tauglich**: Top/Bottom Kupfer (`.GTL/.GBL`), Maske (`.GTS/.GBS`), Silkscreen (`.GTO/.GBO`),
  Kontur (`.GKO`), Bohrdatei (`.XLN`, Excellon inch 2.4) und **beide Paste-Layer (`.GTP` Top, `.GBP` Bottom)**.
  Top-Paste hat 125 Oeffnungen = alle 125 SMD-Pads des .brd (Position und Groesse 1:1, geprueft); `.GBP` ist leer, weil nichts auf der Unterseite sitzt.
  Es musste daher **keine Paste-Datei nachgeneriert werden**; das ZIP wurde byte-identisch uebernommen.
- Bohrdatei: 52 Bohrungen (44 x 0,8 mm Vias/P2, 2 x 1,016 C12, 2 x 1,397 P1, 4 x 3,0 mm Montage) stimmen mit .brd ueberein.
- **Gerber-Ursprung != Platinen-Ecke:** Eagle hat einen Offset von (6,4209 / 0,2540) mm in die Gerber-Koordinaten geschrieben. Die CPL-Koordinaten wurden um genau diesen Versatz verschoben, damit sie im Koordinatensystem der Gerber-Dateien liegen. In der JLC-Vorschau pruefen, dass die Bauteile auf den Pads liegen.
- Grafische Pruefung: `render/*.png`. Details: `GERBER_CHECK.md`.

## BOM: Teilewahl und Ergaenzungen gegenueber V1

Es gelten die **angepassten V2-Werte**, soweit sie 1:1 auf V1-Pads passen (nur Wert-/Typtausch, keine neuen Teile). Alle Teile sind laut JLC-Teileseite **"PCBA Type: Economic and Standard"**
(Kontrolle am 2026-11-28 live gegen `jlcpcb.com/partdetail`, siehe `PARTS_CHECK.csv`); **kein Teil ist "Standard Only"**. Alle haben Lager >= 862 (P2 am knappsten, L3 1,6k).
12 Extended-Teile (je ca. 3 USD Einmalgebuehr): C107120 (C1), C17384 (R15), C53284030 (R2-R4), C98021 (L1/L2), C43183 (L3), C910822 (F1/F2), C92651 (OC1), C336082 (OC2),
C371172 (U2), C90074 (P1), C2883430 (P2), C46550439 (C12). Preferred (keine Gebuehr): C1717 (C4), C22466362 (D1-D5), C20069155 (Q1). Rest Basic.

### Geaenderte Werte (V1 -> jetzt)

| Ref | V1 | jetzt | LCSC | Grund / Rechnung |
|---|---|---|---|---|
| Q1 | BC847B | **BC817-40** (hongjiacheng, Preferred) | C20069155 | Nutzerentscheid V2; SOT-23, Pinout B-E-C wie V1 (Pad 1 = B, 2 = E, 3 = C geprueft). BC847B (C20069135, Preferred) waere ebenfalls lieferbar |
| R14 | 270R | **150R** | C17471 | OC2-LED-Strom: `tscircuit/docs/netlist_v1.md` Abschnitt "OC2 LED current". Worst case IF 4,8 mA -> IC 0,92 mA bei CTR 19 % gegen noetige 0,94 mA = Reserve 0,98x (V1 grenzwertig); mit 150R IF 8,7 mA -> 1,65 mA = 1,76x |
| R13 | 4k7 | **3k3** | C26010 | 6N137 empfiehlt RL 330R..4k (FIX_LIST_R3 m5); VOL <= 0,6 V < ESP32-VIL 0,82 V |
| C5 | 10n | **4,7n** | C1744 | TX-Flankenverzoegerung 56 % -> 26 % der Bitzeit im Worst case (FIX_LIST_R3 m4) |
| LD2, LD3 | gruen (Vf 2,6-3,1 V) | **gelb KT-0805Y** | C2296 | Gruene 0805-LED hat an 3,3 V fast keine Reserve; gelb Vf 1,8-2,4 V (FIX_LIST_R3 M1). V1-Package CHIP-LED0805 ist 0805, passt |
| R18, R19 | 1k2 | **330R** | C17630 | zu gelb: IF = (3,3 - 1,7..2,2 - 0,1..0,4) / 330 = 2,0..4,8 mA (V1 mit 1k2 + gruen: < 1 mA) |
| D7 | PMEG3020EGW | **B5819W (SL)** 1 A / 40 V | C8598 | PMEG3020EGW gibt es bei JLC nur als MSKSEMI-Kopie (Extended, 2,9k Lager, SOD-123FL); B5819W ist Basic, SOD-123 passt auf V1-Pads (V2-Teil) |
| U1 | LM393 (Schaltplanwert LMV393IDR) | **LM393DR2G** | C7955 | Basic; entspricht `bom/BOM.csv`; LMV393IDR (C7984, Extended, nur 2,7-5,5 V) bleibt Alternative |
| C12 | 2200u/25V THT E5-10,5 | **2200uF/25V Polymer-Al D10 x L17, P5,0** | C46550439 | Es gibt kein Standard-Elko 2200uF/25V mit 10 mm Durchmesser bei JLC (Standard: D13). Das Polymerteil passt in E5-10,5 (Pad +/-2,54 vs. Raster 5,0). Wave-Soldering-Teil, Hoehe 17 mm |
| P1 | MSTBA2 (Phoenix) | **Phoenix 1757242 = MSTBA 2,5/2-G-5,08** (Original) | C90074 | JLC fuehrt das Original-V1-Teil (4,4k Lager, Economic, aktiv). Stifte 1,0 mm quadratisch -> 1,4-mm-Bohrung = Phoenix-Empfehlung = V1-Bohrung 1,397; Steckseite wie V1. Ersetzt KF2EDGRC-5.08-2P (C441236, EasyEDA-Bohrung 1,8 mm, Stiftmass nicht verifizierbar) |
| P2 | CON-LSTB_04 | **Rundstift-Leiste 1x4, 2,54 mm, XKB X5511WV-04-C35D35-1000** | C2883430 | C32713270 hat Vierkantstifte 0,64 mm (Diagonale 0,9 mm) und passt nicht in die 0,8-mm-Bohrung. Das Eagle-Package zeigt 0,5-mm-Stifte (Layer 51) im Raster 2,54; Rundstift Ø0,5 passt in 0,8. Stiftdurchmesser aus Datenblatt nicht verifizierbar (Datenblatt-Hosts gesperrt), EasyEDA-Footprint empfiehlt 0,91 mm Bohrung (kleinster aller Rundstift-Typen). Stock 862 |

Unveraendert zu V1 (Werte wie `bom/BOM.csv`): C1 68p, C2/C10 10u, C3 1n, C4 1n5, C6-C9/C13 100n, C11 22u, D1-D5 BAT42(W), D6 1N4148(W), F1/F2 Sicherung 0805,
L1/L2 4R7 (LQH32PN4R7, V1-Pads 1,6 x 2,2 mm bei +/-1,4 mm decken die Anschluesse des 3225-Teils ab), L3 4R7 5x5 (siehe Hinweis), R1-R12, R15, R17, R2-R4 68R 2010, OC1 6N137, OC2 6N136, U2 JW5017S, LD1 rot, P2 4-pol 2,54.
**Nicht uebernommen (V2-only):** C30, F3, MCU-Seite, 2 x 1000uF SMD, USB-C, ESP32, Taster, 5V->3V3-LDO (V1 hat nur einen THT-2200uF-Platz).

### Footprint-Kompatibilitaet (V1-Pads vs. EasyEDA-Footprint der gewaehlten Teile)

Aus `CPL_CHECK.md` (Pad-Restfehler) und `FOOTPRINT_CHECK.md` des tscircuit-Ordners:
- **R/C 0805, 1206, 2010, SOD-123, SOT-23, SOT-23-6, SOIC-8:** passen (Restfehler <= 0,2 mm).
- **OC1/OC2 (V1: SO8-GW300):** V1 ist ein SMD-Gull-Wing-**DIP-8 mit 2,54-mm-Raster** (Reihenabstand 9,38 mm, Pad 1,0 x 1,27 mm). Gewaehlte Lite-On-Teile (SOP-8 2,54 mm, Reihenabstand 9,09 mm, Beinspitze aussen 10,3 mm) liegen auf den Pads, aber nur mit ca. 1 mm Auflage statt ca. 1,8 mm. Loetbar, aber kleine Lotflaeche (Schablone = Padgroesse). Bewertung: Fuss (ca. 1 mm) liegt komplett auf dem Pad (Pad 4,19..5,19 mm, Beinspitze 5,15 mm), kaum Spitzen-Hohlkehle; reflowtauglich, aber DFM/Reflow-Ergebnis in JLC-Preview pruefen (Stage 2 Rework moeglich). Kein SMD-DIP-Teil mit exakt 9,38 mm gesucht: Pin-1-Position und 2,54-mm-Raster stimmen.
- **L3 (V1 INDUCTOR_0520: Pads 2 x 2,5 mm bei +/-2,5 mm):** SWPA5020S4R7MT hat Anschluesse bei +/-2,0 mm (2,1 x 4,2 mm). Ueberlappung nur ca. 1,5 mm in x, 2,5 mm in y: schwaecher als vorgesehen, Loetstellen in der JLC-DFM/Bestueckungsvorschau ansehen. Bewertung 2026-11-29: alle 5x5-Alternativen (CR5040, FNR5040, GXNR5020 ...) haben denselben 5,0-mm-Koerper, die Anschluesse liegen bei +/-1,1..2,5 mm; Land +/-1,5..3,5 mm -> ca. 1,0 mm Auflage plus 1,0 mm Aussen-Hohlkehle, Paste 2 x 2,5 mm. Fuer Reflow loetbar (Selbstzentrierung), kein besser passendes 5x5-Teil -> **C43183 bleibt**, DFM in JLC-Preview. Alternative bei Problemen: L3 als DNP und von Hand loeten oder anderes 5020-Teil mit weiter aussenliegenden Anschluessen.
- **P1 (THT):** C90074 ist das Original-Phoenix-Teil (EasyEDA-Bohrung 1,5 mm, V1 1,397 mm = Phoenix-Empfehlung 1,4 mm fuer 1,0-mm-Vierkantstifte). Pads und Reihenversatz stimmen (Pad-Restfehler 0,000 mm), Koerper liegt wie im Eagle-Package auf der -y-Seite (Steckseite zur Platinenkante).
- **P2 (THT):** C2883430 Rundstift (siehe Tabelle); Restfehler 0,000 mm. Rest-Risiko: Stiftdurchmesser nicht per Datenblatt verifiziert -> in JLC-Preview/DFM keine Bohrungswarnung erwartet; im Zweifel P2 DNP und Reichelt/Mouser-Rundstiftleiste (Ø0,5) von Hand.
- **C12:** Anschlussdraht Ø0,6 mm im 1,016-mm-Loch, Raster 5,0 vs Pad 5,08 (+/-0,04 mm) unkritisch; Hoehe 17 mm; ESR 16 mOhm, Ripple 4,7 A bei 100 kHz (Last nur ca. 1 A) ok; 25 V am 24-V-Bus nur geringe Spannungsreserve.

## Bekannte V1-Punkte (nur Hinweise, aus `tscircuit/docs/netlist_v1.md` und den Reviews)

- **OC2-LED-Strom:** mit 270R nur ca. 4,8 mA im Worst case => Reserve < 1 bei 6N136-CTR 19 %: deshalb R14 = 150R (siehe oben). GPIO-Last am MCU-Tx steigt dadurch auf ca. 12-16 mA typ./max (OC2 + LD2) - bei ESP32 in Ordnung (Standard 20 mA), bei anderen MCUs pruefen.
- Schaltplan-Wert von U1 ist `LMV393IDR`, die V1-BOM/Package sagt `LM393`.
- 3,3-V-Seite (`MCUVCC`) kommt vom MCU ueber P2.1; keine 3V3-Versorgung auf der Platine. Offener Tx-Draht ist laut netlist_v1.md sicher (Bus idle).
- Isolationsstrecke Kupfer EMS/MCU: 5,14 mm Pour-Luecke, kleinster Kupferabstand 6,74 mm; nur OC1/OC2 ueberbruecken (keine Y-Kondensatoren).
- Maske/THT: C12, P1, P2 haben im Eagle-Package `stop="no"`, im Gerber sind die Lötaugen (Bottom-Maske `.GBS`) aber geoeffnet (Render pruefen: THT-Pads blank).
- LD1-LD3 (0805) und Dioden haben im JLC-Katalog je nach Hersteller unterschiedliche Polaritaetsmarkierungen: in der JLC-Vorschau pruefen (siehe `FAB_CHECKLIST.md`).

## Offene Punkte
1. P2-Stiftdurchmesser (Ø0,5 erwartet) am Datenblatt/Muster bestaetigen; P1 ist V1-Original. Details: `ORDER_JLC_FULL.md`.
2. Randabstand: 11 Bauteile (u. a. R7, D2, LD1-LD3) liegen mit der Pad-Kante < 2,5 mm vom Platinenrand (JLC-Hinweis "Bauteilkoerper >= 2,5 mm"). Die JLC-DFM entscheidet (Prozessrand / Rueckfrage).
3. Rotationen/Polaritaet in der JLC-Vorschau bestaetigen (CPL-Drehrichtung CCW ist Annahme wie im V2-Projekt; nicht gegen JLC getestet).
4. Lager/Klasse (Basic/Extended) bei der Bestellung neu pruefen; Stand 2026-11-28.
