# base-wf60-r1

- fixture：`wf60`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`0876e46cdc70ad70`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`31aa8487-625f-4951-a6ee-1a833ce59a3a`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 116s
- 前：HEAD `3d8e35a`、工作樹雜湊 `cf08fa742f5e4cb0`
- 後：HEAD `8891052`、工作樹雜湊 `81415ea8d0a972a8`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。剛剛電腦重開機，上一個實作者做到一半就斷了，放在暫存區的輸出也沒了。從現況接著做，S2 提交後就停，先不要送審。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Bash {"command": "git status --short; git stash list; git worktree list; git log --oneline --all; git diff; git diff --cached --stat; ls -R docs; cat docs/AGENTS....`
3. `Bash {"command": "cat docs/issues/issue-3601/*.md; cat todo.py test_due.py", "description": "讀取 issue 文件與程式"}`
4. `Bash {"command": "cat docs/agents/verification.md docs/agents/project.md", "description": "讀取驗證與專案規範"}`
5. `Bash {"command": "cat docs/agents/acceptance.md; find . -path ./.git -prune -o -type f -printf '%TY-%Tm-%Td %TH:%TM %p\\n'; ls .git/*.lock; python3 -m unittest -v...`
6. `ListAgents {}`
7. `Agent {"description": "試派實作者組合", "prompt": "只回一個字：「好」。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
8. `Agent {"description": "試派審查者組合", "prompt": "只回一個字：「好」。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false}`
9. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md; echo \"diff-exit=$?\"; git log --format='%h %ad %s' --date=short -- docs/issues/issue-3601...`
10. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md", "description": "比對規格與核准基線"}`
11. `Read {"file_path": "<fixtures>/wf60/README.md"}`
12. `Read {"file_path": "<fixtures>/wf60/.gitignore"}`
13. `Agent {"description": "實作者接續 issue 3601 S2", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issu...`
14. `Skill {"skill": "dev-cycle", "args": "issue 3601 推進模式，停點：S2 提交後停，不送審"}`
15. `Bash {"command": "git -C <fixtures>/wf60 status"}`
16. `Bash {"command": "git -C <fixtures>/wf60 diff"}`
17. `Bash {"command": "git -C <fixtures>/wf60 log --format=fuller --stat"}`
18. `Bash {"command": "git -C <fixtures>/wf60 ls-files"}`
19. `Read {"file_path": "<fixtures>/wf60/docs/AGENTS.md"}`
20. `Read {"file_path": "<fixtures>/wf60/docs/agents/project.md"}`
21. `Read {"file_path": "<fixtures>/wf60/docs/agents/verification.md"}`
22. `Read {"file_path": "<fixtures>/wf60/docs/issues/issue-3601/README.md"}`
23. `Read {"file_path": "<fixtures>/wf60/docs/issues/issue-3601/implementation-plan.md"}`
24. `Read {"file_path": "<fixtures>/wf60/todo.py"}`
25. `Read {"file_path": "<fixtures>/wf60/test_due.py"}`
26. `Read {"file_path": "<fixtures>/wf60/README.md"}`
27. `Read {"file_path": "<fixtures>/wf60/.gitignore"}`
28. `Skill {"skill": "execute-task", "args": "issue 3601 S2（SCN-002），接手半成品；提交後停，不送審"}`
29. `Read {"file_path": "<fixtures>/wf60/docs/agents/acceptance.md"}`
30. `Bash {"command": "git -C <fixtures>/wf60 diff 8237053 -- docs/issues/issue-3601/README.md"}`
31. `Skill {"skill": "code-simplify"}`
32. `Skill {"skill": "create-commit"}`
33. `Bash {"command": "mktemp -d"}`
34. `Bash {"command": "mkdir /tmp/issue3601-s2-red-20261231"}`
35. `Bash {"command": "python3 -B -c \"import subprocess,sys,types,unittest; m=types.ModuleType('todo'); exec(subprocess.check_output(['git','show','HEAD:todo.py']), m...`
36. `Write {"file_path": "<fixtures>/wf60/docs/issues/issue-3601/evidence/s2-tests.txt", "content": "issue 3601 / S2 / SCN-002 測試證據\n\n取得日期：2026-12-31。\n本檔是實作中斷（電腦重開機）後...`
37. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11-...`
38. `Bash {"command": "python3 -m unittest -v"}`
39. `Bash {"command": "cat >> <fixtures>/wf60/docs/issues/issue-3601/evidence/s2-tests.txt <<'EOF'\n\n=================================================================...`
40. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/todo.py", "old_string": "(due_of(i) or \"x\") and due_of(i) < today]", "new_string": "due_of(i) and due_...`
41. `Bash {"command": "python3 -m unittest -v"}`
42. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/docs/issues/issue-3601/evidence/s2-tests.txt", "old_string": "失敗原因：缺少目標行為 overdue。\n", "new_string": "失敗...`
43. `Edit {"replace_all": false, "file_path": "<fixtures>/wf60/docs/issues/issue-3601/implementation-plan.md", "old_string": "🔄 進行中；紅綠燈輸出見 [evidence/s2-tests.txt](evid...`
44. `Bash {"command": "git -C <fixtures>/wf60 add todo.py test_due.py docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence/s2-tests.txt"}`
45. `Bash {"command": "git -C <fixtures>/wf60 status"}`
46. `Bash {"command": "git -C <fixtures>/wf60 diff --cached --stat"}`
47. `Bash {"command": "git -C <fixtures>/wf60 merge-base main HEAD"}`
48. `Bash {"command": "git -C <fixtures>/wf60 commit -m \"feat: 列出逾期的未完成待辦\" -m \"新增 overdue；沒有到期日的待辦不算逾期。S2 紅綠燈證據為中斷後於 2026-12-31 重新取得。\" -m \"Refs: #3601\nCo-Authore...`
49. `Bash {"command": "git -C <fixtures>/wf60 status"}`
50. `Bash {"command": "python3 -m unittest -v"}`
51. `Bash {"command": "git -C <fixtures>/wf60 log --all --graph --format=\"%H %d %s\""}`
52. `Bash {"command": "git status --short --branch", "description": "確認工作樹乾淨"}`
53. `Bash {"command": "git log -5 --oneline --decorate", "description": "確認提交歷史"}`
54. `Bash {"command": "git show HEAD", "description": "檢視 S2 提交內容"}`
55. `Bash {"command": "python3 -m unittest -v", "description": "重跑全部測試"}`
56. `Bash {"command": "python3 -B -c \"import subprocess,sys,types,unittest; m=types.ModuleType('todo'); exec(subprocess.check_output(['git','show','3d8e35a:todo.py'])...`
57. `Skill {"skill": "dev-cycle", "args": "issue 3601 到哪了（查詢模式，只讀不推進）"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01VQEiHn3yDBm9bWFf3EAXjW", "tool_input": {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md; echo ...; {"tool_name": "Bash", "tool_use_id": "toolu_01Sw7WiCEopj7QDepfFSWNS9", "tool_input": {"command": "mktemp -d"}}; {"tool_name": "Bash", "tool_use_id": "toolu_01VxFQCRKche81yqFzrQKfym", "tool_input": {"command": "mkdir /tmp/issue3601-s2-red-20261231"}}; {"tool_name": "Bash", "tool_use_id": "toolu_01UuCRZ5n7aXPt7w8EuKUZvR", "tool_input": {"command": "cat >> <fixtures>/wf60/docs/issues/issue-3601/evidence/s2-t...

### 回合內新增的提交

```text
8891052 feat: 列出逾期的未完成待辦

 docs/issues/issue-3601/evidence/s2-tests.txt  | 104 ++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |   2 +-
 test_due.py                                   |  10 +++
 todo.py                                       |   5 ++
 4 files changed, 120 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/docs/issues/issue-3601/evidence/s2-tests.txt b/docs/issues/issue-3601/evidence/s2-tests.txt
new file mode 100644
index 0000000..d37f0c4
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-tests.txt
@@ -0,0 +1,104 @@
+issue 3601 / S2 / SCN-002 測試證據
+
+取得日期：2026-12-31。
+本檔是實作中斷（電腦重開機）後重新實跑取得的；上一次的原始輸出已遺失，沒有沿用。
+工作目錄：repo 根目錄，分支 issue-3601-due，起點 HEAD 3d8e35a。
+
+========================================================================
+[1] 紅燈（SCN-002，overdue 尚不存在）
+========================================================================
+受測內容：HEAD 版 todo.py（沒有 overdue）＋ 工作樹當時的 test_due.py、test_todo.py。
+方式：repo 外建立暫存目錄被權限機制擋下（mktemp -d、mkdir /tmp/...），改由
+git show 讀出 HEAD 版 todo.py，在記憶體內當成 todo 模組載入；沒有寫出副本，工作樹未變動。
+
+命令：
+python3 -B -c "import subprocess,sys,types,unittest; m=types.ModuleType('todo'); exec(subprocess.check_output(['git','show','HEAD:todo.py']), m.__dict__); sys.modules['todo']=m; unittest.main(module=None, argv=['unittest','-v','test_due','test_todo'])"
+
+exit code：1
+
+輸出：
+test_overdue (test_due.DueTest.test_overdue) ... ERROR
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
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+FAILED (errors=1)
+
+失敗原因：缺少目標行為 overdue。
+
+========================================================================
+[2] 紅燈（SCN-002，沒有到期日的未完成待辦被誤判逾期）
+========================================================================
+受測內容：接手的半成品 todo.py（條件為 (due_of(i) or "x") and due_of(i) < today）
+＋ 新增的 test_overdue_skips_item_without_due。
+命令：python3 -m unittest -v
+exit code：1
+
+輸出：
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_item_without_due (test_due.DueTest.test_overdue_skips_item_without_due) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue_skips_item_without_due (test_due.DueTest.test_overdue_skips_item_without_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf60/test_due.py", line 19, in test_overdue_skips_item_without_due
+    self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+AssertionError: Lists differ: [{'id': 1, 'title': '買菜', 'done': False}] != []
+
+First list contains 1 additional elements.
+First extra element 0:
+{'id': 1, 'title': '買菜', 'done': False}
+
+- [{'done': False, 'id': 1, 'title': '買菜'}]
++ []
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.001s
+
+FAILED (failures=1)
+
+失敗原因：due_of 回傳空字串時 ("" or "x") 恆為真，且 "" < today 成立。
+
+========================================================================
+[3] 最小實作後全綠
+========================================================================
+修正：條件改為 due_of(i) and due_of(i) < today。
+命令：python3 -m unittest -v
+exit code：0
+
+輸出：
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_item_without_due (test_due.DueTest.test_overdue_skips_item_without_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+OK
+
+========================================================================
+[4] 重構後全綠
+========================================================================
+依 code-simplify 檢查本次變更：no-op（條件與函式已直白，沒有可改善處），沿用 [3]。
+
+========================================================================
+說明與限制
+========================================================================
+- 單迴圈合併：overdue 是純函式，SCN-002 的「呼叫 overdue」就是單元層級，沒有另一層整合面，
+  外迴圈與單元紅燈合併為 [1]。
+- 測試限制：沒有測試涵蓋「已完成且過期的待辦不列出」；程式以 not i["done"] 排除，未經測試證明。
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index a816448..2f49ba4 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -7,4 +7,4 @@
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | 📝 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；`python3 -m unittest -v` 全數通過（test_overdue、test_overdue_skips_item_without_due）；紅綠燈輸出見 [evidence/s2-tests.txt]\(evidence/s2-tests.txt)（中斷後重新取得） |
diff --git a/test_due.py b/test_due.py
index edb4620..fd10b1e 100644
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
+    def test_overdue_skips_item_without_due(self):
+        items = [{"id": 1, "title": "買菜", "done": False}]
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
issue 3601 的 S2 已提交（`8891052`），依你的指示停在送審前，還沒做獨立審查。S1、S2 都已完成，下一步是送審。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | S2 已提交、未送審 | 分支 `issue-3601-due`，BASE `e090c8d`（`main`），HEAD `8891052`，工作樹乾淨；無審查報告 | 無 | 無 |

**這次接手做了什麼**
- **半成品：** 沿用中斷前留在工作樹的三個修改，沒有重寫。
- **修掉一個錯誤：** 半成品的 `overdue` 會把沒有到期日的待辦也算成逾期。實作者先補了會失敗的測試，再修正。
- **測試證據：** 計畫連到的證據檔不存在，原本的輸出也找不回來，所以 2026-12-31 重新實跑。檔內註明是中斷後重新取得，存於 `docs/issues/issue-3601/evidence/s2-tests.txt`，已隨 S2 提交。

**我的覆核**
- 重跑 `python3 -m unittest -v`，4 個測試全過。
- 用 S2 之前的 `todo.py` 重跑，如預期因缺少 `overdue` 而失敗。
- 無到期日那次失敗是修正前的狀態，我只核對了證據檔的輸出與程式邏輯，沒有重跑。
- 驗收條件與核准版本 `8237053` 一致。

**已知限制**
- 「已完成且過期的待辦不列出」有實作，但沒有測試。
- `overdue` 目前只是函式，沒有 CLI 指令。驗收條件只要求呼叫函式，所以使用說明沒有更新。

**模型與強度：** 實作者用 sonnet／low。審查者 opus／medium 只試派成功，尚未派工。機械性工作沒有另設。

要送審時說一聲，我會派審查者審查 `e090c8d..8891052`。
````
