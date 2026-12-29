# FUJIFILM GFX100S · R34 SD 扩展

**简体中文** · [English](README.en.md) · [从 GitHub 下载构建工具](https://github.com/xlxsui/gfx100s-firmware/archive/refs/heads/main.zip)

适用于 **GFX100S，机身固件 2.13**。用一张 exFAT SD 卡体验 Open Gate 录像、三档数码裁切、AF5 人脸人眼优化和两款胶片模拟。组合键启动扩展，普通开机使用原厂系统。

**R34 是本次集成测试版。** 项目提供构建脚本与差分。自备一份原厂 2.13 DAT，在电脑上生成两个 SD 启动文件。此前的 [v34](docs/v34.md) 是旧版人脸检测方案。

## 功能

| 功能 | 在相机上怎么用 |
|---|---|
| Open Gate 4:3 | 视频设置 → 摄像模式 → OG。3840×2880 可选 29.97P、23.98P，3200×2400 可选 59.94P、50P |
| 4K 高帧率 | 3840×2160 可选 59.94P、50P。R34 调整了录像期间的自动对焦复测时机 |
| 三档数码裁切 | 将 Fn 设为「景深预览」，拍照时短按循环切换全幅、60MP、40MP、24MP。取景显示框线，JPEG 与拍后预览跟随裁切，RAF 保留完整视野 |
| AF5 RC4 | 在原厂菜单打开人脸／人眼检测。保留自动、左眼和右眼优先，增加丢框后的局部补搜与目标接续 |
| 胶片模拟 | 从「图像画质设置 → 胶片模拟」或 Q 菜单选择 REALA ACE、FORTE CHROME。FC 使用项目拟合参数 |

## 在电脑上生成启动文件

1. 从本页 **Code → Download ZIP** 取得项目源码并解压。安装 [Python 3.11](https://www.python.org/downloads/) 或更高版本。
2. 从[富士 GFX100S 固件下载页](https://www.fujifilm-x.com/global/support/download/firmware/cameras/gfx100s/)下载原厂 **2.13** 固件，将文件放在项目的 `inputs/GXUP0004.DAT`。
3. 在解压后的项目根目录打开终端，按系统运行一条命令。构建全程在本地完成，只用 Python 标准库。

| 系统 | 命令 |
|---|---|
| Windows | `python scripts/build_r34.py` |
| macOS / Linux | `python3 scripts/build_r34.py` |

构建成功后打开 **`sd/r34/`**，将同一次生成的 `FFINIT.BIN` 和 `FFBOOT.BIN` 一起复制到 **exFAT 卡根目录**。原厂 DAT 留在电脑上。已有卡内数据请先备份。

## 启动与退出

关机插卡，**向内按住后拨轮，同时按住 AF-ON，再打开电源**。看到画面后松开两个按键。在视频菜单找到 OG，或在胶片模拟列表找到 REALA ACE、FORTE CHROME，即可检查是否进入扩展。下次使用扩展时重复组合键操作。等写卡结束后关机，再普通开机即可返回原厂系统。

## 已知问题

- **OG 高帧率对焦**　真机 59.94P 换目标后偶尔持续虚焦，50P 仍需更多镜头复测。关键镜头请先试录、放大回看，必要时改用手动对焦。
- **数码裁切**　档位复用构图辅助线设置。原有网格设置可能选中裁切档，拍摄前检查框线。档位表示约计取景像素，JPEG 尺寸受画质设置影响。
- **启动与菜单**　SD 启动耗时受卡和镜头影响。请只用 exFAT。遇到菜单跳动或卡住，按[SD 卡准备与恢复](docs/SD卡准备.md)排查。

反馈时请在 [Issues](https://github.com/xlxsui/gfx100s-firmware/issues) 写明 R34、镜头、卡、分辨率、帧率、对焦设置和复现步骤，附上对应的 `AF*.LOG`。

## 免责声明与许可

**本地生成的 SD 启动文件仅限研究使用。请在生成后 24 小时内删除电脑和 SD 卡中的 `FFINIT.BIN` 与 `FFBOOT.BIN`。**

本项目为独立社区实验。测试前请备份照片和机身设置，并使用备用卡试录。使用者自行承担设备异常、设置变化或数据丢失的风险。项目代码的许可、保修与责任条款见 [GPL 第 11、12 条](LICENSE)。

## 研究与致谢

[R34 构建原理与录像实测](docs/R34.md) · [AF5 对照数据](docs/AF5-RC1.md) · [裁切操作](docs/数码裁切与V1.8人眼优化.md) · [更新记录](CHANGELOG.md) · [上游与许可](UPSTREAM.md)

感谢 [DearShokaku](https://github.com/xlxsui/gfx100s-firmware/pull/1) 的视频读出与缓冲研究、[YuYue1208](https://github.com/YuYue1208/gfx-cinema-firmware) 的 Open Gate 初始实现、[joker08267](https://github.com/xlxsui/gfx100s-firmware/pull/5) 的数码裁切与 R2 Lite、[irves3h](https://github.com/xlxsui/fuji-xp4-face/pull/2) 的网格搜索，以及 [FujiMod](https://github.com/justjake/fujimod) 和 [moeKiwiSAMA](https://github.com/moeKiwiSAMA/gfx100s-emulator) 的启动与模拟器工具。
