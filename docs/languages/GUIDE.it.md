# Guida tecnica del TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · **Italiano** · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[README del progetto](README.it.md) · [Dati d’interfaccia](../../hardware/interface.json)

## Interfaccia elettrica

Sensore **PAW3222LU-TJDU**, alimentazione e logica **3.3 V**. Collegare la massa della tastiera e del modulo. Disalimentare prima di cablare o maneggiare l’FPC. Vista dal lato sensore con FPC verso il basso, origine in alto a sinistra, X a destra e Y verso il basso. La vista opposta è speculare. I contatti FPC sono numerati da 1 a 6 da sinistra.

| Pin | Segnale | Direzione e funzione | Centro Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Dati seriali bidirezionali | 14.85 |
| 2 | NCS | Selezione chip, ingresso attivo basso | 12.31 |
| 3 | MOTION | Uscita interrupt movimento, attiva bassa | 9.77 |
| 4 | SCLK | Ingresso clock seriale | 7.23 |
| 5 | GND | Massa comune | 4.69 |
| 6 | VCC | Alimentazione 3.3 V | 2.15 |

Colonne a X=0 e 17 mm, passo 2.54, dall’alto VCC → GND → SCLK → MOTION → NCS → SDIO. I contatti omonimi condividono il numero. Il controller pilota NCS e SCLK e legge MOTION su un ingresso di interrupt. SDIO usa un singolo filo bidirezionale. Verificare multiplexing, controller e driver; evitare alimentazioni VCC indipendenti simultanee.

FPC 6 contatti, passo 0.5 mm, contatti inferiori, fermo a ribalta, cavo da 0.3 mm. Aprire il fermo, inserire dritto fino in fondo e richiudere. Verificare i contatti e continuità su entrambe le estremità. Il colore del rinforzo non indica la piedinatura. Cavo e fermo vanno lasciati liberi da carichi meccanici.

## Dimensioni e montaggio

![Disegno del modulo](../../docs/images/TB3222-interface.svg)

Quote in mm. PCB **17 × 17**, R1, spessore **1.0 mm** senza componenti. Quattro fori Ø1.5 per M1.4 a (3,3), (14,3), (3,14), (14,14), interasse 11 × 11. Preforo nominale dei semifori Ø0.9144, rame modulo 1.524. Le piazzole ospiti hanno altre quote. Altezza totale, sfera, lente esatta, distanza di lavoro e staffa da verificare con pezzi reali. Il disegno asimmetrico corrisponde alla lente originale, 0.001 mm è la precisione di visualizzazione. Per una lente diversa verificare codice, perni, orientamento, sporgenza e altezza.

| Perno | X | Y | Foro modulo | Asola A, larghezza × lunghezza |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Usare appoggi piani e distanziali isolanti. Scegliere lunghezze e verificare che punte, dadi e rondelle lascino liberi piazzole, componenti e ottica. Prevedere spazio per fermo e curvatura FPC. Per prototipi saldare i fili ai semifori con scarico della trazione e percorso lontano da sfera e lente. Allineare i pin in saldatura, fissare due angoli opposti e completare le giunzioni. Controllare rame, maschera, spazio sotto il modulo e supporto. Qualificare stencil e eventuale rifusione aggiuntiva.

## Impronte e importazione delle librerie

| Variante | KiCad | EasyEDA Professional | Piazzole elettriche | NPTH ospite | Apertura |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Origine al centro del modulo, fori (±5.5, ±5.5). Ø1.6 NPTH consigliati sulla scheda ospite, fori modulo Ø1.5. Le versioni elettriche mappano 12 piazzole su 6 segnali. Pin 1 quadrato **1.8 × 1.8 mm**, 2–6 oblunghi **2.2 × 1.6 mm**. Espansione maschera 0.05 mm e strato pasta anteriore. M1.4/FPC meccanica con zero piazzole elettriche e connettore FPC separato.

- **KiCad 10.0.5.** Aggiungere `hardware/kicad/TB3222.pretty` con nome **TB3222** e [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) per quattro simboli associati. Un `.kicad_mod` isolato va in una cartella `.pretty`. Fab indica corpo e orientamento. Courtyard A 20 × 18 mm, B X=±10, Y=−9 a +9.5. Usare `Edge.Cuts` chiusi.
- **EasyEDA Professional V4.1.93.** Importare [la libreria .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) in locale, cercare **TB3222**. Quattro dispositivi, due simboli e quattro impronte. I [.efoo nativi 3.0](../../hardware/easyeda) sono disponibili singolarmente. Il pacchetto corrisponde alle [sorgenti anonimizzate](../../hardware/easyeda/library-source). Per sostituire le vecchie piazzole rettangolari usare la libreria completa.

EasyEDA usa mil e asse Y verso l’alto. Il generatore converte le coordinate. Mantenere origine e scala. Component Shape mostra il corpo, Component Marking il riferimento, Multi-Layer gli scassi e i fori. Se si monta rovesciato, specchiare anche lo scasso decentrato. Dopo aver cambiato [interface.json](../../hardware/interface.json), [rigenerare e verificare entrambi i formati](../../tools/generate_footprints.py).

## Lente e scassi della scheda ospite

![Scassi A e B](../../docs/images/TB3222-AB-clearance.svg)

Riferimento serigrafico bianco del modulo con linea mediana **8.90 × 7.30**, spessore circa 0.10, esterno circa 9.00 × 7.40. Centro (8.493, 8.534), scarto dal centro del modulo (−0.007, +0.034). Indica la posizione. Il campo ottico non è specificato.

**A** riguarda le prime tre varianti. Tre asole passanti oblunghe verticali non metallizzate, gioco radiale minimo circa 0.25 mm. Il substrato centrale rimane, serigrafia 9.10 × 7.50 interrotta presso asole.

**B / LensSlot** unisce tre zone sovrapposte in un’apertura passante non metallizzata che libera i tre perni.

| Zona | X | Y | Dimensioni |
| --- | --- | --- | --- |
| Lente | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Passivi superiori | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| Connettore FPC | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Raccordi R0.5 con utensile nominale Ø1.0. Il centro cresce di circa 0.30 mm per lato, l’apertura FPC supera di 0.4 mm la proiezione del bordo inferiore. Serigrafia bianca a 0.30 all’esterno, riferimento inferiore fuori dal taglio. Fori e piazzole restano in posizione. Lavorare la scheda ospite. Verificare utensile, sporgenza dei perni, altezza, accesso al fermo e curvatura cavo.

## Integrazione ZMK

Nel manifesto west della tastiera fissare un commit verificato di `zmk-driver-tb3222`. [Modulo Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [driver](../../src/paw3222.c) e [binding](../../dts/bindings/pixart,paw3222.yaml) definiscono `pixart,paw3222` per PAW3222LU-TJDU. Configurare le credenziali delle dipendenze private nell’ambiente di build.

Attivare `CONFIG_ZMK_POINTING` e `CONFIG_PAW3222` con SPI/GPIO/INPUT. Verificare `spi-max-frequency` sul controller (riferimento upstream fino a 2 MHz). `irq-gpios` per MOTION attivo basso. `res-cpi` da 608 a 4826 con passo 38, 1216 codificabile. Misurare l’effetto di `force-awake`. `power-gpios` serve a un interruttore di alimentazione opzionale sulla scheda ospite.

SPI modo 3, una linea SDIO bidirezionale. nRF SPIM upstream associa MOSI e MISO allo stesso GPIO. Verificare direzione e forme d’onda prima di cablare, evitando di unire uscite indipendenti. Connettere gli eventi Zephyr a `zmk,input-listener`. Se il sensore è sulla metà periferica, inoltrare gli eventi e gestirli sul lato centrale. Trasformare gli assi con i processori di input ZMK. Il binding non contiene `invert-x` / `invert-y`.

Prima degli esempi, documentare tastiera/PCB, MCU, cablaggio, commit ZMK, orientamento, driver, ruolo nello split, movimento, click, risveglio e riconnessione Bluetooth. Per misure di consumo indicare alimentazione, punto di misura e firmware. [Moduli ZMK](https://zmk.dev/docs/features/modules) · [Integrazione pointing](https://zmk.dev/docs/hardware-integration/pointing)

## Provenienza e convalida

Driver Apache-2.0 da [sekigon-gonnoc, commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), derivato da Zephyr input_paw32xx di Google LLC. Sono stati adattati registrazione modulo/DTS, header pubblico, commenti CPI e dipendenze SPI/GPIO/INPUT. Logica di registri, inizializzazione e movimento mantenuta. [NOTICE](../../NOTICE)

Revisione del **2026-11-05** per interfaccia e quote, apertura KiCad e SVG, rilettura e associazioni EasyEDA, pad e fori A/B, coerenza archivio e sorgenti. I 475 record non di intestazione del PCB modulo coincidevano. Conservati UUID e simbolo a 6 segnali. [Verifica del pacchetto](../../tools/check_package.py)

Restano da verificare build per la tastiera, comunicazione, accoppiamento, altezza ottica, tracking e consumi. Il pacchetto pubblico offre interfaccia, driver, simboli e impronte ospiti. Schema, sbroglio, PCB di produzione, Gerber e BOM interni restano esclusi. [Apache-2.0](../../LICENSE)
