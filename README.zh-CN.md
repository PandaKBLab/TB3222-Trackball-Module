# TB3222 轨迹球模块

[English](README.md) · **简体中文** · [日本語](README.ja.md) · [Deutsch](docs/languages/README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

用于 ZMK 键盘的轨迹球传感器模块，传感器具体型号为 **PixArt PAW3222LU-TJDU**。

本库提供成品模块的使用资料、ZMK 驱动和宿主板封装。**模块按整体器件接入**。内部原理图、布线、生产 PCB、Gerber 和内部物料表不在本库发布范围内。

![模块接口与机械尺寸](docs/images/TB3222-interface.svg)

| 项目 | 规格 |
| --- | --- |
| 模块外形 | 17 × 17 mm，外角 R1 |
| PCB 板厚 | **1.0 mm**，不代表组装后总高度 |
| 供电 / 信号电平 | **3.3 V / 3.3 V**；不要接 5 V |
| 对外信号 | VCC、GND、SCLK、MOTION、NCS、SDIO |
| 通信 | SCLK + SDIO + NCS，单根双向 SDIO；MOTION 为低有效运动中断 |
| 固定孔 | 四个 Ø1.5 mm 通孔，用于 **M1.4 螺丝**；孔距 11 × 11 mm |
| 连接方式 | 两侧半孔焊接、6P / 0.5 mm FPC，或从半孔引线 |
| 透镜安装孔 | 按 **PAW3222LU-TJDU 原版配套透镜**孔位设计；见机械尺寸图 |

球径、镜片具体料号、光学工作高度和支架尺寸尚未定版。本库的 PCB 安装尺寸不能替代完整轨迹球结构设计。

## 引脚与接入

从传感器面观察，FPC 座在下方，FPC 信号焊盘从左向右：**1 SDIO、2 NCS、3 MOTION、4 SCLK、5 GND、6 VCC**。

左右两侧半孔都从上到下排列为 **VCC → GND → SCLK → MOTION → NCS → SDIO**，节距 2.54 mm。FPC 为下接触、翻盖锁扣式，适用排线厚度 0.3 mm；请核对接触面和两端导通，不要凭加强片颜色推断线序。

螺丝或支架承担机械固定，FPC 和导线不承担球体荷载。半孔焊接需核对方向、模块背面及透镜定位柱避让，并确认成品模块适用的焊接工艺。插拔排线前请断电。

ZMK 接入时，在键盘配置的 west 依赖中固定本库提交，启用 SPI、GPIO、input、ZMK pointing 和 `CONFIG_PAW3222`，再按实际键盘配置总线、双向 SDIO、MOTION 与 input listener。分体从机上的模块还需要输入事件转发。具体接入配置待实测后发布。

## 使用资料

[简体中文技术指南](docs/languages/GUIDE.zh-CN.md)汇总接口与引脚、机械尺寸、KiCad 和嘉立创 EDA 导入、A/B 开槽、ZMK 驱动、来源及验证状态。

原专题页仍可直接查看：[接口](docs/interface.md) · [机械尺寸与安装](docs/mechanical-and-installation.md) · [器件库](hardware/README.md) · [ZMK](docs/zmk.md) · [驱动来源](docs/driver-provenance.md) · [验证](docs/validation.md)。

**当前不发布键盘示例代码或示例固件。后续只加入真实键盘测试过的接入配置。** 驱动已作为本库的 Zephyr/ZMK 模块整理，实物通信、方向、睡眠和功耗仍需在目标键盘上测试。

## 器件库与封装下载

优先下载[嘉立创EDA 完整器件库](hardware/easyeda/TB3222_Module_Library.elibz2)，其中已关联 **4 个器件、2 个符号、4 个封装**。导入后在“器件 → 本地自用库”搜索 **TB3222**。KiCad 用户可下载[符号库](hardware/kicad/TB3222.kicad_sym)，并将封装库名称设置为 **TB3222**。

**1 号脚为 1.8 × 1.8 mm 方形焊盘，2～6 号脚为 2.2 × 1.6 mm 长圆形焊盘**；位置和脚号保持不变。**A 款常规版**：按原三孔中心开两个 **2.0 × 2.4 mm**、一个 **2.5 × 2.9 mm** 的竖向长圆槽，中部基材保留；9.10 × 7.50 mm 参考丝印避开槽口。**B 款 LensSlot**：透镜区 **9.50 × 7.90 mm**、顶部阻容避让区 **6.0 × 3.0 mm**、底部 FPC 座区 **6.0 × 5.0 mm** 连为一个贯穿开口，转角 **R0.5**。FPC 槽超出模块下边投影 **0.4 mm**，丝印位于槽外。

![A、B款宿主板开槽设计](docs/images/TB3222-AB-clearance.svg)

仅 M1.4/FPC 版为**无 PCB 电气焊盘的机械器件**，FPC 座需独立接线，避免产生不存在的六脚焊盘映射。坐标均按传感器面视图；若翻面安装，须同步镜像整个器件及偏置的光学窗口。

![器件与封装版本](docs/images/TB3222-cad-variants.svg)


| 安装方式 | KiCad | 嘉立创EDA 专业版 |
| --- | --- | --- |
| 半孔焊接 | [Castellated](hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [Castellated](hardware/easyeda/TB3222_Castellated_17x17mm.efoo) |
| 半孔焊接 + M1.4 固定 | [Castellated + M1.4](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [Castellated + M1.4](hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) |
| M1.4 固定，另接 FPC / 导线 | [M1.4](hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [M1.4](hardware/easyeda/TB3222_M1p4_17x17mm.efoo) |
| 半孔 + M1.4 + 透镜开槽 | [LensSlot](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [LensSlot](hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) |

这些是**安装成品模块的宿主板封装**。其中 Ø1.6 mm 孔为宿主板建议避让孔，模块自身固定孔为 Ø1.5 mm。封装不包含模块内部线路，不生成轨迹球支架；透镜脚已按上述 A/B 方案避让，实物突出量与装配高度仍需确认。

## 许可

本库软件、原创文档、符号、器件及对外封装按 [Apache-2.0](LICENSE) 发布。驱动第三方版权与来源见 [NOTICE](NOTICE)。此许可不授予未发布的内部硬件设计资料。
