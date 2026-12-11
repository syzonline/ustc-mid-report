# 字体配置说明（`template/fonts/`）

本模板参考 [`ustctug/modern-ustc-proposal`](https://github.com/ustctug/modern-ustc-proposal) 的字库方案，支持三种字体模式（在 `main.tex` 中通过 `\usepackage[...]{midreport}` 切换）：

1. **`original`（默认，原件同名模式）**：
   - 运行 `make -C template fetch-fonts` 即可将以下原件同名核心字体一键拉取并注册到 `~/.local/share/fonts/ustc-midreport/`（也可手动放入本目录，已加 `.gitignore` 防止误提交）：
     - `STXINGKA.ttf`（**华文行楷 / STXingkai**，来源 `chengda/popular-fonts`）—— 封面校名
     - `STKAITI.ttf`（**华文楷体 / STKaiti**，来源 `chengda/popular-fonts`）—— 说明页正文
     - `SimSun.ttf`（**宋体 / SimSun**，来源 `StellarCN/scp_zh`）—— 封面表单、说明标题、表 1–4 主体与签名
     - `SimHei.ttf`（**黑体 / SimHei**，来源 `StellarCN/scp_zh`）—— 封面主标题、一级标题、评审表标题及表头
     - `SimKai.ttf`（**楷体_GB2312 / KaiTi_GB2312**，来源 `StellarCN/scp_zh`）—— 封面底部落款
     - `Deng.ttf` / `Dengb.ttf`（**等线常规与粗体 / DengXian**，来源 `lithiumice/ttf_fonts`）—— 表 1 竖排大类目、评审表意见区、考核结论子表与页码
     - `times.ttf` / `timesbd.ttf` / `timesi.ttf` / `timesbi.ttf`（**Times New Roman**，来源 `siaimes/pytorch`）—— 西文与数字
   - 若系统未安装 `DengXian` 且未放置 `Deng.ttf`，模板会自动回退为 `Noto Sans CJK SC Light/Medium` 保持细洁无衬线风格。
2. **`enhanced`（纯开源替代模式）**：
   - 使用 `MaShanZheng-Regular.ttf`（行楷）、`LXGWWenKai-Regular/Medium.ttf`（楷体）、`Noto Sans CJK SC`（黑体/等线）、`FandolSong`（宋体）、`Liberation Serif`（西文）。
3. **`draft`（零外部下载兜底模式）**：
   - 仅依赖 TeX Live 内置 `Fandol` 中文四体与 `TeXGyreTermesX`。
