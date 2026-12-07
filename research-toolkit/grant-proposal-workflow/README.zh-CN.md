# 课题申报与图文设计工作流

独立发布的申报设计技能，适用于国社科、地方社科、校级课题等场景中的研究内容组织和配图设计。

[English](README.md) · [技能正文](skills/grant-proposal-workflow/SKILL.md)

先读取当年通知和模板，再建立“指南要求—现实问题—研究问题—研究任务—方法数据—验证方式—预期成果”对应关系。并列子研究说明共同维度，递进子研究说明输入输出；总体图、子研究图与正文使用相同模块名和顺序。

## 安装

```sh
git clone https://github.com/DongFFF/grant-proposal-workflow.git
cd grant-proposal-workflow
python tools/install_skills.py --dry-run
python tools/install_skills.py
```

仅安装当前技能，默认位置为 `$CODEX_HOME/skills`，未设置时为 `~/.codex/skills`。已有技能默认跳过；加 `--replace` 会先备份再替换。其他兼容工具可用 `--dest` 指定技能目录。安装后重新加载技能列表。

```text
请使用 $grant-proposal-workflow，按照通知模板梳理各子研究的输入输出、方法数据和预期成果，再设计对应配图。
```

[研究设计映射模板](skills/grant-proposal-workflow/references/design-mapping.md)提供可调整的通用示例。具体绘图可搭配独立的[学术绘图技能](https://github.com/DongFFF/publication-chart-skill)，也可使用现有绘图工具。

本技能不写死往年字数、周期或匿名要求，实际申报以用户提供的当年文件为准。未完成的研究使用计划语态，既有访谈、成果和实证结论需对应真实材料。

Python 3.10+。安装器与校验器无需额外 Python 包；附 2 项安装测试。检查结构和链接不等于评估研究价值。采用 MIT 许可，未包含未公开申报书。[原合集](https://github.com/DongFFF/research-workflow-skills)仍保留。
