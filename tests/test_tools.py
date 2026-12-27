import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import tools

ITEM = {"repo": "a/b", "pushed": "2026-12-01", "archived": False, "stars": 1, "licence": "MIT"}
ROW = {"name": "甲", "repo": "a/b", "use": "写代码", "what": "说明", "seen": "2026-12"}


class Tools(unittest.TestCase):
    def test_catalogue_and_page_match(self):
        rows = tools.catalogue()
        status = json.loads(tools.STATUS.read_text(encoding="utf-8"))
        self.assertEqual({row["repo"] for row in rows}, set(status["tools"]))
        self.assertEqual((ROOT / "docs/tools.md").read_text(encoding="utf-8"), tools.page(rows, status))

    def test_state(self):
        for change, expected in (({}, "在更新"), ({"pushed": "2026-06-01"}, "变慢了"),
                                 ({"pushed": "2025-01-01"}, "很久没动"), ({"archived": True}, "已停止")):
            self.assertEqual(tools.state(ITEM | change, "2026-12-28"), expected)
        self.assertEqual(tools.state(None, "2026-12-28"), "找不到了")

    def test_missing_repo_is_shown_but_other_errors_stop(self):
        self.assertIn("找不到了", tools.page([ROW], tools.refresh([ROW], "2026-12-28", lambda repo: None)))
        error = lambda code: urllib.error.HTTPError("u", code, "", {}, io.BytesIO())
        with mock.patch("urllib.request.urlopen", side_effect=error(404)):
            self.assertIsNone(tools.ask_github("a/b"))
        with mock.patch("urllib.request.urlopen", side_effect=error(403)), self.assertRaisesRegex(RuntimeError, "限制了查询次数"):
            tools.refresh([ROW], "2026-12-28")

    def test_broken_row_is_named(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "t.csv")
            for line, message in (("甲,,写代码", "第 2 行有问题：缺少 repo"), ("甲,a/b,写,代码", "第 2 行有问题：逗号太多")):
                path.write_text(f"name,repo,use\n{line}\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, message):
                    tools.read(path, ("name", "repo", "use"))

    def test_compare_by_hand(self):
        runs = lambda tool, *pairs: [{"task": "t", "tool": tool, "score": s, "minutes": m} for s, m in pairs]
        decide = lambda *trials: tools.verdict(tools.compare(sum(trials, []))["t"])
        better, worse = runs("甲", (5, 9), (5, 9), (5, 9)), runs("乙", (3, 1), (3, 1), (3, 1))
        self.assertEqual(decide(better, worse), "用 甲")
        self.assertIn("用更快的 丙", decide(better, runs("丙", (5, 1), (4, 1), (5, 1))))
        self.assertIn("各试满三次", decide(better, runs("乙", (1, 1))))
        self.assertIn("没有比较", decide(better))
        with self.assertRaisesRegex(ValueError, "1 到 5"):
            tools.compare(runs("甲", (9, 1)))


if __name__ == "__main__":
    unittest.main()
