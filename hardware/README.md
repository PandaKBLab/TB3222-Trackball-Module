# 器件、符号与宿主板封装

[English](../docs/languages/GUIDE.en.md) · **简体中文** · [日本語](../docs/languages/GUIDE.ja.md) · [Deutsch](../docs/languages/GUIDE.de.md) · [Français](../docs/languages/GUIDE.fr.md) · [Español](../docs/languages/GUIDE.es.md) · [Português (Brasil)](../docs/languages/GUIDE.pt-BR.md) · [한국어](../docs/languages/GUIDE.ko.md) · [Italiano](../docs/languages/GUIDE.it.md) · [Русский](../docs/languages/GUIDE.ru.md) · [Polski](../docs/languages/GUIDE.pl.md)

用于把 **TB3222 / PAW3222LU-TJDU 成品模块**装到键盘或载板上。全部封装由[对外接口参数](interface.json)生成，不包含模块内部器件、铜走线或制造板文件。

![四个版本](../docs/images/TB3222-cad-variants.svg)

优先下载[嘉立创EDA 完整器件库](easyeda/TB3222_Module_Library.elibz2)。包内包含 4 个器件、2 个符号和 4 个关联封装，均按成品模块表达。导入后在“器件 → 本地自用库”中搜索 **TB3222**，不再需要手工绑定裸芯片符号。

![六信号模块符号](../docs/images/TB3222-device-symbol.png)

## 选择版本

| 文件名 | 电气焊盘 | 宿主板固定孔 |
| --- | --- | --- |
| `TB3222_Castellated_17x17mm` | 左右各 6 个 SMD 焊盘 | 无 |
| `TB3222_Castellated_M1p4_17x17mm` | 左右各 6 个 SMD 焊盘 | 4 × Ø1.6 NPTH |
| `TB3222_M1p4_17x17mm` | 无；另接 FPC 或导线 | 4 × Ø1.6 NPTH |
| `TB3222_Castellated_M1p4_LensSlot_17x17mm` | 左右各 6 个 SMD 焊盘 | 4 × Ø1.6 NPTH；B 款连体透镜 / 阻容 / FPC 开口 |

四个固定孔中心为 (±5.5, ±5.5)。模块本体固定孔是 Ø1.5，用 M1.4 螺丝；Ø1.6 仅为宿主板避让建议。封装原点位于 17 × 17 模块中心。

## 统一引脚编号

1 SDIO、2 NCS、3 MOTION、4 SCLK、5 GND、6 VCC。两侧同名焊盘编号相同，共 12 个焊盘、6 个逻辑引脚。编号与模块 FPC 引脚一致，不是内部元件管脚号。

从传感器面观察、FPC 在下：VCC 在两侧最上方，SDIO 在最下方。KiCad 的 Y 向下；嘉立创EDA 的原生坐标 Y 向上，生成器已完成转换，**不要再手动镜像**。

1 号脚为 **1.8 × 1.8 方形**，2～6 号脚为 **2.2 × 1.6 长圆形**，用于识别方向。阻焊扩展 0.05，含正面锡膏层。焊盘为参考焊接图样，需按实际工艺审查钢网与二次回流条件。17 × 17 模块本体轮廓位于说明/本体层，**不是铣槽**；A 款包含三个独立透镜脚槽；LensSlot / B 款包含一个连体开口。

仅 M1.4/FPC 安装版为无电气焊盘的机械器件，符号不产生六根电气连线。FPC 接口应通过独立连接器接入。

## KiCad

在封装库管理中将 `kicad/TB3222.pretty` 作为本地封装库添加，再分配所需封装。下载单个 `.kicad_mod` 时，把它放入自己的 `.pretty` 文件夹后添加该文件夹。

将 [TB3222.kicad_sym](kicad/TB3222.kicad_sym) 加入符号库，并将 `.pretty` 的库名设为 **TB3222**，即可使用已设置默认封装的四个符号。电气版各有 6 个逻辑引脚；机械版无电气引脚。

本次实际解析验证版本为 KiCad 10.0.5，其他版本请先导入检查。Fab 层为模块外形与方向说明，Courtyard 在 A 款为 20 × 18；B 款为 X = ±10、Y = −9～+9.5 的参考安装边界；这不包含操作 FPC 锁扣、排线弯曲或轨迹球支架的全部空间。

## 嘉立创EDA 专业版

在专业版的库文件导入功能中选择 **TB3222_Module_Library.elibz2**，目标选择本地自用库，导入器件及关联符号、封装。本次验证环境为专业版 V4.1.93。

完整库的可审查源码位于 [library-source](easyeda/library-source)，与导入包内容逐字节一致；已去除账号及创建者身份信息。`easyeda/` 根目录的单独 `.efoo` 是生成的 3.0 封装源码，供单独管理封装时使用。若此前导入过旧矩形焊盘版，请优先使用完整器件库所关联的新封装。

本体图形位于 Component Shape 层，参考边界位于 Component Marking 层；固定孔和光学窗口为 Multi-Layer 挖槽区域。原生文件内部长度单位为 mil，界面显示可切换 mm。请保留其原点与比例，不要将源码里的 mil 数值当成 mm。

## 机械避让

![A、B款开槽](../docs/images/TB3222-AB-clearance.svg)

**A 款**适用于前三种常规安装版本，均保留中央基材，按原三孔中心添加三个竖向长圆贯穿槽：L1、L3 为 **2.0 × 2.4**，L2 为 **2.5 × 2.9**。槽相对模块原孔最少约留 0.25 / 边。透镜参考丝印为 **9.10 × 7.50**，遇到槽口断开，避免印在空中。

**B 款 LensSlot**把中部透镜区 **9.50 × 7.90**、顶部阻容占位避让区 **6.0 × 3.0**、底部 FPC 座区 **6.0 × 5.0** 连为一个贯穿开口，转角 **R0.5**。三个透镜脚已包含在该开口内，不重复钻孔。FPC 区延伸到模块下边投影外 **0.4**。白色丝印沿槽外绘制，原底边方向线也避开 FPC 槽。

两种设计均只加工**宿主板**；不改成品模块 PCB。KiCad 使用闭合 `Edge.Cuts`；嘉立创EDA 使用 Multi-Layer 挖槽区域。窗口数据只表达外部装配避让，不公开内部电路或器件值。翻面安装时镜像整个器件。槽尺寸按当前二维占位留余量，透镜柱伸出量、FPC 锁扣与排线操作空间仍需实物确认。完整尺寸见[安装说明](../docs/mechanical-and-installation.md)。

参考：[嘉立创EDA 焊盘形状](https://prodocs.lceda.cn/cn/pcb/place-pad/index.html)、[挖槽区域](https://prodocs.lceda.cn/cn/pcb/place-slot-region/)。

## 重新生成

运行本库 `tools/generate_footprints.py`，仅依赖 Python 标准库。修改对外接口参数后应重新生成并复核两个格式；不要用内部模块 PCB 文件替换本目录文件。
