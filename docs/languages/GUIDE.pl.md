# Poradnik techniczny TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · **Polski**

[README projektu](README.pl.md) · [Dane interfejsu](../../hardware/interface.json)

## Interfejs elektryczny

Czujnik **PAW3222LU-TJDU**, zasilanie i logika **3.3 V**. Połącz masę modułu i klawiatury. Wyłącz zasilanie przed podłączeniem przewodów i taśmy FPC. Widok od strony czujnika z FPC na dole, początek w lewym górnym rogu, X w prawo, Y w dół. Widok tylnej strony jest lustrzany. Styki FPC 1–6 biegną od lewej.

| Pin | Sygnał | Kierunek i funkcja | Środek Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Dwukierunkowe dane szeregowe | 14.85 |
| 2 | NCS | Wejście wyboru układu, aktywne stanem niskim | 12.31 |
| 3 | MOTION | Wyjście przerwania ruchu, aktywne stanem niskim | 9.77 |
| 4 | SCLK | Wejście zegara szeregowego | 7.23 |
| 5 | GND | Wspólna masa | 4.69 |
| 6 | VCC | Zasilanie 3.3 V | 2.15 |

Rzędy półotworów przy X=0 i 17 mm, raster 2.54 mm, od góry VCC → GND → SCLK → MOTION → NCS → SDIO. Pady danego sygnału mają wspólny numer. Kontroler steruje NCS i SCLK, odbiera MOTION na wejściu przerwania i używa jednej dwukierunkowej linii SDIO. Sprawdź funkcje pinów, kontroler i sterownik. Unikaj jednoczesnego zasilania VCC z niezależnych źródeł.

Złącze FPC ma 6 dolnych styków, raster 0.5 mm, uchylną blokadę i taśmę 0.3 mm. Otwórz blokadę, wsuń taśmę prosto do końca i zamknij. Zweryfikuj stronę styków i ciągłość na obu końcach. Kolor usztywnienia nie określa numeracji. Odciąż taśmę i blokadę mechanicznie.

## Wymiary i montaż

![Rysunek modułu](../../docs/images/TB3222-interface.svg)

Wymiary w mm. PCB **17 × 17**, R1, bez elementów **1.0 mm**. Cztery przelotowe Ø1.5 dla M1.4 w (3,3), (14,3), (3,14), (14,14), rozstaw 11 × 11. Nominalny otwór przed wykonaniem półotworu Ø0.9144, obrys miedzi modułu 1.524. Pady płytki bazowej mają osobne wymiary. Całkowita wysokość, kula, dokładna soczewka, odległość robocza, uchwyt i tolerancje wymagają weryfikacji na wzorcu. Niesymetryczny układ odpowiada oryginalnej soczewce. 0.001 mm jest dokładnością zapisu. Przy wymianie sprawdź numer, trzpienie, kierunek, wysokość i wystawanie.

| Trzpień | X | Y | Otwór modułu | Szczelina A, szer. × dł. |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Stosuj płaskie podpory i izolacyjne dystanse. Dobierz długość śrub, sprawdź odstęp końca, nakrętki i podkładki od elementów, padów i optyki. Zapewnij dostęp do blokady, miejsce na zgięcie i odciążenie. W prototypie lutuj przewody do półotworów, mocując je z dala od kuli i soczewki. Przy montażu lutowanym wyrównaj numery, zamocuj dwa przeciwległe rogi, po czym dolutuj resztę. Sprawdź miedź, maskę, spód i podparcie. Zweryfikuj szablon oraz powtórny rozpływ dla zmontowanego modułu.

## Footprinty płytki bazowej i import

| Wariant | KiCad | EasyEDA Professional | Pady elektryczne | NPTH bazy | Wycięcie |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Początek w środku modułu. Otwory mocujące (±5.5, ±5.5). Zalecane Ø1.6 NPTH na płytce bazowej, Ø1.5 w module. Wersje elektryczne mają 12 padów przypisanych do 6 sygnałów. Pad 1 kwadratowy **1.8 × 1.8 mm**, 2–6 podłużne **2.2 × 1.6 mm**, rozszerzenie maski 0.05 mm i warstwa pasty na górze. Wersja mechaniczna M1.4/FPC ma zero padów elektrycznych, użyj osobnego złącza FPC.

- **KiCad 10.0.5.** Dodaj `hardware/kicad/TB3222.pretty` jako **TB3222** oraz [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) dla czterech powiązanych symboli. Pojedynczy `.kicad_mod` umieść w `.pretty`. Fab oznacza obrys i orientację. Courtyard A 20 × 18 mm, B X=±10 i Y=−9 do +9.5. Wycięcia jako zamknięte `Edge.Cuts`.
- **EasyEDA Professional V4.1.93.** Zaimportuj [bibliotekę .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) do lokalnej biblioteki i wyszukaj **TB3222**. Zawiera 4 komponenty, 2 symbole i 4 footprinty. Dostępne są pojedyncze [pliki .efoo w formacie 3.0](../../hardware/easyeda). Pakiet odpowiada [zanonimizowanym źródłom](../../hardware/easyeda/library-source). Do wymiany starszych prostokątnych padów użyj kompletnej biblioteki.

EasyEDA używa mil i osi Y w górę. Generator przelicza współrzędne. Zachowaj początek i skalę. Component Shape pokazuje obrys, Component Marking obszar odniesienia, a regiony frezowania Multi-Layer otwory i wycięcia. Przy montażu odwróconym odbij cały element z przesuniętym otworem. Po zmianie [interface.json](../../hardware/interface.json) [wygeneruj i sprawdź oba formaty](../../tools/generate_footprints.py).

## Soczewka i wycięcia płytki bazowej

![Wycięcia A i B](../../docs/images/TB3222-AB-clearance.svg)

Biały znacznik płytki ma oś linii **8.90 × 7.30**, grubość ok. 0.10, wymiar zewnętrzny ok. 9.00 × 7.40. Środek (8.493, 8.534), przesunięcie (−0.007, +0.034). To odniesienie pozycji. Pole widzenia optyki pozostaje nieokreślone.

**A** dla pierwszych trzech wersji. Trzy oddzielne pionowe niemetalizowane szczeliny L1–L3, minimalny luz promieniowy ok. 0.25 mm. Środek laminatu zachowany, obrys 9.10 × 7.50 omija szczeliny.

**B / LensSlot** łączy trzy zachodzące na siebie obszary w jedno niemetalizowane wycięcie przelotowe, obejmujące trzy trzpienie.

| Obszar | X | Y | Wymiary |
| --- | --- | --- | --- |
| Soczewka | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Górne elementy pasywne | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| Złącze FPC | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Zaokrąglenia R0.5 dla nominalnego frezu Ø1.0. Strefa środkowa powiększona o ok. 0.30 na stronę. Wycięcie FPC wychodzi 0.4 mm poza rzut dolnej krawędzi. Biały nadruk jest 0.30 na zewnątrz, dolny znacznik omija wycięcie. Położenie padów i mocowań pozostaje. Frezowanie dotyczy płytki bazowej. Sprawdź narzędzie, wystawanie trzpieni, wysokość, dostęp do blokady i łuk taśmy.

## Integracja ZMK

Przypnij zweryfikowany commit `zmk-driver-tb3222` w west klawiatury. [Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [sterownik](../../src/paw3222.c) i [binding](../../dts/bindings/pixart,paw3222.yaml) stosują `pixart,paw3222` dla PAW3222LU-TJDU. Dostęp do prywatnych zależności konfiguruj w środowisku kompilacji.

Włącz `CONFIG_ZMK_POINTING` i `CONFIG_PAW3222` z SPI/GPIO/INPUT. Zweryfikuj `spi-max-frequency` na kontrolerze (górna wartość referencyjna upstream 2 MHz). `irq-gpios` dla aktywnego niskiego MOTION. `res-cpi` od 608 do 4826 co 38, 1216 jest kodowalne. Zmierz pobór przed `force-awake`. `power-gpios` służy do opcjonalnego zewnętrznego przełącznika zasilania.

SPI w trybie 3, jeden dwukierunkowy SDIO. W upstream nRF SPIM przypisuje MOSI i MISO do jednego GPIO. Sprawdź przełączanie kierunku i przebiegi, unikaj łączenia niezależnie sterowanych wyjść. Zdarzenia Zephyr podłącz do `zmk,input-listener`. Przekaż wejścia z połówki peryferyjnej do centralnej. Osie konfiguruj procesorami wejścia ZMK. Binding nie udostępnia `invert-x` ani `invert-y`.

Przed publikacją przykładów zapisz model/wersję PCB, MCU, okablowanie, commit ZMK, położenie modułu, parametry, rolę połówki oraz wyniki prób ruchu, kliknięcia, uśpienia/wybudzenia i ponownego połączenia Bluetooth. Dla poboru podaj zasilanie, punkt pomiaru i ustawienia. [Moduły ZMK](https://zmk.dev/docs/features/modules) · [Integracja wskaźnika](https://zmk.dev/docs/hardware-integration/pointing)

## Pochodzenie i weryfikacja

Sterownik Apache-2.0 z [sekigon-gonnoc, commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b) wywodzi się z Zephyr input_paw32xx Google LLC. Zintegrowano moduł i DTS, nagłówek publiczny, komentarze CPI i zależności SPI/GPIO/INPUT. Zachowano logikę rejestrów, inicjalizacji i raportowania ruchu. [NOTICE](../../NOTICE)

**2026-11-05** sprawdzono interfejs, wymiary, odczyt i SVG KiCad, ponowne otwarcie i powiązania EasyEDA, geometrię i zgodność archiwum ze źródłami. Zgodnych było 475 rekordów PCB poza nagłówkiem. Zachowano UUID i symbol sześciu sygnałów. [Kontrola pakietu](../../tools/check_package.py)

Kompilacja dla docelowej klawiatury, komunikacja, pasowanie, wysokość optyczna, śledzenie i pobór oczekują na testy. Publiczny pakiet obejmuje interfejs, sterownik, symbole i footprinty bazowe. Schemat wewnętrzny, trasowanie, produkcyjne PCB, Gerber i wewnętrzny BOM pozostają poza pakietem. [Apache-2.0](../../LICENSE)
