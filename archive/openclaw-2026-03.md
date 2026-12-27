# 2026 年 3 月怎么用 OpenClaw

> 归档。整理自两台机器（一台服务器、一台个人电脑）的 OpenClaw 配置备份，最后更新在 2026-04，版本停在 2026.3.23。只留做法，不含账号、密钥和对话。工具更新很快，照着配之前先查官方文档。

## 当时想解决什么

让一个常驻的 agent 在聊天软件里随时接活，并且记得之前的事。

## 怎么搭的

- **入口**：Telegram、微信、飞书、元宝，都接到同一个 agent。
- **模型**：MiniMax M2.7 为主，失败时依次退到 M2.5、M2.1。
- **写代码**：OpenClaw 不直接写，用 acpx 调用 Claude Code；人在外面时用 HappyCoder 从手机接管。
- **记忆**：全部是 Markdown 文件。每天一份流水记录，另有一份长期记忆。长期记忆只在私聊里读，群聊里不读，避免把个人信息带出去。
- **启动说明拆成小文件**：环境、用户、开发方式、GitHub 各一份，按编号读，不塞进一个大提示词。

## 六个角色的分工

| 角色 | 做什么 |
|---|---|
| Leader | 判断任务难度，拆分、派发、汇总 |
| Researcher | 搜索和抓取网页 |
| Coder | 写代码、调试 |
| Analyst | 分析数据、出报告 |
| Writer | 写文档 |
| QA | 测试和检查 |

简单任务直接派给一个角色；复杂任务拆开并行，前一步做完再解锁下一步。

## 装过的 skill

- **信息获取**：web-access、scrapling、searxng、perplexity-search、page-agent
- **内容处理**：pdf-translate、getnote、notion
- **编程**：acpx、happycoder、cli-anything、amis-dashboard
- **做 skill 的 skill**：skill-creator、skill-builder、deeplearning-ai-skill-builder
- **其他**：telegram-memory（记录群聊）、evomap（agent 协作市场）、libtv

## 相关内容

- 多 agent 分工的完整调研：[multi-agent-collaboration](../multi-agent-collaboration/)
- 浏览器控制：[browser-control-and-computer-use](../agent-tools/browser-control-and-computer-use.md)
