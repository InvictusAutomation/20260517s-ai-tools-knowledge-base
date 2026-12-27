# Skill 放在哪一层

以 Claude Code 为例，2026-12-28 按[官方文档](https://code.claude.com/docs/en/skills)核对。旧报告把 skill 和 CLAUDE.md 混在了一起，这里分开写。

**CLAUDE.md 每次都会读，放规矩。skill 用到才读，放做法。**

| 放哪 | 路径 | 谁能用到 | 适合放 |
|---|---|---|---|
| 个人 | `~/.claude/skills/名字/SKILL.md` | 这台电脑上你的所有项目 | 换个项目也会这么做的事 |
| 项目 | `.claude/skills/名字/SKILL.md` | 在这个仓库里工作的人 | 只对这个项目成立的做法 |
| 子目录 | `子目录/.claude/skills/名字/SKILL.md` | 在那个子目录里工作时 | 大仓库里某一块的特殊做法 |

## 新写一个之前

1. 这件事做过三次了吗？没有就先别写。
2. 已有的能不能加一段？能就不新建。
3. 换一个项目还成立吗？成立放个人，不成立放项目。

写完过一个月看一次：从来没用到的删掉，说明写得不清楚、经常叫不出来的改描述。这几条是整理时的建议，不是官方规定。

## 装别人的之前

skill 会让 AI 照着执行命令。先把 SKILL.md 和脚本读一遍，再装。[SkillSpector](https://github.com/NVIDIA/SkillSpector) 可以帮忙先扫一遍，但不能代替自己看。
