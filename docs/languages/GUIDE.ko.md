# TB3222 기술 가이드

[English](GUIDE.en.md) · [简体中文](GUIDE.zh-CN.md) · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · **한국어** · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[프로젝트 README](README.ko.md) · [인터페이스 데이터](../../hardware/interface.json)

## 전기 인터페이스

센서는 **PAW3222LU-TJDU**, 전원과 신호는 **3.3 V**입니다. 키보드와 모듈의 접지를 공통으로 연결합니다. 배선과 FPC 탈착 전에 전원을 끕니다. FPC가 아래인 센서 면에서 왼쪽 위가 원점, X는 오른쪽, Y는 아래입니다. 뒤쪽에서 보면 좌우가 반대입니다. FPC 1~6번은 왼쪽에서 오른쪽 순서입니다.

| 핀 | 신호 | 방향과 기능 | 반홀 중심 Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | 양방향 직렬 데이터 | 14.85 |
| 2 | NCS | 액티브 로우 칩 선택 입력 | 12.31 |
| 3 | MOTION | 액티브 로우 움직임 인터럽트 출력 | 9.77 |
| 4 | SCLK | 직렬 클록 입력 | 7.23 |
| 5 | GND | 공통 접지 | 4.69 |
| 6 | VCC | 3.3 V 전원 | 2.15 |

반홀 열은 X=0과 17 mm, 피치는 2.54 mm입니다. 위에서 VCC → GND → SCLK → MOTION → NCS → SDIO이며 양쪽 동일 신호는 같은 핀 번호입니다. 호스트가 SCLK와 NCS를 구동하고 MOTION을 인터럽트 가능 입력에 연결합니다. SDIO는 단일 양방향 선입니다. 핀 멀티플렉싱과 컨트롤러 및 드라이버 동작을 확인합니다. 별도 전원의 VCC 동시 공급을 피합니다.

FPC는 6핀, 피치 0.5 mm, 하부 접점과 플립 잠금, 케이블 두께 0.3 mm입니다. 잠금쇠를 열고 케이블을 끝까지 똑바로 넣은 뒤 닫습니다. 보강판 색상 대신 접점 방향과 양단 도통을 확인합니다. FPC와 잠금쇠에 하중을 가하지 않습니다.

## 기구 치수와 조립

![모듈 기구 도면](../../docs/images/TB3222-interface.svg)

단위 mm. PCB 외형 **17 × 17**, R1, 부품 제외 두께 **1.0 mm**입니다. M1.4용 Ø1.5 통과 구멍은 (3,3), (14,3), (3,14), (14,14)에 있으며 간격은 11 × 11입니다. 반홀의 원래 공칭 드릴은 Ø0.9144, 모듈 동박 크기는 1.524입니다. 호스트 패드 치수는 별도입니다. 총 높이, 볼 지름, 렌즈 품번, 작동 거리, 브래킷 치수와 공차는 실물로 확인해야 합니다. 비대칭 세 구멍은 정품 렌즈용입니다. 소수점 셋째 자리는 표시 정밀도입니다. 렌즈 교체 시 품번, 기둥, 방향과 높이를 확인합니다.

| 렌즈 기둥 | X | Y | 모듈 구멍 | A 슬롯 폭 × 길이 |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

평평한 지지대와 적절한 절연 스페이서를 사용합니다. 나사 길이와 끝단, 와셔 및 너트가 부품·패드·광학부에 닿는지 확인합니다. PCB가 휘지 않게 조립합니다. FPC 잠금쇠 조작과 굽힘에 필요한 공간, 케이블 장력 완화를 확보합니다. 시제품 전선을 반홀에 납땜할 때 모듈과 전선을 함께 고정하고 볼과 렌즈를 피합니다. 반홀 납땜 시 핀을 맞추고 대각선 두 곳을 먼저 고정합니다. 동박, 솔더 마스크, 후면 간섭 및 구조 지지를 확인합니다. 스텐실과 재리플로 조건은 완성 모듈로 별도 검증합니다.

## 호스트 기판 풋프린트 가져오기

| 변형 | KiCad | EasyEDA Professional | 전기 패드 | 호스트 NPTH | 개구 |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

원점은 모듈 중심입니다. 체결 구멍은 (±5.5, ±5.5), 호스트 권장 Ø1.6 NPTH, 모듈 Ø1.5입니다. 전기 버전은 12개 패드에 6개 신호를 배정합니다. 1번은 **1.8 × 1.8 mm 정사각형**, 2~6번은 **2.2 × 1.6 mm 장원형**. 마스크 확장 0.05 mm 및 앞면 페이스트 층을 포함합니다. M1.4/FPC 기구 버전의 전기 패드는 0개로, FPC는 별도 연결합니다.

- **KiCad 10.0.5.** `hardware/kicad/TB3222.pretty`를 **TB3222**로 등록하고 [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym)을 추가합니다. 심볼 4개에 기본 풋프린트가 지정되어 있습니다. 개별 `.kicad_mod`는 `.pretty`에 넣습니다. Fab는 외형과 방향, Courtyard는 A 20 × 18 mm, B X=±10 및 Y=−9~+9.5입니다. 개구부는 닫힌 `Edge.Cuts`로 처리합니다.
- **EasyEDA Professional V4.1.93.** [전체 .elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2)를 로컬 개인 라이브러리에 가져와 **TB3222**를 검색합니다. 디바이스 4개, 심볼 2개, 연계 풋프린트 4개. [개별 네이티브 3.0 .efoo](../../hardware/easyeda)도 제공됩니다. 패키지는 [익명화 소스](../../hardware/easyeda/library-source)와 일치합니다. 이전 직사각형 패드의 교체에는 전체 라이브러리를 사용합니다.

EasyEDA는 mil 단위와 위로 향하는 Y를 사용합니다. 생성기가 이미 변환하므로 원점과 비율을 유지합니다. Component Shape는 본체, Component Marking은 참조 외곽, Multi-Layer 슬롯은 구멍 및 개구부입니다. 뒤집어 장착하면 편심 개구부까지 전체를 미러링합니다. [interface.json](../../hardware/interface.json)을 변경하면 [생성기](../../tools/generate_footprints.py)로 두 형식을 재생성하고 검토합니다.

## 렌즈 위치와 호스트 기판 개구부

![A/B 개구부](../../docs/images/TB3222-AB-clearance.svg)

원래 흰색 실크 표시의 중심선 치수는 **8.90 × 7.30**, 선폭 약 0.10, 외곽 약 9.00 × 7.40입니다. 중심은 (8.493, 8.534), 모듈 중심 대비 (−0.007, +0.034)입니다. 위치 참조이며 광학 시야는 별도입니다.

**A**는 처음 세 변형에 적용합니다. L1~L3에 비도금 세로 장원 관통 슬롯을 두고 중앙 기판을 남깁니다. 최소 반경 여유 약 0.25 mm, 9.10 × 7.50 실크는 슬롯을 피합니다.

**B / LensSlot**은 겹치는 세 영역을 비도금 관통 개구 하나로 합쳐 렌즈 기둥 세 곳을 포함합니다.

| 영역 | X 범위 | Y 범위 | 공칭 치수 |
| --- | --- | --- | --- |
| 렌즈 | 3.743–13.243 | 4.584–12.484 | 9.50 × 7.90 |
| 상부 수동 부품 | 5.550–11.550 | 2.400–5.400 | 6.0 × 3.0 |
| FPC 커넥터 | 5.501–11.501 | 12.400–17.400 | 6.0 × 5.0 |

전이부 R0.5는 공칭 Ø1.0 공구 기준입니다. 중앙부는 원래 참조선에서 한쪽 약 0.30 mm 확장되고, FPC 개구는 모듈 하단 투영에서 0.4 mm 더 나갑니다. 실크 중심선은 개구 외측 0.30이고 하단 방향 표시는 개구를 피합니다. 패드와 고정 구멍 위치는 유지합니다. 호스트 기판만 가공합니다. 렌즈 돌출량, 높이, 가공 공구, 잠금쇠 접근, 케이블 굽힘 공간을 확인합니다.

## ZMK 통합

키보드 west 매니페스트에 검토된 커밋을 `zmk-driver-tb3222`로 고정합니다. [Zephyr](../../zephyr/module.yml), [CMake](../../CMakeLists.txt), [Kconfig](../../Kconfig), [드라이버](../../src/paw3222.c), [바인딩](../../dts/bindings/pixart,paw3222.yaml)을 사용합니다. PAW3222LU-TJDU용 compatible은 `pixart,paw3222`입니다. 비공개 의존성의 인증은 빌드 환경에서 설정합니다.

`CONFIG_ZMK_POINTING`과 SPI/GPIO/INPUT을 사용하는 `CONFIG_PAW3222`를 활성화합니다. `spi-max-frequency`는 목표 컨트롤러에서 검증합니다. 업스트림 참조 상한은 2 MHz입니다. `irq-gpios`는 액티브 로우 MOTION입니다. `res-cpi`는 608~4826, 간격 38이며 1216은 인코딩 가능합니다. `force-awake`는 소비 전력을 측정한 뒤 사용합니다. `power-gpios`는 호스트의 별도 전원 스위치용입니다.

SPI 모드 3과 양방향 SDIO 한 선을 씁니다. 업스트림 nRF SPIM은 MOSI/MISO를 한 GPIO에 매핑합니다. 독립 출력끼리 바로 연결하지 말고 방향 전환과 파형을 검증합니다. Zephyr 입력을 `zmk,input-listener`에 연결합니다. 분할 키보드 주변 장치에서 중앙으로 입력을 전달합니다. 바인딩에 `invert-x`/`invert-y`가 없으므로 축 변환은 ZMK 입력 프로세서로 처리합니다.

대상 키보드 시험 후 예제를 공개합니다. 키보드/PCB 버전, MCU, 배선, ZMK 커밋, 장착 방향, 드라이버 설정, 분할 역할과 움직임, 클릭, 절전 복귀, Bluetooth 재연결을 기록합니다. 소비 전력에는 전원, 측정 위치와 펌웨어 설정을 표시합니다. [ZMK 모듈](https://zmk.dev/docs/features/modules) · [포인팅 통합](https://zmk.dev/docs/hardware-integration/pointing)

## 드라이버 출처와 검증

Apache-2.0 드라이버는 Google LLC Zephyr input_paw32xx에서 파생된 [sekigon-gonnoc의 df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b)을 기반으로 합니다. 모듈 및 DTS 등록, 공개 헤더, CPI 주석, SPI/GPIO/INPUT 의존성을 정리했습니다. 레지스터, 초기화와 움직임 보고 로직은 업스트림을 유지합니다. [NOTICE](../../NOTICE)

**2026-11-05**에는 인터페이스와 치수, KiCad 읽기/SVG, EasyEDA 라이브러리 재열기 및 연계, 패드·홀·A/B 형상과 패키지 소스 일치를 검토했습니다. 모듈 PCB의 헤더 외 475개 레코드가 일치했고 풋프린트 UUID와 6신호 심볼이 유지됐습니다. [패키지 검사](../../tools/check_package.py)

목표 펌웨어 빌드, 하드웨어 통신, 조립 공차, 광학 높이, 추적과 전력은 검증 대기입니다. 공개 범위는 인터페이스, 드라이버, 심볼과 호스트 풋프린트입니다. 내부 회로도, 배선, 제조 PCB, Gerber와 내부 BOM은 공개하지 않습니다. [Apache-2.0](../../LICENSE)
