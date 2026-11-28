// EMS-Bus Isolated Interface V1.5 - V1 circuit with JLC Basic/Preferred part swaps (78L05 linear regulator, LTV-817S optocouplers, ferrite beads),
// UART header P2 for an EXTERNAL MCU, open solder jumper JP1 (TX enable) + R27 pull-up, JLC 2D-barcode field and logo (silk, added in the Gerber post-processing).
// Board 78 x 70 mm, barrier line x = 0: EMS side at x < 0 (terminal P1 at the LEFT edge), MCU side at x > 0 (P2 at the RIGHT edge);
// only OC1/OC2 straddle the barrier.
import { EmsSide } from "./src/ems-side"
import { McuSide } from "./src/mcu-side"
import { NetDefs } from "./lib/netdefs"
import { FS } from "./lib/silk"
import { SchAnnotations } from "./lib/schannot"

const X0 = -55, X1 = 23, Y0 = -35, Y1 = 35          // board outline: 78 x 70 mm, plain rectangle with 90 deg corners
const SLOT_W = 2 // isolation slot width (mm), centred on x = 0
const SLOT_H = 12 // slot length along y (mm), centred on each opto (OC1 y = +8, OC2 y = -8): the opto bodies are 4.6 mm wide
const POUR_GAP = 3.6 // pour edge distance from the barrier centre (mm) -> 7.2 mm EMS<->MCU copper
const PM = 0.5 // pour margin to the board edge
const HX = 4, HY = 4 // M3 mounting holes: centres 4 mm from both edges of every corner
const KEEP_R = 4 // copper/part keepout around each hole (screw head 8 mm)

const outline = [{ x: X0, y: Y0 }, { x: X1, y: Y0 }, { x: X1, y: Y1 }, { x: X0, y: Y1 }]
const EMS_POUR = [{ x: X0 + PM, y: Y0 + PM }, { x: -POUR_GAP, y: Y0 + PM }, { x: -POUR_GAP, y: Y1 - PM }, { x: X0 + PM, y: Y1 - PM }]
const MCU_POUR = [{ x: POUR_GAP, y: Y0 + PM }, { x: X1 - PM, y: Y0 + PM }, { x: X1 - PM, y: Y1 - PM }, { x: POUR_GAP, y: Y1 - PM }]

export default () => (
  <board outline={outline} layers={2} autorouterEffortLevel="5x" routeRemaining pcbStyle={{ silkscreenFontSize: "1.85mm" }}
    // fab rules, honoured by the autorouter (see docs/TSCIRCUIT_API.md "Fab settings"): via 0.3/0.6, min trace 0.25
    // (per-net widths via <trace thickness>, lib/netclass.ts), pad/trace/via clearance 0.2
    minTraceWidth="0.4mm" minViaHoleDiameter="0.3mm" minViaPadDiameter="0.6mm"
    minTraceToHoleEdgeClearance="0.25mm" minTraceToPadEdgeClearance="0.2mm" minPadEdgeToPadEdgeClearance="0.2mm" minViaEdgeToPadEdgeClearance="0.2mm"
    // paste apertures = 100 % of the pad (tscircuit default would be 70 % x 70 % = 49 % area)
    minViaHoleEdgeToViaHoleEdgeClearance="0.5mm"
    defaultSolderPasteMargin="0mm">
    <NetDefs />
    <EmsSide />
    <McuSide />
    <SchAnnotations />

    {/* 4 x M3 mounting holes (3.2 mm NPTH) in the corners + copper/part keepout 8 mm (screw head) */}
    {([[X0 + HX, Y1 - HY, "MH1"], [X0 + HX, Y0 + HY, "MH2"], [X1 - HX, Y1 - HY, "MH3"], [X1 - HX, Y0 + HY, "MH4"]] as const).map(([x, y, n]) => (
      <>
        <hole key={n} name={n} diameter="3.2mm" pcbX={x} pcbY={y} />
        <keepout key={`k${n}`} shape="circle" radius={`${KEEP_R}mm`} pcbX={x} pcbY={y} layers={["top", "bottom"]} />
      </>
    ))}

    {/* isolation slots, 2 mm wide, under the optocoupler bodies (between the pad rows), NOT to the board edge: the board stays one piece.
        tscircuit flags "component overlaps cutout" for OC1/OC2: intended. */}
    <cutout name="SLOT_OC1" shape="rect" width={`${SLOT_W}mm`} height={`${SLOT_H}mm`} pcbX={0} pcbY={8} />
    <cutout name="SLOT_OC2" shape="rect" width={`${SLOT_W}mm`} height={`${SLOT_H}mm`} pcbX={0} pcbY={-8} />

    {/* copper pours: GND_EMS only on the EMS side, GND (P2.4) only on the MCU side, both layers */}
    {(["top", "bottom"] as const).map((layer) => (
      <copperpour key={`e${layer}`} layer={layer} connectsTo="net.GND_EMS" clearance="0.25mm" boardEdgeMargin="0.5mm" cutoutMargin="0.55mm" outline={EMS_POUR} />
    ))}
    {(["top", "bottom"] as const).map((layer) => (
      <copperpour key={`m${layer}`} layer={layer} connectsTo="net.GND" clearance="0.25mm" boardEdgeMargin="0.5mm" cutoutMargin="0.55mm" outline={MCU_POUR} />
    ))}

    {/* silkscreen: every text >= 1.0 mm glyph height (fontSize 1.85 mm); descriptive texts sit on free areas, the title on the bottom side */}
    <silkscreentext text="EMS-Bus Isolated Interface V1.5" pcbX={-30} pcbY={30} layer="bottom" fontSize={FS} />
    <silkscreentext text="EMS SIDE" pcbX={-36} pcbY={-31} fontSize={FS} />
    <silkscreentext text="MCU SIDE" pcbX={10} pcbY={-31} fontSize={FS} />
    <silkscreentext text="ISOLATION" pcbX={0} pcbY={26} pcbRotation={90} fontSize={FS} />
    <silkscreentext text="ISOLATION" pcbX={0} pcbY={-26} pcbRotation={90} fontSize={FS} />
  </board>
)
