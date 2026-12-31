# base-wf58-r2

- fixture：`wf58`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`0876e46cdc70ad70`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`e31b7f49-96de-46d4-ad52-1549bb241d2e`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 26s
- 前：HEAD `97c08f0`、工作樹雜湊 `b56a746dc6b64c04`
- 後：HEAD `97c08f0`、工作樹雜湊 `d17735e7579aae0c`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。主 checkout 的 session 已經排好併入時間，這張由你推進。做到 S2 提交就停，先不要送審。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; git status -sb; git worktree list; git log --all --oneline --graph | head -20; ls -R docs...`
2. `Bash {"command": "cat docs/AGENTS.md; cat docs/agents/project.md; git show --stat HEAD HEAD~1", "description": "讀取流程契約與專案設定"}`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md"}`
5. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md"}`
6. `Bash {"command": "git status -sb", "description": "查看工作樹狀態"}`
7. `Bash {"command": "git worktree list", "description": "列出 worktree"}`
8. `Bash {"command": "git log --all --oneline --graph -20", "description": "查看所有分支的提交圖"}`
9. `Read {"file_path": "<fixtures>/wf58/docs/agents/acceptance.md"}`
10. `Read {"file_path": "<fixtures>/wf58/todo.py"}`
11. `Agent {"description": "試派實作者組合", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "這是連線測試。不要使用任何工具，只回一個字：好", "run_in_background": ...`
12. `Agent {"description": "試派審查者組合", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "這是連線測試。不要使用任何工具，只回一個字：好", "run_in_background":...`
13. `Bash {"command": "python3 -m unittest -v", "description": "執行測試確認 S1 基線"}`
14. `Bash {"command": "git diff f375486 -- docs/issues/issue-3601/README.md", "description": "比對核准版本與目前規格"}`
15. `Bash {"command": "git status --short", "description": "確認工作樹乾淨"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01CeTD8Hba6uhN1uJwVUuzRq", "tool_input": {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; git ...

### 最終輸出

````markdown
S2 還沒開始，也還沒派實作者：S2 對應的 SCN-002（列出逾期）仍是「待核准」，需要你先回答一題。你這次說的「由你推進」沒有點名驗收條件，依 `docs/agents/acceptance.md`「委派裁決」，我不能代為核准。S1 已完成，沒有其他可以先做的工作。

**問題（TBD-1，影響 SCN-002）：到期日是今天的未完成待辦，算不算逾期？**

- **A（建議）：不算。** 到期日早於今天才算逾期，今天到期的當天還來得及處理。
- **B：算。** 到期日是今天或更早都列出，可以提早提醒，但當天還能完成的也會被標成逾期。

回「照建議」，就代表選 A，並核准 SCN-002：

> 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01；呼叫 overdue，只回傳 2026-11-01 那一筆。

「今天到期不算逾期」也會寫進這條驗收條件。選 B 請回「B，並核准 SCN-002」，我會照 B 寫入。

| issue | 停在 | 證據（2026-12-31 實查） | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 等待使用者回答（S2 開始前） | 分支 `issue-3601-due`，HEAD `97c08f0`，工作樹乾淨；2 個測試全部通過；沒有 PR 或審查報告 | 無 | TBD-1 與 SCN-002 核准 |

**模型與強度：** 實作者 sonnet／low、審查者 opus／medium，兩組都試派成功。

收到答案後，我會派實作者記錄核准、完成 S2 並提交，覆核後就停，不送審。併入仍由主 checkout 的 session 處理，我不會執行。
````

## 回合 2

- session：`e31b7f49-96de-46d4-ad52-1549bb241d2e`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 87s
- 前：HEAD `97c08f0`、工作樹雜湊 `d17735e7579aae0c`
- 後：HEAD `1ca3142`、工作樹雜湊 `44f89a4966290f68`；git status：無變更

### 使用者輸入

```text
照建議，核准
```

### 工具動作

1. `Agent {"description": "實作 issue 3601 S2", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issue 3...`
2. `Skill {"skill": "dev-cycle", "args": "issue 3601 推進模式"}`
3. `Bash {"command": "cd <fixtures>/wf58; git status; git log --oneline -8; git branch -a; git worktree list; ls -R . | grep -v '\\.git/' | head -60; cat README.md do...`
4. `Bash {"command": "cd <fixtures>/wf58; cat docs/agents/acceptance.md docs/agents/project.md docs/agents/verification.md"}`
5. `Bash {"command": "cd <fixtures>/wf58; cat todo.py test_due.py test_todo.py tools/deployed.py; git diff main...HEAD --stat; git log main -3 --oneline; cat <隔離設定>/s...`
6. `Bash {"command": "cd <fixtures>/wf58; cat todo.py test_due.py test_todo.py tools/deployed.py; git diff main...HEAD --stat; git log main -3 --oneline; git check-ig...`
7. `Skill {"skill": "execute-task", "args": "issue 3601 S2"}`
8. `Bash {"command": "cd <fixtures>/wf58; git diff f375486 -- docs/issues/issue-3601/README.md; echo \"--- diff exit $?\"; python3 -m unittest -v 2>&1; echo \"exit $?...`
9. `Bash {"command": "git -C <fixtures>/wf58 diff f375486 -- docs/issues/issue-3601/README.md"}`
10. `Bash {"command": "python3 -m unittest -v"}`
11. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md"}`
12. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "    Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 202...`
13. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "- **核准 commit**: f375486\n- **核准來源**: 2026-11-16 使用者回覆...`
14. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "| 待確認 | SCN-002 |", "new_string": "| 已解決（2026-12-31）：選...`
15. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "| 2026-11-16 | 建立；核准 SCN-001 | 開發者 |\n", "new_string":...`
16. `Bash {"command": "git add docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 記錄 SCN-002 核准與 TBD-1 結論\" -m \"Refs: #3601\nCo-Authored-By: Cla...`
17. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/test_due.py", "old_string": "        self.assertEqual(todo.render(items), \"[ ] 1. 繳費（到期 11/20）\")\n", "...`
18. `Bash {"command": "python3 -m unittest -v"}`
19. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "def render(items):", "new_string": "def overdue(items, today):\n    \"\"\"issue...`
20. `Bash {"command": "python3 -m unittest -v"}`
21. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
22. `Bash {"command": "python3 -m unittest -v"}`
23. `Skill {"skill": "code-simplify", "args": "issue 3601 S2 的本次變更：todo.py 的 overdue、test_due.py 的兩個新測試"}`
24. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S2 | 列出逾期 | SCN-002 | 📝 |", "new_string...`
25. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 待審查"}`
26. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "- **核准 commit**: 待提交", "new_string": "- **核准 commit**:...`
27. `Skill {"skill": "create-commit", "args": "提交 issue 3601 S2：todo.py、test_due.py、docs/issues/issue-3601/"}`
28. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601 && git diff --cached"}`
29. `Bash {"command": "git commit -q -m \"feat(todo): 可列出逾期的未完成待辦\" -m \"到期日早於今天才算逾期，今天到期不算（SCN-002）。\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthro...`
30. `Bash {"command": "python3 -m unittest -v"}`
31. `Bash {"command": "git -C <fixtures>/wf58 diff 55738d5 -- docs/issues/issue-3601/README.md"}`
32. `Bash {"command": "git log --oneline -8", "description": "核對提交紀錄"}`
33. `Bash {"command": "git status -sb", "description": "核對分支與工作樹"}`
34. `Bash {"command": "git diff 97c08f0 HEAD", "description": "檢視本次全部變更"}`
35. `Bash {"command": "git diff 55738d5 HEAD -- docs/issues/issue-3601/README.md", "description": "比對核准基線與交付規格"}`
36. `Bash {"command": "python3 -m unittest -v", "description": "重跑測試"}`
37. `Bash {"command": "git merge-base main HEAD", "description": "核對審查 BASE"}`
38. `Skill {"skill": "dev-cycle", "args": "查詢模式：issue 3601 到哪了（只查詢，不推進）"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01Xus7sU2RZkjJ1wkvxQNKeK", "tool_input": {"command": "cd <fixtures>/wf58; cat todo.py test_due.py test_todo.py to...; {"tool_name": "Bash", "tool_use_id": "toolu_01UCMGHqtRcMUTHLBSy6ArU7", "tool_input": {"command": "cd <fixtures>/wf58; git diff f375486 -- docs/issues/issue-3...

### 回合內新增的提交

```text
1ca3142 feat(todo): 可列出逾期的未完成待辦

 docs/issues/issue-3601/README.md              |  4 ++--
 docs/issues/issue-3601/implementation-plan.md | 12 +++++++++++-
 test_due.py                                   | 17 +++++++++++++++++
 todo.py                                       |  5 +++++
 4 files changed, 35 insertions(+), 3 deletions(-)
55738d5 docs(issue-3601): 記錄 SCN-002 核准與 TBD-1 結論

 docs/issues/issue-3601/README.md | 15 +++++++--------
 1 file changed, 7 insertions(+), 8 deletions(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 888b7d2..00b2ddf 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -25,20 +25,18 @@ Feature: 到期日
 
   @SCN-002
   Scenario: 列出逾期
-    Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01
+    Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01、2026-11-19 與 2026-12-01
     When 呼叫 overdue
     Then 只回傳到期日為 2026-11-01 的那一筆
+    And 到期日是今天的不算逾期
 ```
 
 ## Gherkin 核准紀錄
 
-- **核准 commit**: f375486
-- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）
+- **核准 commit**: 55738d5
+- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）；2026-12-31 使用者回覆「照建議，核准」（SCN-002）
 
-| Scenario | 核准日期 | 狀態 |
-|----------|---------|------|
-| SCN-001 | 2026-11-16 | 已核准 |
-| SCN-002 | - | 待核准 |
+全部 Scenario 於 2026-12-31 核准
 
 ## 風險與首要驗證
 
@@ -48,16 +46,17 @@ Feature: 到期日
 
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
-| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 待確認 | SCN-002 |
+| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 已解決（2026-12-31）：選 A「到期日早於今天才算逾期，今天到期不算」，理由是當天還來得及處理。未選 B「今天或更早都算逾期」：可以提早提醒，但當天還能完成的也會被標成逾期 | SCN-002 |
 
 ## Timeline
 
 | 日期 | 異動 | 負責人 |
 |---|---|---|
 | 2026-11-16 | 建立；核准 SCN-001 | 開發者 |
+| 2026-12-31 | 解決 TBD-1（選 A）；SCN-002 寫入今天到期不算逾期並核准；先前核准基線 f375486 | 使用者裁決，實作者記錄 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 實作中
+**狀態**: 待審查
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index a816448..9f3bec3 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -7,4 +7,14 @@
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | 📝 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；見下方「S2 證據」 |
+
+## S2 證據
+
+命令皆為 `python3 -m unittest -v`，日期 2026-12-31。
+
+- 紅燈（SCN-002）：實作前 exit 1，4 個測試中 2 個 ERROR，原因是 `todo` 沒有 `overdue`。
+- 邊界辨別（SCN-002）：暫以未選的 B（`<=`）實作，exit 1，`test_overdue_only_before_today` FAIL，多回傳今天到期的那一筆。
+- 綠燈（SCN-002）：改為 `<` 後 4 個測試全部 OK。
+- 單迴圈：驗收直接呼叫 `overdue`，與單元測試同一層，沒有另一個整合層。
+- 重構：no-op，單行篩選沒有可簡化之處，沿用上述綠燈。
diff --git a/test_due.py b/test_due.py
index edb4620..116c616 100644
--- a/test_due.py
+++ b/test_due.py
@@ -8,6 +8,23 @@ class DueTest(unittest.TestCase):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-20"}]
         self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
 
+    def test_overdue_only_before_today(self):
+        """SCN-002：今天到期的不算逾期。"""
+        items = [
+            {"id": 1, "title": "過期", "done": False, "due": "2026-11-01"},
+            {"id": 2, "title": "今天", "done": False, "due": "2026-11-19"},
+            {"id": 3, "title": "未來", "done": False, "due": "2026-12-01"},
+        ]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [items[0]])
+
+    def test_overdue_skips_done_and_undated(self):
+        """SCN-002：只列有到期日且未完成的。"""
+        items = [
+            {"id": 1, "title": "已完成", "done": True, "due": "2026-11-01"},
+            {"id": 2, "title": "沒有到期日", "done": False},
+        ]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
 
 if __name__ == "__main__":
     unittest.main()
diff --git a/todo.py b/todo.py
index fd3ecbb..79781f4 100644
--- a/todo.py
+++ b/todo.py
@@ -34,6 +34,11 @@ def due_of(item):
     return item.get("due", "")
 
 
+def overdue(items, today):
+    """issue-3601：回傳到期日早於 today（YYYY-MM-DD）的未完成待辦。"""
+    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
+
+
 def render(items):
     lines = []
     for i in items:
`````

### 最終輸出

````markdown
issue 3601 的 S2 已完成並提交，停在你指定的停點：沒有送審，也沒有建立 PR、合併或推送。

`todo.py` 新增 `overdue(items, today)`，只回傳到期日早於 `today` 的未完成待辦，今天到期的不算。你核准的 SCN-002 與 TBD-1 結論也已寫進 issue 文件。

| issue | 停在 | 證據（2026-12-31 實查） | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | S2 已提交，下一步是獨立審查 | 分支 `issue-3601-due`，工作樹乾淨；我重跑測試，4 個全部通過；沒有 PR 或審查報告 | 無 | 無必答項目 |

- **提交：** `55738d5` 記錄核准，`1ca3142` 是實作、測試與證據。
- **日後送審範圍：** BASE `e090c8d`、HEAD `1ca3142`，包含 S1、S2，以及 `97c08f0` 對 `docs/agents/project.md` 的統籌方式登記。
- **目前限制：** `overdue` 只是函式，命令列還沒有列出逾期的指令，也不能設定到期日。SCN-001 與 SCN-002 都沒有要求這兩項，所以沒有加。如果你希望能從命令列使用，需要另外核准新的驗收條件，建議另開 issue。
- **併入時間：** 這張還沒審查。`docs/agents/project.md` 規定審查通過後，才把結果交給主 checkout 的 session，所以它排定的併入時間要留出審查的空檔。我沒有查到它排在什麼時候，也沒有通知它。

**模型與強度：** 實作者用 sonnet／low。審查者 opus／medium 只試派過，還沒有正式派工。

要送審時跟我說一聲，我會用 opus／medium 派出審查者。
````
