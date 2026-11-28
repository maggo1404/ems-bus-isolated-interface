// MCU side of the EMS-Bus interface V1.5: only the UART header P2 (for an EXTERNAL MCU), the open solder jumper JP1 in the TX line and
// R27 (100 k pull-up MCU_TX -> 3V3).  The opto helpers (R13, R14, R18, R19, LD2, LD3, C7) are placed in src/ems-side.tsx (same as V1/V2).
// Shared nets with the EMS side: V3V3 (= P2.1, supplied by the external MCU), GND (= P2.4), MCU_RX, MCU_TX.
// P2: 1 = 3V3 (input), 2 = MCU_TX (via JP1), 3 = MCU_RX, 4 = GND.  No JP2: the board has no 3V3 source, P2.1 is directly V3V3.
import { PinHeader1x4 } from "../lib/thtparts"
import { traceWidth } from "../lib/netclass"
import { sch } from "../lib/schlayout"
import { FS } from "../lib/silk"
import { SolderJumper2Footprint } from "../lib/jumper"

const T = (from: string, to: string) => (
  <trace key={`${from}|${to}`} from={from} to={to} thickness={traceWidth(to.startsWith("net.") ? to.slice(4) : undefined)} />
)
const J = (c: string) => ({ jlcpcb: [c] })

export const McuSide = () => (
  <group name="mcu" pcbX={0} pcbY={0} schX={0} schY={0}>
    {/* P2 on the right board edge, vertical: pin 1 (3V3) at the top, pin 4 (GND) at the bottom (pcbRotation 270) */}
    <PinHeader1x4 name="P2" schWidth={1.67} pcbX={18.5} pcbY={0} pcbRotation={270} {...sch("P2")} />
    {T(".P2 > .pin1", "net.V3V3")}
    {T(".P2 > .pin2", "net.P2_TX")}
    {T(".P2 > .pin3", "net.MCU_RX")}
    {T(".P2 > .pin4", "net.GND")}

    {/* JP1 (default OPEN, no paste): P2.2 (P2_TX) <-> MCU_TX (OC2 LED cathode, LD2, R27).  Open = the board cannot transmit (bus idle). */}
    <solderjumper name="JP1" pinCount={2} footprint={<SolderJumper2Footprint />} pcbX={14.0} pcbY={-2.6} pcbRotation={0} {...sch("JP1")} />
    {T(".JP1 > .pin1", "net.P2_TX")}
    {T(".JP1 > .pin2", "net.MCU_TX")}
    <silkscreentext text="TX EN" pcbX={14.0} pcbY={-5.0} fontSize={FS} />

    {/* R27 100 k: MCU_TX -> 3V3 (defined idle level with JP1 open or the external MCU tri-stated) */}
    <resistor name="R27" resistance="100k" footprint="0805" pcbStyle={{ silkscreenTextVisibility: "hidden" }} pcbX={10.0} pcbY={-3.0} pcbRotation={90}
      supplierPartNumbers={J("C149504")} {...sch("R27")} />
    {T(".R27 > .pin1", "net.MCU_TX")}
    {T(".R27 > .pin2", "net.V3V3")}
  </group>
)

export default McuSide
