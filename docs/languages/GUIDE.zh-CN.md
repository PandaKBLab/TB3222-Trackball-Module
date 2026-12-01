# TB3222 技术指南

[English](GUIDE.en.md) · **简体中文** · [日本語](GUIDE.ja.md) · [Deutsch](GUIDE.de.md) · [Français](GUIDE.fr.md) · [Español](GUIDE.es.md) · [Português (Brasil)](GUIDE.pt-BR.md) · [한국어](GUIDE.ko.md) · [Italiano](GUIDE.it.md) · [Русский](GUIDE.ru.md) · [Polski](GUIDE.pl.md)

[项目 README](../../README.zh-CN.md) · [对外接口参数](../../hardware/interface.json) · [原分篇资料](../../docs/interface.md)

## 接口与引脚

TB3222 搭载 **PixArt PAW3222LU-TJDU**。供电和信号电平均为 **3.3 V**。键盘与模块共地，接线、插拔 FPC 前断电。

从传感器面观察，FPC 在下。板图坐标原点在左上角，X 向右，Y 向下。从背面观察时左右关系镜像。此视图中 FPC 焊盘从左到右为 1～6。

| 引脚 | 信号 | 方向与功能 | 半孔中心 Y / mm |
| --- | --- | --- | ---: |
| 1 | SDIO | 双向串行数据 | 14.85 |
| 2 | NCS | 低有效片选输入 | 12.31 |
| 3 | MOTION | 低有效运动中断输出 | 9.77 |
| 4 | SCLK | 串行时钟输入 | 7.23 |
| 5 | GND | 电源和信号参考地 | 4.69 |
| 6 | VCC | 3.3 V 供电 | 2.15 |

两列半孔位于 X=0、17 mm，节距 2.54 mm，从上到下为 VCC → GND → SCLK → MOTION → NCS → SDIO。同名焊盘共用逻辑脚号。主控驱动 SCLK、NCS，MOTION 接支持中断的输入，SDIO 使用一根双向线。核对控制器、引脚复用和驱动兼容性。通常选一种连接方式，避免独立电源同时给 VCC 供电。

FPC 为 6P，0.5 mm 节距，下接触翻盖锁扣，适用 0.3 mm 排线。开锁后将排线平直插到底再锁定，核对两端接触方向和导通关系。排线及锁扣不可承受固定力。

## 机械尺寸与安装

![模块机械和接口图](../../docs/images/TB3222-interface.svg)

尺寸单位为 mm。PCB 外形 **17 × 17**、角 R1、裸板厚 **1.0 mm**。四个 Ø1.5 M1.4 螺丝间隙孔中心为 (3,3)、(14,3)、(3,14)、(14,14)，孔距 11 × 11。模块半孔名义原钻径 Ø0.9144，模块铜盘外包 1.524。宿主板焊盘尺寸单独定义。总体高度、球径、透镜具体料号、光学工作距离和支架尺寸尚未确定。当前尺寸为名义值，需实物确认公差和配合。

三孔按 PAW3222LU-TJDU 原版配套透镜定位柱设计，显示坐标取至 0.001 mm。更换透镜时核对料号、柱位、方向、突出量和高度。

| 孔 | 中心 X | 中心 Y | 模块孔径 | A 款宿主板槽宽 × 长 |
| --- | ---: | ---: | ---: | ---: |
| L1 | 4.993 | 11.226 | Ø1.45 | 2.0 × 2.4 |
| L2 | 11.978 | 11.226 | Ø2.00 | 2.5 × 2.9 |
| L3 | 11.978 | 5.816 | Ø1.45 | 2.0 × 2.4 |

- **M1.4 螺丝。** 通过四角间隙孔固定支架或垫柱，使用平整绝缘支撑。按堆叠厚度选螺丝，检查尾端、螺母和垫片与器件、焊盘及光学区的间隙，避免压弯 PCB。
- **FPC。** 独立固定模块，留出开锁扣和排线弯曲的空间并做应力释放。
- **半孔焊接。** 对齐外形和脚号，先固定对角焊点。检查背面间隙、阻焊和结构支撑，按实际工艺审查钢网及成品模块二次回流条件。
- **半孔引线。** 可用于样机。固定模块与线束，避开球和透镜。

## 宿主板 PCB 封装与器件库

![四种 PCB 封装](../../docs/images/TB3222-cad-variants.svg)

| 版本 | KiCad | 嘉立创 EDA 专业版 | 电气焊盘数 | 宿主板 NPTH | 开槽 |
| --- | --- | --- | ---: | ---: | --- |
| Castellated | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_17x17mm.efoo) | 12 | 0 | A |
| Castellated + M1.4 | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) | 12 | 4 × Ø1.6 | A |
| M1.4 / FPC | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_M1p4_17x17mm.efoo) | 0 | 4 × Ø1.6 | A |
| LensSlot | [.kicad_mod](../../hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [.efoo](../../hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) | 12 | 4 × Ø1.6 | B |

封装以模块中心为原点。四个宿主板固定孔位于 (±5.5, ±5.5)，建议孔径 Ø1.6，模块本体孔径 Ø1.5。电气版为 12 焊盘、6 个逻辑信号，共用 FPC 编号。1 号脚 **1.8 × 1.8 mm 方形**，2～6 号脚 **2.2 × 1.6 mm 长圆形**，阻焊扩展 0.05 mm，有正面锡膏层。机械 M1.4/FPC 版有 0 个电气焊盘，使用独立 FPC 连接器。

- **KiCad。** 将 `hardware/kicad/TB3222.pretty` 注册为 **TB3222**，并添加 [TB3222.kicad_sym](../../hardware/kicad/TB3222.kicad_sym)，可使用 4 个有关联封装的符号。单独下载的 `.kicad_mod` 放入 `.pretty` 文件夹。验证环境为 KiCad 10.0.5。Fab 层标示外形和方向，A 款 Courtyard 20 × 18 mm，B 款范围 X=±10、Y=−9～+9.5。用闭合 `Edge.Cuts` 表达开槽。
- **嘉立创 EDA 专业版。** 导入 [TB3222_Module_Library.elibz2](../../hardware/easyeda/TB3222_Module_Library.elibz2) 到本地自用库，搜索 **TB3222**。含 4 个器件、2 个符号和 4 个关联封装，已用 V4.1.93 验证。[hardware/easyeda](../../hardware/easyeda) 另有原生 3.0 `.efoo`，[已去除身份信息的源码](../../hardware/easyeda/library-source)与导入包一致。旧矩形焊盘版优先替换为完整库。

嘉立创 EDA 原生坐标用 mil、Y 向上，生成器已完成换算。保留原点和比例。Component Shape 为本体，Component Marking 为参考边界，孔和开窗用 Multi-Layer 挖槽区域。本体轮廓用于参考。翻面安装时整体镜像器件和偏置的开口。修改 [interface.json](../../hardware/interface.json) 后，运行 [generate_footprints.py](../../tools/generate_footprints.py) 并复核两个格式。

## 透镜位置与宿主板开槽

![A/B 款开槽](../../docs/images/TB3222-AB-clearance.svg)

原模组板顶层白色丝印中心线为 **8.90 × 7.30**，线宽约 0.10，外缘约 9.00 × 7.40。中心坐标 (8.493, 8.534)，相对模块中心 (−0.007, +0.034)。它用于表明位置，光学视场尚未定义。

**A 款**用于前三种安装版本，中央保留基材。L1～L3 为三个独立竖向长圆非金属化贯穿槽，最小径向余量约 0.25 mm。9.10 × 7.50 参考丝印在槽口断开。

**B 款 LensSlot** 将三个重叠区域合为一个非金属化贯穿开口，透镜脚已被开口覆盖。

| 区域 | X 范围 | Y 范围 | 名义尺寸 |
| --- | --- | --- | --- |
| 中部透镜 | 3.743～13.243 | 4.584～12.484 | 9.50 × 7.90 |
| 顶部阻容避让 | 5.550～11.550 | 2.400～5.400 | 6.0 × 3.0 |
| FPC 座避让 | 5.501～11.501 | 12.400～17.400 | 6.0 × 5.0 |

转角 **R0.5**，对应名义 Ø1.0 铣刀。中部比原丝印中心线每边多约 0.30；FPC 区超出模块下边投影 0.4 mm。白色丝印中心线位于槽外 0.30，方向线避开开口。宿主板固定孔和焊盘位置保留。按实物和板厂条件核对透镜柱突出量、装配高度、铣刀、锁扣操作和排线弯曲空间。槽均加工在宿主板上。

## ZMK 接入

在键盘自己的 west 清单中，以 `zmk-driver-tb3222` 添加并固定已审核提交。[Zephyr 模块](../../zephyr/module.yml)、[CMake](../../CMakeLists.txt)、[Kconfig](../../Kconfig) 接入[驱动](../../src/paw3222.c)和[设备树绑定](../../dts/bindings/pixart,paw3222.yaml)。`pixart,paw3222` 沿用上游名称，本模块实际型号 PAW3222LU-TJDU。私有依赖须在构建环境配置访问权限，令牌勿进清单。

| 配置 | 用途 |
| --- | --- |
| `CONFIG_ZMK_POINTING` | 启用指针功能 |
| `CONFIG_PAW3222` | 启用驱动，依赖 SPI、GPIO、INPUT |
| `spi-max-frequency` | 按实际控制器验证；上游参考上限 2 MHz |
| `irq-gpios` | 低有效 MOTION，核对输入及上下拉 |
| `res-cpi` | 608～4826，步进 38；1216 为可编码值 |
| `force-awake` | 强制唤醒，先测功耗 |
| `power-gpios` | 宿主板外加可选电源开关，非模块信号 |

SPI 模式 3，使用单根双向 SDIO。上游 nRF SPIM 将 MOSI/MISO 映射到同一 GPIO，接线前核对控制器行为、方向切换和波形，避免把独立推挽输出直接相连。Zephyr 输入接 `zmk,input-listener`。分体从机传感器需要 input split 转发和主机处理。轴向变换通过 ZMK input processor 完成，绑定无 `invert-x`、`invert-y`。

键盘示例、引脚表和固件将在实测后发布。记录型号/PCB 版、主控、接线、ZMK 提交、方向、参数、分体角色以及运动、点击、睡眠唤醒和蓝牙重连。功耗记录注明供电、测量位置和固件设置。[外部模块](https://zmk.dev/docs/features/modules) · [模块创建](https://zmk.dev/docs/development/module-creation) · [指针集成](https://zmk.dev/docs/hardware-integration/pointing)

## 来源与验证

驱动源自 [sekigon-gonnoc/zmk-driver-paw3222 的 df65288](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b)，基于 Google LLC 的 Zephyr input_paw32xx，采用 Apache-2.0。本库注册模块及 DTS 路径，调整头文件和 CPI 注释，声明 SPI/GPIO/INPUT 依赖并避免循环。寄存器、初始化和运动上报逻辑延续上游。来源见 [NOTICE](../../NOTICE)。

**2026-11-05** 检查覆盖电气及尺寸资料、KiCad 原生解析/SVG、嘉立创 EDA 库回读及关联、焊盘与固定孔、A/B 开槽和归档内容。模块 PCB 的 475 条非文档头记录一致，保留封装 UUID 和六信号符号。[检查脚本](../../tools/check_package.py)验证格式、链接、规格及发布范围。

目标固件编译、实物通信、结构配合、光学高度、跟踪与功耗仍待验证。公开内容为接口、驱动、符号及宿主板 PCB 封装。内部原理图、走线、生产文件、Gerber 和内部 BOM 属于未发布设计。公开软件、原创资料及 CAD 库采用 [Apache-2.0](../../LICENSE)。
