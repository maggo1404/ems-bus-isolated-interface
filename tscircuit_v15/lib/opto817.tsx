// LTV-817S-TA1-C (Lite-On, JLC C109227, Basic), SMD-4 "OPTO-SMD-4_L4.6-W6.5-P2.54-LS10.3-BL" (EasyEDA footprint, scratch/easyeda/C109227.json):
// 4 pads 1.5 x 3.0 mm at x = +-1.27, y = +-5.0; the inner pad edges are 7.0 mm apart (y = +-3.5), body 4.58 x 6.5 mm.
// Datasheet pinout: 1 = LED anode, 2 = LED cathode, 3 = emitter, 4 = collector.  EasyEDA (y up): pad 1 (-1.27,-5), 2 (+1.27,-5), 3 (+1.27,+5), 4 (-1.27,+5).
// On the board the part is rotated by +-90 deg so that the two pad pairs sit left/right of the isolation barrier (x = 0):
//   OC1: pcbRotation 270 -> LED pair (1, 2) at x = -5 (EMS side), phototransistor (3, 4) at x = +5 (MCU side)
//   OC2: pcbRotation  90 -> LED pair (1, 2) at x = +5 (MCU side), phototransistor (3, 4) at x = -5 (EMS side)
import type { ChipProps } from "tscircuit"
import { Dot } from "./silk"

export const Opto817Footprint = () => (
  <footprint>
    <smtpad portHints={["pin1"]} shape="rect" width="1.5mm" height="3mm" pcbX={-1.27} pcbY={-5} />
    <smtpad portHints={["pin2"]} shape="rect" width="1.5mm" height="3mm" pcbX={1.27} pcbY={-5} />
    <smtpad portHints={["pin3"]} shape="rect" width="1.5mm" height="3mm" pcbX={1.27} pcbY={5} />
    <smtpad portHints={["pin4"]} shape="rect" width="1.5mm" height="3mm" pcbX={-1.27} pcbY={5} />
    {/* body outline between the pad rows (4.58 x 6.5 mm), pad rows themselves stay free of silk; pin-1 dot beside pad 1 */}
    <silkscreenpath route={[{ x: -2.29, y: -3.25 }, { x: -2.29, y: 3.25 }]} />
    <silkscreenpath route={[{ x: 2.29, y: -3.25 }, { x: 2.29, y: 3.25 }]} />
    <Dot x={-3.0} y={-5.0} />
  </footprint>
)

export const Opto817 = (props: Partial<ChipProps> & { name: string; leftPins: [string, string]; rightPins: [string, string] }) => {
  const { leftPins, rightPins, ...rest } = props as any
  return (
    <chip
      manufacturerPartNumber="LTV-817S-TA1-C"
      supplierPartNumbers={{ jlcpcb: ["C109227"] }}
      pinLabels={{ pin1: ["ANODE"], pin2: ["CATHODE"], pin3: ["EMITTER"], pin4: ["COLLECTOR"] }}
      footprint={<Opto817Footprint />}
      schPinArrangement={{ leftSide: { direction: "top-to-bottom", pins: leftPins }, rightSide: { direction: "top-to-bottom", pins: rightPins } }}
      {...rest}
    />
  )
}
