# Módulo de trackball TB3222

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Português (Brasil)** · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Módulo sensor para teclados ZMK com **PixArt PAW3222LU-TJDU**. O repositório disponibiliza documentação de integração, driver Zephyr/ZMK e footprints de PCB para instalar o módulo montado na placa hospedeira.

![Dimensões e interface](../../docs/images/TB3222-interface.svg)

- **Placa:** 17 × 17 mm, cantos R1, espessura de 1.0 mm. Quatro furos Ø1.5 mm para parafusos M1.4, em malha 11 × 11 mm.
- **Alimentação e lógica:** 3.3 V.
- **Conexões:** meios-furos metalizados, FPC de 6 contatos no passo de 0.5 mm ou fios soldados nos meios-furos.
- **Óptica:** furação da lente original. Diâmetro da esfera, referência exata da lente, altura óptica e suporte ainda estão em definição.

## Pinagem e montagem

Vista pelo lado do sensor, com FPC embaixo. Da esquerda para a direita **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**. As duas fileiras laterais vão de cima para baixo na ordem VCC → GND → SCLK → MOTION → NCS → SDIO, passo de 2.54 mm. NCS e MOTION são ativos em nível baixo, e SDIO é bidirecional. O FPC tem contato inferior, trava basculante e aceita cabo de 0.3 mm. Confira orientação e continuidade com a alimentação desligada. Fixe o módulo mecanicamente.

## Bibliotecas e footprints de PCB

A [biblioteca completa do EasyEDA Professional](../../hardware/easyeda/TB3222_Module_Library.elibz2) contém 4 dispositivos, 2 símbolos e 4 footprints associados. Após importar, pesquise **TB3222** na biblioteca local. No KiCad, registre a [biblioteca de símbolos](../../hardware/kicad/TB3222.kicad_sym) e use **TB3222** como nome da biblioteca de footprints.

| Variante | KiCad | EasyEDA Professional | Pads | NPTH | Abertura |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Pad 1 quadrado de 1.8 × 1.8 mm, demais oblongos de 2.2 × 1.6 mm. A variante **A** preserva o centro da placa e adiciona três rasgos para os pinos da lente. **B / LensSlot** une os recortes da lente, dos passivos superiores e do FPC. O dispositivo mecânico M1.4/FPC exige conector separado.

## ZMK e documentação

Fixe um commit revisado no manifesto west como `zmk-driver-tb3222`. Ative SPI, GPIO, INPUT, ZMK Pointing e `CONFIG_PAW3222`. Configure SDIO bidirecional e o encaminhamento de eventos da metade periférica. Exemplos serão publicados após testes em teclados reais.

O [guia técnico](GUIDE.pt-BR.md) reúne pinagem, montagem, importação, recortes A/B, ZMK, origem do driver e validação. Licença [Apache-2.0](../../LICENSE). Créditos em [NOTICE](../../NOTICE).
