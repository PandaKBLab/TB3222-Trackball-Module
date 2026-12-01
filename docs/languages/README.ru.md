# Модуль трекбола TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · **Русский** · [Polski](README.pl.md)

Модуль датчика для клавиатур ZMK с **PixArt PAW3222LU-TJDU**. В репозитории находятся документация по интеграции, драйвер Zephyr/ZMK и посадочные места для установки готового модуля на несущую плату.

![Размеры и интерфейс модуля](../../docs/images/TB3222-interface.svg)

- Плата 17 × 17 mm, углы R1, толщина 1.0 mm. Четыре отверстия Ø1.5 mm для винтов M1.4 с шагом 11 × 11 mm.
- Питание и логические уровни 3.3 V.
- Подключение через металлизированные полуотверстия, 6-контактный FPC с шагом 0.5 mm или провода, припаянные к полуотверстиям.
- Отверстия под штатную линзу датчика. Диаметр шара, точный артикул линзы, оптическая высота и кронштейн уточняются.

## Подключение и крепление

Вид со стороны датчика, FPC снизу. Слева направо **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. Оба ряда полуотверстий идут сверху вниз VCC → GND → SCLK → MOTION → NCS → SDIO с шагом 2.54 mm. NCS и MOTION активны низким уровнем, SDIO двунаправлен. Нижние контакты FPC рассчитаны на шлейф 0.3 mm. Отключите питание, проверьте ориентацию контактов и прозвоните шлейф. Нагрузку несут винты или кронштейн.

## Символы, компоненты и посадочные места

[Полная библиотека EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) содержит 4 компонента, 2 символа и 4 связанных посадочных места. После импорта найдите **TB3222** в локальной библиотеке. В KiCad добавьте [символы](../../hardware/kicad/TB3222.kicad_sym) и зарегистрируйте библиотеку посадочных мест под именем **TB3222**.

| Вариант | KiCad | EasyEDA Professional | Площадки | NPTH | Вырез |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Площадка 1 квадратная 1.8 × 1.8 mm, остальные продолговатые 2.2 × 1.6 mm. **A** сохраняет центр несущей платы и даёт три паза для штифтов линзы. **B / LensSlot** объединяет проёмы для линзы, верхних пассивных компонентов и FPC. У механического варианта M1.4/FPC разъём подключается отдельно.

## ZMK и документация

Закрепите проверенный коммит в манифесте west как `zmk-driver-tb3222`. Включите SPI, GPIO, INPUT, ZMK Pointing и `CONFIG_PAW3222`. Настройте двунаправленный SDIO и передачу событий, если модуль на периферийной половине раздельной клавиатуры. Примеры появятся после испытаний на реальных клавиатурах.

[Техническое руководство](GUIDE.ru.md) описывает распиновку, установку, библиотеки, вырезы A/B, ZMK, происхождение драйвера и состояние проверок. [Apache-2.0](../../LICENSE) · [NOTICE](../../NOTICE)
