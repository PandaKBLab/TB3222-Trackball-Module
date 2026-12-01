# 接口定义

[English](languages/GUIDE.en.md) · **简体中文** · [日本語](languages/GUIDE.ja.md) · [Deutsch](languages/GUIDE.de.md) · [Français](languages/GUIDE.fr.md) · [Español](languages/GUIDE.es.md) · [Português (Brasil)](languages/GUIDE.pt-BR.md) · [한국어](languages/GUIDE.ko.md) · [Italiano](languages/GUIDE.it.md) · [Русский](languages/GUIDE.ru.md) · [Polski](languages/GUIDE.pl.md)

传感器：**PAW3222LU-TJDU**。供电和全部接口逻辑均为 **3.3 V**。接线、插拔排线前断电。模块与键盘必须共地。

## 观察方向

从**传感器面**观察，FPC 座位于模块下方。本文坐标以模块左上角为 (0, 0)，X 向右、Y 向下。翻到背面观察会左右镜像，不能直接照搬引脚顺序。

| 本库统一脚号 / FPC 脚号 | 信号 | 相对模块的方向 | 功能 | 两侧半孔中心 Y / mm |
| --- | --- | --- | --- | --- |
| 1 | SDIO | 双向 | 单线串行数据 | 14.85 |
| 2 | NCS | 输入 | 片选，低有效 | 12.31 |
| 3 | MOTION | 输出 | 运动中断，低有效 | 9.77 |
| 4 | SCLK | 输入 | 串行时钟 | 7.23 |
| 5 | GND | 地 | 电源与信号公共参考地 | 4.69 |
| 6 | VCC | 电源 | 3.3 V | 2.15 |

左右两列半孔均从上到下排列为 **VCC → GND → SCLK → MOTION → NCS → SDIO**。列中心位于 X=0 和 X=17 mm，纵向节距 2.54 mm。相同信号的左右半孔在宿主板封装中使用同一脚号。

## FPC

- 6P，接触间距 0.5 mm，翻盖锁扣式、下接触；适用排线厚度 0.3 mm。
- 按上述传感器面视图，FPC 信号焊盘 **从左向右为 1～6**：SDIO、NCS、MOTION、SCLK、GND、VCC。
- 这里的方向是模块座子焊盘的定义，不能用排线蓝色加强片或“同面/异面”名称推断线序。另一端接口需按实际排线接触面和导通关系核对。
- 翻开锁扣，平直插到底再合上。排线和锁扣不能承担模块固定力。

## 接入约束

SCLK、NCS 由键盘主控驱动；MOTION 接可用中断输入。SDIO 是一根双向线，不能按普通四线 SPI 将两个独立信号随意连接。主控的总线实例、引脚复用和驱动必须支持这里使用的通信方式。

FPC 与两侧半孔是同一组对外接口。通常选择一种连接方式；不要让多个独立电源同时给 VCC 供电。没有公开的 5 V 兼容规格，请只使用 3.3 V。

宿主板原理图只需将 TB3222 表示为六信号模块。不要把驱动寄存器说明误当成模块内部电路资料。
