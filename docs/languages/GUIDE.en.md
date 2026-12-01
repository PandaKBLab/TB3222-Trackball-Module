# TB3222 technical guide

**English** · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[Project README](../../README.md) · [Machine-readable interface dimensions](../../hardware/interface.json)

## Electrical interface

TB3222 uses the PixArt **PAW3222LU-TJDU**. Supply and logic are **3.3 V**. Connect the keyboard and module grounds together. Power down before wiring or inserting/removing the FPC. The interface is rated for 3.3 V operation.

View the sensor face with the FPC at the bottom. For board dimensions, the origin is the top left, X points right and Y down. The reverse face mirrors the view. The FPC pads are numbered left to right, 1–6.

| Pin | Signal | Direction and function | Castellated pad center Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Bidirectional serial data | 14.85 |
| 2 | NCS | Active-low chip-select input | 12.31 |
| 3 | MOTION | Active-low motion interrupt output | 9.77 |
| 4 | SCLK | Serial clock input | 7.23 |
| 5 | GND | Common power and signal reference | 4.69 |
| 6 | VCC | 3.3 V supply | 2.15 |

Both edge columns run VCC → GND → SCLK → MOTION → NCS → SDIO from top to bottom, at X = 0 and 17 mm and 2.54 mm pitch. Mirrored pads share the same logical pin number. The host controller drives SCLK and NCS and receives MOTION on an interrupt-capable input. SDIO is a single bidirectional wire. Check pin multiplexing and controller/driver support. Use one connection method where possible and avoid simultaneous independent VCC supplies.

The flip-lock FPC has six bottom contacts at 0.5 mm pitch and takes a 0.3 mm cable. Open the latch, insert the cable straight to its stop and close it. Verify contact orientation and end-to-end continuity, since stiffener color and cable marketing names do not establish pin order. Keep mechanical load off the FPC and latch.

## Mechanical dimensions and installation

![Module outline and pin orientation](../../docs/images/TB3222-interface.svg)

Dimensions are in mm. PCB outline **17 × 17**, R1 corners, bare PCB thickness **1.0 mm**. Four Ø1.5 clearance holes for M1.4 screws are centered at (3,3), (14,3), (3,14), (14,14), on an 11 × 11 pattern. Castellations start from nominal Ø0.9144 holes with 1.524 mm module copper lands. Host lands have separate dimensions. Overall height, ball diameter, exact lens part number, working distance and bracket size remain open. The current board drawing gives nominal positions, with manufacturing tolerances and physical fit still to verify.

The three lens posts follow the original matching PAW3222LU-TJDU lens pattern. Coordinates are rounded to 0.001 mm for display. Check replacement lenses for actual part number, orientation, protrusion and height.

| Post | X | Y | Module hole | A-type host slot, width × length |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

- **M1.4 screws.** Use flat supports or insulated standoffs in the four clearance holes. Select screw length for the stack and protect parts, lands and optics from washers or nuts. Check tail clearance and avoid bending the board.
- **FPC.** Secure the module independently. Leave room to operate the latch and bend the cable. Provide strain relief.
- **Castellated soldering.** Align the outline and pin numbers, tack opposite corners, then solder the remaining joints. Review underside clearance, copper, solder mask and support. Paste layers are a starting point for stencil review. Qualify any second reflow for the assembled module.
- **Wires.** For prototypes, solder to the castellations and secure the module and harness. Route away from ball and lens.

## Host-board PCB footprints and library import

![Four PCB footprint variants](../../docs/images/TB3222-cad-variants.svg)

| Variant | KiCad | EasyEDA Professional | Electrical lands | Host NPTH | Cutout |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

The origin is the module center. Hole centers are (±5.5, ±5.5) relative to it. Module holes are Ø1.5 and suggested host NPTH are Ø1.6. Electrical variants map 12 SMD lands to six signals. Pin 1 is square **1.8 × 1.8 mm**, pins 2–6 are oblong **2.2 × 1.6 mm**, with 0.05 mm solder-mask expansion and a front paste layer. The M1.4/FPC mechanical variant has zero electrical pads. Connect the FPC with a separate connector.

- **KiCad.** Add `hardware/kicad/TB3222.pretty` to the footprint table as **TB3222** and register [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) for four linked symbols. Place a downloaded `.kicad_mod` in a `.pretty` folder. Verified with KiCad 10.0.5. Fab shows body and orientation. The courtyard is 20 × 18 mm in A and X = ±10, Y = −9 to +9.5 in B. Use closed `Edge.Cuts` for cutouts.
- **EasyEDA Professional.** Import [TB3222_Module_Library.elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) into the local personal library and search **TB3222** under Devices. It has 4 devices, 2 symbols and 4 linked footprints. Verified in V4.1.93. Individual native 3.0 `.efoo` files are in [hardware/easyeda](../../hardware/easyeda). The package matches the anonymized [reviewable source](../../hardware/easyeda/library-source). Prefer the complete library if replacing older rectangular pads.

EasyEDA's native file uses mils and Y up. The generator already converts coordinates from Y down. Preserve origin and scale. Component Shape shows the body, Component Marking shows the reference outline, and Multi-Layer slot regions represent holes and openings. The 17 × 17 body outline is a reference. If mounting on the reverse face, mirror the entire part and offset cutout. Regenerate both formats from [interface.json](../../hardware/interface.json) with [generate_footprints.py](../../tools/generate_footprints.py) and review the result.

## Lens and host-board cutouts

![A and B cutout geometry](../../docs/images/TB3222-AB-clearance.svg)

The original PCB top silkscreen reference has a centerline of **8.90 × 7.30**, about 0.10 line width and an outside size of about 9.00 × 7.40. Its center is (8.493, 8.534), or (−0.007, +0.034) relative to the module center. It marks position. Optical field of view remains unspecified.

**A.** Three vertical oblong unplated through slots at L1–L3, with approximately 0.25 mm minimum radial clearance. The middle substrate remains intact. The 9.10 × 7.50 silkscreen clears the slots. A applies to the first three variants in the table.

**B / LensSlot.** Mill the overlapping zones as one connected unplated opening. This opening already covers all three lens posts.

| Zone | X range | Y range | Nominal size |
| --- | --- | --- | --- |
| Lens | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Upper passive components | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| FPC connector | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Use R0.5 transitions, equivalent to a nominal Ø1.0 cutter radius at the corner. The center zone adds about 0.30 mm per side to the original reference centerline. The FPC opening extends 0.4 mm past the lower module projection. The white silkscreen centerline is offset 0.30 mm outside the opening and the bottom orientation mark clears the slot. Host pads and mounting holes keep their positions. Verify cutter size, lens-post protrusion, stack height, latch access and cable bend with the manufacturer and actual parts. Cutouts are on the host PCB.

## ZMK integration

Register this repository as a pinned west dependency named `zmk-driver-tb3222` in your keyboard configuration. The [Zephyr module](../../zephyr/module.yml), [CMake](../../CMakeLists.txt) and [Kconfig](../../Kconfig) load the [driver](../../src/paw3222.c) and [binding](../../dts/bindings/pixart,paw3222.yaml). The compatible string `pixart,paw3222` is inherited from upstream. The module uses PAW3222LU-TJDU. If the build uses a private dependency, configure access in the build environment and keep credentials out of the manifest.

| Setting | Integration requirement |
| --- | --- |
| `CONFIG_ZMK_POINTING` | Enable pointer support. |
| `CONFIG_PAW3222` | Enable the driver with SPI, GPIO and INPUT. |
| `spi-max-frequency` | Verify on the target controller. Upstream's reference maximum is 2 MHz. |
| `irq-gpios` | Active-low MOTION. Check the input and pulls. |
| `res-cpi` | 608–4826 in steps of 38. 1216 is an encodable value. |
| `force-awake` | Can increase power. Measure before enabling. |
| `power-gpios` | Optional switch on the host. The TB3222 connector has six signals. |

SPI mode 3 and one bidirectional SDIO are used. The upstream nRF SPIM configuration maps MOSI and MISO to the same GPIO. Verify controller behavior, direction switching and waveforms before wiring. Avoid tying independently driven outputs together. Route Zephyr input events to `zmk,input-listener`. A sensor on a split peripheral needs input event forwarding and processing on the central side. Use ZMK input processors for axis transforms, as the binding has no `invert-x` or `invert-y`.

Keyboard configurations, pin assignments and example firmware will follow tests on actual keyboards. Record the PCB and controller, wiring, ZMK commit, orientation, driver parameters, split role and motion, click, sleep/wake and Bluetooth reconnect results. Record supply, measurement point and firmware settings when reporting power. [ZMK external modules](https://zmk.dev/docs/features/modules) · [Module creation](https://zmk.dev/docs/development/module-creation) · [Pointing integration](https://zmk.dev/docs/hardware-integration/pointing)

## Driver provenance and validation

The Apache-2.0 driver incorporates [sekigon-gonnoc/zmk-driver-paw3222 at df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), derived from Google LLC's Zephyr input_paw32xx driver. Integration names the module, registers the DTS directory, moves the public header, aligns CPI comments with code and declares SPI/GPIO/INPUT dependencies without a dependency cycle. Upstream register, initialization and motion reporting logic is retained. See [NOTICE](../../NOTICE).

The **2026-11-05** package review confirmed the nominal electrical/interface dimensions, KiCad readback and SVG render, EasyEDA local-library readback and associations, pad and hole geometry, closed A/B cutouts and archive parity with public source. All 475 non-header records of the module PCB matched across that hardware review. Existing footprint UUIDs and the six-signal symbol were preserved. The [package checker](../../tools/check_package.py) audits public package scope, formats, links and shared specifications.

Target firmware compilation, hardware communication, fit, optical height, tracking and power remain to verify. The public package covers the finished module interface, driver, symbols and host footprints. Internal schematics, routing, production PCB, Gerber and internal BOM are outside its scope. The public software, original documentation and CAD libraries are distributed under [Apache-2.0](../../LICENSE).
