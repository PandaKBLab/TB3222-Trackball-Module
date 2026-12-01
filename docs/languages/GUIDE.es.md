# Guía técnica del TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · **Español** · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[README del proyecto](README.es.md) · [Datos de interfaz](../../hardware/interface.json)

## Interfaz eléctrica

**PAW3222LU-TJDU**, alimentación y lógica de **3.3 V**. Comparta tierra con el teclado. Desconecte la alimentación antes de cablear o manipular el FPC. Vista desde la cara del sensor con el FPC abajo, origen arriba a la izquierda, X derecha e Y abajo. La vista posterior está reflejada. Pines FPC de izquierda a derecha, 1 a 6.

| Pin | Señal | Dirección y función | Centro Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Datos serie bidireccionales | 14.85 |
| 2 | NCS | Entrada de selección activa en bajo | 12.31 |
| 3 | MOTION | Salida de interrupción activa en bajo | 9.77 |
| 4 | SCLK | Entrada de reloj serie | 7.23 |
| 5 | GND | Tierra común | 4.69 |
| 6 | VCC | Alimentación 3.3 V | 2.15 |

Almenas a X=0 y 17 mm, paso 2.54, orden descendente VCC → GND → SCLK → MOTION → NCS → SDIO. Mismo número para ambos pads de cada señal. El controlador dirige NCS y SCLK, recibe MOTION en una entrada de interrupción y usa un único SDIO bidireccional. Compruebe multiplexado, controlador y driver. Evite fuentes VCC independientes simultáneas.

FPC de 6 contactos, paso 0.5 mm, contacto inferior, pestillo abatible, cable de 0.3 mm. Abra el pestillo y deslice el cable recto hasta el fondo antes de cerrarlo. Verifique los contactos y continuidad en ambos extremos. El color del refuerzo no determina el cableado. Mantenga el esfuerzo mecánico fuera del conector.

## Dimensiones y montaje

![Plano del módulo](../../docs/images/TB3222-interface.svg)

Cotas en mm. PCB **17 × 17**, R1 y **1.0 mm** de grosor sin componentes. Orificios Ø1.5 para M1.4 en (3,3), (14,3), (3,14), (14,14), separación 11 × 11. Taladro nominal previo de almenas Ø0.9144, cobre del módulo 1.524. Los pads anfitriones tienen dimensiones propias. Quedan por confirmar tolerancias, altura total, bola, lente exacta, distancia de trabajo y soporte. Los tres agujeros corresponden a la lente original, en patrón asimétrico. 0.001 mm es resolución de visualización. Al cambiar de lente, compruebe referencia, postes, orientación, altura y saliente.

| Poste | X | Y | Orificio del módulo | Ranura A, ancho × largo |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Use soportes planos o separadores aislantes. Elija longitud de tornillo y holgura de tuerca y arandela según el montaje, evitando doblar la placa. Deje espacio para accionar el pestillo y doblar el cable. En prototipos con hilos, suelde a las almenas y dé alivio de tensión al arnés, lejos de bola y lente. Para montaje por soldadura, alinee la numeración, fije dos esquinas opuestas y complete la soldadura. Compruebe cobre, máscara, espacio posterior y soporte. Valide el esténcil y el segundo ciclo de reflujo con el módulo ensamblado.

## Huellas de placa anfitriona e importación

| Variante | KiCad | EasyEDA Professional | Pads eléctricos | NPTH anfitrión | Corte |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Origen en el centro, posiciones (±5.5, ±5.5) para fijación y Ø1.6 NPTH sugerido frente a Ø1.5 en el módulo. Versiones eléctricas: 12 pads para 6 señales. Pin 1 cuadrado **1.8 × 1.8 mm**, 2–6 oblongos **2.2 × 1.6 mm**, expansión de máscara 0.05 mm, capa de pasta frontal. Versión M1.4/FPC mecánica con cero pads eléctricos, use un conector FPC separado.

- **KiCad 10.0.5.** Añada `hardware/kicad/TB3222.pretty` como **TB3222** y [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym). Hay cuatro símbolos asociados. Para un `.kicad_mod` individual use una carpeta `.pretty`. Fab representa el cuerpo y la orientación. Courtyard A 20 × 18 mm, B X=±10 e Y=−9 a +9.5. Cortes en `Edge.Cuts` cerrado.
- **EasyEDA Professional V4.1.93.** Importe [la biblioteca .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) a su biblioteca local y busque **TB3222**. Incluye 4 dispositivos, 2 símbolos y 4 huellas. [Archivos nativos .efoo 3.0](../../hardware/easyeda) disponibles por separado. El paquete coincide con las [fuentes anonimizadas](../../hardware/easyeda/library-source). Use la biblioteca completa para sustituir pads rectangulares antiguos.

EasyEDA usa mils e Y hacia arriba, con conversión ya aplicada. Conserve origen y escala. Component Shape muestra el cuerpo, Component Marking sus referencias, y Multi-Layer los orificios y cortes. Si monta en la cara inversa, refleje también la abertura descentrada. Tras cambiar [interface.json](../../hardware/interface.json), [regenere y compruebe ambas variantes de formato](../../tools/generate_footprints.py).

## Aberturas de lente y de la placa anfitriona

![Cortes A y B](../../docs/images/TB3222-AB-clearance.svg)

Marco blanco del módulo, centro de línea **8.90 × 7.30**, trazo aprox. 0.10, exterior aprox. 9.00 × 7.40. Centro (8.493, 8.534), relativo (−0.007, +0.034). Es una referencia de posición. Campo óptico por determinar.

**A** en las primeras tres variantes. Tres ranuras oblongas verticales no metalizadas, mínimo radial aprox. 0.25 mm, sustrato central intacto y marco 9.10 × 7.50 interrumpido ante las ranuras.

**B / LensSlot** reúne tres zonas superpuestas en una abertura pasante no metalizada. Ya libera los tres postes.

| Zona | X | Y | Dimensiones |
| --- | --- | --- | --- |
| Lente | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Pasivos superiores | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| Conector FPC | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Radios R0.5 para fresa nominal Ø1.0. Centro ampliado aprox. 0.30 por lado. El FPC se extiende 0.4 mm más allá del borde inferior proyectado. Serigrafía blanca a 0.30 fuera del hueco y marca de orientación despejada. Orificios y pads mantienen sus posiciones. Mecanice en la placa anfitriona. Valide fresa, saliente de postes, altura, acceso al pestillo y curvatura del cable.

## Integración ZMK

Fije `zmk-driver-tb3222` en west a un commit revisado. [Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [controlador](../../src/paw3222.c) y [binding](../../dts/bindings/pixart,paw3222.yaml) definen `pixart,paw3222` para este sensor. Gestione acceso a dependencias privadas fuera del manifiesto.

Active `CONFIG_ZMK_POINTING` y `CONFIG_PAW3222` con SPI/GPIO/INPUT. Verifique `spi-max-frequency` en el controlador, con referencia máxima de 2 MHz en origen. `irq-gpios` es MOTION activo en bajo. `res-cpi` 608–4826 en pasos de 38, 1216 es codificable. Mida consumo antes de activar `force-awake`. `power-gpios` requiere conmutación externa.

SPI modo 3, un SDIO bidireccional. El upstream nRF SPIM asigna MOSI y MISO al mismo GPIO. Valide cambio de dirección y formas de onda. Evite unir salidas independientes. Conecte los eventos Zephyr a `zmk,input-listener` y reenvíe desde la mitad periférica al central. Gestione los ejes con procesadores de entrada de ZMK. La vinculación carece de `invert-x` / `invert-y`.

Antes de publicar ejemplos, registre teclado/PCB, MCU, conexiones, commit ZMK, orientación, parámetros, papel central/periférico y pruebas de movimiento, clic, suspensión, activación y reconexión Bluetooth. Para consumo, indique alimentación, punto de medida y configuración. [Módulos ZMK](https://zmk.dev/docs/features/modules) · [Integración de apuntadores](https://zmk.dev/docs/hardware-integration/pointing)

## Procedencia y validación

Controlador Apache-2.0 basado en [sekigon-gonnoc, commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), derivado de Zephyr input_paw32xx de Google LLC. Integración de módulo y DTS, cabecera pública, comentarios CPI y dependencias SPI/GPIO/INPUT. Conserva registros, inicialización e informes de movimiento. [NOTICE](../../NOTICE)

La revisión del **2026-11-05** cubrió interfaz, dimensiones, lectura y SVG KiCad, reapertura y asociaciones EasyEDA, geometría A/B y paquete frente a fuentes. Coincidieron los 475 registros de PCB ajenos a cabeceras, y se conservaron UUID de huellas y símbolo de seis señales. [Comprobación de paquete](../../tools/check_package.py)

Pendientes: compilación del teclado objetivo, comunicación, ajuste físico, altura óptica, seguimiento y consumo. Se publican interfaz, controlador, símbolos y huellas anfitrionas. Esquemas internos, pistas, PCB de producción, Gerber y BOM interna quedan fuera. [Apache-2.0](../../LICENSE)
