# Rondo · 口红广告｜V1 复验入口

[查看时间线](https://github.com/hjh006/rondo-4665/releases/download/v1.0.0/Rondo-4665-Timeline.jpg) · [下载静音成片](https://github.com/hjh006/rondo-4665/releases/download/v1.0.0/Rondo-4665-Master.mp4) · [完整发行包](https://github.com/hjh006/rondo-4665/releases/tag/v1.0.0) · [解压和重开说明](DELIVERY.md)

**版本范围**　订单 #4665。成片、工程及原始 336 帧沿用 v1.0.0。补充材料提供独立复验与检查脚本勘误，未替换原片或重新计价。

![三镜动作抽帧、帧号和时间码](https://github.com/hjh006/rondo-4665/releases/download/v1.0.0/Rondo-4665-Timeline.jpg)

| 时间区间 | 帧号 | 观察与复核 |
|---|---|---|
| 0 至 4 秒 | 1–96 | 盖体移开，55 帧释放后落台。对照第 24、48、72 帧及 S01 缓存。 |
| 4 至 9 秒 | 97–216 | 107 帧释放导向筒，独立关键帧联动膏芯旋升。第 126、156、186 帧可见高度变化。 |
| 9 至 14 秒 | 217–336 | 同一台面上三色并排换焦，223 帧承托机构释放。查看第 241、289、313、336 帧。 |

区间右端为下一镜起点或片尾。旋升联动含动画驱动和局部限位，物理解算只涵盖镜头说明中的刚体段。每镜小样、首中尾和同帧对照见解压后的 `08_preview/S01` 至 `S03`。

## 文件和授权核对

从 Release 下载 [Suite.zip](https://github.com/hjh006/rondo-4665/releases/download/v1.0.0/Rondo-4665-Suite.zip) 及 14 个 Frames 分卷，全部解到同一空目录。GitHub 自动生成的 Source code 压缩包不含完整交付物。可先按 [Volumes.csv](Volumes.csv) 校验分卷，或在已下载全部 19 个附件的目录运行 `sha256sum -c release-sha256.txt`，校验表从[此处](evidence-v1/release-sha256.txt)另存，再在解压目录运行 `sha256sum -c SHA256SUMS`。不要在网页索引目录执行此命令。

- [manifest.json](manifest.json) 含工程参数、场景范围、输出路径、权利文件引用及 426 项文件记录。工程在 `01_project/Rondo.blend`，资源与缓存说明在 `02_assets`、`03_cache`，逐帧目录为 `04_render/S01` 至 `S03`，后期在 `05_edit/Assembly.blend`，静音说明见 `06_audio`，成片与预览在 `07_output`、`08_preview`，另附 `09_evidence` 和 [分镜表](shotlist.csv)。
- [权属链与约定用途](RIGHTS.md) · [素材、工具、署名和许可依据](BOM.csv) · [逐文件对应附件](RightsFiles.csv) · [结构参考与原创边界](reference-to-model.md)。425 条逐件记录不含该表本身和 manifest，这两项的摘要在 [SHA256SUMS](SHA256SUMS)。原清单共 427 项，校验文件自身另计。
- AI 辅助原创程序建模、动画和渲染。参考只用于观察结构和尺度。成片为静音，未导入品牌素材、外部录音或客户参考片。仅限实际持有和可授予的既有商业广告验收、编辑、制作与展示范围。文件对应表不代替另行签章，不增加独占、转让、再许可或训练授权。
- [逐项验收表](acceptance_matrix.csv) · [独立检查记录及复验命令](evidence-v1/CHECK.md) · [原始 12 帧复渲记录](Rerender.csv)。14.000 秒 × 25 元/秒为 350 元。成交按平台约定，客户实际回复决定验收。


## 原件定位

[原发行标签指向的提交](https://github.com/hjh006/rondo-4665/commit/b15e2c74028395ac44669509606c77d1b7651f51) 与 [交付清单固定版本](https://github.com/hjh006/rondo-4665/tree/e45fe48deff711465b1473518ac3da7a1fa2bf00) 分开保存。标签对应源码不含渲染分卷。实际解压工程为 `01_project/Rondo.blend`，SHA-256 为 `5b2fdd7269d5d05528f788094d6a13cd38f45d6ae616fd9354aaeb76a20bc658`。本次仅补充说明和复验记录。

# rondo-4665
PhoenAIx Studio — original brand-neutral lipstick commercial, order #4665.
