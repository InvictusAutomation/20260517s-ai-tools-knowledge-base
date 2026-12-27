# AI 工具知识库

**现在该用哪个 AI，人和多个 AI 怎么分工？**

工具每周都在变，抄下来的榜单两周就过时。所以这里不追新，只做三件事：把值得看的工具按用途放好，用程序核对它们还有没有人维护，用你自己的任务决定用哪个。

![功能图](docs/map.svg)

## 从哪看起

| 你想问 | 看这里 |
|---|---|
| 做某件事有哪些工具 | [工具清单](docs/tools.md)，40 个，按用途分 |
| 该用哪个模型 | [选模型的三步](docs/models.md) |
| 要不要让几个 AI 一起干 | [人和多个 AI 怎么分工](docs/teamwork.md) |
| skill 该放在哪 | [Skill 放在哪一层](docs/skills.md) |

![三种分工](docs/teamwork.svg)

## 怎么用

需要 Python 3.10 以上，不用装别的东西。

```bash
python tools.py find 浏览器      # 按用途或名字找
python tools.py refresh         # 去 GitHub 核对近况，重写工具清单；没设 GITHUB_TOKEN 时一小时一次
python -m unittest discover tests
```

加新工具：在 [tools.csv](tools.csv) 加一行，再运行 `refresh`。

## 按自己的任务比

照 [examples/trials.csv](examples/trials.csv) 的格式建一个 `trials.csv`，每试一次记一行：做的什么、用的谁、打几分、花几分钟。然后：

```bash
python tools.py compare
# 改一个小 bug：前两名差不多，用更快的 工具乙
#   工具乙  4.7 分，3 分钟，试过 3 次
#   工具甲  4.7 分，7 分钟，试过 3 次
# 查一件最近的事：试的次数不够，先各试满三次
```

`trials.csv` 只留在本机，不会提交到 git。

## 要知道的

- 「在更新」只说明有人维护，不代表好用。清单里的工具大多没有试用记录。
- 许可写着「自定义，要看原文」的，商用之前先读。

最初想做什么、哪些还没成熟，见 [IDEAS.md](IDEAS.md)。
