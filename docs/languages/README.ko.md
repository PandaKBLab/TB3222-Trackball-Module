# TB3222 트랙볼 모듈

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · **한국어** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

**PixArt PAW3222LU-TJDU**를 탑재한 ZMK 키보드용 트랙볼 센서 모듈입니다. 이 저장소는 완성 모듈의 통합 문서, Zephyr/ZMK 드라이버, 호스트 기판용 PCB 풋프린트를 제공합니다.

![모듈 치수와 인터페이스](../../docs/images/TB3222-interface.svg)

- PCB는 17 × 17 mm, 모서리 R1, 두께 1.0 mm입니다. M1.4 나사 통과 구멍 4개는 Ø1.5 mm이며 11 × 11 mm 간격입니다.
- 전원과 로직은 모두 3.3 V입니다.
- 양쪽 캐스텔레이션 패드, 6핀 0.5 mm 피치 FPC 또는 캐스텔레이션에 납땜한 전선으로 연결합니다.
- 센서 정품 렌즈의 장착 구멍을 사용합니다. 볼 지름, 정확한 렌즈 품번, 광학 작동 높이와 브래킷 치수는 확정 전입니다.

## 연결과 장착

FPC를 아래로 두고 센서 면을 보면 왼쪽부터 **1 SDIO, 2 NCS, 3 MOTION, 4 SCLK, 5 GND, 6 VCC**입니다. 양쪽 반홀은 위에서 아래로 VCC → GND → SCLK → MOTION → NCS → SDIO이며 피치는 2.54 mm입니다. NCS와 MOTION은 액티브 로우이고 SDIO는 양방향입니다. 하부 접점 FPC는 두께 0.3 mm 케이블용입니다. 전원을 끈 뒤 접점 방향과 연속성을 확인합니다. 모듈은 나사나 브래킷으로 고정합니다.

## 심볼, 디바이스 및 PCB 풋프린트

[EasyEDA Professional 전체 디바이스 라이브러리](../../hardware/easyeda/TB3222_Module_Library.elibz2)에는 디바이스 4개, 심볼 2개, 연결된 풋프린트 4개가 있습니다. 가져온 뒤 로컬 라이브러리에서 **TB3222**를 검색합니다. KiCad는 [심볼 라이브러리](../../hardware/kicad/TB3222.kicad_sym)와 **TB3222** 풋프린트 라이브러리를 등록합니다.

| 변형 | KiCad | EasyEDA Professional | 패드 | NPTH | 개구부 |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

1번 패드는 1.8 × 1.8 mm 정사각형, 나머지는 2.2 × 1.6 mm 장원형입니다. **A**는 호스트 기판 중앙을 유지하고 렌즈 기둥용 슬롯 3개를 씁니다. **B / LensSlot**은 렌즈, 상부 수동 부품, FPC 공간을 개구부 하나로 연결합니다. 기구 전용 M1.4/FPC는 별도 FPC 커넥터를 사용합니다.

## ZMK와 문서

검토한 커밋을 west 매니페스트에 `zmk-driver-tb3222`로 고정합니다. SPI, GPIO, INPUT, ZMK 포인팅 및 `CONFIG_PAW3222`를 활성화합니다. 양방향 SDIO를 구성합니다. 분할 키보드의 주변 장치 쪽 모듈은 입력 이벤트 전달이 필요합니다. 예제는 실제 키보드 시험 이후에 공개합니다.

[기술 가이드](GUIDE.ko.md)에서 핀 배치, 기구 치수, 라이브러리, A/B 가공, ZMK, 드라이버 출처와 검증 상태를 확인할 수 있습니다. [Apache-2.0](../../LICENSE) · [NOTICE](../../NOTICE)
