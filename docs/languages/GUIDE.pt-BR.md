# Guia técnico do TB3222

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · **Português (Brasil)** · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[README do projeto](README.pt-BR.md) · [Dados de interface](../../hardware/interface.json)

## Interface elétrica

**PAW3222LU-TJDU**, alimentação e lógica de **3.3 V**. Use terra comum com o teclado. Desligue antes de conectar fios ou manusear o FPC. Vista do lado do sensor com FPC embaixo, origem no canto superior esquerdo, X à direita e Y para baixo. A vista traseira é espelhada. No FPC, pinos 1 a 6 da esquerda para a direita.

| Pino | Sinal | Sentido e função | Centro Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | Dados seriais bidirecionais | 14.85 |
| 2 | NCS | Seleção do chip, entrada ativa em nível baixo | 12.31 |
| 3 | MOTION | Interrupção de movimento, saída ativa em nível baixo | 9.77 |
| 4 | SCLK | Entrada de clock serial | 7.23 |
| 5 | GND | Terra comum | 4.69 |
| 6 | VCC | Alimentação 3.3 V | 2.15 |

Fileiras em X=0 e 17 mm, passo 2.54, ordem descendente VCC → GND → SCLK → MOTION → NCS → SDIO. Os pads do mesmo sinal compartilham o número. O controlador aciona NCS e SCLK, recebe MOTION numa entrada de interrupção e usa um único SDIO bidirecional. Verifique o multiplexamento e o driver. Evite fontes VCC independentes ao mesmo tempo.

FPC de 6 contatos, passo 0.5 mm, contato inferior, trava basculante, cabo de 0.3 mm. Abra a trava, insira o cabo reto até o fim e feche. Confira contatos e continuidade das duas pontas. A cor do reforço do cabo não define a pinagem. Retire a carga mecânica do cabo e da trava.

## Dimensões e montagem

![Desenho mecânico](../../docs/images/TB3222-interface.svg)

Dimensões em mm. PCB **17 × 17**, cantos R1, placa nua de **1.0 mm**. Quatro furos passantes Ø1.5 para M1.4 nos centros (3,3), (14,3), (3,14), (14,14), malha 11 × 11. Furo nominal dos meios-furos antes do corte Ø0.9144, dimensão do cobre no módulo 1.524. A placa hospedeira tem pads próprios. Altura total, esfera, modelo exato de lente, distância de trabalho e suporte seguem em definição. O padrão assimétrico corresponde à lente original. 0.001 mm é precisão de apresentação. Confira tolerâncias, encaixe e, para outra lente, referência, posição dos pinos e altura.

| Pino da lente | X | Y | Furo do módulo | Rasgo A, largura × comprimento |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

Use apoios planos ou espaçadores isolantes. Dimensione os parafusos conforme o conjunto, mantendo arruelas, porcas e pontas longe de componentes, pads e óptica. Reserve espaço para trava e curvatura do FPC. Alivie a tração dos fios e fixe o módulo longe da esfera e da lente. Para soldar os meios-furos, alinhe a pinagem, fixe cantos opostos e solde os demais pads. Verifique cobre, máscara, folga inferior e suporte. Qualifique estêncil e refluxo adicional com o módulo montado.

## Footprints e importação de biblioteca

| Variante | KiCad | EasyEDA Professional | Pads elétricos | NPTH hospedeiro | Abertura |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

Origem no centro, furos em (±5.5, ±5.5). Recomenda-se Ø1.6 NPTH na placa hospedeira, enquanto o módulo usa Ø1.5. Versões elétricas: 12 pads para 6 sinais. Pino 1 quadrado **1.8 × 1.8 mm**, 2–6 oblongos **2.2 × 1.6 mm**. Expansão de máscara 0.05 mm e pasta na face superior. Variante mecânica M1.4/FPC sem pads elétricos, com conexão FPC separada.

- **KiCad 10.0.5.** Cadastre `hardware/kicad/TB3222.pretty` como **TB3222** e [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym) para quatro símbolos vinculados. Um `.kicad_mod` avulso fica numa pasta `.pretty`. Fab mostra corpo e orientação. Courtyard A 20 × 18 mm, B X=±10 e Y=−9 a +9.5. Use contornos fechados no `Edge.Cuts`.
- **EasyEDA Professional V4.1.93.** Importe a [biblioteca .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) para a biblioteca local e pesquise **TB3222**. Inclui 4 dispositivos, 2 símbolos e 4 footprints. [Arquivos .efoo nativos 3.0](../../hardware/easyeda) podem ser importados individualmente. O pacote corresponde às [fontes anonimizadas](../../hardware/easyeda/library-source). Use o pacote completo para substituir a versão antiga de pads retangulares.

EasyEDA usa mil e eixo Y para cima. O gerador já faz a conversão. Preserve origem e escala. Component Shape mostra o corpo, Component Marking a referência, e regiões de rasgo Multi-Layer os furos e recortes. Em montagem invertida, espelhe também a abertura deslocada. Ao alterar [interface.json](../../hardware/interface.json), [gere novamente](../../tools/generate_footprints.py) e confira ambos os formatos.

## Lente e recortes na placa hospedeira

![Recortes A e B](../../docs/images/TB3222-AB-clearance.svg)

Marcação branca original com linha central **8.90 × 7.30**, traço de aproximadamente 0.10 e dimensões externas 9.00 × 7.40. Centro (8.493, 8.534), relativo (−0.007, +0.034). É uma referência de posição. O campo óptico ainda não está especificado.

**A** nas três primeiras variantes. Três rasgos oblongos verticais não metalizados em L1–L3, folga radial mínima aproximada de 0.25 mm. O centro da placa é preservado, com serigrafia 9.10 × 7.50 interrompida junto aos rasgos.

**B / LensSlot** resulta da união de três áreas sobrepostas em uma abertura passante não metalizada. Inclui todos os pinos da lente.

| Área | X | Y | Dimensões |
| --- | --- | --- | --- |
| Lente | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| Passivos superiores | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| Conector FPC | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

Junções R0.5 para fresa nominal Ø1.0. Área central amplia cerca de 0.30 por lado. O recorte FPC avança 0.4 mm além da projeção inferior do módulo. Serigrafia branca a 0.30 da abertura, marca inferior livre. Posições dos pads e dos furos preservadas. Usine na placa hospedeira. Confira fresa, protrusão dos pinos, altura, abertura da trava e curvatura da fita.

## Integração ZMK

No west do teclado, fixe um commit revisado de `zmk-driver-tb3222`. [Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt) e [Kconfig](../../Kconfig) registram o [driver](../../src/paw3222.c) e o [binding](../../dts/bindings/pixart,paw3222.yaml) `pixart,paw3222`. Sensor PAW3222LU-TJDU. Faça a autenticação de dependências privadas no ambiente de build.

Ative `CONFIG_ZMK_POINTING` e `CONFIG_PAW3222` com SPI/GPIO/INPUT. Verifique `spi-max-frequency` no controlador (referência upstream de até 2 MHz). `irq-gpios` recebe MOTION ativo em nível baixo. `res-cpi` de 608 a 4826 em passos de 38, com 1216 configurável. Meça o impacto de `force-awake`. `power-gpios` é opcional para alimentação com chave na placa hospedeira.

SPI modo 3 e SDIO bidirecional único. A referência upstream nRF SPIM atribui MOSI e MISO ao mesmo GPIO. Confirme troca de direção e forma de onda, sem unir saídas independentes. Conecte eventos Zephyr a `zmk,input-listener`. Em teclados divididos, encaminhe os eventos da metade periférica ao lado central. Use processadores de entrada do ZMK para eixos. O binding não inclui `invert-x` ou `invert-y`.

Antes de publicar exemplos, registre teclado/PCB, MCU, ligação, commit ZMK, orientação, parâmetros, papel no split, movimento, clique, suspensão/retorno e reconexão Bluetooth. Para consumo, registre alimentação, ponto de medição e firmware. [Módulos ZMK](https://zmk.dev/docs/features/modules) · [Integração de apontadores](https://zmk.dev/docs/hardware-integration/pointing)

## Origem e verificação

Driver Apache-2.0 de [sekigon-gonnoc, commit df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b), derivado de Zephyr input_paw32xx da Google LLC. Integração de módulo e DTS, cabeçalho público, comentários de CPI e dependências SPI/GPIO/INPUT, com lógica de registros, inicialização e movimento preservada. [NOTICE](../../NOTICE)

A revisão de **2026-11-05** verificou interface, dimensões, leitura e SVG no KiCad, reabertura e vínculos EasyEDA, geometria e coincidência dos arquivos de biblioteca com as fontes. Os 475 registros da PCB do módulo fora do cabeçalho permaneceram idênticos. UUIDs e símbolo de seis sinais foram mantidos. [Verificação do pacote](../../tools/check_package.py)

Compilação para teclado alvo, comunicação física, encaixe, altura óptica, rastreamento e consumo aguardam testes. O pacote público contém driver, interfaces, símbolos e footprints para placa hospedeira. Esquema, roteamento, PCB de produção, Gerber e BOM internos seguem fora do pacote. [Apache-2.0](../../LICENSE)
