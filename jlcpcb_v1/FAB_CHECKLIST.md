# FAB-Checkliste V1.0 (JLCPCB PCB + PCBA)

Stand 2026-11-28. Dateien: siehe `README.md`. Alles in diesem Ordner wird von `make_jlc.py` erzeugt (BOM/CPL/Gerber-ZIP), die Texte hier sind von Hand.

## 1. Bestellformular PCB
| Feld | Wert |
|---|---|
| Upload | `EMSinterface_V1.0-gerbers_JLC.zip` |
| Lagen / Groesse | 2 Lagen, 68,9 x 33,6 mm (Vorschau soll das Rechteck mit 4 Montagebohrungen zeigen) |
| Dicke / Kupfer | 1,6 mm, 1 oz (35 um laut Design Rules) |
| Oberflaeche | HASL (bleifrei) oder ENIG; Economic-Tabelle: 1,6 mm gruen/schwarz HASL oder ENIG |
| Mindest-Strukturen | Leiterbahn/Abstand 8 mil (0,2 mm), Via-Bohrung 0,8 mm, kleinste Bohrung 0,8 mm: unkritisch |
| Menge | 2-50 (Economic) |
| Delivery Format | Single PCB (oder Panel mit mouse bites; kein V-Cut bei Economic) |
| Bohrungen | Vorschau: 4 x 3,0 mm = NPTH (kein Kupferring), alle anderen PTH |

## 2. Bestellformular PCBA
| Feld | Wert |
|---|---|
| PCBA aktivieren | ja, **Economic**, Bestueckungsseite **Top** (einseitig) |
| Anzahl bestueckter Platinen | wie PCB-Menge |
| BOM / CPL | `EMSinterface_V1.0-BOM_JLCPCB.csv`, `EMSinterface_V1.0-CPL_JLCPCB.csv` |
| Teile-Schritt | alle 36 Zeilen muessen "matched" sein; nichts als "Standard Only" markiert (alle 36 sind "Economic and Standard") |
| Extended-Teile | 12 (je ca. 3 USD): C107120, C17384, C53284030, C98021, C43183, C910822, C92651, C336082, C371172, C90074, C2883430, C46550439. Preferred-Extended (gratis): C1717, C22466362, C20069155 |
| Gegenstecker P1 / Teile ausserhalb der BOM | P1-Gegenstecker (5,08-mm-Stecker) separat; nicht in BOM |
| THT-Teile | C12, P1, P2: "Wave Soldering"-Teile, in Economic erlaubt (laut JLC-FAQ); falls im Order-Schritt abgelehnt: Teile aus BOM+CPL streichen und von Hand bestuecken |
| Fiducials/Schienen | bei Economic nicht noetig (JLC ergaenzt Werkzeuglöcher ggf. selbst) |

## 3. Economic-PCBA-Check (Regeln: `tscircuit/docs/JLC_ECONOMIC.md`)
| Punkt | V1 | Ergebnis |
|---|---|---|
| Lagen / Dicke | 2 / 1,6 mm | ok |
| Einzelgroesse | 68,885 x 33,645 mm (Minimum 10 x 10, Maximum 470 x 500) | ok |
| Seiten | alle 54 Bauteile Top, Bottom leer | ok (einseitig) |
| Kleinste Bauform | 0805 (2010, SOT-23, SOT-23-6, SOIC-8) | ok (>= 0402) |
| Kleinster IC-Pinabstand | 0,95 mm (SOT-23-6), 1,27 mm (SOIC-8) | ok (>= 0,4) |
| PCBA Type je Teil | alle 36 LCSC-Nummern "Economic and Standard" (live geprueft) | ok, **kein Standard-Only-Teil** |
| Menge | 2-50 | Bestellung |
| Randabstand Bauteilkoerper >= 2,5 mm | 11 Teile mit Pad-Kante < 2,5 mm (R7 1,15; LD1-3, D2 1,2; D5, D6 1,21; C11 1,31; C13 1,52; P2 1,64; C12 2,28 mm) | **Hinweis**, Layout V1 fix; JLC-DFM entscheidet |
| Paste-Layer (Schablone) | `.GTP` mit 125 Oeffnungen vorhanden | ok |

## 4. Manuell in der JLC-Vorschau pruefen (Bestueckungsansicht "Preview" nach dem Teile-Schritt)
- **Position:** Bauteile liegen auf ihren Pads (CPL ist um (6,4209 / 0,2540) mm gegen die .brd-Koordinaten verschoben, weil Eagle den Gerber-Ursprung so gesetzt hat). Sitzt alles um denselben Betrag daneben, Versatz in der CPL korrigieren.
- **Drehrichtung:** CPL-Drehung gegen den Uhrzeigersinn. Kontrolle an den 90/270-Teilen: U1, U2, OC1, OC2, P1, P2, D5, D6, LD1-LD3, C12.
- **Polaritaet / Pin 1:**
  - D1-D7: Kathode (Strich) muss auf dem Eagle-Pad `C` sitzen (V1: Pad `C` liegt bei Rotation 0 links).
  - LD1-LD3: Kathode = Eagle-Pad `C` (V1 Pad `C` oben bei Rotation 0, Anode `A` unten). Bei gelber LED C2296 und roter C84256 unterscheidet sich die Pin-Reihenfolge im EasyEDA-Footprint, daher in der Vorschau ansehen.
  - C12 (Polymer-Elko): Minuspol auf Pad `-` (V1: Pad `+` links bei Rotation 0, Silk-Plus auf der Platine).
  - Q1 (BC817-40): Pad 1 = B (links), Pad 2 = E, Pad 3 = C.
  - U1 LM393: Pin 1 (Punkt/Kerbe) am Eagle-Pad 1 (V1: links unten bei Rotation 0, U1 ist 270 Grad gedreht).
  - U2 JW5017S (SOT-23-6): Pin 1 = BST. OC1/OC2: Pin 1 auf Pad 1 (V1: Pad 1 oben links bei Rotation 0, OC2 ist 180 Grad gedreht).
- **Lotfuss:** OC1/OC2 und L3 (Pads kleiner/kuerzer als EasyEDA) in der DFM-Ansicht kontrollieren.
- **P1/P2:** P1 = Phoenix-Original (Steckseite zur linken Platinenkante), P2 = Rundstift Ø0,5; keine Bohrungswarnung erwartet. Gesamtliste: `ORDER_JLC_FULL.md`.
- **Bohrungen:** 3,0-mm-Montagebohrungen als NPTH.
- **Bestellung:** Teilestatus/Preis neu ansehen (Basic vs. Extended kann sich aendern), Lager >= Menge * Bauteile pro Platine.
