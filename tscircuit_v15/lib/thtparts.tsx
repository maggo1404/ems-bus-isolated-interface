// THT / odd footprints taken from Eagle EMSinterface_V1.0.lbr and EasyEDA
import type { ChipProps } from "tscircuit"
import { FS } from "./silk"

// 2-pin 5.08 mm header KF2EDGRC-5.08-2P (JLC C441236; replaces Phoenix MSTBA): pads 2.5 mm, drill 1.8 mm, pin1 left
export const Mstba2 = (props: Partial<ChipProps> & { name: string }) => (
  <chip
    manufacturerPartNumber="KF2EDGRC-5.08-2P"
    supplierPartNumbers={{ jlcpcb: ["C441236"] }}
    pinLabels={{ pin1: ["P1"], pin2: ["P2"] }}
    schPinArrangement={{ rightSide: { direction: "top-to-bottom", pins: ["P1", "P2"] } }}
    footprint={
      <footprint>
        <platedhole portHints={["pin1"]} shape="circle" holeDiameter="1.8mm" outerDiameter="2.5mm" pcbX={-2.54} pcbY={0} />
        <platedhole portHints={["pin2"]} shape="circle" holeDiameter="1.8mm" outerDiameter="2.5mm" pcbX={2.54} pcbY={0} />
        {/* right-angle body (EasyEDA C441236): x +-5.88, y -10.9 ... +1.3 about the pin axis; wire opening / plug face at local -Y
            (the board edge when placed with pcbRotation 270 at x = edge + 10.9) */}
        <silkscreenpath route={[{ x: -5.88, y: 1.5 }, { x: 5.88, y: 1.5 }, { x: 5.88, y: -10.6 }, { x: -5.88, y: -10.6 }, { x: -5.88, y: 1.5 }]} />
        <silkscreentext text="EMS BUS" pcbX={0} pcbY={-5.5} fontSize={FS} />
      </footprint>
    }
    {...(props as any)}
  />
)

// Resistor 2010 (CL2010FN68RB, JLC C53284030) with the lbr's pad dims (1.8 x 2.7 at +-2.2 mm)
export const Res2010Footprint = () => (
  <footprint>
    <smtpad portHints={["pin1"]} shape="rect" width="1.8mm" height="2.7mm" pcbX={-2.2} pcbY={0} />
    <smtpad portHints={["pin2"]} shape="rect" width="1.8mm" height="2.7mm" pcbX={2.2} pcbY={0} />
  </footprint>
)

// 1x4 pin header 2.54 mm, HX PZ2.54-1x4P (JLC C32713270), EasyEDA HDR-TH_4P-P2.54-V-M: holes 1.1 mm, pads 1.7 mm (pin 1 square), pin 1 at -3.81
export const PinHeader1x4 = (props: Partial<ChipProps> & { name: string }) => (
  <chip
    manufacturerPartNumber="PZ2.54-1x4P"
    supplierPartNumbers={{ jlcpcb: ["C32713270"] }}
    pinLabels={{ pin1: ["V3V3"], pin2: ["MCU_TX"], pin3: ["MCU_RX"], pin4: ["GND"] }}
    schPinArrangement={{ leftSide: { direction: "top-to-bottom", pins: ["V3V3", "MCU_TX", "MCU_RX", "GND"] } }}
    footprint={
      <footprint>
        <platedhole portHints={["pin1"]} shape="circular_hole_with_rect_pad" holeDiameter="1.1mm" rectPadWidth="1.7mm" rectPadHeight="1.7mm" pcbX={-3.81} pcbY={0} />
        <platedhole portHints={["pin2"]} shape="circle" holeDiameter="1.1mm" outerDiameter="1.7mm" pcbX={-1.27} pcbY={0} />
        <platedhole portHints={["pin3"]} shape="circle" holeDiameter="1.1mm" outerDiameter="1.7mm" pcbX={1.27} pcbY={0} />
        <platedhole portHints={["pin4"]} shape="circle" holeDiameter="1.1mm" outerDiameter="1.7mm" pcbX={3.81} pcbY={0} />
        <silkscreenpath route={[{ x: -5.08, y: 1.27 }, { x: 5.08, y: 1.27 }, { x: 5.08, y: -1.27 }, { x: -5.08, y: -1.27 }, { x: -5.08, y: 1.27 }]} />
      </footprint>
    }
    {...(props as any)}
  />
)
