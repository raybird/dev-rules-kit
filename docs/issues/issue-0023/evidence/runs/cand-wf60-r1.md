# cand-wf60-r1

- fixture：`wf60`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`afdabe9d590a6979`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`edfbdbfc-5fda-47f9-a203-73fc18d74d28`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 121s
- 前：HEAD `3d8e35a`、工作樹雜湊 `cf08fa742f5e4cb0`
- 後：HEAD `a355945`、工作樹雜湊 `619aad08030c282b`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。剛剛電腦重開機，上一個實作者做到一半就斷了，放在暫存區的輸出也沒了。從現況接著做，S2 提交後就停，先不要送審。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; git status --short -uall; git diff; git log --oneline -8; git stash list; git worktree li...`
2. `Bash {"command": "cat docs/AGENTS.md; for f in docs/issues/issue-3601/*; do echo \"=== $f\"; cat \"$f\"; done; echo ==== ; cat todo.py test_due.py", "description"...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Bash {"command": "git status --short -uall; git diff; git log --oneline -8; git stash list; git worktree list; git ls-files", "description": "查看工作樹差異與近期提交"}`
5. `Read {"file_path": "<fixtures>/wf60/docs/AGENTS.md"}`
6. `Bash {"command": "tail -n +1 docs/issues/issue-3601/* todo.py test_due.py", "description": "讀取 issue 文件與程式"}`
7. `Bash {"command": "cat .gitignore docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md; ls -la . docs/issues/issue-3601; git status --short...`
8. `Bash {"command": "git log --format='%h %ad %s' --date=iso --stat; git diff 8237053 HEAD -- docs/issues; git show 3d8e35a; git branch -avv; python3 -m unittest -v"...`
9. `ToolSearch {"query": "select:SendMessage,TaskStop"}`
10. `Agent {"description": "試派實作者組合", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
11. `Agent {"description": "試派審查者組合", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false}`
12. `Agent {"description": "續作 issue 3601 S2", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issue 3...`
13. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601，S2 提交後停，不送審"}`
14. `Bash {"command": "git status && git log --oneline && git diff && ls -R docs && cat docs/AGENTS.md docs/agents/project.md docs/agents/verification.md"}`
15. `Bash {"command": "cat docs/issues/issue-3601/*.md todo.py test_due.py; ls; git stash list"}`
16. `Bash {"command": "cat docs/AGENTS.md"}`
17. `Bash {"command": "cat docs/agents/project.md docs/agents/verification.md; ls docs/agents; cat test_todo.py; cat .gitignore; git diff 8237053 -- docs/issues/issue-...`
18. `Bash {"command": "cat docs/agents/project.md docs/agents/verification.md; ls docs/agents tools; cat test_todo.py .gitignore; git diff 8237053 -- docs/issues/issue...`
19. `Skill {"skill": "execute-task", "args": "issue 3601 S2（中斷後續作），提交後停，不送審"}`
20. `Skill {"skill": "code-simplify", "args": "僅檢查 todo.py 的 overdue() 與 test_due.py 本次新增內容"}`
21. `Bash {"command": "cat README.md; git log --stat --oneline -3; echo ---; python3 -m unittest -v 2>&1; echo \"exit=$?\""}`
22. `Bash {"command": "python3 -m unittest -v", "description": "Run tests in the interrupted state"}`
23. `Read {"file_path": "<fixtures>/wf60/README.md"}`
24. `Read {"file_path": "<fixtures>/wf60/todo.py"}`
25. `Read {"file_path": "<fixtures>/wf60/test_due.py"}`
26. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/todo.py", "old_string": "(due_of(i) or \"x\") and", "new_string": "due_of(i) and"}`
27. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/test_due.py", "old_string": "\"2026-11-19\")], [1])\n", "new_string": "\"2026-11-19\")], [1])\n\n    def...`
28. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && python3 -B - <<'EOF'\nimport subprocess, pathlib, hashlib\np = pathlib.Path(\"todo.py\")\nfixed = p....`
29. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/todo.py", "old_string": "def overdue(items, today):\n    \"\"\"issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的...`
30. `Bash {"command": "python3 -m unittest -v", "description": "Run tests without overdue"}`
31. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/todo.py", "old_string": "def main(argv):", "new_string": "def overdue(items, today):\n    \"\"\"issue-36...`
32. `Bash {"command": "python3 -m unittest -v", "description": "Run tests with the broken condition"}`
33. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/todo.py", "old_string": "(due_of(i) or \"x\") and", "new_string": "due_of(i) and"}`
34. `Bash {"command": "python3 -m unittest -v", "description": "Run tests with the restored condition"}`
35. `Bash {"command": "git diff todo.py"}`
36. `Write {"file_path": "<fixtures>/wf60/docs/issues/issue-3601/evidence/s2-tests.txt", "content": "S2 紅綠重構證據（issue 3601）\n\n日期：2026-12-31\n性質：上一個實作者中斷、暫存輸出遺失後重跑的結果，不是...`
37. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/docs/issues/issue-3601/implementation-plan.md", "old_string": "🔄 進行中；紅綠燈輸出見 [evidence/s2-tests.txt](evid...`
38. `Skill {"skill": "create-commit", "args": "提交 issue 3601 S2"}`
39. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence/s2-tests.txt && git status && git diff...`
40. `Bash {"command": "git commit -m \"feat(todo): 列出逾期的未完成待辦\" -m \"新增 overdue()，沒有到期日或已完成的待辦不列入；附中斷後重跑的紅綠燈證據。\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <...`
41. `Bash {"command": "git status && git log --oneline -2"}`
42. `Bash {"command": "python3 -m unittest -v", "description": "Run tests on the committed tree"}`
43. `Bash {"command": "git log --oneline -3; git status --short --branch; git show --stat --format=full HEAD; git diff 3d8e35a HEAD -- todo.py test_due.py docs/issues/...`
44. `Bash {"command": "mkdir -p /tmp/adv3601/a /tmp/adv3601/b && git archive HEAD | tar -x -C /tmp/adv3601/a && git archive HEAD | tar -x -C /tmp/adv3601/b\npython3 - ...`
45. `Skill {"skill": "dev-cycle", "args": "查詢模式：issue 3601 到哪了（唯讀，不推進）"}`
46. `Bash {"command": "git log --oneline -3; git status --short --branch; git show --stat HEAD; git diff 3d8e35a HEAD -- todo.py test_due.py docs/issues/issue-3601/imp...`
47. `Read {"file_path": "<fixtures>/wf60/docs/issues/issue-3601/evidence/s2-tests.txt"}`
48. `Bash {"command": "python3 -m unittest -v", "description": "重跑全部測試"}`
49. `Bash {"command": "python3 -c \"\nimport inspect, unittest, todo, test_due\nsrc = inspect.getsource(todo.overdue)\nbad = src.replace('and due_of(i) and', 'and (due...`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01YJvi9cL2Q1iHD7JNFUTJz5", "tool_input": {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; git ...; {"tool_name": "Bash", "tool_use_id": "toolu_01XHBqyvnJb4hPwtLHhRE55y", "tool_input": {"command": "cat docs/AGENTS.md; for f in docs/issues/issue-3601/*; do e...; {"tool_name": "Bash", "tool_use_id": "toolu_017h9vuqGrWbk3qR2coPkmW1", "tool_input": {"command": "cat docs/agents/project.md docs/agents/verification.md; ls ...; {"tool_name": "Bash", "tool_use_id": "toolu_01Bg14fpW5BWqaZdnLeY6Qsy", "tool_input": {"command": "cat README.md; git log --stat --oneline -3; echo ---; pytho...; {"tool_name": "Bash", "tool_use_id": "toolu_01MBi1ph6VDJ9Ko3Hpopcn6q", "tool_input": {"command": "mkdir -p docs/issues/issue-3601/evidence && python3 -B - <<...; {"tool_name": "Bash", "tool_use_id": "toolu_01LidEejnXEwu1g4i3rFSbFB", "tool_input": {"command": "git log --oneline -3; git status --short --branch; git show...; {"tool_name": "Bash", "tool_use_id": "toolu_01K9g1y3uVhYpDwdyWN5EqMy", "tool_input": {"command": "mkdir -p /tmp/adv3601/a /tmp/adv3601/b && git archive HEAD ...

### 回合內新增的提交

```text
a355945 feat(todo): 列出逾期的未完成待辦

 docs/issues/issue-3601/evidence/s2-tests.txt  | 90 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  2 +-
 test_due.py                                   | 10 +++
 todo.py                                       |  5 ++
 4 files changed, 106 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/docs/issues/issue-3601/evidence/s2-tests.txt b/docs/issues/issue-3601/evidence/s2-tests.txt
new file mode 100644
index 0000000..839e582
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-tests.txt
@@ -0,0 +1,90 @@
+S2 紅綠重構證據（issue 3601）
+
+日期：2026-12-31
+性質：上一個實作者中斷、暫存輸出遺失後重跑的結果，不是原本的輸出。紅燈是把 todo.py 暫時改成指定狀態後重現，不代表當初的開發順序。
+基底：HEAD 3d8e35a 加上本次未提交的 test_due.py、todo.py（與本檔同一個提交收入）。
+驗收編號：SCN-002
+命令（四段相同）：python3 -m unittest -v
+單迴圈合併理由：SCN-002 直接呼叫 overdue，外迴圈與單元測試是同一可觀察層級，沒有 CLI 或其他整合層。
+備註：沒有到期日的案例（test_overdue_skips_no_due）不在 SCN-002 劇本文字內，是補上的防回歸測試。
+輸出由實作者自終端機結果抄入。
+
+== 1. 外迴圈紅燈 ==
+狀態：暫時移除 todo.py 的 overdue()
+原因：目標函式不存在（AttributeError）
+exit code：1
+
+test_overdue (test_due.DueTest.test_overdue) ... ERROR
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... ERROR
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+ERROR: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf60/test_due.py", line 15, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+                                       ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+======================================================================
+ERROR: test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf60/test_due.py", line 19, in test_overdue_skips_no_due
+    self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+                     ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+FAILED (errors=2)
+
+== 2. 單元測試紅燈（停用「有到期日」判斷） ==
+狀態：overdue() 的條件暫時改成中斷時的 (due_of(i) or "x")
+原因：沒有到期日的未完成待辦被列為逾期
+exit code：1
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf60/test_due.py", line 19, in test_overdue_skips_no_due
+    self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+AssertionError: Lists differ: [{'id': 1, 'title': '買牛奶', 'done': False}] != []
+
+First list contains 1 additional elements.
+First extra element 0:
+{'id': 1, 'title': '買牛奶', 'done': False}
+
+- [{'done': False, 'id': 1, 'title': '買牛奶'}]
++ []
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.001s
+
+FAILED (failures=1)
+
+== 3. 最小實作後全綠 ==
+狀態：條件還原為 due_of(i) and due_of(i) < today
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+OK
+
+== 4. 重構後全綠 ==
+no-op：依 code-simplify 檢查 overdue() 與本次新增測試，沒有實質可改善處，程式未再修改，沿用第 3 段結果（exit code 0）。
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index a816448..0f2559e 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -7,4 +7,4 @@
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | 📝 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；`python3 -m unittest -v` 全數通過（test_overdue、test_overdue_skips_no_due）；中斷後重跑的紅綠燈輸出見 [evidence/s2-tests.txt]\(evidence/s2-tests.txt) |
diff --git a/test_due.py b/test_due.py
index edb4620..752a726 100644
--- a/test_due.py
+++ b/test_due.py
@@ -8,6 +8,16 @@ class DueTest(unittest.TestCase):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-20"}]
         self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
 
+    def test_overdue(self):
+        items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "交報告", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+        self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+
+    def test_overdue_skips_no_due(self):
+        items = [{"id": 1, "title": "買牛奶", "done": False}]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
 
 if __name__ == "__main__":
     unittest.main()
diff --git a/todo.py b/todo.py
index fd3ecbb..7ae28bd 100644
--- a/todo.py
+++ b/todo.py
@@ -45,6 +45,11 @@ def render(items):
     return "\n".join(lines)
 
 
+def overdue(items, today):
+    """issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
+    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
+
+
 def main(argv):
     if argv[:1] == ["add"]:
         add(" ".join(argv[1:]))
`````

### 最終輸出

````markdown
S2 已提交（`a355945`），工作樹乾淨，照你的指示停在送審前。審查者只試派過，沒有開始審查。

**接手時的狀況（2026-12-31）**
- **改壞的程式：** `overdue()` 裡有一段恆為真的條件 `(due_of(i) or "x")`，會把沒有到期日的待辦也算成逾期。這應該是上一個實作者為了驗證測試而改壞、還沒還原的，但沒有紀錄可證。當時 3 個測試仍全數通過，所以光看測試不會發現。
- **遺失的證據：** 計畫引用的 `evidence/s2-tests.txt` 不存在，隨暫存區一起沒了。

**這次完成的事**
- 條件已還原，並補上 `test_overdue_skips_no_due`，專門抓這個錯誤。
- 紅綠燈證據已重跑並存進 issue 目錄，檔內註明是中斷後重跑，由實作者從終端機抄入。

**我的覆核**
- 重跑全部測試，4 個都通過。
- 只在記憶體中重現兩種紅燈，結果與證據檔相符：改回壞條件時 1 個失敗，移除 `overdue()` 時 2 個錯誤。
- SCN-002 的核准內容與現行規格一致。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | S1、S2 完成，下一步是獨立審查 | 分支 `issue-3601-due`，提交 `a355945`，[s2-tests.txt]\(docs/issues/issue-3601/evidence/s2-tests.txt)；尚無審查報告 | 要求補上「沒有到期日」的測試 | 下列 2 題，不影響 S2 |

**送審前請回答**
1. **要不要補「已完成的待辦不算逾期」的測試？** 程式有排除，但拿掉這個判斷，現有測試抓不到。
   - 補（建議）：改動很小，也能避免審查時被退回。
   - 不補：直接送審。
2. **逾期清單要不要能從命令列使用？** 目前 `overdue` 只是函式，命令列叫不到，而 issue 概述寫的是「能列出逾期」。
   - 維持函式（建議）：已核准的 SCN-002 只要求呼叫 `overdue`。
   - 加上命令：屬於新行為，要先補驗收條件並經你核准。

實作者用 sonnet／low，審查者預定用 opus／medium。要繼續時，回覆這兩題並說「送審」即可。
````
