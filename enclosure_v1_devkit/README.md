# 3D-Druck-Gehäuse (PLA): EMS-Interface V1.0 + ESP32-S3-DevKitC-1

Gehäuse für die Originalplatine **V1.0** (`hardware/EMSinterface_V1.0.brd`, 68,9 × 33,6 mm) und ein
**ESP32-S3-DevKitC-1 N16R8** (diymore-Clone, zwei USB-C, PCB-Antenne). Beide liegen nebeneinander und sind
mit vier Dupont-Leitungen verbunden. Modelliert mit [text-to-cad](https://github.com/earthtojake/text-to-cad)
(build123d, Skill in `.claude/skills/cad/`).

Getroffene Entscheidungen: V1.0 + DevKit · nebeneinander, Kabel · interne PCB-Antenne · 3D-Druck in **PLA** ·
**beide USB-C-Ports** (nativ „USB“ und „UART“) nach außen · Dupont-Stecker **von unten** am DevKit (Stiftleisten wie geliefert) ·
**C12 stehend** · **Wandlaschen** · Logo (Black Swan) auf dem Deckel · keine LED-Fenster im Deckel.

![geschlossen](img/closed_iso.png)
![Anschlussseite: UART, USB, EMS-Stecker](img/ports_left.png)
![offen, Draufsicht](img/open_top.png)
![Deckel von oben: Beschriftung und Logo](img/lid_top.png)

## Maße

- Außen **104,5 × 66,7 × 39,2 mm** (Wanne 36,8 + Deckel 2,4), mit Eck-Schraubdomen 114,5 × 78,8 mm, mit Wandlaschen 96,8 mm tief
- Innen 100,5 × 62,7 × 34,8 mm, Wand 2,0 mm, Boden 2,0 mm
- V1-Platine auf 4 Pfosten (5 mm), Oberseite bei z = 8,6 mm; DevKit-Platine 22,5 mm über dem Boden (Platz für Stiftleiste 2,5 + Dupont 14 + Kabelbogen 6), Oberseite bei z = 26,1 mm
- Linke Wand: zwei USB-C-Ausschnitte je 11,4 × 5,5 mm + 45°-Dach (Stecker mit Knickschutz bis ca. 11 × 6 mm), 2 mm Steg dazwischen, daneben das P1-Fenster 14 × 15 mm + Dach
- Bezugssystem: Ursprung = Eagle-Ursprung der V1-Platine (unten links), z = 0 Bodenunterseite

## Dateien

| Datei | Inhalt |
|---|---|
| `STL/tub.stl`, `3MF/tub.3mf` | Wanne, Druckausrichtung (Boden auf dem Bett) |
| `STL/lid.stl`, `3MF/lid.3mf` | Deckel mit Gravur (Beschriftung + Logo), **Außenseite auf dem Bett** |
| `STL/lid_plain.stl`, `3MF/lid_plain.3mf` | Deckel ohne Gravur (bestand die Druckprüfung ohne Befund) |
| `STEP/*.step` | Wanne, Deckel und `assembly.step` (Einbaulage mit Platzhaltern für Platine, DevKit, Stecker, Dupont) |
| `src/spec.py` | Maße der Platinen und Bauteile (Quellen im Kopf) |
| `src/enclosure.py` | Gehäuse, alle einstellbaren Parameter oben (`model.param`) |
| `src/assembly.py` | Baugruppe mit Platzhaltern für die Prüfungen |
| `src/exports.py` | schreibt STEP/STL/3MF neu |
| `checks/clearance.py`, `checks/results.txt` | Abstandsprüfung und letztes Prüfprotokoll |
| `assets/blackswan.jpeg`, `assets/blackswan_lid.json` | Logo-Vorlage und daraus erzeugte Konturen (mm) für die Deckelgravur |
| `tools/vectorize_logo.py` | erzeugt `blackswan_lid.json` aus dem Bild (OpenCV); Vorschau in `img/logo_vectorised.png` |

Neu erzeugen: `uv tool install cad`, dann im Ordner `enclosure_v1_devkit/`: `cad server start`, `cad run src/exports.py`.
Telemetrie von `cad` abschalten: `cad telemetry off` (oder `DO_NOT_TRACK=1`).

Parameter (in `src/enclosure.py` ändern und neu exportieren): `wall`, `floor`, `lid_thickness`, `v1_post_height`,
`devkit_height` (22,5: Dupont von unten), `p2_dupont_space`, `screw_pilot` (2,5 für M3 selbstschneidend in PLA, 4,0 für
Gewindeeinsätze), `lid_lip_clearance`, `usb_ports` (0 = beide Buchsen, 1 = nur nativer USB-Port, 2 = nur UART),
`usb_cutout_width` (11,4 mm; die Buchsen liegen 13,4 mm auseinander, der Steg dazwischen ist 13,4 − Breite),
`logo` (1 = Logo gravieren, 0 = ohne), `led_windows` (0 = geschlossener Deckel; 1 = alte Variante mit Lichtleitern
für PWR/TX/RX, dann werden auch `light_pipes.*` wieder exportiert).

## Teileliste

| Menge | Teil |
|---|---|
| 1 | Wanne, 1 Deckel (PLA) |
| 4 | M3 × 6 Linsen-/Zylinderkopfschrauben für die V1-Platine (selbstschneidend in Ø2,5-Kernloch) |
| 4 | M3 × 12 für den Deckel (Kernloch Ø2,5, 10 mm tief in den Eckdomen) |
| 4 | Schrauben für die Wandlaschen (Loch Ø4,5) |
| 4 | Dupont-Leitungen Buchse-Buchse, ca. 15 cm (an P2 ggf. als 1×4-Gehäuse) |
| 1 | Gegenstecker P1 (Phoenix MSTB 2,5/2-ST-5,08 o. ä.), ragt durch die linke Wand nach außen wie beim Original |

## Verdrahtung P2 → DevKit

| P2 (V1) | Signal | DevKit-Pin | Lage am DevKit (Antenne zeigt nach rechts) |
|---|---|---|---|
| 1 | 3V3 | **3V3** | hintere Reihe, Pin 1 (am Antennenende) |
| 2 | TX (MCU → EMS) | **GPIO17** | hintere Reihe, Pin 10 |
| 3 | RX (EMS → MCU) | **GPIO5** | hintere Reihe, Pin 5 |
| 4 | GND | **G** | vordere Reihe (zur V1-Platine), Pin 1 (am Antennenende) |

In EMS-ESP: Board-Profil *Custom*, Rx = GPIO5, Tx = GPIO17 (wie im Haupt-README).
Die Leitungen laufen von P2 (rechts) um das Ende der Trennwand herum unter das DevKit.

## Druck

- PLA, Düse 0,4, Schicht 0,2 mm, 3 Wandlinien, 20 % Infill, **keine Stützen**. Die Ausschnitte für P1 und USB haben 45°-Dächer.
- Deckel mit der Außenseite nach unten drucken. Die Gravur (0,6 mm tief) liegt dann auf dem Bett.
- Logo: 50 mm breit, mittig über dem Schriftzug „EMS-ESP32“ (Mitte x = 44, y = 35, `LOGO_XY`). Die Linien sind mindestens rund 0,75 mm breit und damit mit einer 0,4-mm-Düse druckbar; nur wenige Engstellen (bis 0,38 mm) füllt der Slicer zu. Die Wasserfläche wird mit bis zu 10,5 mm Brückenlänge überbrückt: **keine Stützen** einschalten. Andere Größe: `python3 tools/vectorize_logo.py <mm>`, dann `LOGO_XY` anpassen und neu exportieren.
- Der Deckel ist geschlossen: Die LEDs PWR/TX/RX der V1-Platine sind von außen nicht sichtbar.
- PLA wird ab ca. 55 °C weich: im Heizungsraum unkritisch, aber nicht direkt an heiße Kesselteile montieren.

## Aufbau

1. Dupont-Leitungen an P2 (V1) und an die vier DevKit-Pins (von unten) stecken.
2. DevKit mit dem USB-Ende an die linke Wand in den Schacht zwischen Trennwand und Rückwand einsetzen. Es liegt auf 4 Stützen, das Antennenende auf 2 Anschlägen hinter den Stiftleisten.
3. V1-Platine auf die 4 Pfosten legen und mit 4 × M3 × 6 verschrauben. Leitungen um das Trennwand-Ende (rechts) führen.
4. Deckel aufsetzen und mit 4 × M3 × 12 verschrauben. Ein Finger drückt auf das Modul-Schirmblech, ein Steg auf die USB-Buchsen (je 0,3 mm Luft).
5. P1-Stecker von außen durch das Fenster stecken. USB-C am nativen Port (Betrieb, Gravur „USB“) oder am UART-Port (serielles Log/Flashen, Gravur „UART“).

## Isolation und Antenne

- Die Trennwand (1,6 mm, vom linken Rand bis x = 56, also über die Optokoppler-Grenze bei x = 52 hinaus) trennt die EMS-Seite der V1 von DevKit und Leitungen. Die beiden EMS-seitigen V1-Schrauben sitzen in eigenen Pfosten.
- Antenne: Vor dem Antennenende des DevKit liegen rund 30 mm freier Raum. Darunter, darüber und davor sind weder Schrauben noch Rippen. Die Anschläge sitzen nur hinter den Stiftleisten, 1,8 mm unter der Platine.

## Prüfungen (`checks/results.txt`, text-to-cad `cad model dfm` / `interference`)

| Prüfung | Ergebnis |
|---|---|
| Druckbarkeit Wanne (FDM, PLA, 0,4 mm) | OK, dünnste Wand 1,0 mm, 0 mm² Überhang, keine Stützen |
| Druckbarkeit Deckel ohne Gravur | OK, dünnste Wand 1,2 mm, keine Stützen |
| Druckbarkeit Deckel mit Gravur | **104 Befunde, alle in den obersten 0,6 mm (Gravur)**: Engstellen im Logo (bis 0,38 mm) und Stellen, an denen sich Buchstabenstriche treffen. Das ist rein kosmetisch und betrifft nicht die Festigkeit. Die längste Brücke ist 10,5 mm über der Wasserfläche des Logos. Wer es sauber will, nimmt `lid_plain`. |
| Kollision Baugruppe | OK, keine Überschneidung (nur Dupont auf Stift als Passung erklärt) |
| Mindestabstände Gehäuse ↔ Bauteile | 0,2 mm (DevKit-Leiste ↔ Anschlag), 0,27 mm (Dupont ↔ Rückwand), 0,3 mm (Deckel ↔ Modul/USB), 0,52 mm (C12 ↔ Trennwand) |

Die Regeln sind allgemeine Druckregeln (text-to-cad), keine Vorgaben eines bestimmten Druckers.
Nicht geprüft: Toleranzen deines Druckers, die Schraubfestigkeit in PLA und die echten Bauteile. Die Platinen
und Bauteile sind nur als Quader und Zylinder modelliert.

## Annahmen: bitte nachmessen

| Annahme | Wert im Modell | Wenn es abweicht |
|---|---|---|
| DevKit-Clone = Espressif-Zeichnung ESP32-S3-DevKitC-1 v1.1 | 25,40 × 62,87 mm, Antennenüberstand 6,3 mm, Stiftreihen 1,27 mm vom Rand | `spec.py` (`DK_W`, `DK_L`, `DK_ANT`, `DK_MOD`) |
| Lage der USB-C-Buchsen | Mitte 19,4 mm (nativ) bzw. 6,0 mm (UART) von der 3V3-Reihen-Kante; Buchse ragt 0,7 mm über die Platine | `DK_USB_U`, `DK_USB_OVERHANG`; sind die Buchsen am Clone vertauscht, nur die Gravur auf dem Deckel tauschen (Schlüssel in `DK_USB_U`) |
| DevKit-Unterseite zwischen den Stiftreihen frei | Stützen 7 und 18,4 mm vom Rand, 10 und 48 mm vom USB-Ende | Stützenlage in `tub_body()` |
| C12 | Ø13 × 26 mm, 1 mm über der Platine | Ø16 passt nicht (Trennwand); Höhe > 27 mm: `Z_IN1` wächst automatisch |
| P1-Gegenstecker | 11,5 breit × 14 hoch | Fenster ist 14 × 15 mm + Dach |
| P2-Winkelstifte + Dupont | Stiftspitzen 8 mm über der Platinenkante, Dupont 14 mm | `P2_PIN_TIP_X`, `p2_dupont_space` |
| Stiftleisten am DevKit | 2,5 mm Kunststoff + 6 mm Stift unter der Platine | `devkit_height` |
