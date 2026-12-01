# TB3222-Trackball-Modul

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Trackball-Sensormodul für ZMK-Tastaturen mit **PixArt PAW3222LU-TJDU**. Das Repository enthält die Dokumentation zur Integration, den Zephyr/ZMK-Treiber und PCB-Footprints für die Trägerplatine des fertigen Moduls.

![Modulmaße und Anschlüsse](../../docs/images/TB3222-interface.svg)

- **Platine:** 17 × 17 mm, Ecken R1, Dicke 1.0 mm. Vier Ø1.5-mm-Durchgangsbohrungen für M1.4-Schrauben im Raster 11 × 11 mm.
- **Versorgung und Logik:** jeweils 3.3 V. Nur mit 3.3 V betreiben.
- **Anschluss:** beidseitige Halblochkontakte, 6-poliges FPC (0.5 mm Raster) oder Drähte an den Halblochkontakten.
- **Optik:** Lochbild für die passende Originallinse. Kugeldurchmesser, genaue Linsennummer, optische Arbeitshöhe und Halterung sind offen.

## Anschluss und Einbau

Sensorseite nach oben, FPC unten. Die FPC-Pins sind von links nach rechts **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. Die beiden Reihen der Halblochkontakte laufen von oben nach unten VCC → GND → SCLK → MOTION → NCS → SDIO (2.54 mm Raster). NCS und MOTION sind aktiv-low, SDIO ist bidirektional. Der FPC-Stecker hat untenliegende Kontakte und ist für 0.3 mm dicke Kabel ausgelegt. Prüfen Sie die Kontakte und Durchgängigkeit bei ausgeschalteter Versorgung. Schrauben oder Halter tragen das Modul.

## Symbole, Bauteile und PCB-Footprints

Die [EasyEDA-Professional-Bauteilbibliothek](../../hardware/easyeda/TB3222_Module_Library.elibz2) enthält 4 Bauteile, 2 Schaltplansymbole und 4 zugeordnete Footprints. Nach dem Import in der lokalen Bibliothek nach **TB3222** suchen. Für KiCad das [Symbol](../../hardware/kicad/TB3222.kicad_sym) und die Footprint-Bibliothek **TB3222** registrieren.

| Variante | KiCad | EasyEDA Professional | Pads | NPTH | Ausschnitt |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Pad 1 ist quadratisch (1.8 × 1.8 mm), Pads 2–6 sind länglich (2.2 × 1.6 mm). **A** lässt die Platinenmitte stehen und hat drei Langlöcher für Linsenstifte. **B / LensSlot** verbindet die Freiräume für Linse, obere passive Bauteile und FPC auf der Trägerplatine. Die rein mechanische M1.4/FPC-Variante hat keine elektrischen Pads.

## Treiber und Dokumentation

Im west-Manifest einen geprüften Commit als `zmk-driver-tb3222` eintragen. SPI, GPIO, INPUT, ZMK Pointing und `CONFIG_PAW3222` aktivieren. Die Verbindung verwendet einen bidirektionalen SDIO-Draht. Ein Modul auf der peripheren Hälfte einer Split-Tastatur benötigt Eingabeweiterleitung. Beispiele folgen nach Tests an echten Tastaturen.

Der [technische Leitfaden](GUIDE.de.md) enthält Pinbelegung, Maße, Bibliotheksimport, Ausschnittgeometrie, ZMK-Integration, Treiberherkunft und Prüfstatus. Software, eigene Dokumentation und CAD-Bibliotheken stehen unter [Apache-2.0](../../LICENSE). Details zur Herkunft stehen in [NOTICE](../../NOTICE).
