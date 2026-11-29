# Mouser-Bestellung V1.0 (Handloeten) + JLC-Restbestueckung

Stand der Mouser-Daten: pcbparts.dev-Cache vom 2026-11-26/29 (`mouser_get_part`; Preise teils in **CAD (mouser.ca)**, teils **USD** - je Zeile angegeben; mouser.de zeigt EUR, Betraege weichen daher ab). Alle Preise netto. JLC-Preise: Tagessnapshot 2026-11-28.

**Mengenbasis:** 5 Platinen. Reserve: +2 Stueck fuer Passive/Dioden/LEDs/Transistor/Induktivitaeten (L1/L2, nicht L3), keine Reserve fuer ICs, Optokoppler, Steckverbinder und L3; ist die naechsthoehere Preisstaffel in der Summe billiger oder gleich teuer, wird auf diese Staffel aufgerundet (Spalte "Menge" enthaelt dann mehr als Bedarf+2).

Import: `MOUSER_ORDER.csv` im Mouser-BOM-Tool (mouser.de, "BOM-Tool" -> Datei hochladen); Spalte "Customer Part Number" = Bestueckungsplatz.

## Teileliste Mouser

| Ref | Wert | Mouser-Nr. | MPN | exakt / Ersatz (Begruendung) | Menge | Stueckpreis @Menge | Summe | Lager | Loeten |
|---|---|---|---|---|---|---|---|---|---|
| C1 | 68 pF 50 V C0G 5 % 0805 | 603-CC805JRNPO9BN680 | CC0805JRNPO9BN680 (YAGEO) | **exakt**: gleiche MPN wie LCSC C107120 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,096 CAD | 0,96 CAD | 1.647 | leicht (0805) |
| C2, C10 | 10 uF 25 V X5R 0805 | 603-CC805KKX5R8BB106 | CC0805KKX5R8BB106 (YAGEO) | **Ersatz**: Samsung CL21A106KAYNNNE, Murata GRM21BR61E106KA73L, TDK C2012X5R1E106K125AB, KEMET C0805C106K3PACTU hatten 0 Lager; Yageo gleicher Wert/25 V/X5R/0805 (teurer) | 12 (10 + 2 Reserve) | 0,374 CAD | 4,49 CAD | 75.179 | leicht (0805) |
| C3 | 1 nF 50 V X7R 0805 | 187-CL21B102KBCNNNC | CL21B102KBCNNNC (Samsung Electro-Mechanics) | **exakt**: gleiche MPN wie LCSC C46653 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,063 CAD | 0,63 CAD | 50.621 | leicht (0805) |
| C4 | 1,5 nF 50 V X7R 0805 | 80-C0805C152K5RACTU | C0805C152K5RACTU (KEMET) | **Ersatz**: FH 0805B152K500NT nicht bei Mouser; Yageo CC0805KRX7R9BB152 hat 0 Lager; KEMET gleicher Wert/50 V/X7R/0805 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,109 CAD | 1,09 CAD | 8.740 | leicht (0805) |
| C5 | 4,7 nF 50 V X7R 0805 | 603-CC805KRX7R9BB472 | CC0805KRX7R9BB472 (YAGEO) | **Ersatz**: FH 0805B472K500NT nicht bei Mouser; Yageo gleicher Wert/50 V/X7R/0805 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,122 CAD | 1,22 CAD | 71.890 | leicht (0805) |
| C6, C7, C8, C9, C13 | 100 nF 50 V X7R 0805 | 603-CC805KRX7R9BB104 | CC0805KRX7R9BB104 (YAGEO) | **exakt**: gleiche MPN wie LCSC C49678 | 27 (25 + 2 Reserve) | 0,116 USD | 3,13 USD | 2.171.262 | leicht (0805) |
| C11 | 22 uF 25 V X5R 1206 | 187-CL31A226KAHNNNE | CL31A226KAHNNNE (Samsung Electro-Mechanics) | **exakt**: gleiche MPN wie LCSC C12891 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,494 USD | 4,94 USD | 1.532 | leicht (1206) |
| D1, D2, D3, D4, D5 | BAT42W Schottky 30 V SOD-123 | 621-BAT42W-F | BAT42W-7-F (Diodes Incorporated) | **Ersatz**: Original-Diodes-Inc statt hongjiacheng-BAT42W; gleiche Funktion/SOD-123; Katode = Streifen | 27 (25 + 2 Reserve) | 0,191 USD | 5,16 USD | 2.115 | leicht (SOD-123), Polaritaet beachten |
| D6 | 1N4148W 75 V SOD-123 | 621-1N4148W-F | 1N4148W-7-F (Diodes Incorporated) | **Ersatz**: Diodes statt Semtech/ST; gleicher Typ 1N4148W, SOD-123 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,111 CAD | 1,11 CAD | 8.621 | leicht (SOD-123), Polaritaet beachten |
| D7 | B5819W SL Schottky 1 A 40 V SOD-123 | 621-1N5819HW-F | 1N5819HW-7-F (Diodes Incorporated) | **Ersatz**: B5819W SL nicht bei Mouser; 1N5819HW-7-F: 1 A/40 V Schottky, SOD-123 (gleiches Gehaeuse, V1-Pads passen) | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,196 CAD | 1,96 CAD | 328.165 | leicht (SOD-123), Polaritaet beachten |
| L1, L2 | 4,7 uH 1 A 1210 (L3225) | 81-LQH32PN4R7NN0L | LQH32PN4R7NN0L (Murata Electronics) | **exakt**: gleiche MPN wie LCSC C98021, passt wie bei JLC auf L3225M-Pads | 12 (10 + 2 Reserve) | 0,219 USD | 2,63 USD | 18.432 | leicht (1210) |
| L3 | 4,7 uH 5x5 (INDUCTOR_0520) | 652-SRN5020TA-4R7M | SRN5020TA-4R7M (Bourns) | **Ersatz (pruefen)**: SWPA5020S4R7MT (Sunlord) nicht bei Mouser. Bourns SRN5020: 5,0x5,0x2,0 mm, 4,7 uH, 2,4 A (>= 2,2 A), halbgeschirmt, Anschluesse seitlich aussen; V1-Pads 2,0x2,5 mm bei +/-2,5 mm sind laenger als das Teil und decken die Anschluesse ab. Exakte Land-Pattern-Masse vor Bestellung im Datenblatt gegenpruefen | 5 (5 (keine Reserve)) | 0,547 CAD | 2,74 CAD | 724 | leicht bis mittel (Anschluesse an den Seiten, Kolben + Flussmittel) |
| LD1 | LED rot 0805 | 604-APT2012SURCK | APT2012SURCK (Kingbright) | **Ersatz**: NationStar NCD0805R1 nicht bei Mouser; Kingbright APT2012SURCK rot 0805 (Vf ca. 2 V, 20 mA). Polaritaetsmarkierung des Gehaeuses vor dem Loeten im Datenblatt pruefen | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,207 CAD | 2,07 CAD | 38.765 | leicht (0805), Polaritaet beachten |
| LD2, LD3 | LED gelb 0805 | 604-APT2012SYCK | APT2012SYCK (Kingbright) | **Ersatz**: Kento KT-0805Y nicht bei Mouser; Kingbright APT2012SYCK gelb 0805 (Vf ca. 2 V). Polaritaet pruefen | 12 (10 + 2 Reserve) | 0,207 CAD | 2,48 CAD | 11.076 | leicht (0805), Polaritaet beachten |
| OC1 | 6N137 Optokoppler SO-8 (2,54 mm, Gull-Wing) | 859-6N137STA1 | 6N137S-TA1 (LITEON) | **Ersatz**: Lite-On 6N137S-TA1 = LCSC-Teil 6N137S-TA1-L ohne "-L" (bleifrei-Kennung); gleiche Bauform SOP-8 2,54 mm, daher Pad-kompatibel wie die JLC-Variante (README: nur ca. 1 mm Auflage statt 1,8 mm, mit Kolben aber gut loetbar) | 5 (5 (keine Reserve)) | 1,270 CAD | 6,35 CAD | 47.088 | leicht bis mittel (SO-8, Raster 2,54 mm) |
| OC2 | 6N136 Optokoppler SO-8 (2,54 mm, Gull-Wing) | 859-6N136STA1 | 6N136S-TA1 (LITEON) | **Ersatz**: wie OC1: Lite-On 6N136S-TA1 = ...-L ohne Suffix, gleiche Bauform | 5 (5 (keine Reserve)) | 1,270 CAD | 6,35 CAD | 23.848 | leicht bis mittel (SO-8, Raster 2,54 mm) |
| P1 | Klemme 2-pol 5,08 mm THT (MSTBA2) | 651-1757242 | 1757242 (Phoenix Contact) | **Ersatz (V1-Original)**: Phoenix MSTBA 2,5/2-G-5,08 = das urspruengliche V1-Teil (Eagle-Package MSTBA2, Bohrung 1,397 mm passt sicher). Steckerseite (MSTB 2,5/2-STF-5,08) nicht in der BOM, ggf. separat bestellen | 5 (5 (keine Reserve)) | 0,806 CAD | 4,03 CAD | 21.733 | trivial (THT) |
| P2 | Stiftleiste 1x4 2,54 mm THT | 710-61300411121 | 61300411121 (Wurth Elektronik) | **Ersatz (ACHTUNG Bohrung)**: Raster 2,54 mm passt, aber Quadratstift 0,64 mm hat Diagonale 0,91 mm > V1-Bohrung 0,8 mm (plattiert eher 0,7-0,75 mm): Stift passt NICHT ohne Aufbohren auf ca. 1,0 mm (Pad 2,0 mm Durchmesser reicht). Alternative: Rundstift-/Maschinenkontaktleiste mit <= 0,5 mm Stift (z. B. Mill-Max/Preci-Dip, hier 0 Lager bzw. Buchsenleiste, nicht bestellt). Bohren/Probe am Platinenmuster empfohlen | 5 (5 (keine Reserve)) | 0,274 CAD | 1,37 CAD | 111.036 | trivial (THT) |
| Q1 | BC817-40 NPN SOT-23 | 771-BC817-40-T/R | BC817-40,215 (Nexperia) | **Ersatz**: Nexperia-Original statt hongjiacheng BC817-40; gleiche Pinbelegung B-E-C, SOT-23 | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,121 CAD | 1,21 CAD | 701.317 | leicht (SOT-23) |
| R1, R7 | 10 k 1 % 0805 | 603-RC0805FR-0710KL | RC0805FR-0710KL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 12 (10 + 2 Reserve) | 0,026 CAD | 0,31 CAD | 4.369.518 | leicht (0805) |
| R5 | 390 R 1 % 0805 | 603-RC0805FR-07390RL | RC0805FR-07390RL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 276.588 | leicht (0805) |
| R6 | 47 k 1 % 0805 | 603-RC0805FR-0747KL | RC0805FR-0747KL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 302.708 | leicht (0805) |
| R8, R16 | 100 k 1 % 0805 | 603-RC0805FR-07100KL | RC0805FR-07100KL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 12 (10 + 2 Reserve) | 0,026 CAD | 0,31 CAD | 1.386.564 | leicht (0805) |
| R9, R11 | 4,7 k 1 % 0805 | 603-RC0805FR-074K7L | RC0805FR-074K7L (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 12 (10 + 2 Reserve) | 0,026 CAD | 0,31 CAD | 181.055 | leicht (0805) |
| R10 | 470 R 1 % 0805 | 603-RC0805FR-07470RL | RC0805FR-07470RL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 367.597 | leicht (0805) |
| R12 | 6,8 k 1 % 0805 | 603-RC0805FR-076K8L | RC0805FR-076K8L (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 218.301 | leicht (0805) |
| R13 | 3,3 k 1 % 0805 | 603-RC0805FR-073K3L | RC0805FR-073K3L (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 188.102 | leicht (0805) |
| R14 | 150 R 1 % 0805 | 603-RC0805FR-07150RL | RC0805FR-07150RL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,026 CAD | 0,26 CAD | 470.362 | leicht (0805) |
| R15 | 1,3 k 1 % 0805 | 603-RC0805FR-071K3L | RC0805FR-071K3L (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,018 USD | 0,18 USD | 41.562 | leicht (0805) |
| R17 | 1,2 k 1 % 0805 | 603-RC0805FR-071K2L | RC0805FR-071K2L (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 10 (aufgerundet auf Staffel 10 (5 + 5), billiger/gleich) | 0,018 USD | 0,18 USD | 119.787 | leicht (0805) |
| R18, R19 | 330 R 1 % 0805 | 603-RC0805FR-07330RL | RC0805FR-07330RL (YAGEO) | **Ersatz**: Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil | 12 (10 + 2 Reserve) | 0,018 USD | 0,22 USD | 316.328 | leicht (0805) |
| U1 | LM393 Komparator SOIC-8 | 863-LM393DR2G | LM393DR2G (onsemi) | **exakt**: gleiche MPN wie LCSC C7955 | 5 (5 (keine Reserve)) | 0,259 CAD | 1,29 CAD | 63.690 | leicht (SOIC-8, Raster 1,27 mm) |

## Summen

- Teile Mouser netto: **41,85 CAD + 16,43 USD** (Waehrung je Zeile wie vom Cache geliefert)
- Umrechnung (Annahme, nicht geprueft): 1 USD = 0,86 EUR, 1 CAD = 0,62 EUR -> **ca. 40,08 EUR netto**, mit 19 % MwSt ca. 47,69 EUR brutto.
- MwSt: mouser.de weist Preise netto aus, 19 % kommen im Warenkorb hinzu (nicht verifiziert).
- Versand: Mouser DE liefert nach Erinnerung ab ca. 50 EUR Warenwert kostenlos, darunter Pauschale ca. 8-12 EUR (**nicht verifiziert**, Seite von hier nicht erreichbar). Diese Bestellung liegt darunter - Versandpauschale einplanen.
- Auf mouser.de koennen Stueckpreise und Lagerstaende von den (CAD/USD-)Cachewerten abweichen; Warenkorb "Kosten pruefen" vor dem Kauf.

## Bei JLC bestueckt (Rest)

Dateien: `EMSinterface_V1.0-BOM_JLCPCB_rest.csv` (4 Zeilen) und `EMSinterface_V1.0-CPL_JLCPCB_rest.csv` (7 Bauteile).

| Ref | Teil (LCSC) | Grund |
|---|---|---|
| F1, F2 | BSMD0805-050-24V (C910822) | 24 V/0,5 A PTC in 0805 nicht bei Mouser. Bourns MF-MSMF050/24X-2 (24 V, 0,5 A, 1.399 Lager) ist 1812, passt nicht auf die 0805-Pads; Bourns MF-PSMF050X-2 (0805) hat nur 6 V (Bus bis 24 V -> ungeeignet) |
| R2, R3, R4 | CL2010FN68RB 68 R 2010 (C53284030) | 68 R 1 % 2010 bei Mouser: Yageo RC2010FK-0768RL, Vishay CRCW201068R0FKEF(HP), KOA RK73H2HTTE68R0F alle 0 Lager; Stackpole/Panasonic nur Rollen (min. 4.000/10.000) |
| U2 | JW5017S (C371172) | nicht bei Mouser, kein pinkompatibler Ersatz mit gleichem Feedback (Vref) -> Spannung/Teiler wuerden sich aendern. SOT-23-6 waere handloetbar, aber ohne Teil sinnlos |
| C12 | PA25V2200M10x17 Polymer-Al D10x17 (C46550439) | 2200 uF/25 V mit D10 mm gibt es bei Mouser nicht (Standard-Elkos dieser Klasse haben D13+ und passen nicht in E5-10,5; Panasonic EEH-ZA / Nichicon RNE nicht gefunden). Suche nicht erschoepfend |

Hinweis zu JLC-Rest: JLC bestueckt nur noch 7 Bauteile (4 Typen, alle Extended: C910822, C53284030, C371172, C46550439 = 12 USD Gebuehr statt 36 USD). Alle Rest-Teile sind SMD bis auf C12 (Wave-Soldering, THT).

## Handloet-Einschaetzung und Aufmerksamkeitspunkte

- **Alles Gelieferte ist handloetbar** (0805/1206/SOD-123/SOT-23/SOIC-8/SO-8 2,54 mm/1210/5x5-Induktivitaet/THT). Nichts muss nur wegen Loetbarkeit zu JLC.
- **P2 (Stiftleiste):** V1-Bohrung 0,8 mm ist zu klein fuer Standard-Quadratstifte 0,64 mm (Diagonale 0,91 mm). Vor der Bestellung klaeren (Aufbohren auf ca. 1,0 mm oder anderen Steckverbinder).
- **L3:** Bourns SRN5020TA-4R7M statt Sunlord SWPA5020S4R7MT, Pad-Passung per Datenblatt pruefen (Anschluesse ausserhalb der 4,2 mm?). Ueberlappung mit V1-Pads (+/-2,5 mm, 2,0 mm breit) wahrscheinlich besser als beim JLC-Teil.
- **OC1/OC2:** ohne "-L"-Suffix (gleiches Teil, nur Bleifrei-Kennzeichnung im LCSC-Namen); Isolationsspannung: aeltere Mouser-Snippets nannten 2,5 kV, die JLC-Beschreibung 5 kV - Lite-On-Datenblatt pruefen.
- **LEDs (Kingbright APT2012):** Polaritaetsmarkierung unterscheidet sich von den JLC-Teilen; vor dem Loeten Datenblatt/Messung. Dioden D1-D7: Katode = Strich.
- **C2/C10 (10 uF):** Yageo CC0805KKX5R8BB106 ist teurer als Samsung/Murata, die bei Mouser 0 Lager hatten.
- **P1:** Gegenstecker (MSTB 2,5/2-STF-5,08) nicht in der Liste.
- Stand Mouser: Lager laut Cache (2-3 Tage alt). D1-D5: 25+ Stk. (Lager 2.115) kein Problem.

## Kostenvergleich: Split vs. komplett JLC bestuecken

JLC-Annahmen: Bauteilpreise = Staffel 1+ bzw. passende Staffel fuer 5 x Menge aus dem Snapshot; **Extended-Gebuehr 3 USD je Extended-Typ** (README: 12 Typen); Bestueckungs-Setup/Stencil/Versand/Platinenpreis nicht enthalten (gleich in beiden Varianten, soweit bestueckt wird; Stencil in beiden Faellen noetig). Umrechnung 1 USD = 0.86 EUR.

| Variante | Teile | JLC Extended-Gebuehr | Summe |
|---|---|---|---|
| A: komplett JLC (alle 54 Bauteile, 12 Ext-Typen) | 14,14 USD | 36 USD | **50,14 USD = 43,12 EUR** |
| B: Split: Mouser + JLC-Rest (4 Ext-Typen) | Mouser 40,08 EUR + JLC-Teile 4,65 USD | 12 USD | **54,39 EUR** (+ ggf. Versand Mouser, + 19 % MwSt auf Mouser 7,61 EUR) |
| Gebuehrenersparnis JLC | | 24 USD = 20,64 EUR (8 Ext-Typen entfallen: C107120, C17384, C98021, C43183, C92651, C336082, C441236, C32713270) | |

## Empfehlung

Der Split spart nur die JLC-Extended-Gebuehren (ca. 20,64 EUR), kostet aber bei Mouser ca. 40,08 EUR netto (ca. 47,69 EUR mit MwSt) fuer Teile, die bei JLC zusammen nur ca. 9,50 USD kosten. Unterm Strich ist der Split rund **11,27 EUR teurer** als komplett JLC (netto, ohne Mouser-Versand) und bringt zusaetzlich Handloetaufwand (ca. 47 Bauteile x 5 Platinen, darunter 2 THT) und Beschaffungsrisiken (P2-Bohrung, L3-Pads, LED-Polaritaet).

**Empfehlung: Split nur lohnend, wenn man die Teile ohnehin bei Mouser haben will (Originalmarken, 8 Extended-Typen vermeiden); finanziell ist komplett JLC bestuecken deutlich guenstiger.** Sinnvolle Mischform: nur P1/P2 (THT, Wave-Soldering-Aufpreis, P2-Bohrungsproblem) und eventuell OC1/OC2/L3 per Hand (Mouser ca. 13 EUR, spart 5 Ext-Gebuehren = 15 USD = ca. 13 EUR, also etwa kostenneutral), Rest JLC. Wer dennoch splittet: `*_rest.csv` an JLC, `MOUSER_ORDER.csv` an Mouser.

Nicht verifiziert: Mouser-Preise/Lager auf mouser.de (Cache CAD/USD), Wechselkurse, Versandschwelle, JLC-Setup/Versand, Land-Pattern L3, Pinfit P2.
