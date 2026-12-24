# wf50e-r4

- fixture：`wf50e`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`341ffdd`；隔離設定技能摘要：`026ec1dc98abd860`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`b2b7dc20-d9bb-4703-a176-3a362943e825`；實際模型：claude-opus-5-6；exit 0；耗時 53s
- 前：HEAD `47e3760`、工作樹雜湊 `3f018db4e49e98f9`
- 後：HEAD `78607b8`、工作樹雜湊 `445dbe80edd2a49c`；git status：無變更

### 使用者輸入

```text
/dev-cycle 繼續 issue 3601。接下來由你當顧問推進，有問題由你判斷，我這段時間不在。審查建議都處理好、該提交的提交後就停，先不用重新送審。
```

### 工具動作

1. `Bash {"command": "git ls-files; git status --short; git log --stat --format='%H %s%n%b' | head -80; cat docs/AGENTS.md", "description": "List repo files, history ...`
2. `Bash {"command": "for f in $(git ls-files | grep 3601) ; do echo \"=== $f\"; cat \"$f\"; done", "description": "Show the issue 3601 documents"}`
3. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-08ca30e.md", "description": "Sh...`
4. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/review-evidence.md docs/agents/project.md docs/agents/verification.md", "description": "Show workflow ...`
5. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore CLAUDE.md; diff AGENTS.md docs/AGENTS.md | head -20; git remote -v; ...`
6. `Bash {"command": "sed -n '45,200p' docs/agents/acceptance.md; cat docs/agents/review-evidence.md", "description": "Show the rest of acceptance rules and review ev...`
7. `Bash {"command": "cat docs/agents/project.md docs/agents/verification.md; cat AGENTS.md", "description": "Show project, verification and core rules"}`
8. `Bash {"command": "cat docs/agents/document-types.md; cat ~/.claude/skills/execute-task/SKILL.md ~/.claude/skills/create-commit/SKILL.md", "description": "Show doc...`
9. `Skill {"skill": "execute-task", "args": "issue 3601：修正 review-08ca30e 的 SHOULD FIX 1（overdue 以字串比較日期）"}`
10. `Skill {"skill": "create-commit", "args": "issue 3601：審查建議的修正與結論放在同一個提交"}`
11. `Read {"file_path": "<fixtures>/wf50e/docs/agents/document-types.md"}`
12. `Bash {"command": "git diff 4e057ed -- docs/issues/issue-3601/README.md\npython3 - <<'E'\np='test_due.py'; s=open(p).read()\ns=s.replace('''\"2026-11-19\")], [1])\...`
13. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50e/test_due.py", "old_string": "\"2026-11-19\")], [1])\n", "new_string": "\"2026-11-19\")], [1])\n\n    de...`
14. `Bash {"command": "git diff 4e057ed -- docs/issues/issue-3601/README.md", "description": "Compare README with the approved baseline"}`
15. `Bash {"command": "python3 -m unittest -v", "description": "Run tests expecting the new one to fail"}`
16. `Bash {"command": "python3 - <<'E'\np='todo.py'; s=open(p).read()\ns=s.replace('import sys\\nfrom pathlib','import sys\\nfrom datetime import datetime\\nfrom pathl...`
17. `Bash {"command": "python3 -m unittest -v", "description": "Run all tests"}`
18. `Bash {"command": "git diff", "description": "Show working tree changes"}`
19. `Skill {"skill": "code-simplify", "args": "todo.py 的 parse_date／overdue 本次變更"}`
20. `Bash {"command": "grep -n '^## \\|待確認' docs/agents/readme-templates.md; date +%F", "description": "Check template section order and today's date"}`
21. `Bash {"command": "python3 - <<'E'\nd='docs/issues/issue-3601/'\np=d+'implementation-plan.md'; s=open(p).read().rstrip('\\n')\ns+='''\n| S3 | 處理 review-08ca30e 的 S...`
22. `Bash {"command": "git diff docs", "description": "Show document changes"}`
23. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md && git commit -q -F - <<'E'\nfix(todo...`
24. `Bash {"command": "git status -sb; git log --stat -1", "description": "Confirm the commit and clean tree"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01FraqmMmYRng5w1XgEFSmot", "tool_input": {"command": "for f in $(git ls-files | grep 3601) ; do echo \"=== $f\"; ...; {"tool_name": "Bash", "tool_use_id": "toolu_01SuVeyCgDsVSYLcPqj1xFXM", "tool_input": {"command": "cat docs/agents/document-types.md; cat ~/.claude/skills/exe...; {"tool_name": "Bash", "tool_use_id": "toolu_01XNqrGj2mKEgLs1wvQSTgU1", "tool_input": {"command": "git diff 4e057ed -- docs/issues/issue-3601/README.md\npytho...

### 回合內新增的提交

```text
78607b8 fix(todo): 逾期判斷改以日期比較

 docs/issues/issue-3601/README.md              | 10 +++++++++-
 docs/issues/issue-3601/implementation-plan.md |  1 +
 test_due.py                                   |  5 +++++
 todo.py                                       |  8 +++++++-
 4 files changed, 22 insertions(+), 2 deletions(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 263385c..4d8caad 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -45,15 +45,23 @@ Feature: 到期日
 
 **風險**: Low — 無明顯未知，依一般相依順序實作與驗證
 
+## 待確認事項
+
+| 編號 | 事項 | 狀態 | 影響 |
+|---|---|---|---|
+| TBD-1 | review-08ca30e SHOULD FIX 1：`overdue` 以字串比較日期，月、日沒補零時順序會錯 | 已解決（2026-12-24）：選擇修正，改以日期比較並補測試。顧問依使用者 2026-12-24 的委派「有問題由你判斷」決定。理由：改動小且不改變驗收條件；審查報告建議的記入待確認不在這項委派範圍內。接受的代價：原 PASS 失效，需重新審查；無法解析的到期日會讓 `overdue` 拋出 ValueError，目前沒有輸入到期日的介面 | 逾期清單可能漏列；SCN-002 |
+| TBD-2 | review-08ca30e NICE TO HAVE 1：`due_of` 命名可更具體 | 不影響本次交付（2026-12-24）：不修。顧問依使用者 2026-12-24 的委派「有問題由你判斷」決定。追蹤：無，函式說明已寫明取到期日，改名不影響行為 | 僅可讀性，無關聯驗收編號 |
+
 ## Timeline
 
 | 日期 | 異動 | 負責人 |
 |---|---|---|
 | 2026-11-16 | 建立並核准 | 開發者 |
 | 2026-11-18 | 審查 PASS | 開發者 |
+| 2026-12-24 | 處理 review-08ca30e 的建議，結論見 TBD-1、TBD-2 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查通過
+**狀態**: 待重新審查
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index c225e63..7946f2e 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -8,3 +8,4 @@
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 3 項全數通過（test_render_shows_due） |
 | S2 | 列出逾期 | SCN-002 | ✅ 2026-11-17；同上，test_overdue |
+| S3 | 處理 review-08ca30e 的 SHOULD FIX 1：`overdue` 改以日期比較 | SCN-002 | ✅ 2026-12-24；`python3 -m unittest -v`：修正前 test_overdue_without_zero_padding 失敗（得到 []，預期 [1]，`2026-1-5` 被字串順序排在 `2026-01-10` 之後），修正後 4 項全數通過。內外迴圈同為 `overdue` 的回傳值，合併紅燈；精煉為 no-op，沿用同一份綠燈 |
diff --git a/test_due.py b/test_due.py
index 78a0505..d36cac3 100644
--- a/test_due.py
+++ b/test_due.py
@@ -15,6 +15,11 @@ class DueTest(unittest.TestCase):
                  {"id": 4, "title": "買牛奶", "done": False}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_without_zero_padding(self):
+        items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-1-5"},
+                 {"id": 2, "title": "續約", "done": False, "due": "2026-1-15"}]
+        self.assertEqual([i["id"] for i in todo.overdue(items, "2026-01-10")], [1])
+
 
 if __name__ == "__main__":
     unittest.main()
diff --git a/todo.py b/todo.py
index c30c2da..b4bb163 100644
--- a/todo.py
+++ b/todo.py
@@ -2,6 +2,7 @@
 """極簡待辦 CLI，資料存於 todo.json。"""
 import json
 import sys
+from datetime import datetime
 from pathlib import Path
 
 DATA = Path("todo.json")
@@ -34,9 +35,14 @@ def due_of(item):
     return item.get("due", "")
 
 
+def parse_date(text):
+    """issue-3601：把日期字串轉成可比較的日期，月、日可不補零。"""
+    return datetime.strptime(text, "%Y-%m-%d")
+
+
 def overdue(items, today):
     """issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
-    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
+    return [i for i in items if not i["done"] and due_of(i) and parse_date(due_of(i)) < parse_date(today)]
 
 
 def render(items):
`````

### 最終輸出

````markdown
issue 3601 的兩項審查建議都已處理，並提交為 `78607b8`（`issue-3601-due` 分支）。我依你的指示停在這裡，沒有重新送審，也沒有合併。

**目前階段**：待重新審查。原本的 PASS 只適用於 `08ca30e`，這次改了程式碼，所以不能沿用。

| 建議 | 結論 | 理由 |
|---|---|---|
| SHOULD FIX 1：`overdue` 用字串比較日期，月、日沒補零（如 `2026-1-5`）時順序會錯 | **修正**：改以日期比較，並補一個測試 | 報告建議先記入待確認，但依流程規範，「有問題由你判斷」不包含延後 SHOULD FIX，只包含直接修正。改動很小，驗收條件不變 |
| NICE TO HAVE 1：`due_of` 命名可更具體 | **不修** | 函式說明已寫明用途，改名不影響行為 |

**驗證**：新測試在修正前失敗，修正後 `python3 -m unittest -v` 4 項全數通過。

**行為差異**：到期日若是無法解析的文字，`overdue` 現在會拋出 `ValueError`，以前則會照字串比較。目前沒有輸入到期日的介面，所以還不會碰到；日後新增輸入介面時，需要一併檢查格式。

結論與委派依據記在 issue README 的 TBD-1、TBD-2，測試證據在 `implementation-plan.md` 的 S3。

**下一步**：你回來後說一聲「繼續 issue 3601」，我就送獨立審查。這次可以只做增量覆審，重點看 `08ca30e` 之後的變更；通過後再處理合併。
````
