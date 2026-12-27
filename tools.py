"""AI 工具清单：按用途找，核对还有没有人维护，用自己的试用记录做决定。

    python tools.py find 浏览器       按用途或名字找
    python tools.py refresh          去 GitHub 核对每个工具的近况，并重写 docs/tools.md
    python tools.py compare          按自己的试用记录排出每类任务用谁

加新工具：在 tools.csv 加一行，再运行 refresh。只用 Python 自带的功能。
"""
import argparse
import csv
import json
import os
import statistics
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
STATUS = ROOT / "data/status.json"


def read(path, needed):
    with open(path, encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    for number, row in enumerate(rows, 2):
        empty = [name for name in needed if not (row.get(name) or "").strip()]
        if empty or None in row:
            raise ValueError(f"{Path(path).name} 第 {number} 行有问题：{'缺少 ' + '、'.join(empty) if empty else '逗号太多，用中文逗号'}")
    return rows


def catalogue():
    rows = read(ROOT / "tools.csv", ("name", "repo", "use", "what", "seen"))
    repeated = {row["repo"].lower() for row in rows if [r["repo"].lower() for r in rows].count(row["repo"].lower()) > 1}
    if repeated:
        raise ValueError(f"重复收录：{'、'.join(sorted(repeated))}")
    return rows


def ask_github(repo):
    """返回仓库近况。仓库没了返回 None，网络或限流的错误往外抛，不当成没了。"""
    request = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={"User-Agent": "tools-check"})
    if os.getenv("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    try:
        with urllib.request.urlopen(request, timeout=20) as reply:
            data = json.load(reply)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        if error.code in (403, 429):
            raise RuntimeError("GitHub 限制了查询次数，过一小时再试，或设置 GITHUB_TOKEN") from error
        raise
    return {"repo": data["full_name"], "pushed": data["pushed_at"][:10], "archived": data["archived"],
            "stars": data["stargazers_count"], "licence": (data.get("license") or {}).get("spdx_id") or ""}


def refresh(rows, today, ask=ask_github):
    """全部查到才写入，不留下一半新一半旧的结果。"""
    with ThreadPoolExecutor(4) as pool:
        found = list(pool.map(lambda row: ask(row["repo"]), rows))
    return {"checked": today, "tools": {row["repo"]: item for row, item in zip(rows, found)}}


def state(item, checked):
    if item is None:
        return "找不到了"
    if item["archived"]:
        return "已停止"
    days = (date.fromisoformat(checked) - date.fromisoformat(item["pushed"])).days
    return "在更新" if days <= 90 else "变慢了" if days <= 365 else "很久没动"


def licence(item):
    if not item or not item["licence"]:
        return "没写"
    return "自定义，要看原文" if item["licence"] == "NOASSERTION" else item["licence"]


def page(rows, status):
    checked, lines = status["checked"], []
    lines += ["# 工具清单", "",
              f"{checked} 用程序核对。「在更新」是指 90 天内有代码改动，**不代表好用，也不代表试用过**。",
              "这一页由 `python tools.py refresh` 生成，不要手改，要改就改 [tools.csv](../tools.csv)。", ""]
    for use in dict.fromkeys(row["use"] for row in rows):
        lines += [f"## {use}", "", "| 工具 | 做什么 | 近况 | 许可 | 收录 |", "|---|---|---|---|---|"]
        for row in rows:
            if row["use"] == use:
                item = status["tools"].get(row["repo"])
                link = f"https://github.com/{item['repo'] if item else row['repo']}"
                lines.append(f"| [{row['name']}]({link}) | {row['what']} | {state(item, checked)} | {licence(item)} | {row['seen']} |")
        lines.append("")
    return "\n".join(lines)


def compare(trials):
    """每类任务里按平均分排。同一个工具试过不到三次的，标明还不能算数。"""
    result = {}
    for task in dict.fromkeys(row["task"] for row in trials):
        tools = {}
        for row in trials:
            if row["task"] == task:
                score, minutes = float(row["score"]), float(row["minutes"])
                if not 1 <= score <= 5 or minutes < 0:
                    raise ValueError(f"「{task}」的分数要在 1 到 5 之间，时间不能是负数")
                tools.setdefault(row["tool"], []).append((score, minutes))
        table = [{"tool": tool, "times": len(runs), "score": statistics.mean(run[0] for run in runs),
                  "minutes": statistics.mean(run[1] for run in runs)} for tool, runs in tools.items()]
        result[task] = sorted(table, key=lambda row: (-row["score"], row["minutes"]))
    return result


def verdict(table):
    if len(table) < 2:
        return "只试过一个，没有比较"
    first, second = table[:2]
    if min(first["times"], second["times"]) < 3:
        return "试的次数不够，先各试满三次"
    if first["score"] - second["score"] < 0.5:
        faster = min(first, second, key=lambda row: row["minutes"])
        return f"前两名差不多，用更快的 {faster['tool']}"
    return f"用 {first['tool']}"


def main(argv=None):
    parser = argparse.ArgumentParser(description="AI 工具清单")
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("find", help="按用途或名字找")
    one.add_argument("word")
    commands.add_parser("refresh", help="去 GitHub 核对近况，重写工具清单页")
    one = commands.add_parser("compare", help="按自己的试用记录比较")
    one.add_argument("--trials", default=ROOT / "trials.csv")
    args = parser.parse_args(argv)
    try:
        if args.command == "compare":
            if not Path(args.trials).exists():
                raise ValueError("还没有 trials.csv，照 examples/trials.csv 的格式记几条")
            for task, table in compare(read(args.trials, ("task", "tool", "score", "minutes"))).items():
                print(f"{task}：{verdict(table)}")
                for row in table:
                    print(f"  {row['tool']}  {row['score']:.1f} 分，{row['minutes']:.0f} 分钟，试过 {row['times']} 次")
            return 0
        rows = catalogue()
        if args.command == "refresh":
            status = refresh(rows, str(date.today()))
            STATUS.parent.mkdir(exist_ok=True)
            STATUS.write_text(json.dumps(status, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            (ROOT / "docs/tools.md").write_text(page(rows, status), encoding="utf-8")
            troubled = [row["name"] for row in rows if state(status["tools"][row["repo"]], status["checked"]) != "在更新"]
            moved = [f"{old} → {item['repo']}" for old, item in status["tools"].items() if item and item["repo"].lower() != old.lower()]
            print(f"核对了 {len(rows)} 个，{len(troubled)} 个要留意{'：' + '、'.join(troubled) if troubled else ''}")
            if moved:
                print("改了地址：" + "；".join(moved))
            return 0
        status = json.loads(STATUS.read_text(encoding="utf-8"))
        found = [row for row in rows if args.word.lower() in " ".join((row["name"], row["use"], row["what"])).lower()]
        for row in found:
            item = status["tools"].get(row["repo"])
            print(f"{row['name']}（{row['use']}）{row['what']}\n  {state(item, status['checked'])}  https://github.com/{row['repo']}")
        print(f"共 {len(found)} 个，{status['checked']} 核对" if found else "没有收录。可以在 tools.csv 加一行。")
    except (OSError, ValueError, RuntimeError) as error:
        print(f"出错了：{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
