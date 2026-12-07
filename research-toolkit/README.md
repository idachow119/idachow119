# 科研与学术写作工具箱

本目录收录固定版本的开源源码、模板和插件。每个工具保留自身的许可声明。

| 用途 | 本仓库中的源码 | 许可与上游版本 |
| --- | --- | --- |
| 科研文献管理 | [tidybib](tidybib/) 在本地统一 BibTeX 格式并按年份排序 | [MIT](tidybib/LICENSE) · [v0.1.3](https://github.com/ntessore/tidybib/releases/tag/v0.1.3) |
| 基金申请构思与撰写 | [grant-proposal-workflow](grant-proposal-workflow/README.zh-CN.md) 将指南要求、研究问题、方法、验证和成果对应起来 | [MIT](grant-proposal-workflow/LICENSE) · [v0.1.0，`43f5d33`](https://github.com/DongFFF/grant-proposal-workflow/tree/43f5d333c411a5999678eca24233c845dd51c6da) |
| 基金申请书排版 | [mynsfc](mynsfc/) 提供 2026 年国自然面上项目正文的 CTeX 模板 | [LPPL 1.3c 或更新版本](mynsfc/mynsfc.dtx) · [v2.00，`07282e3`](https://github.com/fredqi/mynsfc/tree/07282e398e591602fc466c9c9a025a7f8bc58dc6) · [CTAN](https://ctan.org/pkg/mynsfc) |
| 学术论文写作 | [abstract-section](abstract-section/) 将 Markdown 摘要章节传给 Pandoc 的模板变量 | [MIT](abstract-section/LICENSE) · [`481de0d`](https://github.com/pandoc-ext/abstract-section/tree/481de0dec6ed2b5275dcb4dc30d169ff539d3d5a) |

以下命令从仓库根目录运行。

## 整理论文参考文献

需要 Python 3.10 或更新版本。文件模式会原地格式化并保存一份 `.untidy` 备份。

```powershell
python -m pip install ./research-toolkit/tidybib
tidybib references.bib
```

## 梳理基金申请思路

先准备当年申报通知和模板，再使用[研究设计映射表](grant-proposal-workflow/skills/grant-proposal-workflow/references/design-mapping.md)。在 Codex 中使用时，可先运行安装预览。确认目标后，运行同一命令并去掉 `--dry-run`。重新加载技能后，调用 `$grant-proposal-workflow`。

```powershell
python ./research-toolkit/grant-proposal-workflow/tools/install_skills.py --dry-run
```

## 编译国自然面上项目正文示例

需要含 CTeX、BibLaTeX 和 Biber 的 TeX 环境。该模板对应 2026 年面上项目正文，正式提交前请对照申报年度的官方模板。

如果缺少 SimSun、SimHei 或 KaiTi，运行 `tex mynsfc.dtx` 生成示例后，可在首次运行 XeLaTeX 前，把 `examples/my-proposal.tex` 的文档类改为 `\documentclass[fontset=fandol]{mynsfc}`。

```powershell
Push-Location ./research-toolkit/mynsfc
tex mynsfc.dtx
Copy-Item -LiteralPath mynsfc.cls,mynsfc.def -Destination examples
Set-Location examples
xelatex -no-shell-escape my-proposal.tex
biber my-proposal
xelatex -no-shell-escape my-proposal.tex
xelatex -no-shell-escape my-proposal.tex
Pop-Location
```

示例 PDF 输出到 `research-toolkit/mynsfc/examples/my-proposal.pdf`。源码默认使用的字体及替代设置见 [mynsfc 源文件](mynsfc/mynsfc.dtx)。

## 导出含摘要的 Markdown 论文

在 `paper.md` 中使用 `# Abstract`，中文标题可写成 `# 摘要 {#abstract}`。下面生成独立 HTML。其他输出格式的摘要位置由所用 Pandoc 模板决定。

```powershell
pandoc paper.md --standalone --metadata title='论文标题' --lua-filter ./research-toolkit/abstract-section/_extensions/abstract-section/abstract-section.lua -o paper.html
```
