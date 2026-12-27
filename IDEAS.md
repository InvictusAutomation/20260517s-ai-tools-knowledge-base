# 想法清单

整理前的状态保存在标签 [`before-cleanup-20261227`](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/tree/before-cleanup-20261227)，包括每周更新的全部内容。成熟与否是整理时的判断，不同意就直接改。

## 成熟，已经做成功能

| 最初的想法 | 来自 | 现在 |
|---|---|---|
| 持续追踪新出现的 AI 工具 | [2026 年 5 到 10 月的每周更新](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/blob/before-cleanup-20261227/agent-tools/README.md) | 从一百多个里挑出 40 个，按用途分，去掉重复 |
| 定期自动更新 | [update_knowledge.py](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/blob/before-cleanup-20261227/.github/scripts/update_knowledge.py) | 旧脚本返回写死的示例。现在真的去 GitHub 核对 |
| 人和多个 AI 怎么分工 | [30 章调研](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/tree/before-cleanup-20261227/multi-agent-collaboration) | 一页：什么时候需要、三种分法、人守哪几步 |
| Skill 分层管理 | [作用域报告](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/blob/before-cleanup-20261227/agent-tools/skill-scope-management.md) | 按官方文档改正，skill 和 CLAUDE.md 分开讲 |

## 半成品

| 想法 | 做到哪 | 还差什么 |
|---|---|---|
| 多个维度比较模型和工具 | 比较程序能用，有判断规则 | 你的真实记录。先选一类每周都做的事，两个工具各试三次 |

## 不成熟，先不写代码

| 想法 | 卡在哪 | 下一步怎么验证 |
|---|---|---|
| 每周自动发现新工具 | 热门榜上大多和你无关，旧更新里同一个工具重复出现好几次 | 先手动加一个月，看哪些来源给出过真的用上的工具 |
| AI 导演团队：分析师、讲故事的、视觉、节奏几个角色一起创作 | [旧代码](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/tree/before-cleanup-20261227/multi-agent-collaboration/multi-agent-director)没有真的调用 AI，引用的文件也不存在 | 用影像工作室的一张分镜表，一个 AI 写和四个角色写各三次，盲选哪个好 |
| 让 AI 自己做实验、自己改进 | 只有一篇[笔记](https://github.com/InvictusAutomation/20260517s-ai-tools-knowledge-base/blob/before-cleanup-20261227/multi-agent-collaboration/multi-agent-director/docs/karpathy-autoresearch.md) | 选一个能自动打分的小任务，先手动跑三轮 |
| 按行业看 AI 怎么协作：金融、医疗、制造、教育 | 案例没有出处 | 等真的要进某个行业时，再查那个行业的公开资料 |

## 删掉的，不再继续

- **每周抄录的模型下载量、论文标题**。没有帮任何决定，两周就过时。
- **Cursor、Copilot、各种 SDK 的长对比**。写于 2026 年 4 月以前，没有出处，功能和价格早已变了。
- **反检测浏览器、泄露的系统提示词、绕过付费的客户端**。不想收在这里推荐给别人。
