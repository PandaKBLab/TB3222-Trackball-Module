# Technischer Leitfaden für TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · **Deutsch** · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[Projekt-README](README.de.md) · [Schnittstellendaten](../../hardware/interface.json)

## Elektrische Schnittstelle

Der **PAW3222LU-TJDU** benötigt **3.3 V** für Versorgung und Logik. Tastatur und Modul gemeinsam erden; vor Verdrahtung oder dem Stecken des FPC ausschalten. Ansicht auf die Sensorseite mit FPC unten. Nullpunkt oben links, X nach rechts, Y nach unten. Rückansicht ist gespiegelt. Die FPC-Pins laufen von links nach rechts, 1 bis 6.

| Pin | Signal | Richtung und Funktion | Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Bidirektionale serielle Daten | 14.85 |
| 2 | NCS | Chip-Auswahl, Eingang aktiv-low | 12.31 |
| 3 | MOTION | Bewegungsinterrupt, Ausgang aktiv-low | 9.77 |
| 4 | SCLK | Serieller Takteingang | 7.23 |
| 5 | GND | Gemeinsamer Massebezug | 4.69 |
| 6 | VCC | 3.3 V Versorgung | 2.15 |

Halblochreihen bei X=0 und 17, Raster 2.54 mm, von oben VCC → GND → SCLK → MOTION → NCS → SDIO. Gleichnamige Pads teilen sich die Pinnummer. Der Controller treibt SCLK und NCS, MOTION geht an einen interruptfähigen Eingang. Für SDIO Pin-Multiplexing und Treiber prüfen. Eine Anschlussart verwenden und die Einspeisung aus mehreren unabhängigen Quellen vermeiden. FPC: 6 Kontakte, 0.5 mm Raster, Kontaktseite unten, Klappverriegelung, Kabeldicke 0.3 mm. Kabel gerade bis zum Anschlag einführen, verriegeln und mit Durchgangsprüfung kontrollieren. Die Farbe der Verstärkung gibt die Kontaktfolge nicht vor.

## Mechanik und Montage

![Maßbild](../../docs/images/TB3222-interface.svg)

Maße in mm. Platine **17 × 17**, Ecken R1, Dicke **1.0 mm**. Vier Ø1.5-Durchgangslöcher bei (3,3), (14,3), (3,14), (14,14) für M1.4, Raster 11 × 11. Die Halblöcher haben vor dem Fräsen Ø0.9144 und die Modulkupferpads ein Außenmaß von 1.524. Toleranzen, Gesamthöhe, Kugeldurchmesser, genaue Linse, Arbeitsabstand und Halterung am Muster klären. Das asymmetrische Lochbild gehört zur Originallinse. Die Anzeige auf 0.001 mm gibt keine Fertigungstoleranz vor.

| Stift | X | Y | Modulbohrung | A-Langloch Breite × Länge |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Modul flach aufsetzen, bei Bedarf isolierende Abstandshalter verwenden. Schraubenlänge und Freiraum zu Bauteilen, Pads und Optik prüfen. Die FPC-Verriegelung und die Kabelbiegung benötigen Platz. Kabel und Drähte benötigen Zugentlastung. Beim Löten die Pinlage ausrichten, gegenüberliegende Ecken zuerst fixieren und dann die restlichen Pads löten. Unterseite, Kupfer, Maske und mechanische Abstützung prüfen. Schablone und erneuten Reflow für das bestückte Modul gesondert qualifizieren.

## Bibliotheken und Footprints für die Trägerplatine

| Variante | KiCad | EasyEDA Professional | Pads | NPTH | Ausschnitt |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Footprint-Ursprung in der Modulmitte. Befestigungslöcher bei (±5.5, ±5.5), empfohlen Ø1.6 NPTH für die Trägerplatine. Elektrische Versionen haben 12 Pads für 6 Signale. Pad 1 ist 1.8 × 1.8 mm quadratisch, Pads 2–6 sind 2.2 × 1.6 mm länglich. Maskenaufweitung 0.05 mm, Paste oben. Die mechanische M1.4/FPC-Version braucht einen getrennt angeschlossenen FPC-Stecker.

- **KiCad 10.0.5:** `hardware/kicad/TB3222.pretty` als **TB3222** und [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) registrieren. Einzelne `.kicad_mod` in einen `.pretty`-Ordner legen. Fab zeigt Körper und Orientierung. Courtyard A ist 20 × 18 mm, B hat X=±10 und Y=−9 bis +9.5. Ausschnitte als geschlossenes `Edge.Cuts`.
- **EasyEDA Professional V4.1.93:** [Bibliothek .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) lokal importieren und **TB3222** suchen. Enthält 4 Bauteile, 2 Symbole und 4 Footprints. [Native 3.0 .efoo](../../hardware/easyeda) sind einzeln verfügbar. Das Paket entspricht den [anonymisierten Quelldateien](../../hardware/easyeda/library-source). Die komplette Bibliothek enthält die aktuellen Padformen.

EasyEDA verwendet mil und Y nach oben. Der Generator konvertiert das bereits. Der Modulrahmen dient als Referenz (Component Shape/Component Marking). Bohrungen und Ausschnitte liegen als Multi-Layer-Schlitzbereiche vor. Bei umgedrehtem Modul das gesamte Bauteil mit dem versetzten Ausschnitt spiegeln. Bei Änderungen an [interface.json](../../hardware/interface.json) beide Formate mit [dem Generator](../../tools/generate_footprints.py) neu erzeugen und prüfen.

## Linsenreferenz und Ausschnitte

![A/B-Ausschnitte auf der Trägerplatine](../../docs/images/TB3222-AB-clearance.svg)

Die weiße Markierung des Moduls hat eine Mittellinie von 8.90 × 7.30, etwa 0.10 Linienbreite, Außenmaß ca. 9.00 × 7.40. Mitte (8.493, 8.534), relativ zur Modulmitte (−0.007, +0.034). Sie zeigt die Lage an. Das Sichtfeld ist offen.

**A** umfasst die ersten drei Varianten. Drei separate, vertikale, unplattierte Langlöcher bei L1–L3, kleinster radialer Freiraum ca. 0.25. Die Mitte bleibt stehen, der 9.10 × 7.50 Bestückungsdruck weicht den Schlitzen aus.

**B / LensSlot** fasst die drei überlappenden Bereiche zu einer unplattierten Öffnung zusammen und umfasst alle Linsenstifte.

| Bereich | X | Y | Größe |
| --- | --- | --- | --- |
| Linse | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Obere passive Bauteile | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| FPC-Stecker | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Übergänge R0.5 (nominal Ø1.0 Fräser). Der mittlere Bereich wächst um ca. 0.30 je Seite. Der FPC-Ausschnitt reicht 0.4 mm über den Modulunterrand hinaus. Druckmittellinie 0.30 außerhalb, Orientierungsmarke frei. Pads und Schraublöcher bleiben an ihren Stellen. Fräser, Linsenstifte, Aufbauhöhe, Verriegelungsraum und Kabelbiegeradius vor Fertigung prüfen.

## ZMK-Integration

`zmk-driver-tb3222` auf einen geprüften Commit im west-Manifest der Tastatur festlegen. [Moduldefinition](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [Treiber](../../src/paw3222.c) und [Binding](../../dts/bindings/pixart,paw3222.yaml) verwenden `pixart,paw3222` für diesen Sensor. Zugangsdaten für private Abhängigkeiten in der Build-Umgebung verwalten.

Aktivieren: `CONFIG_ZMK_POINTING`, `CONFIG_PAW3222` mit SPI, GPIO, INPUT. `spi-max-frequency` am Controller prüfen (2 MHz upstream-Referenzgrenze), `irq-gpios` auf aktiv-low MOTION konfigurieren. `res-cpi` reicht von 608 bis 4826 in Schritten von 38 (1216 ist darstellbar). `force-awake` erst nach Leistungsmessung verwenden. `power-gpios` steuert eine optionale externe Schaltung.

SPI-Modus 3, ein bidirektionales SDIO. Upstream nRF SPIM verwendet einen GPIO für MOSI und MISO. Richtungswechsel und Signale messen, separat getriebene Ausgänge nicht zusammenschalten. Zephyr-Eingaben an `zmk,input-listener` übergeben, bei Split-Peripherie zum Zentralteil weiterleiten. Achsen über ZMK-Input-Processors ändern. Das Binding enthält weder `invert-x` noch `invert-y`.

Beispiele erfordern Hardwaretests. Testprotokoll: Tastatur/PCB-Version, MCU, Verdrahtung, ZMK-Commit, Einbaurichtung, Treiberparameter, Split-Rolle sowie Bewegung, Klick, Aufwachen und Bluetooth-Wiederverbindung. Strommessung mit Versorgung, Messpunkt und Firmware-Einstellungen dokumentieren. [ZMK-Module](https://zmk.dev/docs/features/modules) · [Pointer-Integration](https://zmk.dev/docs/hardware-integration/pointing)

## Herkunft und Prüfstatus

Apache-2.0-Treiber von [sekigon-gonnoc, Commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), basierend auf Googles Zephyr input_paw32xx. Die Integration ändert Modulregistrierung, Header, CPI-Kommentar und Abhängigkeiten. Register, Initialisierung und Bewegungsmeldungen entsprechen upstream. [NOTICE](../../NOTICE)

**2026-11-05** geprüft: externe Maße, KiCad-Lesen und SVG, EasyEDA-Library-Import und Verknüpfungen, PCB-Footprint-Geometrie, A/B-Öffnungen, Paketinhalt. Die 475 Nicht-Header-Datensätze der Modulplatine waren identisch. Die bestehenden Footprint-UUIDs und das 6-Signal-Symbol wurden erhalten. Der [Paketcheck](../../tools/check_package.py) prüft Formate, Links und Veröffentlichungsumfang.

Build für Zieltastatur, Kommunikation, Passform, Optikhöhe, Tracking und Leistungsaufnahme stehen aus. Veröffentlicht sind Treiber, Schnittstelle, Symbole und Trägerplatinen-Footprints. Interne Schaltung, Layout, Produktionsdaten, Gerber und interne Stückliste sind unveröffentlicht. [Apache-2.0](../../LICENSE)
