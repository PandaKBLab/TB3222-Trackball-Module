# Módulo de trackball TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Español** · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Módulo sensor para teclados ZMK con **PixArt PAW3222LU-TJDU**. El repositorio ofrece documentación de integración, el controlador Zephyr/ZMK y huellas PCB para instalar el módulo ensamblado en una placa anfitriona.

![Dimensiones e interfaz](../../docs/images/TB3222-interface.svg)

- **Placa:** 17 × 17 mm, esquinas R1 y grosor 1.0 mm. Cuatro orificios Ø1.5 mm para tornillos M1.4, con separación 11 × 11 mm.
- **Alimentación y lógica:** 3.3 V.
- **Conexiones:** contactos almenados, FPC de 6 contactos con paso de 0.5 mm o hilos soldados a las almenas.
- **Óptica:** patrón para la lente original del sensor. Quedan pendientes el diámetro de bola, referencia exacta de la lente, altura óptica y soporte.

## Conexión y montaje

Mirando la cara del sensor con el FPC abajo, de izquierda a derecha **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. Ambas filas laterales, de arriba abajo, siguen VCC → GND → SCLK → MOTION → NCS → SDIO, paso 2.54 mm. NCS y MOTION son activos en bajo y SDIO es bidireccional. Use un cable de 0.3 mm para el conector de contacto inferior. Apague el equipo antes de tocar el cable y compruebe continuidad y orientación. Sujete el módulo por separado.

## Símbolos, dispositivos y huellas PCB

La [biblioteca completa de EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) incluye 4 dispositivos, 2 símbolos y 4 huellas asociadas. Tras importarla, busque **TB3222** en su biblioteca local. Para KiCad añada la [biblioteca de símbolos](../../hardware/kicad/TB3222.kicad_sym) y registre **TB3222** como nombre de biblioteca de huellas.

| Variante | KiCad | EasyEDA Professional | Pads | NPTH | Abertura |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

El pad 1 es cuadrado de 1.8 × 1.8 mm y los demás son oblongos de 2.2 × 1.6 mm. **A** deja el centro de la placa y añade tres ranuras para la lente. **B / LensSlot** combina lente, pasivos superiores y conector FPC en una abertura de la placa anfitriona. La variante mecánica M1.4/FPC conecta el FPC por separado.

## ZMK y documentación

Fije un commit en el manifiesto west bajo `zmk-driver-tb3222`. Active SPI, GPIO, INPUT, ZMK Pointing y `CONFIG_PAW3222`. Configure SDIO bidireccional y el reenvío de eventos si el sensor está en la mitad periférica. Los ejemplos se publicarán tras las pruebas físicas.

La [guía técnica](GUIDE.es.md) cubre patillaje, montaje, bibliotecas, cortes A/B, ZMK, origen del controlador y validación. Licencia [Apache-2.0](../../LICENSE). Atribuciones en [NOTICE](../../NOTICE).
