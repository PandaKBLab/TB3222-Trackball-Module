# ZMK 驱动

[English](languages/GUIDE.en.md) · **简体中文** · [日本語](languages/GUIDE.ja.md) · [Deutsch](languages/GUIDE.de.md) · [Français](languages/GUIDE.fr.md) · [Español](languages/GUIDE.es.md) · [Português (Brasil)](languages/GUIDE.pt-BR.md) · [한국어](languages/GUIDE.ko.md) · [Italiano](languages/GUIDE.it.md) · [Русский](languages/GUIDE.ru.md) · [Polski](languages/GUIDE.pl.md)

驱动和模块资料在本仓库统一维护。传感器具体型号为 **PAW3222LU-TJDU**；驱动的设备树兼容名保留上游的 `pixart,paw3222`，这不是在声明其他型号可直接替换。

**当前不发布键盘示例代码、示例引脚分配或示例固件。接入配置将在真实键盘测试后上传。** 本页说明驱动接口和后续集成所需条件。

## 模块结构

根目录的 `zephyr/module.yml` 注册本库；`CMakeLists.txt`、`Kconfig` 接入构建；`src/paw3222.c` 为驱动，设备树约束见 `dts/bindings/pixart,paw3222.yaml`。

在键盘配置仓库的 west 清单中增加本仓库作为依赖，给它唯一项目名 `zmk-driver-tb3222`，并固定到已审核提交。私有仓库需要构建环境具有读取权限；请不要把访问令牌写入 west 清单或提交到仓库。

本库本身不带键盘的 `config/`、`build.yaml` 或固件构建流程。使用者应在自己的键盘配置仓库中配置设备和构建目标。

## 驱动配置约定

| 配置 | 含义 |
| --- | --- |
| `CONFIG_ZMK_POINTING` | 启用 ZMK 指针支持 |
| `CONFIG_PAW3222` | 启用本库传感器驱动；依赖 SPI、GPIO、INPUT |
| `CONFIG_SPI` / `CONFIG_GPIO` / `CONFIG_INPUT` | 由键盘构建启用相应基础子系统 |
| `compatible` | `pixart,paw3222` |
| `spi-max-frequency` | 目标控制器实际验证过的总线频率；上游参考配置上限为 2 MHz，不能作为本模块整机实测指标 |
| `irq-gpios` | MOTION，低有效；GPIO 能力与上下拉应按键盘设计核对 |
| `res-cpi` | 驱动分辨率值：608～4826，步进 38；例如 1216 是可编码的参数值，并非推荐键盘示例 |
| `force-awake` | 强制保持唤醒，可影响功耗；不要在没有测量时默认启用 |
| `power-gpios` | 上游可选电源控制，**不是 TB3222 对外引脚**。只有键盘具备独立电源开关电路时才适用 |

驱动采用 SPI 模式 3。模块仅提供一根双向 SDIO。上游 nRF SPIM 接法将 MOSI 和 MISO 映射到同一 GPIO；这依赖具体控制器和驱动行为，不代表任意主控可以把两根推挽输出直接短接。应在目标键盘上验证读写方向切换、波形与稳定性。

ZMK 还需要将传感器的 Zephyr input 事件接到 `zmk,input-listener`。分体键盘若将模块装在从机侧，需要 input split 转发，并在主机侧处理指针事件。不要仅把驱动节点复制到从机就认为它会自动变成主机鼠标报告。

当前设备树绑定不提供 `invert-x` / `invert-y` 参数；方向变换需要在 ZMK 的 input processor 配置中处理，并随实际装配方向测试。

## 实物测试后再发布的内容

后续键盘接入配置必须记录：键盘型号和 PCB 版本、主控、实际接线、ZMK 提交、模块装配方向、驱动参数、分体主从位置，以及运动/点击/休眠唤醒/蓝牙重连测试结果。功耗数值需注明供电、测量位置和固件设置。

在此之前，本库驱动状态为“按上游代码整理，等待 TB3222 目标键盘实测”。不要将源码整理或编译成功等同于光学跟踪、续航和休眠已经验证。

## 官方参考

- [ZMK 外部模块](https://zmk.dev/docs/features/modules)
- [ZMK 模块创建](https://zmk.dev/docs/development/module-creation)
- [ZMK 指针设备集成](https://zmk.dev/docs/hardware-integration/pointing)
- [驱动上游与版权](driver-provenance.md)
