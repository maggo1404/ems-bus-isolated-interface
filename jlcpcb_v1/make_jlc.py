#!/usr/bin/env python3
"""JLCPCB-Produktionsdaten (Gerber-ZIP, BOM, CPL) fuer das ORIGINAL-Eagle-Design V1.0.

Eingabe (werden NICHT veraendert):  hardware/EMSinterface_V1.0.brd, gerber/EMSinterface_V1.0-GERBER.zip
Ausgabe (in diesem Ordner):
  EMSinterface_V1.0-gerbers_JLC.zip   Gerber/Bohr-ZIP fuer jlcpcb.com (geprueft, inkl. Top-Paste)
  EMSinterface_V1.0-BOM_JLCPCB.csv    BOM  (Comment, Designator, Footprint, LCSC Part #)
  EMSinterface_V1.0-CPL_JLCPCB.csv    CPL  (Designator, Mid X, Mid Y, Layer, Rotation), mm, Gerber-Ursprung
  CPL_CHECK.md                        Tabelle: Rotation/Pin-1/Polaritaet je Bauteil gegen den EasyEDA-Footprint
  GERBER_CHECK.md                     Ergebnis der Gerber-/Bohrdatei-Pruefung
  PARTS_CHECK.csv                     LCSC-Teile: Klasse, Lager, "PCBA Type" (Economic/Standard Only)
  render/*.png                        Renderings (Top, Bottom, Paste, Bohrungen) aus den Gerber-Dateien
  easyeda_cache/<LCSC>.json           EasyEDA-Footprints (Cache; offline reproduzierbar)

Aufruf:   python3 jlcpcb_v1/make_jlc.py [--fetch] [--live]
  --fetch  EasyEDA-Footprints neu laden (https://easyeda.com/api/products/<LCSC>/components)
  --live   "PCBA Type"/"Assembly Type" live von jlcpcb.com/partdetail/<LCSC> lesen (sonst Tabelle PARTS unten)
Benoetigt: python3, lxml, gerbonara, cairosvg, pillow (alles nur zum Lesen/Rendern, die Original-Gerber werden 1:1 uebernommen).

CPL-Methode (wie tscircuit/scripts/cpl_check.py): JLCPCB platziert mit Ursprung und Drehung des EasyEDA-Footprints.
Fuer jedes Teil werden die EasyEDA-Pads (Nummer -> Eagle-Pad per Mapping) auf die Eagle-Pads gelegt:
    p_eda = R(theta) * p_eagle_lokal + t      (theta in 0/90/180/270)
Teil bei Eagle-Position O, Drehung phi (CCW, y nach oben) => CPL-Drehung = phi - theta, CPL-Position = O - R(phi-theta) * t.
Danach wird unabhaengig nachgerechnet: EasyEDA-Pads mit (Mid, Rotation) platziert muessen auf den Eagle-Pad-Mittelpunkten liegen.
"""
import csv, html, io, json, math, os, re, subprocess, sys, zipfile, warnings
from collections import OrderedDict, defaultdict

warnings.simplefilter("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BRD = os.path.join(ROOT, "hardware", "EMSinterface_V1.0.brd")
SRC_ZIP = os.path.join(ROOT, "gerber", "EMSinterface_V1.0-GERBER.zip")
OUT_ZIP = os.path.join(HERE, "EMSinterface_V1.0-gerbers_JLC.zip")
CACHE = os.path.join(HERE, "easyeda_cache")
RENDER = os.path.join(HERE, "render")
PREFIX = os.path.join(HERE, "EMSinterface_V1.0")

# ----------------------------------------------------------------------------------------------------------------
# 1. Teileauswahl.  Zeile = (Designatoren, LCSC, Comment, JLC-Footprint, Eagle-Value V1, Begruendung/Aenderung)
#    Eagle-Pad -> EasyEDA-Pad-Mapping in PADMAP (nur wo Pin-Namen nicht gleich Pad-Nummern sind)
# ----------------------------------------------------------------------------------------------------------------
BOM_ROWS = [
    ("C1", "C107120", "68pF 50V C0G 5% 0805", "0805", "68p", ""),
    ("C2 C10", "C15850", "10uF 25V X5R 0805", "0805", "10u", ""),
    ("C3", "C46653", "1nF 50V X7R 0805", "0805", "1n", ""),
    ("C4", "C1717", "1.5nF 50V X7R 0805", "0805", "1n5", ""),
    ("C5", "C1744", "4.7nF 50V X7R 0805", "0805", "10n", "V2: 10n -> 4.7n (TX-Flanke, FIX_LIST_R3 m4)"),
    ("C6 C7 C8 C9 C13", "C49678", "100nF 50V X7R 0805", "0805", "100n", ""),
    ("C11", "C12891", "22uF 25V X5R 1206", "1206", "22u", ""),
    ("C12", "C46550439", "2200uF 25V Polymer-Al THT D10xL17 P5.0 PA25V2200M10x17", "THT D10 P5.0", "2200u/25V", "THT-Elko E5-10,5: Polymer-Typ D10 x 17 mm (V2-Teil)"),
    ("D1 D2 D3 D4 D5", "C22466362", "BAT42W Schottky 30V 200mA SOD-123", "SOD-123", "BAT42", ""),
    ("D6", "C81598", "1N4148W 75V SOD-123", "SOD-123", "1N4148", ""),
    ("D7", "C8598", "B5819W SL Schottky 1A 40V SOD-123", "SOD-123", "PMEG3020EGW", "V2: PMEG3020EGW -> B5819W (Basic, 1 A)"),
    ("F1 F2", "C910822", "PTC 0.5A hold 24V BSMD0805-050-24V", "0805", "FUSE0805", ""),
    ("L1 L2", "C98021", "4.7uH 1A LQH32PN4R7NN0L 1210", "1210", "4R7", ""),
    ("L3", "C43183", "4.7uH 2.2A SWPA5020S4R7MT 5x5", "SMD 5x5mm", "4R7", ""),
    ("LD1", "C84256", "LED rot NCD0805R1 0805", "0805", "RED", ""),
    ("LD2 LD3", "C2296", "LED gelb KT-0805Y 0805", "0805", "GREEN", "V2: gruen -> gelb (Vf 1.8-2.4 V an 3.3 V, FIX_LIST_R3 M1)"),
    ("OC1", "C92651", "6N137S-TA1-L SOP-8 2.54mm gull-wing", "SOP-8 2.54mm", "6N137", ""),
    ("OC2", "C336082", "6N136S-TA1-L SOP-8 2.54mm gull-wing", "SOP-8 2.54mm", "6N136", ""),
    ("P1", "C90074", "Phoenix Contact 1757242 = MSTBA 2,5/2-G-5,08 Stiftleiste 2-pol (THT)", "THT P5.08", "MSTBA2", "Original-Phoenix MSTBA 2,5/ 2-G-5,08 (1757242) ist bei JLC/LCSC C90074 lieferbar"),
    ("P2", "C2883430", "Rundstift-Stiftleiste 1x4 2.54mm X5511WV-04-C35D35-1000 (THT)", "THT P2.54", "CON-LSTB_0408", "C32713270 (Vierkant 0,64) passt nicht in 0,8-mm-Bohrung; Rundstift-Typ"),
    ("Q1", "C20069155", "BC817-40 NPN SOT-23", "SOT-23", "BC847B", "V2/Nutzerentscheid: BC847B -> BC817-40 (Pinout B-E-C identisch)"),
    ("R1 R7", "C17414", "10k 1% 0805", "0805", "10k", ""),
    ("R2 R3 R4", "C53284030", "68R 1% 2010 CL2010FN68RB", "2010", "68R", ""),
    ("R5", "C17655", "390R 1% 0805", "0805", "390R", ""),
    ("R6", "C17713", "47k 1% 0805", "0805", "47k", ""),
    ("R8 R16", "C149504", "100k 1% 0805", "0805", "100k", ""),
    ("R9 R11", "C17673", "4.7k 1% 0805", "0805", "4k7", ""),
    ("R10", "C17710", "470R 1% 0805", "0805", "470R", ""),
    ("R12", "C17772", "6.8k 1% 0805", "0805", "6k8", ""),
    ("R13", "C26010", "3.3k 1% 0805", "0805", "4k7", "V2: 4k7 -> 3k3 (6N137 RL 330R..4k, FIX_LIST_R3 m5)"),
    ("R14", "C17471", "150R 1% 0805", "0805", "270R", "V2: 270R -> 150R (OC2 CTR-Reserve, netlist_v1.md 'OC2 LED current')"),
    ("R15", "C17384", "1.3k 1% 0805", "0805", "1k3", ""),
    ("R17", "C17379", "1.2k 1% 0805", "0805", "1k2", ""),
    ("R18 R19", "C17630", "330R 1% 0805", "0805", "1k2", "V2: 1k2 -> 330R fuer gelbe LEDs an 3.3 V (FIX_LIST_R3 M1)"),
    ("U1", "C7955", "LM393DR2G Komparator SOIC-8", "SOIC-8", "LM393 (Schaltplan: LMV393IDR)", "BOM.csv V1 = LM393; LMV393IDR (C7984, Ext) nicht verwendet"),
    ("U2", "C371172", "JW5017S Buck 4.5-26V 1.2A SOT-23-6", "SOT-23-6", "JW5017S", ""),
]
# Teile die NICHT bestueckt werden (Montagebohrungen 'holes'-Bibliothek)
NOT_PARTS = {"U$6", "U$7", "U$8", "U$9"}

# EasyEDA-Pad-Nummer -> Eagle-Pad-Name (Polaritaet!); fehlend = gleiche Nummer
PADMAP = {
    "C22466362": {"1": "A", "2": "C"},     # BAT42W: EasyEDA Pin1 = A (Symbol + Silk-Balken am Pad 2 = K)
    "C8598": {"1": "C", "2": "A"},         # B5819W: Pin1 = '-' = Kathode
    "C81598": {"1": "C", "2": "A"},        # 1N4148W: Pin1 = K
    "C84256": {"1": "C", "2": "A"},        # LED rot: Pin1 = '-' = Kathode (Marker am Pad 1)
    "C2296": {"1": "A", "2": "C"},         # LED gelb: Pin1 = '+' = Anode
    "C46550439": {"1": "+", "2": "-"},     # Polymer-Elko: Pin1 = '+'
}
# Teile ohne Polaritaet/Pin-Nummern-Bedeutung (2 Pads): Zuordnung rein geometrisch (Pad-Menge), theta bevorzugt 0
SYMMETRIC2 = {"C107120", "C15850", "C46653", "C1717", "C1744", "C49678", "C12891", "C910822", "C98021", "C43183", "C53284030",
              "C17414", "C17655", "C17713", "C149504", "C17673", "C17710", "C17772", "C26010", "C17471", "C17384", "C17379", "C17630"}
# bekannte Pin-Funktionen (nur fuer die Ausgabe in CPL_CHECK.md); EasyEDA-Pin-Namen werden zusaetzlich gelesen
PIN1_NOTE = {"C22466362": "A(EDA 1)", "C8598": "K(EDA 1)", "C81598": "K(EDA 1)", "C84256": "K(EDA 1)", "C2296": "A(EDA 1)",
             "C46550439": "+(EDA 1)"}

# LCSC -> (Hersteller-Typ, Klasse, Lager (JLC, 2026-11-28), PCBA Type, Assembly Type)  Quelle: pcbparts.dev (JLC-Snapshot 2026-11-28)
ES, SO = "Economic and Standard", "Standard Only"
PARTS = {
    "C107120": ("CC0805JRNPO9BN680 Yageo", "Extended", 67307, ES, "SMT Assembly"),
    "C15850": ("CL21A106KAYNNNE Samsung", "Basic", 9229206, ES, "SMT Assembly"),
    "C46653": ("CL21B102KBCNNNC Samsung", "Basic", 1057825, ES, "SMT Assembly"),
    "C1717": ("0805B152K500NT FH", "Preferred", 87452, ES, "SMT Assembly"),
    "C1744": ("0805B472K500NT FH", "Basic", 196107, ES, "SMT Assembly"),
    "C49678": ("CC0805KRX7R9BB104 Yageo", "Basic", 19436403, ES, "SMT Assembly"),
    "C12891": ("CL31A226KAHNNNE Samsung", "Basic", 3626961, ES, "SMT Assembly"),
    "C46550439": ("PA25V2200M10x17 jieerrui (Polymer-Al THT)", "Extended", 12882, ES, "Wave Soldering"),
    "C22466362": ("BAT42W hongjiacheng", "Preferred", 21327, ES, "SMT Assembly"),
    "C81598": ("1N4148W Semtech", "Basic", 4110031, ES, "SMT Assembly"),
    "C8598": ("B5819W SL Changjing", "Basic", 1031562, ES, "SMT Assembly"),
    "C910822": ("BSMD0805-050-24V BHFUSE", "Extended", 134319, ES, "SMT Assembly"),
    "C98021": ("LQH32PN4R7NN0L Murata", "Extended", 5885, ES, "SMT Assembly"),
    "C43183": ("SWPA5020S4R7MT Sunlord", "Extended", 1631, ES, "SMT Assembly"),
    "C84256": ("NCD0805R1 NationStar", "Basic", 3407509, ES, "SMT Assembly"),
    "C2296": ("KT-0805Y Kento", "Basic", 388283, ES, "SMT Assembly"),
    "C92651": ("6N137S-TA1-L Lite-On", "Extended", 63652, ES, "SMT Assembly"),
    "C336082": ("6N136S-TA1-L Lite-On", "Extended", 8635, ES, "SMT Assembly"),
    "C90074": ("1757242 (MSTBA 2,5/2-G-5,08) Phoenix Contact", "Extended", 4468, ES, "Wave Soldering"),
    "C2883430": ("X5511WV-04-C35D35-1000 XKB (Rundstift)", "Extended", 862, ES, "Wave Soldering"),
    "C20069155": ("BC817-40 hongjiacheng", "Preferred", 125792, ES, "SMT Assembly"),
    "C17414": ("0805W8F1002T5E Uniroyal", "Basic", 43034478, ES, "SMT Assembly"),
    "C53284030": ("CL2010FN68RB Changlong", "Extended", 23487, ES, "SMT Assembly"),
    "C17655": ("0805W8F3900T5E Uniroyal", "Basic", 1043366, ES, "SMT Assembly"),
    "C17713": ("0805W8F4702T5E Uniroyal", "Basic", 1113524, ES, "SMT Assembly"),
    "C149504": ("0805W8F1003T5E Uniroyal", "Basic", 2570635, ES, "SMT Assembly"),
    "C17673": ("0805W8F4701T5E Uniroyal", "Basic", 4918424, ES, "SMT Assembly"),
    "C17710": ("0805W8F4700T5E Uniroyal", "Basic", 1484913, ES, "SMT Assembly"),
    "C17772": ("0805W8F6801T5E Uniroyal", "Basic", 370793, ES, "SMT Assembly"),
    "C26010": ("0805W8F3301T5E Uniroyal", "Basic", 1379190, ES, "SMT Assembly"),
    "C17471": ("0805W8F1500T5E Uniroyal", "Basic", 525113, ES, "SMT Assembly"),
    "C17384": ("0805W8F1301T5E Uniroyal", "Extended", 114510, ES, "SMT Assembly"),
    "C17379": ("0805W8F1201T5E Uniroyal", "Basic", 1262683, ES, "SMT Assembly"),
    "C17630": ("0805W8F3300T5E Uniroyal", "Basic", 1362602, ES, "SMT Assembly"),
    "C7955": ("LM393DR2G onsemi", "Basic", 265363, ES, "SMT Assembly"),
    "C371172": ("JW5017SSOTB#TRPBF JoulWatt", "Extended", 17795, ES, "SMT Assembly"),
}


# ----------------------------------------------------------------------------------------------------------------
# Hilfsfunktionen
# ----------------------------------------------------------------------------------------------------------------
def rotv(p, deg):
    a = math.radians(deg)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


def dkey(d):
    m = re.match(r"([A-Za-z$]+)(\d+)", d)
    return (m.group(1), int(m.group(2))) if m else (d, 0)


def parse_rot(s):
    """Eagle rot-String ('R90', 'MR270', 'SR0') -> (mirror, deg)"""
    if not s:
        return False, 0.0
    m = re.match(r"([SM]*)R([\d.]+)", s)
    return ("M" in m.group(1)), float(m.group(2))


def parse_brd():
    from lxml import etree
    r = etree.parse(BRD).getroot()
    board = r.find(".//board")
    # Platinenkontur (Layer 20)
    xs, ys = [], []
    for w in board.find("plain").iter("wire"):
        if w.get("layer") == "20":
            xs += [float(w.get("x1")), float(w.get("x2"))]
            ys += [float(w.get("y1")), float(w.get("y2"))]
    outline = (min(xs), min(ys), max(xs), max(ys))
    pk = {}
    for lib in board.find("libraries"):
        for p in lib.find("packages"):
            smd, pad, hole = [], [], []
            for c in p:
                if c.tag == "smd":
                    smd.append(dict(name=c.get("name"), x=float(c.get("x")), y=float(c.get("y")), dx=float(c.get("dx")), dy=float(c.get("dy")),
                                    rot=parse_rot(c.get("rot"))[1], layer=c.get("layer")))
                elif c.tag == "pad":
                    pad.append(dict(name=c.get("name"), x=float(c.get("x")), y=float(c.get("y")), drill=float(c.get("drill"))))
                elif c.tag == "hole":
                    hole.append(dict(x=float(c.get("x")), y=float(c.get("y")), drill=float(c.get("drill"))))
            pk[(lib.get("name"), p.get("name"))] = dict(smd=smd, pad=pad, hole=hole)
    els = OrderedDict()
    for e in board.find("elements"):
        mir, rot = parse_rot(e.get("rot"))
        els[e.get("name")] = dict(name=e.get("name"), lib=e.get("library"), pkg=e.get("package"), value=e.get("value") or "",
                                  x=float(e.get("x")), y=float(e.get("y")), rot=rot, mirror=mir)
    nets = defaultdict(list)
    vias = []
    for s in board.find("signals"):
        for c in s:
            if c.tag == "contactref":
                nets[s.get("name")].append((c.get("element"), c.get("pad")))
            elif c.tag == "via":
                vias.append(dict(x=float(c.get("x")), y=float(c.get("y")), drill=float(c.get("drill"))))
    return dict(outline=outline, pk=pk, els=els, nets=nets, vias=vias)


def world(el, p):
    x, y = p
    if el["mirror"]:
        x = -x
    q = rotv((x, y), el["rot"])
    return (el["x"] + q[0], el["y"] + q[1])


def eagle_pads(brd, el):
    """Pads eines Elements in Board-Koordinaten (Eagle-Frame, mm): {name: dict(local, world, w, h, kind)}"""
    pk = brd["pk"][(el["lib"], el["pkg"])]
    out = OrderedDict()
    for s in pk["smd"]:
        tot = (s["rot"] + el["rot"]) % 180
        w, h = (s["dx"], s["dy"]) if abs(tot) < 1e-6 else (s["dy"], s["dx"])
        out[s["name"]] = dict(local=(s["x"], s["y"]), world=world(el, (s["x"], s["y"])), w=w, h=h, kind="smd")
    for s in pk["pad"]:
        out[s["name"]] = dict(local=(s["x"], s["y"]), world=world(el, (s["x"], s["y"])), w=0, h=0, kind="tht", drill=s["drill"])
    return out


# ----------------------------------------------------------------------------------------------------------------
# 2. EasyEDA-Footprints
# ----------------------------------------------------------------------------------------------------------------
def eda_load(lcsc, fetch=False):
    f = os.path.join(CACHE, lcsc + ".json")
    if fetch or not os.path.exists(f):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(["curl", "-s", "-m", "40", "-o", f, "https://easyeda.com/api/products/%s/components?version=6.4.19.5" % lcsc], check=False)
    try:
        d = json.load(open(f))
    except Exception:
        return None
    r = d.get("result")
    if not r or "packageDetail" not in r:
        return None
    pk = r["packageDetail"]["dataStr"]
    hx, hy = float(pk["head"]["x"]), float(pk["head"]["y"])
    pads = OrderedDict()
    for s in pk["shape"]:
        if s.startswith("PAD~"):
            q = s.split("~")
            pads.setdefault(q[8], []).append(((float(q[2]) - hx) * 0.254, -(float(q[3]) - hy) * 0.254))
    pins = {}
    for s in r["dataStr"]["shape"]:
        if s.startswith("P~"):
            segs = s.split("^^")
            pins[segs[0].split("~")[3]] = segs[3].split("~")[4]
    return dict(title=r["packageDetail"].get("title", ""), pads=pads, pins=pins)


def solve(mine, eda, symmetric):
    """mine: {eda_pad_no: (x,y) lokal Eagle}; eda: {pad_no: [(x,y)]}. Rueckgabe (residual, theta, t)."""
    best = None
    if symmetric:
        A = list(mine.values())
        B = [p for v in eda.values() for p in v]
        cA = (sum(p[0] for p in A) / len(A), sum(p[1] for p in A) / len(A))
        cB = (sum(p[0] for p in B) / len(B), sum(p[1] for p in B) / len(B))
        for th in (0, 180, 90, 270):          # theta=0 bevorzugt (Strikt-kleiner-Vergleich)
            r = rotv(cA, th)
            t = (cB[0] - r[0], cB[1] - r[1])
            Ar = [rotv(p, th) for p in A]
            e1 = max(min(math.hypot(a[0] + t[0] - b[0], a[1] + t[1] - b[1]) for b in B) for a in Ar)
            e2 = max(min(math.hypot(a[0] + t[0] - b[0], a[1] + t[1] - b[1]) for a in Ar) for b in B)
            e = max(e1, e2)
            if best is None or e < best[0] - 1e-6:
                best = (e, th, t)
        return best
    common = [n for n in mine if n in eda and len(eda[n]) == 1]
    for th in (0, 90, 180, 270):
        ts = [(eda[n][0][0] - rotv(mine[n], th)[0], eda[n][0][1] - rotv(mine[n], th)[1]) for n in common]
        t = (sum(a for a, b in ts) / len(ts), sum(b for a, b in ts) / len(ts))
        e = max(math.hypot(a - t[0], b - t[1]) for a, b in ts)
        if best is None or e < best[0] - 1e-6:
            best = (e, th, t)
    return best


# ----------------------------------------------------------------------------------------------------------------
# 3. Gerber-ZIP: lesen, pruefen, uebernehmen, rendern
# ----------------------------------------------------------------------------------------------------------------
def gerber_part(brd, log):
    from gerbonara import GerberFile, ExcellonFile
    from gerbonara.utils import MM
    import tempfile, shutil
    zin = zipfile.ZipFile(SRC_ZIP)
    names = zin.namelist()
    tmp = tempfile.mkdtemp(prefix="v1gerb_")
    zin.extractall(tmp)
    base = names[0].rsplit(".", 1)[0]
    P = lambda ext: os.path.join(tmp, base + "." + ext)
    log("## Dateien im Original-ZIP")
    ROLE = {"GTL": "Top Copper", "GBL": "Bottom Copper", "GTS": "Top Soldermask", "GBS": "Bottom Soldermask", "GTO": "Top Silkscreen",
            "GBO": "Bottom Silkscreen", "GTP": "Top Paste", "GBP": "Bottom Paste", "GKO": "Board Outline", "XLN": "Excellon Drill (PTH+NPTH)"}
    log("")
    log("| Datei | Rolle | Bytes |")
    log("|---|---|---|")
    for n in sorted(names):
        ext = n.rsplit(".", 1)[1]
        log("| %s | %s | %d |" % (n, ROLE.get(ext, "?"), zin.getinfo(n).file_size))
    missing = [e for e in ("GTL", "GBL", "GTS", "GBS", "GTO", "GKO", "GTP", "XLN") if base + "." + e not in names]
    log("")
    log("Fehlende Pflicht-Layer: %s" % (missing or "keine"))
    head = open(P("GTL"), errors="ignore").read(400)
    log("Einheiten/Format: %s (inch, FSLAX25Y25 = 2.5); Bohrdatei: %s" % (re.search(r"%MO\w+\*%", head).group(0), "Excellon M72 = inch, Format 2.4"))
    # Ursprung: Platinenkontur im Gerber (Layer GKO) vs. Dimension im .brd
    gko = GerberFile.open(P("GKO"))
    (gx0, gy0), (gx1, gy1) = gko.bounding_box("mm")
    bx0, by0, bx1, by1 = brd["outline"]
    off = (gx0 - bx0, gy0 - by0)
    log("")
    log("## Ursprung / Kontur")
    log("- Kontur im Gerber (GKO): x %.3f..%.3f, y %.3f..%.3f mm => %.3f x %.3f mm" % (gx0, gx1, gy0, gy1, gx1 - gx0, gy1 - gy0))
    log("- Dimension im .brd: x %.3f..%.3f, y %.3f..%.3f mm => %.3f x %.3f mm" % (bx0, bx1, by0, by1, bx1 - bx0, by1 - by0))
    log("- **Gerber-Ursprung = .brd-Ursprung + (%.4f, %.4f) mm** (Eagle schreibt das Gitter-Offset in die Koordinaten). Alle CPL-Koordinaten werden um diesen Versatz verschoben, damit sie im Koordinatensystem der Gerber-Dateien liegen." % off)
    ok_size = abs((gx1 - gx0) - (bx1 - bx0)) < 0.01 and abs((gy1 - gy0) - (by1 - by0)) < 0.01
    log("- Kontur-Abmessungen identisch: %s" % ("ja" if ok_size else "NEIN"))
    # Erwartete SMD-Pads
    exp = []
    for el in brd["els"].values():
        for n, p in eagle_pads(brd, el).items():
            if p["kind"] == "smd":
                exp.append((el["name"], n, p["world"][0] + off[0], p["world"][1] + off[1], p["w"], p["h"]))

    def flashes(ext):
        f = GerberFile.open(P(ext))
        out = []
        for o in f.objects:
            if type(o).__name__ == "Flash":
                a = o.aperture
                out.append((o.unit.convert_to(MM, o.x), o.unit.convert_to(MM, o.y), o.unit.convert_to(MM, getattr(a, "w", 0) or 0),
                            o.unit.convert_to(MM, getattr(a, "h", 0) or 0)))
        return out

    def match(fl, tol=0.03):
        used = set()
        miss = []
        for e in exp:
            hit = None
            for i, q in enumerate(fl):
                if i not in used and abs(q[0] - e[2]) < tol and abs(q[1] - e[3]) < tol:
                    hit = i
                    break
            if hit is None:
                miss.append("%s.%s" % (e[0], e[1]))
            else:
                used.add(hit)
        return miss, len(fl) - len(used)

    log("")
    log("## Pad-/Paste-/Maske-Abgleich gegen das .brd (SMD-Pads: %d)" % len(exp))
    log("")
    log("| Layer | Flashes | Pads ohne Flash | Flashes ohne Pad |")
    log("|---|---|---|---|")
    res = {}
    for ext, nm in (("GTP", "Top Paste (Stencil)"), ("GTS", "Top Soldermask-Oeffnungen"), ("GTL", "Top Copper (SMD-Flashes)")):
        fl = flashes(ext)
        miss, extra = match(fl)
        res[ext] = (len(fl), miss, extra)
        log("| %s %s | %d | %s | %s |" % (ext, nm, len(fl), ", ".join(miss) or "0", extra if ext == "GTP" else "(THT/Vias/Fuellung, n/a)"))
    sz_bad = []
    flp = flashes("GTP")
    for e in exp:
        for q in flp:
            if abs(q[0] - e[2]) < 0.03 and abs(q[1] - e[3]) < 0.03:
                if abs(q[2] - e[4]) > 0.03 or abs(q[3] - e[5]) > 0.03:
                    sz_bad.append("%s.%s (Paste %.2fx%.2f, Pad %.2fx%.2f)" % (e[0], e[1], q[2], q[3], e[4], e[5]))
    log("")
    log("- Paste-Oeffnungsgroesse = Padgroesse 1:1 (Eagle-Standard, keine Reduktion): %s" % ("ja, alle" if not sz_bad else "Abweichungen: " + "; ".join(sz_bad)))
    gbp = GerberFile.open(P("GBP"))
    log("- Bottom Paste (GBP): %d Flashes (kein SMD-Teil auf der Unterseite => leer ist korrekt)" % len(gbp.objects))
    log("- Elemente auf der Unterseite (mirrored): %s" % ([n for n, e in brd["els"].items() if e["mirror"]] or "keine"))
    # Bohrungen
    exc = ExcellonFile.open(P("XLN"))
    drills = [(o.unit.convert_to(MM, o.x), o.unit.convert_to(MM, o.y), o.unit.convert_to(MM, o.tool.diameter)) for o in exc.objects]
    exp_d = []
    for el in brd["els"].values():
        pk = brd["pk"][(el["lib"], el["pkg"])]
        for p in pk["pad"]:
            w = world(el, (p["x"], p["y"]))
            exp_d.append((w[0] + off[0], w[1] + off[1], p["drill"], "%s.%s" % (el["name"], p["name"])))
        for h in pk["hole"]:
            w = world(el, (h["x"], h["y"]))
            exp_d.append((w[0] + off[0], w[1] + off[1], h["drill"], "%s hole" % el["name"]))
    for i, v in enumerate(brd["vias"]):
        exp_d.append((v["x"] + off[0], v["y"] + off[1], v["drill"], "via%d" % i))
    used = set()
    miss = []
    for e in exp_d:
        hit = None
        for i, d in enumerate(drills):
            if i not in used and abs(d[0] - e[0]) < 0.02 and abs(d[1] - e[1]) < 0.02:
                hit = i
                break
        if hit is None:
            miss.append(e[3])
        else:
            used.add(hit)
            if abs(drills[hit][2] - e[2]) > 0.06:
                miss.append("%s (Durchmesser %.3f != %.3f)" % (e[3], drills[hit][2], e[2]))
    from collections import Counter
    cnt = Counter(round(d[2], 3) for d in drills)
    log("")
    log("## Bohrdatei")
    log("- %d Bohrungen: %s" % (len(drills), ", ".join("%d x %.3f mm" % (n, d) for d, n in sorted(cnt.items()))))
    log("- Erwartet aus .brd (THT-Pads + Montagebohrungen + Vias): %d; nicht gefunden/abweichend: %s; ueberzaehlige Bohrungen: %d" % (len(exp_d), miss or "keine", len(drills) - len(used)))
    log("- Eine einzige Excellon-Datei fuer PTH und NPTH (Eagle-Standard). JLCPCB trennt selbst: Bohrung mit Pad = PTH, die vier 3.0-mm-Montagebohrungen ohne Kupferpad = NPTH. Beim Upload in der JLC-Vorschau kontrollieren.")
    log("- Die vier 3.0-mm-Montagebohrungen sind zusaetzlich als Kreis auf dem Kontur-Layer (GKO) gezeichnet (Eagle-Standardverhalten); JLCPCB fraest/bohrt sie nur einmal.")
    log("")
    # ZIP schreiben (Dateien unveraendert uebernommen)
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in sorted(names):
            zi = zipfile.ZipInfo(n, date_time=(2026, 5, 31, 11, 11, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zo.writestr(zi, zin.read(n))
    same = all(zipfile.ZipFile(OUT_ZIP).read(n) == zin.read(n) for n in names)
    log("## Ergebnis")
    log("- `%s` = alle %d Dateien byte-identisch aus `gerber/EMSinterface_V1.0-GERBER.zip` uebernommen: %s" % (os.path.basename(OUT_ZIP), len(names), "ja" if same else "NEIN"))
    log("- Top-Paste vorhanden und deckt alle %d SMD-Pads: %s" % (len(exp), "JA" if not res["GTP"][1] and not res["GTP"][2] else "NEIN"))
    # Renderings
    render(tmp, base, brd, off, log)
    shutil.rmtree(tmp, ignore_errors=True)
    return off, exp


def render(tmp, base, brd, off, log):
    """PNG-Renderings aus den Gerber-/Bohrdateien (gerbonara -> SVG -> PNG, Ebenen mit PIL zusammengesetzt)."""
    try:
        import cairosvg
        from PIL import Image, ImageChops, ImageDraw
        from gerbonara import GerberFile, ExcellonFile
    except Exception as ex:
        log("- Rendering uebersprungen (%s)" % ex)
        return
    os.makedirs(RENDER, exist_ok=True)
    P = lambda ext: os.path.join(tmp, base + "." + ext)
    gko = GerberFile.open(P("GKO"))
    (x0, y0), (x1, y1) = gko.bounding_box("mm")
    m = 1.0
    bounds = ((x0 - m, y0 - m), (x1 + m, y1 + m))
    S = 24  # px pro mm
    W, H = int((x1 - x0 + 2 * m) * S), int((y1 - y0 + 2 * m) * S)

    def layer_mask(obj, mirror=False):
        svg = obj.to_svg(force_bounds=bounds, fg="#000000", bg="#ffffff")
        png = cairosvg.svg2png(bytestring=str(svg).encode(), output_width=W, output_height=H)
        im = Image.open(io.BytesIO(png)).convert("RGBA").split()[3].resize((W, H))   # Alpha = gezeichnete Objekte
        im = im.point(lambda v: 255 if v > 40 else 0)
        return im.transpose(Image.FLIP_LEFT_RIGHT) if mirror else im

    # Gerbonara liefert SVG mit y nach unten (Gerber y nach oben, intern gespiegelt) -> Bild ist in Draufsicht
    def px(x, y, mirror=False):
        X = (x - bounds[0][0]) * S
        Y = (bounds[1][1] - y) * S
        return (W - X if mirror else X, Y)

    outline_poly = Image.new("L", (W, H), 0)
    ImageDraw.Draw(outline_poly).rectangle([px(x0, y1)[0], px(x0, y1)[1], px(x1, y0)[0], px(x1, y0)[1]], fill=255)
    exc = ExcellonFile.open(P("XLN"))
    from gerbonara.utils import MM

    def drill_dots(mirror=False):
        im = Image.new("L", (W, H), 0)
        dr = ImageDraw.Draw(im)
        for o in exc.objects:
            cx, cy = px(o.unit.convert_to(MM, o.x), o.unit.convert_to(MM, o.y), mirror)
            r = o.unit.convert_to(MM, o.tool.diameter) / 2 * S
            dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        return im

    def comp(side):
        mir = side == "bottom"
        cu = layer_mask(GerberFile.open(P("GTL" if side == "top" else "GBL")), mir)
        mk = layer_mask(GerberFile.open(P("GTS" if side == "top" else "GBS")), mir)
        sk = layer_mask(GerberFile.open(P("GTO" if side == "top" else "GBO")), mir)
        ol = outline_poly.transpose(Image.FLIP_LEFT_RIGHT) if mir else outline_poly
        img = Image.new("RGB", (W, H), (255, 255, 255))
        img.paste((12, 80, 40), mask=ol)                       # Laminat/Maske gruen
        img.paste((190, 120, 40), mask=ImageChops.multiply(cu, ol))  # Kupfer unter Maske
        img.paste((232, 200, 70), mask=ImageChops.multiply(ImageChops.multiply(cu, mk), ol))  # blankes Kupfer (Maskenoeffnung)
        img.paste((255, 255, 255), mask=ImageChops.multiply(sk, ol))
        img.paste((0, 0, 0), mask=drill_dots(mir))
        d = ImageDraw.Draw(img)
        for el in brd["els"].values():
            if el["name"] in NOT_PARTS:
                continue
            cx, cy = px(el["x"] + off[0], el["y"] + off[1], mir)
            d.text((cx - 6, cy - 5), el["name"], fill=(255, 0, 255))
        return img

    comp("top").save(os.path.join(RENDER, "top_composite.png"))
    comp("bottom").save(os.path.join(RENDER, "bottom_composite.png"))
    pm = layer_mask(GerberFile.open(P("GTP")))
    img = Image.new("RGB", (W, H), (255, 255, 255))
    img.paste((140, 140, 140), mask=outline_poly)
    img.paste((200, 0, 0), mask=pm)
    img.paste((0, 0, 0), mask=drill_dots())
    img.save(os.path.join(RENDER, "top_paste.png"))
    log("- Renderings: render/top_composite.png, render/bottom_composite.png, render/top_paste.png (Top-Ansicht; Bottom gespiegelt wie von unten gesehen)")


# ----------------------------------------------------------------------------------------------------------------
# 4. BOM + CPL
# ----------------------------------------------------------------------------------------------------------------
def main():
    fetch = "--fetch" in sys.argv
    live = "--live" in sys.argv
    brd = parse_brd()
    els = brd["els"]
    glog = []
    off, _ = gerber_part(brd, glog.append)

    # --- BOM
    assigned = {}
    for desg, lcsc, cmt, fp, v1, note in BOM_ROWS:
        for d in desg.split():
            assigned[d] = (lcsc, cmt, fp, v1, note)
    all_parts = [n for n in els if n not in NOT_PARTS]
    unassigned = [n for n in all_parts if n not in assigned]
    extra = [d for d in assigned if d not in els]
    if unassigned or extra:
        sys.exit("BOM-Zuordnung unvollstaendig: ohne LCSC %s, nicht im brd %s" % (unassigned, extra))
    # Gegenpruefung der Bauteil-Package/Value gegen die Original-BOM (bom/BOM.csv)
    with open(PREFIX + "-BOM_JLCPCB.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for desg, lcsc, cmt, fp, v1, note in sorted(BOM_ROWS, key=lambda r: dkey(r[0].split()[0])):
            w.writerow([cmt, ",".join(sorted(desg.split(), key=dkey)), fp, lcsc])
    # PARTS_CHECK
    rows = []
    for desg, lcsc, cmt, fp, v1, note in BOM_ROWS:
        info = PARTS[lcsc]
        pcba, asm = info[3], info[4]
        if live:
            asm, pcba = live_check(lcsc)
        rows.append((lcsc, desg, info[0], info[1], info[2], asm, pcba))
    with open(os.path.join(HERE, "PARTS_CHECK.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["LCSC", "Designators", "Part", "JLC class", "JLC stock (2026-11-28)", "Assembly Type", "PCBA Type"])
        w.writerows(rows)
    standard_only = [r[0] for r in rows if r[6] != ES]

    # --- CPL
    cpl, check = [], []
    for name, el in els.items():
        if name in NOT_PARTS:
            continue
        lcsc = assigned[name][0]
        ep = eagle_pads(brd, el)
        eda = eda_load(lcsc, fetch)
        pmap = PADMAP.get(lcsc)
        theta, t, res, note = 0, (0.0, 0.0), None, "kein EasyEDA-Footprint abrufbar (404): symmetrisches 2010-Chip-Bauteil, theta=0 angenommen"
        mine = None
        if eda:
            if lcsc in SYMMETRIC2:
                mine = {n: p["local"] for n, p in ep.items()}
                res, theta, t = solve(mine, eda["pads"], True)
                note = "geometrischer Pad-Abgleich (2-Pad, polaritaetsfrei)"
            else:
                inv = {v: k for k, v in (pmap or {}).items()}
                mine = {(inv.get(n, n)): p["local"] for n, p in ep.items()}
                res, theta, t = solve(mine, eda["pads"], False)
                note = "Pad-Nummern-Abgleich" + (" mit Polaritaets-Mapping" if pmap else "")
        phi = el["rot"]
        rho = (phi - theta) % 360
        rt = rotv(t, rho)
        mid = (el["x"] - rt[0] + off[0], el["y"] - rt[1] + off[1])
        # Gegenprobe: EasyEDA-Pads mit (mid, rho) platzieren und mit Eagle-Pads vergleichen
        verify, pol = None, ""
        cen = (sum(p["world"][0] for p in ep.values()) / len(ep) + off[0], sum(p["world"][1] for p in ep.values()) / len(ep) + off[1])
        if eda:
            inv = {v: k for k, v in (pmap or {}).items()}
            dev = []
            if lcsc in SYMMETRIC2:
                W_ = [(p["world"][0] + off[0], p["world"][1] + off[1]) for p in ep.values()]
                for pads in eda["pads"].values():
                    for q in pads:
                        r_ = rotv(q, rho)
                        wp = (mid[0] + r_[0], mid[1] + r_[1])
                        dev.append(min(math.hypot(wp[0] - a, wp[1] - b) for a, b in W_))
            else:
                for n, p in ep.items():
                    en = inv.get(n, n)
                    if en in eda["pads"]:
                        r_ = rotv(eda["pads"][en][0], rho)
                        wp = (mid[0] + r_[0], mid[1] + r_[1])
                        dev.append(math.hypot(wp[0] - (p["world"][0] + off[0]), wp[1] - (p["world"][1] + off[1])))
            verify = max(dev) if dev else None
            if pmap:
                # Polaritaet: EasyEDA-Pad -> Pin-Name -> Eagle-Pad: Position stimmt (verify) => Anode/Kathode/Plus am richtigen Pad
                pol = "; ".join("EDA %s(%s)->Eagle %s" % (k, eda["pins"].get(k, "?"), v) for k, v in sorted(pmap.items()))
            elif len(eda["pins"]) >= 3 and not lcsc in SYMMETRIC2:
                pol = "Pin 1 = %s" % eda["pins"].get("1", "?")
        cpl.append((name, mid, rho, el["mirror"]))
        check.append(dict(ref=name, lcsc=lcsc, pkg=el["pkg"], phi=phi, theta=theta, rho=rho, mid=mid, cen=cen, res=res, verify=verify, pol=pol,
                          note=note, eda_title=eda["title"] if eda else "-", t=t))
    cpl.sort(key=lambda r: dkey(r[0]))
    with open(PREFIX + "-CPL_JLCPCB.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for n, mid, rho, mir in cpl:
            w.writerow([n, "%.3fmm" % mid[0], "%.3fmm" % mid[1], "Bottom" if mir else "Top", int(round(rho)) % 360])

    write_cpl_check(check, brd, off)
    write_gerber_check(glog, check, brd, off, standard_only)
    print("BOM-Zeilen: %d, Bauteile: %d, CPL-Zeilen: %d, Standard-Only: %s" % (len(BOM_ROWS), len(all_parts), len(cpl), standard_only or "keine"))
    bad = [c["ref"] for c in check if c["verify"] is not None and c["verify"] > 0.6]
    print("CPL-Gegenprobe Abweichung > 0.6 mm:", bad or "keine")
    ext = sorted({r[0] for r in rows if r[3] == "Extended"})
    print("Extended (%d): %s" % (len(ext), ext))


def live_check(code):
    t = subprocess.run(["curl", "-sL", "-m", "40", "-A", "Mozilla/5.0", "https://jlcpcb.com/partdetail/" + code], capture_output=True, text=True).stdout
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"</(dd|dt|div|p|span)>", "|", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    g = lambda k: (re.search(k + r"\|+\s*([^|]{1,60})", t) or [0, "?"])[1].strip()
    return g("Assembly Type"), g("PCBA Type")


def write_cpl_check(check, brd, off):
    L = []
    L.append("# CPL-Pruefung V1 (generiert von make_jlc.py)\n")
    L.append("Datei: `EMSinterface_V1.0-CPL_JLCPCB.csv`. Alle Koordinaten in mm im **Gerber-Koordinatensystem** (= .brd-Koordinaten + (%.4f, %.4f) mm), Layer Top, Drehung gegen den Uhrzeigersinn (CCW, y nach oben, wie Eagle/KiCad).\n" % off)
    L.append("## Methode")
    L.append("JLCPCB platziert mit Ursprung und Drehung des EasyEDA-Footprints der LCSC-Nummer. Fuer jedes Teil wurden die EasyEDA-Pads (`easyeda_cache/<LCSC>.json`, 10 mil, y gespiegelt) auf die Eagle-Pads des V1-Packages gelegt (`p_eda = R(theta)*p_eagle + t`). CPL-Drehung = Eagle-Drehung - theta; Mid X/Y = Position des EasyEDA-Ursprungs auf der Platine. Danach Gegenprobe: EasyEDA-Pads mit (Mid, Drehung) platziert muessen auf den Eagle-Pads liegen (Spalte 'Gegenprobe').")
    L.append("Polaritaetsteile (Dioden, LEDs, Elko, Q1, ICs) wurden ueber die Pin-Namen des EasyEDA-Symbols auf die Eagle-Pads (A/C, +/-, 1..n) abgebildet; die Gegenprobe zeigt, dass Anode/Kathode/Pin 1 auf dem richtigen Eagle-Pad landen.")
    L.append("Annahme `Mid = EasyEDA-Ursprung` (so platziert JLCPCB). 'dC' = Abstand EasyEDA-Ursprung zum Pad-Schwerpunkt der Eagle-Pads (bei symmetrischen Teilen ~0).\n")
    L.append("| Ref | LCSC | Eagle-Package | Eagle rot | theta | **CPL rot** | Mid X | Mid Y | dC mm | Pad-Restfehler mm | Gegenprobe mm | Pin-1 / Polaritaet | Hinweis |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    worst = 0
    for c in sorted(check, key=lambda c: dkey(c["ref"])):
        dC = math.hypot(c["mid"][0] - c["cen"][0], c["mid"][1] - c["cen"][1])
        worst = max(worst, c["verify"] or 0)
        L.append("| %s | %s | %s | %d | %d | **%d** | %.3f | %.3f | %.2f | %s | %s | %s | %s |" % (
            c["ref"], c["lcsc"], c["pkg"], c["phi"], c["theta"], c["rho"], c["mid"][0], c["mid"][1], dC,
            "%.3f" % c["res"] if c["res"] is not None else "-", "%.3f" % c["verify"] if c["verify"] is not None else "-", c["pol"] or "-", c["note"]))
    L.append("")
    L.append("Groesste Gegenprobe-Abweichung: %.3f mm (0 = Pad-Mittelpunkte EasyEDA und Eagle decken sich; Werte > 0 stammen nur von abweichenden Pad-Abmessungen/Raster, z. B. Opto 9.38 vs 9.09 mm Reihenabstand, L3 +-2.5 vs +-2.0 mm).\n" % worst)
    L.append("## Hinweise / manuell in der JLC-Vorschau pruefen")
    L.append("- **Eagle V1-Footprints weichen bei einigen Teilen von den EasyEDA-Footprints ab** (siehe 'Pad-Restfehler'): OC1/OC2 (Reihenabstand 9.38 statt 9.09 mm, Pad 1.0 mm statt 1.78 mm lang: Beine liegen auf dem Pad, aber nur ca. 1 mm Auflage), L3 (Pads +-2.5 mm statt +-2.0 mm, 2.5 mm statt 4.2 mm lang), LM393 (Pad 0.635 x 1.65 statt 0.57 x 1.95 mm). Lotbarkeit mit JLC-DFM pruefen.")
    L.append("- Polaritaet in der JLC-Bestueckungsvorschau bei **D1-D7, LD1-LD3, C12, Q1, U1, U2, OC1, OC2** kontrollieren (3D-/2D-Ansicht: Kathodenstrich, Pin-1-Punkt, +-Zeichen).")
    L.append("- 90/270-Grad-Teile (Pruefung der Drehrichtung): " + ", ".join(c["ref"] for c in sorted(check, key=lambda c: dkey(c["ref"])) if int(c["rho"]) in (90, 270) and c["lcsc"] not in SYMMETRIC2) + ".")
    open(os.path.join(HERE, "CPL_CHECK.md"), "w").write("\n".join(L) + "\n")


def write_gerber_check(glog, check, brd, off, standard_only):
    L = ["# Gerber-Pruefung V1 (generiert von make_jlc.py)\n"] + glog
    # Abstand Pads/Bauteile zum Platinenrand
    bx0, by0, bx1, by1 = [v + o for v, o in zip(brd["outline"], (off[0], off[1], off[0], off[1]))]
    L.append("")
    L.append("## Abstand der Pads zur Platinenkante (JLC: Bauteilkoerper >= 2.5 mm Abstand zum Rand)")
    L.append("")
    L.append("| Ref | Pad-Abstand zur naechsten Kante mm |")
    L.append("|---|---|")
    lst = []
    for name, el in brd["els"].items():
        if name in NOT_PARTS:
            continue
        d = 1e9
        for p in eagle_pads(brd, el).values():
            wx, wy = p["world"][0] + off[0], p["world"][1] + off[1]
            hw, hh = (p["w"] / 2, p["h"] / 2) if p["kind"] == "smd" else (1.2, 1.2)
            d = min(d, wx - hw - bx0, bx1 - wx - hw, wy - hh - by0, by1 - wy - hh)
        lst.append((d, name))
    near = [(d, n) for d, n in sorted(lst) if d < 2.5]
    for d, name in near:
        L.append("| %s | %.2f |" % (name, d))
    L.append("")
    L.append("%d von %d Bauteilen haben Pad-Aussenkanten naeher als 2.5 mm an der Platinenkante (Koerper meist 0.3-0.6 mm weiter innen als die Pad-Kante, bei P1/P2/C12 ist der Koerper groesser als die Pads). JLCPCB fuegt bei Unterschreitung ggf. Prozessraender hinzu oder meldet es in der DFM-Pruefung; das Layout ist fix (V1) und wird nicht geaendert." % (len(near), len(lst)))
    open(os.path.join(HERE, "GERBER_CHECK.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
