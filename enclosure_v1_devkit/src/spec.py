"""Fixed geometry of the parts that go into the enclosure (no tuning here).

Frame: the V1.0 board's Eagle origin (hardware/EMSinterface_V1.0.brd, lower left corner of the
board outline) is X = 0, Y = 0. Z = 0 is the outside of the enclosure floor. Units: mm.

Sources
- V1.0 board: outline, holes, P1/P2/C12/LED positions read from hardware/EMSinterface_V1.0.brd.
- ESP32-S3-DevKitC-1: Espressif dimension drawing DXF_ESP32-S3-DevKitC-1_V1.1_20220429.dxf
  (board 25.40 x 62.87, rows 22.86 apart, headers on the bottom, module antenna overhangs 6.3 mm).
  The diymore "N16R8" clone is wider: board measured 27.18 mm across the rows, pin rows 25.4 mm
  (1 inch) apart and centred (0.89 mm pin centre to edge). USB sockets and module are assumed
  centred as on the Espressif board; length and lengthwise positions from the drawing.
"""

# ---------------------------------------------------------------- V1.0 interface board
PCB_T = 1.6
V1_W = 68.885            # X
V1_H = 33.645            # Y
V1_HOLES = ((4.445, 4.445), (4.445, 29.21), (64.77, 29.21), (64.77, 4.445))
V1_HOLE_D = 3.0

# P1: Phoenix MSTBA 2,5/2-G-5,08 (horizontal header), Eagle MSTBA2 rot R270 at (1.402, 16.837)
P1_Y = 16.837
P1_PIN_X = 3.942                     # pin row
P1_BODY = (-6.094, 5.970, P1_Y - 6.096, P1_Y + 6.096)   # x0, x1, y0, y1 (silk outline)
P1_BODY_H = 12.0                     # header height above the board (assumed, Phoenix MSTBA-G class)
P1_PLUG_W = 11.5                     # mating plug MSTB 2,5/2-ST-5,08 (assumed), across Y
P1_PLUG_H = 14.0                     # plug height above the board top (assumed)
P1_PLUG_L = 18.0                     # plug length outside the header face (assumed)

# P2: 1x4 right-angle pin header (Eagle CON-LSTB_04 rot R90 at (66.04, 16.8275)), pins point +X
P2_X = 66.04
P2_Y = 16.8275
P2_PIN_YS = tuple(P2_Y + d for d in (-3.81, -1.27, 1.27, 3.81))   # pin 1 = 3V3 ... pin 4 = GND
P2_PIN_TIP_X = 77.0                  # tip of the horizontal pins (assumed 8 mm beyond the edge)
DUPONT_L = 14.0                      # Dupont female housing length
DUPONT_W = 2.6

# C12 2200 uF / 25 V standing (user: standing), Eagle E5-10,5 at (14.605, 27.6225)
C12_XY = (14.605, 27.6225)
C12_D = 13.0                         # 12.5 or 13 mm can (assumed 13)
C12_H = 26.0                         # can + sleeve height (25 mm can, assumed 26 with sleeve)
C12_STANDOFF = 1.0                   # can bottom above the board

# LEDs (0805, top side)
LEDS = {"PWR": (46.6725, 30.7975), "TX": (54.61, 30.7975), "RX": (60.0075, 30.7975)}
LED_H = 0.8

# Opto barrier of the V1 board (OC1/OC2 at x = 52.07): EMS side x < 52, MCU side x > 52
V1_BARRIER_X = 52.07

# ---------------------------------------------------------------- ESP32-S3-DevKitC-1
DK_W = 27.18             # across the pin rows (DevKit local u), measured on the diymore clone
DK_L = 62.865            # PCB length (DevKit local v, v = 0 at the USB end)
DK_ANT = 6.29            # module antenna overhang beyond the PCB end
DK_ROW_PITCH = 25.40                      # pin row centre to centre (Espressif board: 22.86)
DK_MOD = (DK_W / 2 - 9.0, DK_W / 2 + 9.0, 43.65, 69.155)   # module u0, u1, v0, v1 (18 mm module, centred)
DK_MOD_H = 3.1
DK_ROW_U = ((DK_W - DK_ROW_PITCH) / 2, (DK_W + DK_ROW_PITCH) / 2)   # pin rows: 3V3 row, GND/TX/RX row
DK_PIN1_V = 61.30                         # pin 1 (3V3 / G) nearest the antenna; pin n: v = 61.30 - (n-1)*2.54
DK_HDR_V = (6.37, 62.89)                  # header plastic along v (bottom side)
DK_HDR_W = 2.54                           # header plastic width across u, centred on the row
DK_HDR_U = tuple((u - DK_HDR_W / 2, u + DK_HDR_W / 2) for u in DK_ROW_U)
DK_HDR_T = 2.5                            # header plastic thickness under the PCB
DK_PIN_BELOW = 8.5                        # pins below the PCB bottom (2.5 plastic + 6 pin)
DK_USB_U = {"usb": DK_W / 2 + 6.70, "uart": DK_W / 2 - 6.70}   # socket centres, 13.4 apart, centred (Espressif: J4 USB, J2 UART)
DK_USB_W = 8.94                           # USB-C receptacle
DK_USB_H = 3.26
DK_USB_OVERHANG = 0.7                     # socket front beyond the PCB edge (clone, assumed)
DK_USB_DEPTH = 7.35

# Wires: P2 pin -> DevKit pin (README pinout: RX = GPIO5, TX = GPIO17)
DK_WIRES = {"3V3": ("3V3", 0, 1), "GPIO17 (TX)": ("TX", 0, 10), "GPIO5 (RX)": ("RX", 0, 5), "GND": ("GND", 1, 1)}


def dk_pin_v(n):
    return DK_PIN1_V - (n - 1) * 2.54
