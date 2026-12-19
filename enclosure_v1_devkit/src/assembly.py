"""Assembly in place: tub, lid with its 2-colour inlay, light pipes (only with led_windows = 1), plus stand-in models of the V1.0 board (with P1 plug,
C12 standing, P2 + Dupont) and the ESP32-S3-DevKitC-1 (pins down, 4 Dupont housings) for the fit
and clearance checks. The stand-ins are boxes and cylinders, not exact parts.
"""

import build123d as bd
from cad import model

from enclosure import (
    DK_X0, DK_Y0, DK_Y1, DK_Z0, DK_Z1, LID_T, PIPE_FLANGE, PIPE_LEN, V1_Z0, V1_Z1, Z_IN1, box, cyl,
    LED_WINDOWS, dk_xy, inlay_body, light_pipe_body, lid, tub,
)
from spec import (
    C12_D, C12_H, C12_STANDOFF, C12_XY, DK_ANT, DK_HDR_T, DK_HDR_V, DK_HDR_W, DK_L, DK_MOD, DK_MOD_H,
    DK_PIN_BELOW, DK_ROW_U, DK_USB_DEPTH, DK_USB_H, DK_USB_OVERHANG, DK_USB_U, DK_USB_W, DK_W,
    DK_WIRES, DUPONT_L, DUPONT_W, LEDS, P1_BODY, P1_BODY_H, P1_PIN_X, P1_PLUG_H, P1_PLUG_L,
    P1_PLUG_W, P1_Y, P2_PIN_TIP_X, P2_X, P2_Y, PCB_T, V1_H, V1_HOLE_D, V1_HOLES, V1_W, dk_pin_v,
)


def named(shape, label, color):
    shape.label, shape.color = label, color
    return shape


def v1_parts():
    pcb = box(0, V1_W, 0, V1_H, V1_Z0, V1_Z1) - [cyl(x, y, V1_Z0 - 1, V1_Z1 + 1, V1_HOLE_D) for x, y in V1_HOLES]
    parts = [named(pcb, "v1_pcb", "#1f7a3a")]
    x0, x1, y0, y1 = P1_BODY
    parts.append(named(box(x0, x1, y0, y1, V1_Z1, V1_Z1 + P1_BODY_H), "p1_header", "#2f9e44"))
    parts.append(named(box(x0 - P1_PLUG_L, x0, P1_Y - P1_PLUG_W / 2, P1_Y + P1_PLUG_W / 2, V1_Z1 + 0.2,
                           V1_Z1 + 0.2 + P1_PLUG_H), "p1_plug", "#37b24d"))
    z = V1_Z1 + C12_STANDOFF
    parts.append(named(cyl(*C12_XY, z, z + C12_H, C12_D), "c12", "#222222"))
    parts.append(named(box(P2_X - 1.3, V1_W + 0.3, P2_Y - 5.1, P2_Y + 5.1, V1_Z1, V1_Z1 + 2.54), "p2_header", "#111111"))
    parts.append(named(box(V1_W + 0.3, P2_PIN_TIP_X, P2_Y - 4.2, P2_Y + 4.2, V1_Z1 + 1.0, V1_Z1 + 1.64), "p2_pins", "#c9a227"))
    xd = V1_W + 0.8
    parts.append(named(box(xd, xd + DUPONT_L, P2_Y - 5.2, P2_Y + 5.2, V1_Z1 + 1.32 - 1.3, V1_Z1 + 1.32 + 1.3),
                       "p2_dupont", "#111111"))
    parts.append(named(box(xd + DUPONT_L, xd + DUPONT_L + 4.0, P2_Y - 4.0, P2_Y + 4.0, V1_Z1 + 0.6, V1_Z1 + 2.0),
                       "p2_wires", "#c92a2a"))
    # tall-ish SMD parts: opto couplers, LEDs; THT legs under the board
    for y in (10.16, 22.86):
        parts.append(named(box(52.07 - 3.3, 52.07 + 3.3, y - 4.7, y + 4.7, V1_Z1, V1_Z1 + 4.0), f"oc_{y:.0f}", "#111111"))
    for name, (x, y) in LEDS.items():
        parts.append(named(box(x - 0.7, x + 0.7, y - 1.05, y + 1.05, V1_Z1, V1_Z1 + 0.8), f"led_{name}", "#ffd43b"))
    legs = [box(P1_PIN_X - 1, P1_PIN_X + 1, P1_Y - 3.6, P1_Y + 3.6, V1_Z0 - 2.5, V1_Z0),
            box(C12_XY[0] - 1, C12_XY[0] + 1, C12_XY[1] - 3.6, C12_XY[1] + 3.6, V1_Z0 - 2.5, V1_Z0),
            box(P2_X - 1, P2_X + 1, P2_Y - 4.9, P2_Y + 4.9, V1_Z0 - 2.5, V1_Z0)]
    parts.append(named(bd.Compound(children=legs), "v1_tht_legs", "#adb5bd"))
    return parts


def dk_box(u0, u1, v0, v1, z0, z1):
    xa, ya = dk_xy(u0, v0)
    xb, yb = dk_xy(u1, v1)
    return box(min(xa, xb), max(xa, xb), min(ya, yb), max(ya, yb), z0, z1)


def devkit_parts():
    parts = [named(dk_box(0, DK_W, 0, DK_L, DK_Z0, DK_Z1), "dk_pcb", "#151515")]
    u0, u1, v0, v1 = DK_MOD
    parts.append(named(dk_box(u0, u1, v0, v1, DK_Z1, DK_Z1 + DK_MOD_H), "dk_module", "#b0b4b8"))
    for name, uc in DK_USB_U.items():
        parts.append(named(dk_box(uc - DK_USB_W / 2, uc + DK_USB_W / 2, -DK_USB_OVERHANG, DK_USB_DEPTH - DK_USB_OVERHANG,
                                  DK_Z1, DK_Z1 + DK_USB_H), f"dk_usb_{name}", "#c0c0c0"))
    for i, (a, b) in enumerate(((0, DK_HDR_W), (DK_W - DK_HDR_W, DK_W))):
        parts.append(named(dk_box(a, b, DK_HDR_V[0], DK_HDR_V[1], DK_Z0 - DK_HDR_T, DK_Z0), f"dk_header_{i}", "#111111"))
        uc = DK_ROW_U[i]
        parts.append(named(dk_box(uc - 0.32, uc + 0.32, DK_HDR_V[0] + 0.6, DK_HDR_V[1] - 0.6, DK_Z0 - DK_PIN_BELOW,
                                  DK_Z0 - DK_HDR_T), f"dk_pins_{i}", "#c9a227"))
    zt = DK_Z0 - DK_HDR_T
    for wire, (_, row, n) in DK_WIRES.items():
        uc, vc = DK_ROW_U[row], dk_pin_v(n)
        h = DUPONT_W / 2
        tag = wire.split(" ")[0].lower()
        parts.append(named(dk_box(uc - h, uc + h, vc - h, vc + h, zt - DUPONT_L, zt), f"dk_dupont_{tag}", "#1c7ed6"))
    return parts


@model
def assembly():
    t = tub().shape
    l = lid().shape
    inlay = inlay_body()                       # labels and logo in the second colour (2-colour lid)
    inlay.label = "lid_inlay"
    pipes = []
    for name, (x, y) in (LEDS.items() if LED_WINDOWS else ()):
        p = bd.Pos(x, y, Z_IN1 + LID_T) * bd.Rot(180, 0, 0) * light_pipe_body()
        p.label = f"light_pipe_{name}"
        pipes.append(p)
    board = bd.Compound(children=v1_parts(), label="v1_board")
    dk = bd.Compound(children=devkit_parts(), label="devkit")
    return bd.Compound(children=[t, l, inlay, *pipes, board, dk], label="assembly")


if __name__ == "__main__":
    assembly()
