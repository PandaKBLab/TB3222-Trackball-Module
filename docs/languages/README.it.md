# Modulo trackball TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · **Italiano** · [Русский](README.ru.md) · [Polski](README.pl.md)

Modulo sensore per tastiere ZMK con **PixArt PAW3222LU-TJDU**. Il repository comprende documentazione di integrazione, driver Zephyr/ZMK e impronte PCB per montare il modulo assemblato su una scheda ospite.

![Dimensioni e interfaccia](../../docs/images/TB3222-interface.svg)

- PCB da 17 × 17 mm con angoli R1, spessore 1.0 mm. Quattro fori passanti Ø1.5 mm per viti M1.4, interasse 11 × 11 mm.
- Alimentazione e logica a 3.3 V.
- Connessione tramite semifori metallizzati, FPC a 6 contatti con passo 0.5 mm, oppure fili saldati ai semifori.
- Foratura per la lente originale abbinata al sensore. Diametro della sfera, codice esatto della lente, altezza ottica e staffa da definire.

## Collegamento e montaggio

Lato sensore in vista, FPC in basso. Da sinistra **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. I semifori sui due lati vanno dall’alto VCC → GND → SCLK → MOTION → NCS → SDIO, passo 2.54 mm. NCS e MOTION sono attivi bassi, SDIO è bidirezionale. FPC con contatti inferiori, blocco a ribalta e cavo da 0.3 mm. Verificare orientamento e continuità ad alimentazione spenta e fissare il modulo separatamente.

## Simboli, dispositivi e impronte PCB

La [libreria completa EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) include 4 dispositivi, 2 simboli e 4 impronte collegate. Dopo l’importazione cercare **TB3222** nella libreria locale. Per KiCad registrare la [libreria di simboli](../../hardware/kicad/TB3222.kicad_sym) e la libreria di impronte con il nome **TB3222**.

| Variante | KiCad | EasyEDA Professional | Piazzole | NPTH | Apertura |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

La piazzola 1 è quadrata (1.8 × 1.8 mm), le altre oblunghe (2.2 × 1.6 mm). **A** conserva il centro del PCB e prevede tre asole per la lente. **B / LensSlot** unisce i vani per la lente, i passivi superiori e il FPC. La variante meccanica M1.4/FPC richiede un FPC separato.

## ZMK e documentazione

Nel manifesto west fissare un commit verificato con nome `zmk-driver-tb3222`. Abilitare SPI, GPIO, INPUT, ZMK Pointing e `CONFIG_PAW3222`. Configurare SDIO bidirezionale e l’inoltro degli eventi dalla metà periferica. Gli esempi seguiranno le prove sulle tastiere reali.

La [guida tecnica](GUIDE.it.md) tratta piedinatura, montaggio, importazione, aperture A/B, ZMK, provenienza del driver e convalida. [Apache-2.0](../../LICENSE) · [NOTICE](../../NOTICE)
