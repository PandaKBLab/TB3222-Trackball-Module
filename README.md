# TB3222 Trackball Module

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Deutsch](docs/languages/README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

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

**A** retains the central substrate and includes three lens-post clearance slots. **B / LensSlot** has one connected through opening for the lens, top passive-component clearance zone and bottom FPC connector. These cutouts belong to the host board; the module PCB is unchanged. Check the actual assembly height and FPC latch/cable space.

## Symbols, devices and host-board footprints

Download the [complete EasyEDA device library](hardware/easyeda/TB3222_Module_Library.elibz2) or the [KiCad symbol library](hardware/kicad/TB3222.kicad_sym). The EasyEDA package includes **4 devices, 2 symbols and 4 associated footprints**. In the device browser, select your local library and search **TB3222**. For KiCad, register the symbol library and name the footprint library **TB3222**.

Pin 1 is a **1.8 × 1.8 mm square**; pins 2–6 are **2.2 × 1.6 mm oval** lands. Pad centers and numbering are unchanged. **A:** two 2.0 × 2.4 mm and one 2.5 × 2.9 mm vertical oblong lens-post slots at the original three hole centers; the 9.10 × 7.50 mm reference silkscreen is interrupted around the slots. **B / LensSlot:** one connected opening with a 9.50 × 7.90 mm central lens zone, 6.0 × 3.0 mm top clearance zone and 6.0 × 5.0 mm FPC zone; rounded transitions are R0.5. The FPC cutout extends **0.4 mm beyond the module bottom projection**. Silkscreen is outside the openings.

The FPC/M1.4-only variant is a **mechanical device with no electrical PCB pads**. Wire the FPC connector separately; it does not create six fictitious PCB pad connections. Coordinates use the sensor-face view. If mounting the module flipped, mirror the entire device, including the offset optical window.

![A and B host-board clearance designs](docs/images/TB3222-AB-clearance.svg)

![CAD variants](docs/images/TB3222-cad-variants.svg)


| Installation | KiCad | EasyEDA, professional edition |
| --- | --- | --- |
| Castellated pads | [Castellated](hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [Castellated](hardware/easyeda/TB3222_Castellated_17x17mm.efoo) |
| Castellated pads + M1.4 | [Castellated + M1.4](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [Castellated + M1.4](hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) |
| M1.4, separate FPC / wire connection | [M1.4](hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [M1.4](hardware/easyeda/TB3222_M1p4_17x17mm.efoo) |
| Castellated + M1.4 + optical window | [LensSlot](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [LensSlot](hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) |

These footprints mount a finished TB3222 module onto a host board. Their origin is the module body center. Pin 1 is a square 1.8 × 1.8 mm land; the remaining lands are oval, 2.2 × 1.6 mm. Suggested host mounting holes are Ø1.6 mm NPTH; the module's own holes are Ø1.5 mm. They contain no internal circuitry.

For KiCad, add `hardware/kicad/TB3222.pretty` to the footprint library table. For EasyEDA, import the native `.efoo` footprint document into the professional edition and save it to your library. See the [PCB footprint and library import guide](docs/languages/GUIDE.en.md).

## ZMK driver

The driver lives in this repository. `zephyr/module.yml` registers `zmk-driver-tb3222`; the device-tree compatible is `pixart,paw3222`. The exact module sensor is **PAW3222LU-TJDU**.

Add this repository as a pinned west dependency in your keyboard configuration. Enable SPI, GPIO, input and ZMK pointing, then `CONFIG_PAW3222`. The bus, bidirectional SDIO handling, MOTION GPIO and input listener must match the actual keyboard. A sensor on a peripheral half of a split keyboard also requires input forwarding.

**No keyboard example code, example pin assignment or example firmware is currently published.** Keyboard configurations will be added only after real hardware tests. The driver is integrated from upstream source and awaits target-keyboard validation; tracking, direction, sleep and power consumption are not hardware-verified.

## Detailed documentation

[Technical guide in English](docs/languages/GUIDE.en.md) covers the pinout, mounting dimensions, KiCad and EasyEDA library import, A/B cutouts, ZMK setup, driver provenance, and validation status.

## License

Software, original documentation, symbols, devices and external footprints are under [Apache-2.0](LICENSE), with third-party attribution in [NOTICE](NOTICE). This license does not cover undistributed internal hardware designs.
