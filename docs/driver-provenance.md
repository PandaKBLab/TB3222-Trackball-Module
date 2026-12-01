# 驱动来源与修改记录

[English](languages/GUIDE.en.md) · **简体中文** · [日本語](languages/GUIDE.ja.md) · [Deutsch](languages/GUIDE.de.md) · [Français](languages/GUIDE.fr.md) · [Español](languages/GUIDE.es.md) · [Português (Brasil)](languages/GUIDE.pt-BR.md) · [한국어](languages/GUIDE.ko.md) · [Italiano](languages/GUIDE.it.md) · [Русский](languages/GUIDE.ru.md) · [Polski](languages/GUIDE.pl.md)

目标模块 TB3222；具体传感器 **PAW3222LU-TJDU**。

驱动基于 [sekigon-gonnoc/zmk-driver-paw3222](https://github.com/sekigon-gonnoc/zmk-driver-paw3222)，固定来源提交 [df652881be2520bde4f64ab6ca35e4c5708f4f9b](https://github.com/sekigon-gonnoc/zmk-driver-paw3222/commit/df652881be2520bde4f64ab6ca35e4c5708f4f9b)，许可 Apache-2.0。

该上游源于 Google LLC 的 Zephyr input_paw32xx 驱动，来源和版权保留在源文件头与 [NOTICE](../NOTICE) 中。

本库集成调整：

- Zephyr 模块命名为 `zmk-driver-tb3222`，注册本库设备树目录。
- 公共头文件移到 `include/zmk_driver_tb3222/paw3222.h`，补充必要类型头文件。
- 头文件分辨率注释改为与当前驱动常量一致的 608～4826、步进 38。
- CMake 使用模块内的 `include` 目录；Kconfig 明确 SPI / GPIO / INPUT 依赖，通过 `depends on` 避免基础总线选择造成依赖环。
- Kconfig 和设备树说明补充具体型号 PAW3222LU-TJDU。
- 保留上游驱动寄存器、初始化和运动上报逻辑；没有声称重新开发了传感器协议。

本轮未修改驱动运行逻辑，未进行 TB3222 实物测试。未包含未确认来源的固件镜像、传感器完整数据手册或模块内部硬件资料。
