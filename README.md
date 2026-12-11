# 中国科学技术大学学术学位研究生学位论文中期报告（LaTeX 模板）

依据中国科学技术大学研究生院培养处《学术学位研究生学位论文中期报告》（二零二五年三月制表）原件规范高保真重建，兼顾 **6 页标准手写空表/短表** 与 **25–30 页博士长文跨页写作** 双场景。

- **严格对齐官方格式**：A4 版心（上/下/左 `21 mm`、右 `20 mm`）、原件 7 款字体（华文行楷、黑体、华文楷体、宋体、楷体_GB2312、等线常规/粗体、Times New Roman）、9×9 简况表网格、15×11 评审表（外框 `1.5 pt`/内框 `0.5 pt`）及末行 `2×4` 嵌套考核结论子表、下划线签字栏与等线 `9 pt` 居中页码。
- **专为博士长报告优化**：二/三/四部分采用可跨页闭合 `0.5 pt` 实线外框（`tcolorbox[breakable]`），支持分章撰写、多级防孤行标题、非浮动图表/并排子图/三线表、数学公式、代码清单与 GB/T 7714 参考文献；封面/简况/评审表字段一处修改三处自动同步；末页评审表自动独立成页且无页码。

---

## 一、最简准备与使用流程（3 步出稿）

```bash
# 1. 拉取并注册原件所需 7 款字体（Linux 首次运行一次即可；Windows/macOS 已自带大部分字体）
make fetch-fonts

# 2. 编辑元数据与正文：
#    - 填写 report.tex 中的姓名、学号、题目、摘要、关键词及评审组成员
#    - 在 chapters/01_*.tex ~ 04_*.tex 中撰写正文，在 refs.bib 中维护参考文献

# 3. 编译输出 PDF -> build/main.pdf
make
```

> 全部字段与 `chapters/*.tex` 保持留空时，直接运行 `make` 或 `make blank` 即可生成供打印手写的 6 页标准空表。打印请选择 **A4、实际大小（100%）**。

---

## 二、环境准备实践指南

### 1. 基础工具依赖

| 依赖项 | 最低要求 / 说明 | 必需性 |
| --- | --- | --- |
| **TeX Live** | 2023 及以上，需包含 `xelatex`、`latexmk`、`bibtex`，以及宏包 `ctex`、`tabularray`、`tcolorbox`、`amsmath`、`bm`、`booktabs`、`caption`、`subcaption`、`enumitem`、`needspace`、`listings`、`gbt7714` | **必需** |
| **Make & curl** | 执行 `Makefile` 快捷指令与自动拉取字库 | 推荐（无 `make` 可直接运行 `latexmk`） |
| **fontconfig** | Linux 下用于 `fc-cache` 注册用户字库 | Linux 必需 |
| **Python 3 + Poppler** | 仅运行自动化回归测试 `make test`（需要 `pdftotext`、`pdffonts`） | 可选（测试用） |

### 2. 各平台环境安装参考

- **Ubuntu / Debian Linux**：
  ```bash
  sudo apt-get update
  sudo apt-get install -y texlive-xetex texlive-lang-chinese texlive-latex-extra \
    texlive-bibtex-extra latexmk fontconfig curl make poppler-utils
  ```
- **macOS**：安装 [MacTeX](https://www.tug.org/mactex/)（或 `brew install --cask mactex`）。
- **Windows**：安装 [TeX Live for Windows](https://www.tug.org/texlive/)（推荐完整版；编辑器可选 VS Code + LaTeX Workshop，编译引擎设为 `xelatex`）。

---

## 三、字体要求与配置方案

### 1. 原件 7 款字体清单与用途

| 字体名（原件要求） | 英文 / 系统家族名 | 模板应用位置 |
| --- | --- | --- |
| **华文行楷** | `STXingkai` | 封面顶部校名“中国科学技术大学”（一号 `26 pt`） |
| **黑体** | `SimHei` | 封面主标题（`26 pt`）、一/二/三/四级大标题（`16 / 15 pt`）、评审表表题与表头 |
| **华文楷体** | `STKaiti` | 第 2 页《说明》3 条编号正文（小二 `18 pt`） |
| **宋体** | `SimSun` | 封面 9 项表单（`20 pt`）、说明标题、表 1–4 主体正文（五号 `10.5 pt`）与签名栏（`12 pt`） |
| **楷体_GB2312** | `KaiTi_GB2312` | 封面底部制表落款（小三 `15 pt` 加粗） |
| **等线（常规 / 粗体）** | `DengXian` | 表 1 左侧竖排加粗类目、评审表意见区、嵌套考核结论子表与页脚页码（`9 pt`） |
| **Times New Roman** | `Times New Roman` | 全文英文、数字与西文正文（常规/粗体/斜体） |

### 2. 一键安装与三种字体模式切换

本模板在 [`main.tex`](main.tex) 中通过 `\usepackage[...]{midreport}` 支持 3 种字体方案：

1. **`original`（默认，100% 原件同名字库）**：
   - **Linux 推荐方式**：运行 `make fetch-fonts`（参考 [`ustctug/modern-ustc-proposal`](https://github.com/ustctug/modern-ustc-proposal) 与 `lithiumice/ttf_fonts` 方案），一键拉取全部 7 款原件字体至 `~/.local/share/fonts/ustc-midreport/` 并自动刷新 `fc-cache`。
   - **手动放置方式**：若无法联网，也可从 Windows 机器 `C:\Windows\Fonts\` 复制 `simsun.ttc`、`simhei.ttf`、`STXINGKA.TTF`、`STKAITI.TTF`、`simkai.ttf`、`Deng.ttf`、`Dengb.ttf`、`times*.ttf` 放入 [`fonts/`](fonts/README.md) 目录（已加入 `.gitignore`，不会提交大体积字体文件）。
   - **安全回退**：若未安装 `DengXian` 且系统存在 `Noto Sans CJK SC`，等线部分会自动回退至 `Noto Sans CJK SC Light/Medium`。
2. **`enhanced`（纯开源替代方案）**：
   - 将 `main.tex` 中 `original` 改为 `enhanced`，并安装系统包 `fonts-noto-cjk`、`fonts-noto-cjk-extra`、`fonts-liberation` 后运行 `make fetch-open-fonts`（拉取 SIL OFL 的 `Ma Shan Zheng` 与 `LXGW WenKai`）。
3. **`draft`（零外部字库兜底方案）**：
   - 将 `main.tex` 中 `original` 改为 `draft`，仅依赖 TeX Live 自带 `Fandol` 中文四体与 `TeXGyreTermesX`，任何 TeX Live 环境均可离线开箱编译。

---

## 四、目录结构与日常写作指引

```text
template/
├── main.tex              # 编译入口（切换 long/strict、original/enhanced/draft、showprompts/hideprompts）
├── midreport.sty         # 核心样式宏包（页面、字体、表格网格、跨页外框、学术图表环境）
├── report.tex            # 表单元数据与评审表字段（修改此处同步封面、简况与评审表）
├── chapters/             # 25–30 页长文分章正文（直接撰写，无需塞入宏参数）
│   ├── 01_overall_progress.tex   # 二、（一）总体进展情况
│   ├── 02_problems_measures.tex  # 二、（二）重难点分析及拟采取的解决措施
│   ├── 03_research_outputs.tex   # 三、已取得的与论文研究内容相关的成果
│   └── 04_next_steps.tex         # 四、下一步研究工作安排
├── figures/              # 报告插图目录（放入 PDF/PNG 图片）
├── refs.bib              # GB/T 7714-2015 参考文献库
├── fonts/                # 本地字体说明与可选手工挂载目录
├── examples/             # 6 页短试填（fields.tex）与 25 页博士长文示例（long_demo/）
├── tests/check.py        # 自动化回归测试（空表/试填/超高拦截/25页长文/字库嵌入/版心边界）
├── build/                # 编译输出 PDF 目录（blank.pdf / example.pdf / long-example.pdf / main.pdf）
└── Makefile              # 一键构建、拉取字库与测试脚本
```

### 长文写作内置工具速查（`chapters/*.tex` 内直接使用）

| 需求 | 推荐写法 | 说明 |
| --- | --- | --- |
| **三级 / 四级标题** | `\reportsubsec{1.1 标题}` / `\reportsubsubsec{（1）子标题}` | 黑体小四 / 宋体加粗五号，内置防页底孤行 |
| **框内插图 / 子图** | `\begin{reportfigure} \includegraphics[width=0.75\linewidth]{figures/x.pdf} \caption{图题}\label{fig:x} \end{reportfigure}` | 替代浮动体 `figure`，原生支持 `subfigure` 并排子图与 `\ref` |
| **框内三线表** | `\begin{reporttable} \caption{表题}\label{tab:x} \begin{tabular}{...} \toprule ... \bottomrule \end{tabular} \end{reporttable}` | 替代浮动体 `table`，内置 `booktabs`、`multirow` 支持 |
| **数学公式与粗体希腊字母** | `equation` / `align`；粗体希腊字母写 `\boldsymbol{\Sigma}` | 避免 `\mathbf{\Sigma}` 在 Unicode 字体下缺字 |
| **代码清单** | `\begin{lstlisting}[language=Python] ... \end{lstlisting}` | 内置浅灰底纹、行号与自动折行 |
| **参考文献（GB/T 7714）** | 正文用 `\cite{key}`，在目标位置调用 `\PrintReportReferences{refs}` | 自动在跨页外框内生成国标数字编号文献表 |

### 宏包选项组合（`main.tex`）

```latex
\usepackage[long,original,showprompts]{midreport}
```

- `long`（默认） / `strict`：`long` 允许二、三、四部分自由跨页（25–30 页）；`strict` 锁定严格 6 页并拦截超高内容。
- `original`（默认） / `enhanced` / `draft`：切换原件字体 / 纯开源高还原字体 / TeX Live 兜底字体。
- `showprompts`（默认） / `hideprompts`：显示或一键隐藏框内“内容要点：…”等填写提示语。

---

## 五、常用命令与预编译示例

```bash
make fetch-fonts       # 拉取原件 7 款字体（original 模式）
make fetch-open-fonts  # 可选：拉取开源行楷/楷体（enhanced 模式）
make                   # 编译当前报告 -> build/main.pdf
make blank             # 编译 6 页标准空表 -> build/blank.pdf
make example           # 编译 6 页短试填示例 -> build/example.pdf
make long-example      # 编译 25 页博士长文示例 -> build/long-example.pdf
make test              # 运行全部 6 组自动化回归测试
make clean             # 清理 build/work/ 编译中间文件
```

不使用 `make` 时，可在当前目录直接执行：

```bash
latexmk -xelatex main.tex
```

可直接预览 `build/` 下的预编译样本：[`build/blank.pdf`](build/blank.pdf)（6 页空表）、[`build/example.pdf`](build/example.pdf)（6 页短试填）、[`build/long-example.pdf`](build/long-example.pdf)（25 页博士长文示例）。

---

## 致谢与参考

- 字体拉取方案参考 [`ustctug/modern-ustc-proposal`](https://github.com/ustctug/modern-ustc-proposal) 与 [`lithiumice/ttf_fonts`](https://huggingface.co/lithiumice/ttf_fonts)。
