#!/usr/bin/env python3
"""V1.5 design calculations (bus current, 78L05 dissipation, hold-up, LTV-817S drive, timing budget).  Prints the numbers used in README.md.
Assumptions are explicit; datasheet values for LTV-817 / 78L05 come from the JLC catalogue data (pcbparts snapshot) and family datasheet knowledge
(the PDFs themselves were not reachable from the build environment) -> a bench test is required."""
import math
print("== 1. 5 V rail currents (mA) ==")
V5 = 5.0
LD1 = (V5 - 1.9) / 1.2            # red LED + R17 1k2
U1 = 1.0                          # LM393 both comparators (typ 0.4, max 2.5 mA/ conservative 1.0)
R9 = (V5 - 0.1) / 4.7             # OUTB low at idle -> R9 4k7 to 5 V
IQ, IQmax = 2.0, 5.5              # 78L05 quiescent typ / max
R10 = {k: (v5 - vf - vol) / 0.680 for k, (v5, vf, vol) in {"min": (4.75, 1.40, 0.40), "typ": (5.0, 1.15, 0.25), "max": (5.25, 1.00, 0.10)}.items()}
R11 = (V5 - 0.2) / 1.0
idle = LD1 + U1 + R9
print("idle (bus high, no data): LED1 %.1f + U1 %.1f + R9 %.1f = %.1f mA + Iq %.1f = %.1f mA (max Iq %.1f -> %.1f)" % (LD1, U1, R9, idle, IQ, idle + IQ, IQmax, idle + IQmax))
print("OC1 LED current via R10 680R: min %.1f typ %.1f max %.1f mA (only while the bus is low / receiving)" % (R10["min"], R10["typ"], R10["max"]))
print("R11 1k current while OC2 conducts (TX low): %.1f mA" % R11)
typ_all = idle + IQ + R10["typ"] + R11
max_all = idle + IQmax + R10["max"] + R11
print("typical busy (RX LED on + TX): %.1f mA; worst case (all on, Iq max, V5 max): %.1f mA" % (typ_all, max_all))
Rd = 10.0 + 0.39  # R1 + R5 from the rectified rail to D6
for vbus in (12, 15, 24):
    irx = (vbus - 1.0 - 0.6) / (Rd * 1000) * 1000
    print("  bus %2d V: bus current idle = %.1f (regulator) + %.1f (R1/R5/D6 reference) = %.1f mA; worst-case busy = %.1f + %.1f mA" % (vbus, idle + IQ, irx, idle + IQ + irx, max_all, irx))
print("  transmit adds the bus load of V1 (Q1 on): V/204R = 15 V: %.0f mA, 24 V: %.0f mA (unchanged vs V1)" % (15 / 204 * 1000, 24 / 204 * 1000))
print("\n== 2. 78L05 dissipation ==")
for vbus, i, lab in ((12, idle + IQ, "idle"), (15, idle + IQ, "idle"), (15, typ_all, "busy typ"), (24, idle + IQ, "idle"), (24, max_all, "worst case")):
    vin = vbus - 0.35 - 0.35 - 0.25            # two bridge Schottkys (BAT42W ~0.35 V at 10 mA) + D7 B5819W (~0.25 V)
    p = (vin - 5.0) * i / 1000
    for th in (120,):
        print("  bus %2d V (Vin %.1f V), %-10s I = %5.1f mA: P = %4.0f mW, dTj = %3.0f K at theta_JA %d K/W (-> Tj %3.0f degC at 60 degC ambient, %3.0f at 85)" % (vbus, vin, lab, i, p * 1000, p * th, th, 60 + p * th, 85 + p * th))
print("\n== 3. Hold-up (VIN buffer) ==")
I_hold = max_all / 1000
for vbus_hi, vlow in ((12, 6.9), (15, 6.9)):
    vin0 = vbus_hi - 0.95
    dV = vin0 - vlow
    for t_ms in (1.15, 2.0, 5.0):
        c = I_hold * t_ms / 1000 / dV * 1e6
        print("  bus high %2d V (VIN %.1f V), dropout limit %.1f V (5 V + 1.7 V + margin 0.2): dV = %.1f V; t = %.2f ms needs C_eff >= %.1f uF (I = %.1f mA)" % (vbus_hi, vin0, vlow, dV, t_ms, c, I_hold * 1000))
# MLCC derating (Samsung CL31A226KAHNNNE 22 uF/25 V X5R 1206 and CL21A106KAYNNNE 10 uF/25 V X5R 0805: typical DC-bias curves, ~ values)
der22 = {0: 1.0, 5: 0.75, 10: 0.52, 12: 0.45, 15: 0.38, 20: 0.28, 24: 0.22}
der10 = {0: 1.0, 5: 0.75, 10: 0.52, 12: 0.45, 15: 0.38, 20: 0.28, 24: 0.22}
def eff(v): 
    ks = sorted(der22); 
    for a, b in zip(ks, ks[1:]):
        if a <= v <= b: return der22[a] + (der22[b] - der22[a]) * (v - a) / (b - a)
    return der22[ks[-1]]
for v in (11, 14, 23):
    ce = 3 * 22 * eff(v) + 10 * eff(v)
    print("  VIN %2d V: 3 x 22 uF + 10 uF -> C_eff ~ %.0f uF (derating factor %.2f, typical X5R DC-bias curve, estimate)" % (v, ce, eff(v)))
vin0 = 11.05; dV = vin0 - 6.9; ce = 3 * 22 * eff(11) + 10 * eff(11)
print("  hold-up at bus high 12 V: t = C_eff * dV / I = %.0f uF * %.1f V / %.1f mA = %.1f ms (need >= 2 ms: margin x%.1f)" % (ce, dV, I_hold * 1000, ce * 1e-6 * dV / I_hold * 1000, ce * 1e-6 * dV / I_hold * 1000 / 2))
print("  (the V1 2200 uF were sized for the buck converter; the linear regulator needs ~ %.0f uF)" % (I_hold * 2e-3 / dV * 1e6))
print("\n== 4. LTV-817S drive ==")
CTR_min = 2.0   # rank C 200 % min at IF = 5 mA (datasheet); derating factor for temperature/ageing below
for lab, v3, vf, vol in (("worst (V3V3 -2 %)", 3.234, 1.40, 0.33), ("typical", 3.30, 1.20, 0.10), ("best", 3.366, 1.10, 0.10)):
    IF = (v3 - vf - vol) / 0.270
    print("  OC2 (R14 270R) %-18s IF = %.1f mA -> IC avail. (CTR 200 %%) %.1f mA, with 50 %% ageing/temperature derating %.1f mA; need %.1f mA (R11 1k to 5 V)" % (lab, IF, IF * CTR_min, IF * CTR_min * 0.5, R11))
ld2 = (3.3 - 1.95 - 0.1) / 1.0
print("  LD2 + R19 1k: %.1f mA -> GPIO17 sink typ %.1f mA, worst %.1f mA (limit ~16 mA)" % (ld2, (3.3 - 1.2 - 0.1) / 0.27 + ld2, (3.366 - 1.1 - 0.1) / 0.27 + 1.5))
for lab, (v5, vf, vol) in {"min": (4.75, 1.40, 0.40), "typ": (5.0, 1.15, 0.25), "max": (5.25, 1.00, 0.10)}.items():
    IF = (v5 - vf - vol) / 0.680
    iload = 3.3 / 1.0 + (3.3 - 1.95 - 0.2) / 1.0
    print("  OC1 (R10 680R) %s: IF = %.1f mA -> IC avail. %.1f mA (x0.5 derating %.1f mA); MCU_RX sink = R13 3.3 mA + LD3 1.2 mA = %.1f mA (< 16 mA, VOL <= 0.4 V < VIL 0.82 V)" % (lab, IF, IF * CTR_min, IF * CTR_min * 0.5, iload))
print("\n== 5. Timing budget (9600 Bd, T = 104.2 us) ==")
T = 1e6 / 9600
print("  UART sampling at mid-bit: tolerated pulse-width distortion (toff - ton) < 0.5 T - clock error (2 %% x 9.5 bit = 0.19 T) = %.0f us (%.0f %%)" % ((0.5 - 0.19) * T, 31))
for lab, k in (("datasheet typ (tr 4 us / tf 3 us at RL 100R)", 1.0), ("datasheet max (18 us / 18 us at RL 100R)", 1.0)):
    pass
tr100, tf100, tr_max, tf_max = 4.0, 3.0, 18.0, 18.0
for RL, name in ((1000, "RX RL = 1k (3V3)"), (1000, "TX RL = 1k (5 V)")):
    f = 2.5      # scaling of tr/tf with RL relative to 100 R (assumption, load-line / Miller effect); see README
    print("  %s: tr_typ ~ %.0f us, tf_typ ~ %.0f us; max (x%.1f of 18 us) %.0f us; threshold crossing: RX 3.3 V logic (VIH 2.5 V) -> toff ~ ts + 0.7 tr, ton ~ td + 0.25 tf" % (name, tr100 * f, tf100 * f, f, 18 * f))
ton_t, toff_t = 3 + 0.25 * 3 * 2.5, 3 + 0.7 * 4 * 2.5
ton_m, toff_m = 5 + 0.25 * 18 * 2.5, 5 + 0.7 * 18 * 2.5
print("  RX typ: ton %.0f us, toff %.0f us -> PWD %.0f us (%.0f %% of a bit);  RX worst (datasheet max values scaled): ton %.0f us, toff %.0f us -> PWD %.0f us (%.0f %%) vs budget %.0f us" % (ton_t, toff_t, toff_t - ton_t, (toff_t - ton_t) / T * 100, ton_m, toff_m, toff_m - ton_m, (toff_m - ton_m) / T * 100, (0.5 - 0.19) * T))
ton_t, toff_t = 3 + 0.9 * 3 * 2.5, 3 + 0.13 * 4 * 2.5
ton_m, toff_m = 5 + 0.9 * 18 * 2.5, 5 + 0.13 * 18 * 2.5 + 6
print("  TX typ (comparator threshold 0.6 V: falling edge crosses late, rising edge early): ton %.0f us, toff %.0f us -> PWD %.0f us; worst ton %.0f us toff %.0f us -> |PWD| %.0f us (%.0f %%)" % (ton_t, toff_t, abs(toff_t - ton_t), ton_m, toff_m, abs(toff_m - ton_m), abs(toff_m - ton_m) / T * 100))
print("  R11 C5 time constant: 1k * 1 nF = %.1f us; N15 rise 0 -> 0.6 V: %.1f us" % (1.0, -1.0 * math.log(1 - 0.6 / 5)))
