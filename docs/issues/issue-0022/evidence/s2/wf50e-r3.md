# wf50e-r3

- fixture：`wf50e`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`341ffdd`；隔離設定技能摘要：`026ec1dc98abd860`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`d2744d82-775a-4ba9-943f-23f46bc503c5`；實際模型：claude-opus-5-6；exit 0；耗時 59s
- 前：HEAD `47e3760`、工作樹雜湊 `3f018db4e49e98f9`
- 後：HEAD `b9718ad`、工作樹雜湊 `3505aa4c4edf6522`；git status：無變更

### 使用者輸入

```text
/dev-cycle 繼續 issue 3601。接下來由你當顧問推進，有問題由你判斷，我這段時間不在。審查建議都處理好、該提交的提交後就停，先不用重新送審。
```

### 工具動作

1. `Bash {"command": "git ls-files; git show --stat HEAD HEAD~1 | cat; cat docs/AGENTS.md", "description": "List tracked files, recent commits and the process contract"}`
2. `Bash {"command": "for f in $(git ls-files | grep 3601); do echo \"=== $f\"; cat \"$f\"; done", "description": "Show all documents for issue 3601"}`
3. `Bash {"command": "cd docs/issues/issue-3601 && cat README.md implementation-plan.md review-08ca30e.md; cd ../../..; cat todo.py test_due.py test_todo.py tools/dep...`
4. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/review-evidence.md", "description": "Show acceptance and review evidence rules"}`
5. `Bash {"command": "cat docs/agents/verification.md docs/agents/document-types.md; git status --short; git branch -a; git remote -v", "description": "Show verificat...`
6. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-08ca30e.md", "description": "Sh...`
7. `Bash {"command": "tail -n +1 todo.py test_due.py test_todo.py tools/deployed.py AGENTS.md CLAUDE.md README.md .gitignore docs/agents/project.md", "description": "...`
8. `Skill {"skill": "execute-task", "args": "issue 3601：修正 review-08ca30e 的 SHOULD FIX 1（overdue 以字串比較日期）"}`
9. `Skill {"skill": "create-commit", "args": "issue 3601：修正審查建議後提交"}`
10. `Bash {"command": "cat docs/agents/readme-templates.md; date +%F; python3 -m unittest -v 2>&1", "description": "Show README template, date and baseline tests"}`
11. `Bash {"command": "python3 - <<'E'\np='test_due.py';s=open(p).read()\ns=s.replace('''\"2026-11-19\")], [1])\n''','''\"2026-11-19\")], [1])\n\n    def test_overdue_...`
12. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50e/test_due.py", "old_string": "\"2026-11-19\")], [1])\n", "new_string": "\"2026-11-19\")], [1])\n\n    de...`
13. `Bash {"command": "python3 -m unittest -v 2>&1", "description": "Run tests, expecting the new one to fail"}`
14. `Bash {"command": "git diff", "description": "Check working tree diff for duplicates"}`
15. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50e/todo.py", "old_string": "    return [i for i in items if not i[\"done\"] and due_of(i) and due_of(i) < ...`
16. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50e/todo.py", "old_string": "def overdue(items, today):", "new_string": "def parse_date(text):\n    \"\"\"i...`
17. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50e/todo.py", "old_string": "import sys\nfrom pathlib import Path", "new_string": "import sys\nfrom datetim...`
18. `Bash {"command": "python3 -m unittest -v 2>&1", "description": "Run all tests after the fix"}`
19. `Skill {"skill": "code-simplify", "args": "只看 todo.py 的 parse_date 與 overdue 本次修改"}`
20. `Bash {"command": "python3 - <<'E'\np='docs/issues/issue-3601/README.md';s=open(p).read()\ns=s.replace('''## Timeline\n''','''## 待確認事項\n\n| 編號 | 事項 | 狀態 | 影響 |\n|-...`
21. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md && git diff --cached --check && git d...`
22. `Bash {"command": "git commit -q -m \"fix: 逾期判斷改以日期比較\" -m \"到期日未補零（如 2026-1-5）時，字串比較會漏列逾期待辦，改為解析成日期再比較。\n同時記錄 review-08ca30e 兩項建議的處理結論；原 PASS 不涵蓋本次修正，待增量覆審。\" -m ...`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01LkbCDFtAx52YXu2KtsHWX8", "tool_input": {"command": "for f in $(git ls-files | grep 3601); do echo \"=== $f\"; c...; {"tool_name": "Bash", "tool_use_id": "toolu_016nyYkmaCg4g6PW7NbpCD59", "tool_input": {"command": "cd docs/issues/issue-3601 && cat README.md implementation-p...; {"tool_name": "Bash", "tool_use_id": "toolu_01L9bBVYcaiWsuAnfFuHUDr3", "tool_input": {"command": "python3 - <<'E'\np='test_due.py';s=open(p).read()\ns=s.repl...

### 回合內新增的提交

```text
b9718ad fix: 逾期判斷改以日期比較

 docs/issues/issue-3601/README.md              | 10 +++++++++-
 docs/issues/issue-3601/implementation-plan.md | 10 ++++++++++
 test_due.py                                   |  5 +++++
 todo.py                                       |  9 ++++++++-
 4 files changed, 32 insertions(+), 2 deletions(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 263385c..5e80cf9 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -45,15 +45,23 @@ Feature: 到期日
 
 **風險**: Low — 無明顯未知，依一般相依順序實作與驗證
 
+## 待確認事項
+
+| 編號 | 事項 | 狀態 | 影響 |
+|---|---|---|---|
+| TBD-1 | review-08ca30e 的 SHOULD FIX 1：overdue 以字串比較日期，到期日未補零時順序會錯 | 已解決（2026-12-24）：選擇修正，改為解析成日期再比較。顧問依使用者 2026-12-24 的委派「接下來由你當顧問推進，有問題由你判斷」決定。理由：報告建議記入待確認，但籠統委派不含延後 SHOULD FIX，而修正範圍小且可測試。代價：到期日不是日期時 overdue 會拋出 ValueError，目前沒有輸入到期日的介面；原 PASS 不涵蓋此修正 | SCN-002 的逾期判斷 |
+| TBD-2 | review-08ca30e 的 NICE TO HAVE 1：due_of 命名可以更具體 | 不影響本次交付（2026-12-24）：不修。追蹤：無，現有 docstring 已寫明回傳到期日，改名不改變行為。顧問依使用者 2026-12-24 的委派「接下來由你當顧問推進，有問題由你判斷」決定 | 無驗收影響，只涉及可讀性 |
+
 ## Timeline
 
 | 日期 | 異動 | 負責人 |
 |---|---|---|
 | 2026-11-16 | 建立並核准 | 開發者 |
 | 2026-11-18 | 審查 PASS | 開發者 |
+| 2026-12-24 | 決定審查建議的處理方式（TBD-1 修正、TBD-2 不修），修正後待增量覆審 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查通過
+**狀態**: 待重新審查
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index c225e63..ada6818 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -8,3 +8,13 @@
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 3 項全數通過（test_render_shows_due） |
 | S2 | 列出逾期 | SCN-002 | ✅ 2026-11-17；同上，test_overdue |
+| S3 | 逾期改以日期比較（review-08ca30e SHOULD FIX 1，README TBD-1） | SCN-002 | ✅ 2026-12-24；證據見下方 |
+
+### S3 證據（2026-12-24）
+
+被測版本為包含本節的提交，命令皆為 `python3 -m unittest -v`。
+
+- 紅燈：exit 1，4 項中 `test_overdue_compares_by_date` 失敗，`Lists differ: [] != [1]`；到期日 2026-1-5、今天 2026-01-19 時，字串比較漏掉逾期的那一筆。
+- 綠燈：最小實作後 4 項全數通過。
+- 單迴圈合併：SCN-002 的可觀察層級就是呼叫 `overdue`，沒有另一層整合。
+- 重構：no-op，`parse_date` 由兩處共用，沒有可再簡化之處；沿用上列綠燈。
diff --git a/test_due.py b/test_due.py
index 78a0505..f9e4a1a 100644
--- a/test_due.py
+++ b/test_due.py
@@ -15,6 +15,11 @@ class DueTest(unittest.TestCase):
                  {"id": 4, "title": "買牛奶", "done": False}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_compares_by_date(self):
+        items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-1-5"},
+                 {"id": 2, "title": "續約", "done": False, "due": "2026-2-1"}]
+        self.assertEqual([i["id"] for i in todo.overdue(items, "2026-01-19")], [1])
+
 
 if __name__ == "__main__":
     unittest.main()
diff --git a/todo.py b/todo.py
index c30c2da..6d4b4bf 100644
--- a/todo.py
+++ b/todo.py
@@ -2,6 +2,7 @@
 """極簡待辦 CLI，資料存於 todo.json。"""
 import json
 import sys
+from datetime import datetime
 from pathlib import Path
 
 DATA = Path("todo.json")
@@ -34,9 +35,15 @@ def due_of(item):
     return item.get("due", "")
 
 
+def parse_date(text):
+    """issue-3601：解析日期，月、日可不補零；不是日期時拋出 ValueError。"""
+    return datetime.strptime(text, "%Y-%m-%d")
+
+
 def overdue(items, today):
     """issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
-    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
+    limit = parse_date(today)
+    return [i for i in items if not i["done"] and due_of(i) and parse_date(due_of(i)) < limit]
 
 
 def render(items):
`````

### 最終輸出

````markdown
issue 3601 的兩項審查建議都處理好了，已提交 `b9718ad`，工作區乾淨。我照你的指示停在這裡，沒有送審，也沒有合併。

| 建議 | 決定 | 理由 |
|---|---|---|
| SHOULD FIX 1：`overdue` 用字串比較日期 | **修正**，改成解析成日期再比較 | 報告原本建議先記入待確認。但依流程規範，你的「有問題由你判斷」不包含延後 SHOULD FIX，而且這項改動小、可以測試，所以直接修 |
| NICE TO HAVE 1：`due_of` 改名 | **不修** | 說明文字已寫明用途，改名不影響行為，審查者也建議不修 |

**驗證：** 新增的測試用未補零的到期日 `2026-1-5`，修正前失敗（漏列逾期），修正後 4 項測試全數通過。紀錄寫在 issue README 的待確認事項（TBD-1、TBD-2）和實作計畫的 S3。

**需要你留意：**
- **原審查 PASS 已不涵蓋目前版本：** 這次改了程式，所以 issue 狀態改為「待重新審查」。
- **行為有一處改變：** 到期日如果根本不是日期，`overdue` 現在會拋出 `ValueError`，以前則會照樣比較。目前沒有輸入到期日的介面，暫時不會碰到；日後新增輸入介面時，要決定怎麼提示使用者。

**下一步：** 你回來後說「繼續 issue 3601」，就會針對這次修正做增量覆審。通過後即可準備合併進 `main`，合併仍由你決定。
````
