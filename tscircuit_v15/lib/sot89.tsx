// 78L05G-AB3-R (UTC, JLC C71136, Basic) SOT-89-3, EasyEDA footprint SOT-89-3_L4.5-W2.5-P1.50-LS4.2-BR (scratch/easyeda/C71136.json):
// pad 1 = OUT (1.356, -1.5) 1.575 x 0.672, pad 3 = IN (1.356, +1.5), pad 2 = GND = centre lead + tab: 5.377 x 1.9 mm polygon (x -3.233 .. +2.144),
// modelled as a rectangle with the same bounding box.  Heat sinking: the tab pad sits inside the GND_EMS pour.
import type { ChipProps } from "tscircuit"
import { Dot } from "./silk"

export const Sot89Footprint = () => (
  <footprint>
    <smtpad portHints={["pin1"]} shape="rect" width="1.575mm" height="0.672mm" pcbX={1.356} pcbY={-1.5} />
    <smtpad portHints={["pin3"]} shape="rect" width="1.575mm" height="0.672mm" pcbX={1.356} pcbY={1.5} />
    <smtpad portHints={["pin2"]} shape="rect" width="5.377mm" height="1.9mm" pcbX={-0.5445} pcbY={0} />
    <silkscreenpath route={[{ x: -3.5, y: 2.4 }, { x: 2.0, y: 2.4 }]} />
    <silkscreenpath route={[{ x: -3.5, y: -2.4 }, { x: 2.0, y: -2.4 }]} />
    <Dot x={3.3} y={-1.5} />
  </footprint>
)

export const Reg78L05 = (props: Partial<ChipProps> & { name: string }) => (
  <chip
    manufacturerPartNumber="78L05G-AB3-R"
    supplierPartNumbers={{ jlcpcb: ["C71136"] }}
    pinLabels={{ pin1: ["OUT"], pin2: ["GND"], pin3: ["IN"] }}
    footprint={<Sot89Footprint />}
    schPinArrangement={{ leftSide: { direction: "top-to-bottom", pins: ["IN", "GND"] }, rightSide: { direction: "top-to-bottom", pins: ["OUT"] } }}
    {...(props as any)}
  />
)
