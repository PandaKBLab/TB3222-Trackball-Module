# Moduł trackballa TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Polski**

Moduł czujnika do klawiatur ZMK z układem **PixArt PAW3222LU-TJDU**. Repozytorium zawiera dokumentację integracji, sterownik Zephyr/ZMK oraz footprinty PCB do montażu gotowego modułu na płytce bazowej.

![Wymiary i interfejs modułu](../../docs/images/TB3222-interface.svg)

- Płytka 17 × 17 mm, naroża R1, grubość 1.0 mm. Cztery otwory Ø1.5 mm pod śruby M1.4 w rastrze 11 × 11 mm.
- Napięcie zasilania i logiki 3.3 V.
- Podłączenie przez metalizowane półotwory, FPC 6-stykowy o rastrze 0.5 mm lub przewody lutowane do półotworów.
- Otwory pod oryginalną soczewkę. Średnica kuli, dokładny numer soczewki, wysokość optyczna i uchwyt pozostają do ustalenia.

## Wyprowadzenia i montaż

Widok od strony czujnika, FPC na dole. Od lewej **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. Oba rzędy półotworów od góry mają kolejność VCC → GND → SCLK → MOTION → NCS → SDIO i raster 2.54 mm. NCS i MOTION są aktywne stanem niskim, SDIO jest dwukierunkowe. FPC ma dolne styki, uchylną blokadę i obsługuje taśmę 0.3 mm. Sprawdź stronę styków i ciągłość przy wyłączonym zasilaniu. Moduł zamocuj śrubami lub uchwytem.

## Symbole, komponenty i footprinty PCB

[Kompletna biblioteka EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) zawiera 4 komponenty, 2 symbole i 4 przypisane footprinty. Po imporcie wyszukaj **TB3222** w bibliotece lokalnej. W KiCad dodaj [bibliotekę symboli](../../hardware/kicad/TB3222.kicad_sym) i zarejestruj bibliotekę footprintów pod nazwą **TB3222**.

| Wariant | KiCad | EasyEDA Professional | Pady | NPTH | Wycięcie |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Pad 1 jest kwadratowy (1.8 × 1.8 mm), pady 2–6 podłużne (2.2 × 1.6 mm). **A** zachowuje środek płytki bazowej i ma trzy szczeliny na trzpienie soczewki. **B / LensSlot** łączy miejsce na soczewkę, górne elementy pasywne i FPC. Wariant mechaniczny M1.4/FPC wymaga osobnego złącza FPC.

## ZMK i dokumentacja

Przypnij sprawdzony commit w manifeście west jako `zmk-driver-tb3222`. Włącz SPI, GPIO, INPUT, ZMK Pointing i `CONFIG_PAW3222`. Skonfiguruj dwukierunkowe SDIO oraz przekazywanie zdarzeń z połówki peryferyjnej klawiatury dzielonej. Przykłady pojawią się po testach na rzeczywistych klawiaturach.

[Poradnik techniczny](GUIDE.pl.md) obejmuje wyprowadzenia, montaż, biblioteki, wycięcia A/B, ZMK, pochodzenie sterownika i status weryfikacji. [Apache-2.0](../../LICENSE) · [NOTICE](../../NOTICE)
