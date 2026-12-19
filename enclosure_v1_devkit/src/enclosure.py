"""3D-printed enclosure (PLA) for the EMS bus interface V1.0 board plus an ESP32-S3-DevKitC-1
(diymore N16R8 clone), side by side, connected by four Dupont wires (P2 -> DevKit pins from below).

Parts: tub (bottom, printed floor down), lid (printed outer face down), light pipes (flange down).
Check: cad model dfm "$ID" --process printing --technology fdm --material pla --nozzle 0.4
"""

import json
from pathlib import Path

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

from spec import (
    C12_D, C12_H, C12_STANDOFF, C12_XY, DK_ANT, DK_HDR_U, DK_HDR_V, DK_HDR_W, DK_L, DK_MOD, DK_MOD_H,
    DK_ROW_U, DK_USB_H, DK_USB_OVERHANG, DK_USB_U, DK_W, DUPONT_L, DUPONT_W, LED_H, LEDS, P1_BODY, P1_PLUG_H,
    P1_PLUG_W, P1_Y, P2_PIN_TIP_X, PCB_T, V1_H, V1_HOLES,
)

# ---------------------------------------------------------------- parameters a person tunes
WALL = model.param("wall", 2.0, min=1.2, max=4, unit="mm")
FLOOR = model.param("floor", 2.0, min=1.2, max=4, unit="mm")
LID_T = model.param("lid_thickness", 2.4, min=1.6, max=4, unit="mm")
POST_H = model.param("v1_post_height", 5.0, min=3, max=10, unit="mm")        # THT legs under V1
DK_UNDER = model.param("devkit_height", 22.5, min=10, max=30, unit="mm")     # floor -> DevKit PCB (Dupont from below)
P2_SPACE = model.param("p2_dupont_space", 17.0, min=10, max=30, unit="mm")   # pin tips -> right wall
PILOT = model.param("screw_pilot", 2.5, min=2.0, max=4.2, unit="mm")         # M3 self-tapping; 4.0 for heat-set inserts
LID_CLR = model.param("lid_lip_clearance", 0.25, min=0.1, max=0.6, unit="mm")
USB_PORTS = model.param("usb_ports", 0, min=0, max=2)                         # 0 = both sockets, 1 = native USB only, 2 = UART only
LED_WINDOWS = model.param("led_windows", 0, min=0, max=1)                     # 1 = light pipes for PWR/TX/RX through the lid
LOGO = model.param("logo", 1, min=0, max=1)                                   # black swan engraving on the lid
MARK_DEPTH = model.param("mark_depth", 0.6, min=0.4, max=1.2, unit="mm")   # engraving / inlay depth (3 layers of 0.2)
USB_W = model.param("usb_cutout_width", 11.4, min=9.5, max=12.4, unit="mm")  # sockets 13.4 mm apart: web = 13.4 - width

# ---------------------------------------------------------------- layout (derived, mm)
X_IN0 = P1_BODY[0] - 0.4                       # left inner wall, 0.4 mm before the P1 header face
X_IN1 = P2_PIN_TIP_X + P2_SPACE                # right inner wall
Y_IN0 = -0.4
PART_Y0 = V1_H + 1.0                           # partition between V1 (EMS side) and the DevKit
PART_T = 1.6
# headers / Dupont housings stick out past the DevKit edge when the rows sit close to it (clone: 0.41 mm)
DK_EDGE_OVER = max(0.0, DUPONT_W / 2 - min(DK_ROW_U[0], DK_W - DK_ROW_U[1]))
DK_Y0 = PART_Y0 + PART_T + 0.4 + DK_EDGE_OVER  # DevKit edges (Y), DevKit local u runs -Y
DK_Y1 = DK_Y0 + DK_W
Y_IN1 = DK_Y1 + 0.3 + DK_EDGE_OVER
LOGO_XY = (44.0, (Y_IN1 + 7.5) / 2)            # logo centre: middle between the title and the back wall
DK_X0 = X_IN0 + DK_USB_OVERHANG + 0.3          # DevKit USB end (local v = 0)
V1_Z0 = FLOOR + POST_H                          # V1 board bottom / top
V1_Z1 = V1_Z0 + PCB_T
DK_Z0 = FLOOR + DK_UNDER                        # DevKit board bottom / top
DK_Z1 = DK_Z0 + PCB_T
Z_IN1 = max(V1_Z1 + C12_STANDOFF + C12_H + 1.2, DK_Z1 + DK_MOD_H + 4.0)   # lid underside
X_OUT0, X_OUT1 = X_IN0 - WALL, X_IN1 + WALL
Y_OUT0, Y_OUT1 = Y_IN0 - WALL, Y_IN1 + WALL
BOSS_D = 8.0
BOSSES = tuple((x + sx, y + sy) for x, sx in ((X_OUT0, -1.0), (X_OUT1, 1.0)) for y, sy in ((Y_OUT0, -2.0), (Y_OUT1, 2.0)))
USB_YS = {name: DK_Y1 - DK_USB_U[name] for name in (("usb", "uart"), ("usb",), ("uart",))[USB_PORTS]}
USB_Z = DK_Z1 + DK_USB_H / 2
MODULE_XY = (DK_X0 + 51.0, DK_Y1 - (DK_MOD[0] + DK_MOD[1]) / 2)
PIPE_D = 3.0
PIPE_FLANGE = (4.0, 1.0)                       # diameter, height
PIPE_LEN = Z_IN1 + LID_T - (V1_Z1 + LED_H + 0.3)    # flange top flush with the lid, end 0.3 above the LED
EARS_X = (8.0, 78.0)

PLA = "#e4e2dc"
INLAY = "#1d1d1f"                                   # second filament (labels and logo, 2-colour lid)


def dk_xy(u, v):
    """DevKit local (u across, v along from the USB end) -> enclosure X, Y."""
    return DK_X0 + v, DK_Y1 - u


def box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)


def cyl(x, y, z0, z1, d):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(d / 2, z1 - z0)


def roof_opening_x(x0, x1, yc, w, z0, z_side):
    """Opening through a wall normal to X: rectangle w wide from z0 to z_side, then a 45 degree
    roof (printable without support), apex at z_side + w/2."""
    rect = box(x0, x1, yc - w / 2, yc + w / 2, z0, z_side)
    s = w / 2 ** 0.5
    diamond = bd.Pos((x0 + x1) / 2, yc, z_side) * bd.Rot(45, 0, 0) * bd.Box(x1 - x0, s, s)
    return rect + diamond


def pla(part):
    part.material = plastics.pla(process=fdm(layer_height_mm=0.2))
    part.color = PLA
    return part


def tub_body():
    outer = box(X_OUT0, X_OUT1, Y_OUT0, Y_OUT1, 0, Z_IN1)
    outer = outer.fillet(2.0, outer.edges().filter_by(bd.Axis.Z))
    body = outer + [cyl(x, y, 0, Z_IN1, BOSS_D) for x, y in BOSSES]
    body = body - box(X_IN0, X_IN1, Y_IN0, Y_IN1, FLOOR, Z_IN1 + 1)

    adds = []
    # V1 board posts (separate per side of the isolation barrier: 2 EMS, 2 MCU)
    adds += [cyl(x, y, FLOOR - 0.5, V1_Z0, 7.0) for x, y in V1_HOLES]
    # partition V1 (EMS side) | DevKit, from the left wall past the opto barrier; ends 3.5 mm under the lid
    adds.append(box(X_IN0 - 0.5, 56.0, PART_Y0, PART_Y0 + PART_T, FLOOR - 0.5, Z_IN1 - 3.5))
    # DevKit support posts (between the pin rows, nothing on the DevKit bottom there)
    for v in (10.0, 48.0):
        for u in (DK_W / 2 - 5.7, DK_W / 2 + 5.7):
            adds.append(cyl(*dk_xy(u, v), FLOOR - 0.5, DK_Z0, 5.0))
    # end stops behind the two header strips at the antenna end, 0.2 mm under the DevKit PCB
    xs0 = DK_X0 + DK_HDR_V[1] + 0.2
    for u0, u1 in ((a + 0.3, b - 0.3) for a, b in DK_HDR_U):
        y1, y0 = DK_Y1 - u0, DK_Y1 - u1
        adds.append(box(xs0, xs0 + 2.8, y0, min(y1 + 1.0, Y_IN1 + 0.5), FLOOR - 0.5, DK_Z0 - 0.2))
    # wall-mount ears (floor level, long sides, not at the antenna)
    for x in EARS_X:
        for side in (-1, 1):
            yw = Y_OUT0 if side < 0 else Y_OUT1
            ye = yw + side * 9.0
            ear = box(x - 6, x + 6, min(yw, ye), max(yw, ye), 0, 3.0) + cyl(x, ye, 0, 3.0, 12.0)
            adds.append(ear - cyl(x, ye, -1, 4, 4.5))
    body = body + adds

    cuts = []
    # P1 plug window (left wall), roof on top
    cuts.append(roof_opening_x(X_OUT0 - 1, X_IN0 + 0.5, P1_Y, P1_PLUG_W + 2.5, V1_Z1 - 1.0, V1_Z1 + P1_PLUG_H + 1.0))
    # USB-C cut-outs USB_W x 5.5 (+ 45 deg roof, apex >= 1 mm under the rim), one per socket
    for y in USB_YS.values():
        cuts.append(roof_opening_x(X_OUT0 - 1, X_IN0 + 0.5, y, USB_W, USB_Z - 3.5, USB_Z + 2.0))
    # pilot holes: V1 posts and lid bosses
    cuts += [cyl(x, y, 1.0, V1_Z0 + 0.1, PILOT) for x, y in V1_HOLES]
    cuts += [cyl(x, y, Z_IN1 - 10.0, Z_IN1 + 0.1, PILOT) for x, y in BOSSES]
    body = body - cuts
    body.label = "tub"
    return pla(body)


def lid_body(labels=True):
    z0, z1 = Z_IN1, Z_IN1 + LID_T
    plate = box(X_OUT0, X_OUT1, Y_OUT0, Y_OUT1, z0, z1)
    plate = plate.fillet(2.0, plate.edges().filter_by(bd.Axis.Z))
    plate = plate + [cyl(x, y, z0, z1, BOSS_D) for x, y in BOSSES]
    # locating lip inside the walls
    c = LID_CLR
    lip = box(X_IN0 + c, X_IN1 - c, Y_IN0 + c, Y_IN1 - c, z0 - 3.0, z0 + 0.5) - box(
        X_IN0 + c + 1.2, X_IN1 - c - 1.2, Y_IN0 + c + 1.2, Y_IN1 - c - 1.2, z0 - 4, z0 + 1)
    adds = [lip]
    # hold-down: finger on the module shield (not the antenna), bar on both USB-C shells
    adds.append(cyl(*MODULE_XY, DK_Z1 + DK_MOD_H + 0.3, z0 + 0.5, 6.0))
    adds.append(box(X_IN0 + c + 0.6, DK_X0 + 4.5, DK_Y0 + 2.0, DK_Y1 - 2.0, DK_Z1 + DK_USB_H + 0.3, z0 + 0.5))
    # light-pipe guide tubes (only with led_windows = 1)
    tube_z = V1_Z1 + LED_H + 3.0
    if LED_WINDOWS:
        for x, y in LEDS.values():
            adds.append(cyl(x, y, tube_z, z0 + 0.5, 5.2))
        (xa, ya), (xb, yb) = LEDS["TX"], LEDS["RX"]       # 5.4 mm apart: join the two tubes
        adds.append(box(xa, xb, ya - 2.0, ya + 2.0, tube_z, z0 + 0.5))
    lid = plate + adds

    cuts = []
    for x, y in (LEDS.values() if LED_WINDOWS else ()):
        cuts.append(cyl(x, y, V1_Z1, z1 + 1, PIPE_D + 0.25))
        cuts.append(cyl(x, y, z1 - PIPE_FLANGE[1], z1 + 1, PIPE_FLANGE[0] + 0.25))
    cuts += [cyl(x, y, z0 - 1, z1 + 1, 3.4) for x, y in BOSSES]
    # labels and logo, MARK_DEPTH deep (engraved, or the pocket of the 2-colour inlay)
    if labels:
        cuts += lid_marks()
    lid = lid - cuts
    lid.label = "lid"
    return pla(lid)


def lid_marks():
    """Labels and logo as solids from MARK_DEPTH below the lid's outer face to 0.4 above it."""
    z1 = Z_IN1 + LID_T
    texts = {"EMS": (2.0, P1_Y, 5.0), "EMS-ESP32": (44.0, 3.0, 6.0)}
    if LED_WINDOWS:
        texts.update({"PWR": (37.0, 30.8, 5.0), "TX": (54.61, 23.6, 5.0), "RX": (68.0, 30.8, 5.0)})
    texts.update({name.upper(): (2.5, y, 5.0) for name, y in USB_YS.items()})
    marks = []
    for text, (x, y, size) in texts.items():
        glyphs = bd.Text(text, font_size=size, font_style=bd.FontStyle.BOLD)   # bold: strokes >= 0.7 mm
        marks.append(bd.Pos(x, y, z1 - MARK_DEPTH) * bd.extrude(glyphs, MARK_DEPTH + 0.4))
    if LOGO:
        for face in logo_faces():
            marks.append(bd.Pos(LOGO_XY[0], LOGO_XY[1], z1 - MARK_DEPTH)
                         * bd.extrude(face, MARK_DEPTH + 0.4, dir=(0, 0, 1)))
    return marks


def inlay_body():
    """Second-colour inlay: exactly fills the pockets of lid_body(), flush with the outer face."""
    z1 = Z_IN1 + LID_T
    slab = box(X_OUT0, X_OUT1, Y_OUT0, Y_OUT1, z1 - MARK_DEPTH, z1)
    marks = lid_marks()
    inlay = slab & marks[0].fuse(*marks[1:])
    inlay.label = "inlay"
    inlay.material = plastics.pla(process=fdm(layer_height_mm=0.2))
    inlay.color = INLAY
    return inlay


def logo_faces():
    """Black swan (assets/blackswan_lid.json, made by tools/vectorize_logo.py) as faces at z = 0."""
    data = json.loads((Path(__file__).resolve().parent.parent / "assets/blackswan_lid.json").read_text())
    faces = []
    for shape in data["shapes"]:
        face = bd.Polygon(*[tuple(p) for p in shape["outer"]], align=None)
        for hole in shape["holes"]:
            face = face - bd.Polygon(*[tuple(p) for p in hole], align=None)
        faces.append(face)
    return faces


def light_pipe_body():
    pipe = cyl(0, 0, 0, PIPE_FLANGE[1], PIPE_FLANGE[0]) + cyl(0, 0, PIPE_FLANGE[1] - 0.1, PIPE_LEN, PIPE_D)
    pipe.label = "light_pipe"
    pipe.material = plastics.pla(process=fdm(layer_height_mm=0.12))
    pipe.color = "#f4f8ff"
    return pipe


@model
def tub():
    return tub_body()


@model
def lid():
    """Lid in assembly position (z = lid underside at Z_IN1)."""
    return lid_body()


@model
def lid_print():
    """Lid turned for printing: outer face on the bed."""
    part = bd.Pos(0, 0, Z_IN1 + LID_T) * bd.Rot(180, 0, 0) * lid_body()
    part.label = "lid"
    return pla(part)


@model
def lid_print_plain():
    """Lid without engraving, turned for printing."""
    part = bd.Pos(0, 0, Z_IN1 + LID_T) * bd.Rot(180, 0, 0) * lid_body(labels=False)
    part.label = "lid"
    return pla(part)


def lid_2color_parts():
    """Body and flush inlay of the 2-colour lid, turned for printing (outer face on the bed)."""
    flip = bd.Pos(0, 0, Z_IN1 + LID_T) * bd.Rot(180, 0, 0)
    body = pla(flip * lid_body())
    body.label = "lid_body"
    inlay = flip * inlay_body()
    inlay.label = "lid_inlay"
    inlay.color = INLAY
    return body, inlay


@model
def lid_print_2color():
    """Lid for a 2-colour print (AMS / ACE): body (filament 1) and inlay (filament 2)."""
    return bd.Compound(children=list(lid_2color_parts()), label="lid_2color")


@model
def lid_print_2color_body():
    return lid_2color_parts()[0]


@model
def lid_print_2color_inlay():
    return lid_2color_parts()[1]


@model
def light_pipes_print():
    pipes = [bd.Pos(i * 8.0, 0, 0) * light_pipe_body() for i in range(len(LEDS))]
    for p, name in zip(pipes, LEDS):
        p.label = f"light_pipe_{name}"
    return bd.Compound(children=pipes, label="light_pipes")


if __name__ == "__main__":
    tub()
    lid()
    lid_print()
    lid_print_plain()
    lid_print_2color()
    lid_print_2color_body()
    lid_print_2color_inlay()
    light_pipes_print()
