# TB3222 Trackball Module

**English** | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

A trackball sensor module for ZMK keyboard integration, based specifically on the **PixArt PAW3222LU-TJDU**.

This repository provides user documentation, a Zephyr/ZMK driver and host-board footprints for the finished module. Internal schematics, copper routing, production PCB files, Gerbers and the internal bill of materials are excluded.

![Module interface and mechanical dimensions](docs/images/TB3222-interface.svg)

| Item | Specification |
| --- | --- |
| PCB outline | 17 × 17 mm, R1 corners |
| PCB thickness | **1.0 mm**, excluding mounted parts and lens |
| Supply / logic | **3.3 V / 3.3 V**; do not connect to 5 V |
| Signals | VCC, GND, SCLK, MOTION, NCS, SDIO |
| Communication | SCLK + one bidirectional SDIO + active-low NCS; active-low MOTION output |
| Mounting | Four Ø1.5 mm clearance holes for **M1.4 screws**, on an 11 × 11 mm pattern |
| Connections | Castellated pads, 6-pin / 0.5 mm FPC, or wires soldered to castellations |
| Lens holes | Pattern for the **original matching lens for PAW3222LU-TJDU** |

Ball diameter, exact lens part number, optical working height and bracket dimensions have not been finalized. PCB mounting dimensions alone do not define a complete trackball assembly.

## Pinout

View the **sensor face**, with the FPC connector at the bottom. FPC signal pads are numbered **1–6 from left to right** in this view:

| Pin | Signal | Direction relative to TB3222 |
| --- | --- | --- |
| 1 | SDIO | Bidirectional data |
| 2 | NCS | Input, active low |
| 3 | MOTION | Output, active low |
| 4 | SCLK | Clock input |
| 5 | GND | Ground |
| 6 | VCC | 3.3 V supply |

On both castellated edges, top to bottom is **VCC → GND → SCLK → MOTION → NCS → SDIO**, at 2.54 mm pitch. Corresponding pads share the same logical pin number. The FPC connector is bottom-contact, flip-lock, for a 0.3 mm-thick cable. Check cable contact orientation and end-to-end continuity. Disconnect power before insertion or removal.

## Installation

- **M1.4 screws:** use the four Ø1.5 mm module holes with suitable supports or standoffs. They are clearance holes, not tapped threads. Select screw length for the actual assembly.
- **FPC:** mechanically secure the module separately. Leave room for the latch and cable bend; the cable must not carry the module or ball load.
- **Castellated soldering:** use the host-board land pattern below. Check orientation, underside clearance and soldering conditions. Paste layers do not establish that the populated module is qualified for a second reflow cycle.
- **Wires:** suitable for prototypes; provide mechanical support and strain relief.

Host footprints do not drill lens holes or provide an optical window. Check lens-post protrusion before placing another PCB below the module.

## Host-board footprints

| Installation | KiCad | EasyEDA, professional edition |
| --- | --- | --- |
| Castellated pads | [Castellated](hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [Castellated](hardware/easyeda/TB3222_Castellated_17x17mm.efoo) |
| Castellated pads + M1.4 | [Castellated + M1.4](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [Castellated + M1.4](hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) |
| M1.4, separate FPC / wire connection | [M1.4](hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [M1.4](hardware/easyeda/TB3222_M1p4_17x17mm.efoo) |

These footprints mount a finished TB3222 module onto a host board. Their origin is the module body center. SMD lands are 2.2 × 1.6 mm. Suggested host mounting holes are Ø1.6 mm NPTH; the module's own holes are Ø1.5 mm. They contain no internal circuitry.

For KiCad, add `hardware/kicad/TB3222.pretty` to the footprint library table. For EasyEDA, import the native `.efoo` footprint document into the professional edition and save it to your library. See [import notes](hardware/README.md) (Chinese).

## ZMK driver

The driver lives in this repository. `zephyr/module.yml` registers `zmk-driver-tb3222`; the device-tree compatible is `pixart,paw3222`. The exact module sensor is **PAW3222LU-TJDU**.

Add this repository as a pinned west dependency in your keyboard configuration. Enable SPI, GPIO, input and ZMK pointing, then `CONFIG_PAW3222`. The bus, bidirectional SDIO handling, MOTION GPIO and input listener must match the actual keyboard. A sensor on a peripheral half of a split keyboard also requires input forwarding.

**No keyboard example code, example pin assignment or example firmware is currently published.** Keyboard configurations will be added only after real hardware tests. The driver is integrated from upstream source and awaits target-keyboard validation; tracking, direction, sleep and power consumption are not hardware-verified.

## Detailed documentation

Detailed guides currently use Chinese; the README is available in all three languages.

- [Interface and orientation](docs/interface.md)
- [Dimensions, lens holes and installation](docs/mechanical-and-installation.md)
- [ZMK requirements](docs/zmk.md)
- [Footprints and import](hardware/README.md)
- [Driver provenance](docs/driver-provenance.md)
- [Validation status](docs/validation.md)

## License

Software, original documentation and external footprints are under [Apache-2.0](LICENSE), with third-party attribution in [NOTICE](NOTICE). This license does not cover undistributed internal hardware designs.
