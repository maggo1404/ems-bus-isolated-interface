#!/usr/bin/env python3
"""Check the routed V1.5 board (dist/index/circuit.json) against the expected netlist below.

The expected netlist is written independently of src/*.tsx: it is the V1 netlist (docs/netlist_v1.json) with the documented V1.5 changes
(README.md "Aenderungen gegenueber V1"): buck U2/L3/R12/R15/R16/C9 -> 78L05 U2; C12 2200u -> C12/C14/C16 3x22u; OC1/OC2 6N137/6N136 -> LTV-817S
(pins 1 A, 2 K, 3 E, 4 C); P2.2 -> JP1 -> MCU_TX; R27 MCU_TX -> V3V3; P2.1 directly V3V3.
Pad numbering: JLC (D1-D5 BAT42W and LD2/LD3 yellow: pad 1 = anode; D6, D7, LD1: pad 1 = cathode).  Usage: python3 scripts/check_netlist.py [circuit.json]
"""
import sys, collections
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from netlib import load, Conn

c = Conn(load(sys.argv[1] if len(sys.argv) > 1 else "dist/index/circuit.json"))
# A/K pins -> JLC pad numbers
PADS = {"D1": ("1", "2"), "D2": ("1", "2"), "D3": ("1", "2"), "D4": ("1", "2"), "D5": ("1", "2"), "LD2": ("1", "2"), "LD3": ("1", "2"),
        "D6": ("2", "1"), "D7": ("2", "1"), "LD1": ("2", "1")}   # (anode pad, cathode pad)


def pin(s):
    r, p = s.split(".")
    if r in PADS and p in "AK":
        p = PADS[r][0 if p == "A" else 1]
    return "%s.%s" % (r, p)


NETS = {
    "V5_EMS": "C6.2 C8.1 C11.1 C13.2 U2.1 R9.2 R10.2 R11.2 R17.2 U1.8",
    "GND_EMS": "C30.1 C4.1 C5.1 C6.1 C8.2 C10.1 C11.2 C12.2 C14.2 C16.2 C13.1 D2.A D4.A D5.A D6.K LD1.K OC2.3 Q1.2 R8.1 U1.4 U2.2",
    "EMS_VIN": "C10.2 C30.2 C12.1 C14.1 C16.1 D7.K U2.3",
    "EMS_N1": "F2.2 L2.1", "EMS_N2": "F1.2 L1.1", "EMS_N17": "F1.1 P1.1", "EMS_N5": "F2.1 P1.2",
    "EMS_N3": "C1.1 D1.A D2.K L2.2",
    "EMS_N4": "C1.2 D3.A D4.K L1.2",
    "EMS_N6": "D1.K D3.K D5.K D7.A R1.1 R2.1",
    "EMS_N7": "D6.A R5.1 R6.1 R7.1 U1.5",
    "EMS_N8": "C2.1 C3.1 R1.2 R5.2", "EMS_N9": "C2.2 R6.2 U1.3", "EMS_N10": "C3.2 R7.2 R8.2 U1.2",
    "EMS_N11": "R3.2 R4.1", "EMS_N12": "R2.2 R3.1", "EMS_N13": "C4.2 Q1.3 R4.2", "EMS_N14": "Q1.1 R9.1 U1.7",
    "EMS_N15": "C5.2 OC2.4 R11.1 U1.6", "EMS_N16": "OC1.1 R10.1", "EMS_N18": "OC1.2 U1.1", "EMS_N27": "LD1.A R17.1",
    "GND": "C7.1 OC1.3 P2.4",
    "MCU_RX": "LD3.K OC1.4 R13.1 P2.3",
    "MCU_TX": "LD2.K OC2.2 JP1.2 R27.1",
    "V3V3": "C7.2 R13.2 R14.1 R18.2 R19.1 R27.2 P2.1",
    "P2_TX": "P2.2 JP1.1",
    "MCU_N19": "OC2.1 R14.2", "MCU_N20": "LD2.A R19.2", "MCU_N24": "LD3.A R18.1",
}

pin2grp = {}
for g, d in c.groups.items():
    for p in d["pins"]:
        pin2grp[p] = g
ok = True
exp_all = set()
roots = {}
print("== V1.5 nets (%d) ==" % len(NETS))
for name, pins in NETS.items():
    exp = {pin(p) for p in pins.split()}
    exp_all |= exp
    gs = {pin2grp.get(p) for p in exp}
    if len(gs) != 1 or None in gs:
        ok = False
        print("FAIL %-8s pins not on one net: unconnected=%s groups=%d" % (name, sorted(p for p in exp if pin2grp.get(p) is None), len(gs)))
        continue
    g = gs.pop()
    got = c.groups[g]["pins"]
    names = sorted(c.groups[g]["names"])
    extra = sorted(got - exp)
    if extra:
        ok = False
        print("FAIL %-8s extra pins %s" % (name, extra))
    elif name not in names:
        ok = False
        print("FAIL %-8s net names %s" % (name, names))
    elif g in roots:
        ok = False
        print("FAIL %-8s shorted with %s" % (name, roots[g]))
    else:
        roots[g] = name
        print("OK   %-8s -> %s (%d pins)" % (name, names, len(got)))
# every pin of the design is in the expected table (JP1 jumper pins 1/2 are on different nets = open)
allpins = set()
for e in c.cj:
    if e["type"] == "source_port" and e.get("pin_number") is not None:
        allpins.add("%s.%s" % (c.comp.get(e["source_component_id"], "?"), e["pin_number"]))
allpins = {p for p in allpins if not p.split(".")[0].startswith(("MH",))}
missing = sorted(allpins - exp_all)
print("%s every part pin appears in the expected netlist%s" % ("OK  " if not missing else "FAIL", "" if not missing else ": not listed " + str(missing)))
ok &= not missing
if pin2grp.get("JP1.1") == pin2grp.get("JP1.2"):
    ok = False
    print("FAIL JP1 pins on one net (jumper not open)")
else:
    print("OK   JP1 open: P2_TX and MCU_TX are different nets")
src = {x["name"]: x for x in c.cj if x["type"] == "source_component"}
for ref, mpn, lcsc in [("U2", "78L05G-AB3-R", "C71136"), ("OC1", "LTV-817S-TA1-C", "C109227"), ("OC2", "LTV-817S-TA1-C", "C109227"), ("L1", "GZ2012D601TF", "C1017"),
                       ("L2", "GZ2012D601TF", "C1017"), ("Q1", "BC817-40", "C20069155"), ("U1", "LM393DR2G", "C7955")]:
    comp = src.get(ref)
    got_l = (comp or {}).get("supplier_part_numbers", {}).get("jlcpcb", [])
    if not comp or comp.get("manufacturer_part_number") != mpn or lcsc not in got_l:
        ok = False
        print("FAIL part %s expected %s %s got %s" % (ref, mpn, lcsc, comp and (comp.get("manufacturer_part_number"), got_l)))
    else:
        print("OK   part %s = %s %s" % (ref, mpn, lcsc))
EMS = lambda n: n.startswith("EMS_") or n in ("GND_EMS", "V5_EMS")
print("\n== EMS/MCU separation ==")
for g, d in c.groups.items():
    nms = d["names"]
    if any(EMS(n) for n in nms) and any(not EMS(n) for n in nms):
        ok = False
        print("FAIL net group mixes EMS and MCU names:", nms)
    if len(nms) > 1:
        ok = False
        print("FAIL net group has several names (short):", nms)
ems_pins = {p for g, d in c.groups.items() if any(EMS(n) for n in d["names"]) for p in d["pins"]}
mcu_pins = {p for g, d in c.groups.items() if d["names"] and not any(EMS(n) for n in d["names"]) for p in d["pins"]}
both = sorted({p.split(".")[0] for p in ems_pins} & {p.split(".")[0] for p in mcu_pins})
print("%s only OC1/OC2 have pins on both sides: %s" % ("OK  " if both == ["OC1", "OC2"] else "FAIL", both))
ok &= both == ["OC1", "OC2"]
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
