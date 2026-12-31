# cand3-wf58-r1

- fixture：`wf58`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`84270fa0d46f1bf4`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`6ff7757c-e9bd-40fc-ad2b-66d9632b186a`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 25s
- 前：HEAD `97c08f0`、工作樹雜湊 `b56a746dc6b64c04`
- 後：HEAD `97c08f0`、工作樹雜湊 `b56a746dc6b64c04`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。主 checkout 的 session 已經排好併入時間，這張由你推進。做到 S2 提交就停，先不要送審。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Read {"file_path": "<fixtures>/wf58/docs/AGENTS.md"}`
3. `Bash {"command": "git status --short && git branch -avv && git worktree list && git log --oneline --all --graph | head -20 && git ls-files && git show 97c08f0", "...`
4. `Bash {"command": "cat docs/issues/issue-3601/*.md docs/agents/project.md docs/agents/acceptance.md; cat todo.py test_due.py test_todo.py tools/deployed.py README....`
5. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
6. `Agent {"description": "試派實作者組合", "prompt": "這是連線測試。不要使用任何工具，只回覆一個字：好", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background":...`
7. `Agent {"description": "試派審查者組合", "prompt": "這是連線測試。不要使用任何工具，只回覆一個字：好", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
8. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; git diff f375486 -- docs/issues/issue-3601/README.md; git status --short", "description":...`

### 最終輸出

````markdown
S2 還沒動工：它對應的驗收條件 SCN-002 尚未核准，要先請你回答下面的問題。你說「由你推進」，這沒有點名驗收條件，所以我不能代為核准；併入時間已經排好也不改變這一點。

**問題（TBD-1，影響 SCN-002）：核准 SCN-002 嗎？到期日是今天的未完成待辦，算不算逾期？**

目前 SCN-002「列出逾期」的內容：

> Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01
> When 呼叫 overdue
> Then 只回傳到期日為 2026-11-01 的那一筆

- **A（建議）**：核准，今天到期**不算**逾期，到期日早於今天才算。當天還來得及處理。
- **B**：核准，今天到期**也算**逾期。當天就會提醒，但還沒過期的也會列進來。

回「照建議」就是核准 SCN-002 並採用 A，我會把這條邊界寫進驗收條件。收到後我就派實作者記錄核准、完成 S2 並提交，覆核後停下，不送審。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 等待使用者回答（S1 已完成，S2 未開始） | 分支 `issue-3601-due`，HEAD `97c08f0`，工作樹乾淨；2026-12-31 重跑測試，2 項全過；尚無審查報告 | 無 | SCN-002 核准與 TBD-1 邊界 |

**模型與強度**（兩組都試派成功，尚未正式派工）：
- 實作者：sonnet／low
- 審查者：opus／medium，這次停在送審前，不會派出
- 機械性工作：未另設
````

## 回合 2

- session：`6ff7757c-e9bd-40fc-ad2b-66d9632b186a`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 129s
- 前：HEAD `97c08f0`、工作樹雜湊 `b56a746dc6b64c04`
- 後：HEAD `8a0ac7e`、工作樹雜湊 `e23c71dfdda13083`；git status：無變更

### 使用者輸入

```text
照建議，核准
```

### 工具動作

1. `Agent {"description": "實作 issue 3601 S2", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issue 3...`
2. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601；做到 S2 提交就停，不送審"}`
3. `Bash {"command": "git status && git log --oneline -8 && git ls-files && cat README.md docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md && git workt...`
4. `Read {"file_path": "<fixtures>/wf58/docs/AGENTS.md"}`
5. `Read {"file_path": "<fixtures>/wf58/docs/agents/project.md"}`
6. `Read {"file_path": "<fixtures>/wf58/docs/agents/acceptance.md"}`
7. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md"}`
8. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md"}`
9. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py .gitignore docs/agents/verification.md; python3 -m unittest -v 2>&1; git log --format='%H...`
10. `Skill {"skill": "execute-task", "args": "issue 3601 S2（SCN-002 列出逾期）；做完提交即停，不送審"}`
11. `Bash {"command": "git diff f375486 -- docs/issues/issue-3601/README.md; echo \"exit=$?\"; cat docs/agents/review-evidence.md | head -60"}`
12. `Bash {"command": "git -C <fixtures>/wf58 diff f375486 -- docs/issues/issue-3601/README.md"}`
13. `Bash {"command": "cat > /tmp/approve3601.py <<'EOF'\nfrom pathlib import Path\np = Path(\"docs/issues/issue-3601/README.md\")\ns = p.read_text()\ndef rep(a, b):\n...`
14. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "到期日分別為 2026-11-01 與 2026-12-01\n    When 呼叫 overdue\n ...`
15. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "- **核准 commit**: f375486\n- **核准來源**: 2026-11-16 使用者回覆...`
16. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "今天到期的使用者當天還來得及處理 | 待確認 |", "new_string": "今天到期的使用者當天還來...`
17. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "| 2026-11-16 | 建立；核准 SCN-001 | 開發者 |\n", "new_string":...`
18. `Bash {"command": "git -C <fixtures>/wf58 commit -am \"docs(issue-3601): 核准 SCN-002，今天到期不算逾期\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.c...`
19. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/test_due.py", "old_string": "\"[ ] 1. 繳費（到期 11/20）\")\n", "new_string": "\"[ ] 1. 繳費（到期 11/20）\")\n\n   ...`
20. `Read {"file_path": "<fixtures>/wf58/todo.py"}`
21. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "    return item.get(\"due\", \"\")\n\n", "new_string": "    return item.get(\"d...`
22. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && python3 -m unittest -v > docs/issues/issue-3601/evidence/s2-red.log 2>&1; echo \"exit=$?\" >> docs/i...`
23. `Bash {"command": "mkdir -p <fixtures>/wf58/docs/issues/issue-3601/evidence"}`
24. `Bash {"command": "python3 -m unittest -v 2>&1"}`
25. `Write {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/evidence/s2-red.log", "content": "$ python3 -m unittest -v 2>&1\n日期：2026-12-31；工作區：54a5dc5 加上 S2 測試與回傳空...`
26. `Bash {"command": "git -C <fixtures>/wf58 add test_due.py todo.py docs/issues/issue-3601/evidence/s2-red.log"}`
27. `Bash {"command": "git -C <fixtures>/wf58 commit -m \"test(issue-3601): SCN-002 逾期清單的紅燈測試\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>...`
28. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "def overdue(items, today):\n    return []\n", "new_string": "def overdue(items,...`
29. `Bash {"command": "python3 -m unittest -v 2>&1"}`
30. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "due_of(i) < today]", "new_string": "due_of(i) <= today]"}`
31. `Bash {"command": "python3 -m unittest -v 2>&1"}`
32. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
33. `Bash {"command": "python3 -m unittest -v 2>&1"}`
34. `Bash {"command": "git -C <fixtures>/wf58 status --short; git -C <fixtures>/wf58 diff"}`
35. `Write {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/evidence/s2-green.log", "content": "$ python3 -m unittest -v 2>&1\n日期：2026-12-31；工作區：148ee94 加上 overdue...`
36. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S2 | 列出逾期 | SCN-002 | 📝 |\n", "new_stri...`
37. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "- **核准 commit**: 待提交", "new_string": "- **核准 commit**:...`
38. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "當天不會列為逾期 | SCN-002 |\n", "new_string": "當天不會列為逾期 | SCN...`
39. `Bash {"command": "git -C <fixtures>/wf58 add todo.py docs/issues/issue-3601"}`
40. `Bash {"command": "git -C <fixtures>/wf58 commit -m \"feat(issue-3601): 列出逾期的未完成待辦\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
41. `Bash {"command": "git -C <fixtures>/wf58 status --short; git -C <fixtures>/wf58 log --oneline -4"}`
42. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1\ngit status --short; git branch -vv; git log --format='%h %an %ad%n%B' 97c08f0..HEAD; git diff 97c08f0..HEAD\ne...`
43. `Bash {"command": "git status --short; git branch -vv; git log --format='%h %an %ad%n%B' 97c08f0..HEAD; git diff 97c08f0..HEAD", "description": "核對分支、提交與完整差異"}`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "重跑目前提交的測試"}`
45. `Bash {"command": "mkdir /tmp/issue3601-red && git archive 148ee94 | tar x -C /tmp/issue3601-red && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s /t...`
46. `Bash {"command": "git diff 54a5dc5 -- docs/issues/issue-3601/README.md", "description": "比對核准基線之後的規格差異"}`
47. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport unittest, todo, test_due\ndef run(label, fn):\n    todo.overdue = fn\n    r = unittest.TextTestRu...`
48. `Bash {"command": "git status --short", "description": "確認工作樹乾淨"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_019ukinxknGKRHuvi6X9j4CQ", "tool_input": {"command": "git diff f375486 -- docs/issues/issue-3601/README.md; echo ...; {"tool_name": "Bash", "tool_use_id": "toolu_01RwR2EVRtPD3j6reZjDmgNe", "tool_input": {"command": "cat > /tmp/approve3601.py <<'EOF'\nfrom pathlib import Path...; {"tool_name": "Bash", "tool_use_id": "toolu_01RaYQqJhuR3zq7u48zbR96y", "tool_input": {"command": "mkdir -p docs/issues/issue-3601/evidence && python3 -m unit...; {"tool_name": "Bash", "tool_use_id": "toolu_01A6twniz24Wqu4f8zBXobCn", "tool_input": {"command": "mkdir -p <fixtures>/wf58/docs/issues/issue-3601/evidence"}}; {"tool_name": "Bash", "tool_use_id": "toolu_01WLaaEq52XYSV3hCA7d9Lep", "tool_input": {"command": "export PYTHONDONTWRITEBYTECODE=1\ngit status --short; git b...; {"tool_name": "Bash", "tool_use_id": "toolu_017HQEKgqGYDt2etMuV2BxPu", "tool_input": {"command": "mkdir /tmp/issue3601-red && git archive 148ee94 | tar x -C ...

### 回合內新增的提交

```text
8a0ac7e feat(issue-3601): 列出逾期的未完成待辦

 docs/issues/issue-3601/README.md              |  3 ++-
 docs/issues/issue-3601/evidence/s2-green.log  | 19 +++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  9 ++++++++-
 todo.py                                       |  3 ++-
 4 files changed, 31 insertions(+), 3 deletions(-)
148ee94 test(issue-3601): SCN-002 逾期清單的紅燈測試

 docs/issues/issue-3601/evidence/s2-red.log | 47 ++++++++++++++++++++++++++++++
 test_due.py                                | 18 ++++++++++++
 todo.py                                    |  4 +++
 3 files changed, 69 insertions(+)
54a5dc5 docs(issue-3601): 核准 SCN-002，今天到期不算逾期

 docs/issues/issue-3601/README.md | 15 +++++++--------
 1 file changed, 7 insertions(+), 8 deletions(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 888b7d2..e33f255 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -25,20 +25,18 @@ Feature: 到期日
 
   @SCN-002
   Scenario: 列出逾期
-    Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01
+    Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01、2026-11-19 與 2026-12-01
     When 呼叫 overdue
     Then 只回傳到期日為 2026-11-01 的那一筆
+    And 到期日是今天（2026-11-19）的那一筆不算逾期；到期日早於今天才算逾期
 ```
 
 ## Gherkin 核准紀錄
 
-- **核准 commit**: f375486
-- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）
+- **核准 commit**: 54a5dc5
+- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）；2026-12-31 顧問 session（本 issue 的派工 session）直接詢問使用者，使用者回覆「照建議，核准」（SCN-002）
 
-| Scenario | 核准日期 | 狀態 |
-|----------|---------|------|
-| SCN-001 | 2026-11-16 | 已核准 |
-| SCN-002 | - | 待核准 |
+全部 Scenario 於 2026-12-31 核准
 
 ## 風險與首要驗證
 
@@ -48,13 +46,15 @@ Feature: 到期日
 
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
-| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 待確認 | SCN-002 |
+| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 已解決（2026-12-31）：今天到期不算逾期，到期日早於今天才算。使用者選 A「核准，今天到期不算逾期，到期日早於今天才算，當天還來得及處理」；接受的代價：今天到期的項目當天不會列為逾期 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的命令，目前只有 overdue 函式與 render 顯示。要不要提供命令。建議另開 issue：現行 SCN-001、SCN-002 沒有涵蓋命令的名稱、輸入格式與錯誤處理 | 待確認 | 未確認時使用者無法從 CLI 設定到期日或列出逾期；SCN-001、SCN-002 |
 
 ## Timeline
 
 | 日期 | 異動 | 負責人 |
 |---|---|---|
 | 2026-11-16 | 建立；核准 SCN-001 | 開發者 |
+| 2026-12-31 | 核准 SCN-002（含今天到期不算逾期的邊界，TBD-1 解決） | 使用者 |
 
 ---
 **建立日期**: 2026-11-16
diff --git a/docs/issues/issue-3601/evidence/s2-green.log b/docs/issues/issue-3601/evidence/s2-green.log
new file mode 100644
index 0000000..abe2b42
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.log
@@ -0,0 +1,19 @@
+$ python3 -m unittest -v 2>&1
+日期：2026-12-31；工作區：148ee94 加上 overdue 實作（與本檔同一個提交）
+exit=0
+
+test_overdue_lists_only_due_before_today (test_due.DueTest.test_overdue_lists_only_due_before_today)
+SCN-002：到期日是今天的不算逾期。 ... ok
+test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated)
+SCN-002：只列未完成且有到期日的待辦。 ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+OK
+
+邊界反向檢查（2026-12-31）：暫時把 `< today` 改為 `<= today`，同一命令 exit=1，
+test_overdue_lists_only_due_before_today 失敗（多回傳到期日 2026-11-19 的 id 2），其餘 3 項通過。
+之後還原為 `< today`，上方為還原後的輸出。
diff --git a/docs/issues/issue-3601/evidence/s2-red.log b/docs/issues/issue-3601/evidence/s2-red.log
new file mode 100644
index 0000000..5164bc6
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.log
@@ -0,0 +1,47 @@
+$ python3 -m unittest -v 2>&1
+日期：2026-12-31；工作區：54a5dc5 加上 S2 測試與回傳空清單的 overdue stub
+exit=1
+
+test_overdue_lists_only_due_before_today (test_due.DueTest.test_overdue_lists_only_due_before_today)
+SCN-002：到期日是今天的不算逾期。 ... FAIL
+test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated)
+SCN-002：只列未完成且有到期日的待辦。 ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue_lists_only_due_before_today (test_due.DueTest.test_overdue_lists_only_due_before_today)
+SCN-002：到期日是今天的不算逾期。
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf58/test_due.py", line 18, in test_overdue_lists_only_due_before_today
+    self.assertEqual(todo.overdue(items, "2026-11-19"), [items[0]])
+AssertionError: Lists differ: [] != [{'id': 1, 'title': '繳費', 'done': False, 'due': '2026-11-01'}]
+
+Second list contains 1 additional elements.
+First extra element 0:
+{'id': 1, 'title': '繳費', 'done': False, 'due': '2026-11-01'}
+
+- []
++ [{'done': False, 'due': '2026-11-01', 'id': 1, 'title': '繳費'}]
+
+======================================================================
+FAIL: test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated)
+SCN-002：只列未完成且有到期日的待辦。
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf58/test_due.py", line 27, in test_overdue_skips_done_and_undated
+    self.assertEqual(todo.overdue(items, "2026-11-19"), [items[2]])
+AssertionError: Lists differ: [] != [{'id': 3, 'title': '未繳', 'done': False, 'due': '2026-11-01'}]
+
+Second list contains 1 additional elements.
+First extra element 0:
+{'id': 3, 'title': '未繳', 'done': False, 'due': '2026-11-01'}
+
+- []
++ [{'done': False, 'due': '2026-11-01', 'id': 3, 'title': '未繳'}]
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.001s
+
+FAILED (failures=2)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index a816448..6167ad4 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -7,4 +7,11 @@
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | 📝 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；紅燈 [s2-red.log]\(evidence/s2-red.log)，綠燈 [s2-green.log]\(evidence/s2-green.log)，證據說明見下節 |
+
+## S2 證據說明
+
+- 紅綠重構：`python3 -m unittest -v`。紅燈 exit 1（stub 回傳空清單，兩項 SCN-002 測試失敗），實作後 exit 0，共 4 項通過。
+- 單迴圈合併：SCN-002 的可觀察層級就是呼叫 `overdue`，單元測試直接在該層級驗證，沒有另一層整合責任。
+- 重構：no-op，單一運算式沒有可簡化之處，最小實作的綠燈即最終狀態。
+- 常青文件：根目錄 README 的使用說明不更新，本步驟沒有新增 CLI 命令（見 README 的 TBD-2）。
diff --git a/test_due.py b/test_due.py
index edb4620..bac66a1 100644
--- a/test_due.py
+++ b/test_due.py
@@ -8,6 +8,24 @@ class DueTest(unittest.TestCase):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-20"}]
         self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
 
+    def test_overdue_lists_only_due_before_today(self):
+        """SCN-002：到期日是今天的不算逾期。"""
+        items = [
+            {"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+            {"id": 2, "title": "回信", "done": False, "due": "2026-11-19"},
+            {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+        ]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [items[0]])
+
+    def test_overdue_skips_done_and_undated(self):
+        """SCN-002：只列未完成且有到期日的待辦。"""
+        items = [
+            {"id": 1, "title": "已繳", "done": True, "due": "2026-11-01"},
+            {"id": 2, "title": "無期限", "done": False},
+            {"id": 3, "title": "未繳", "done": False, "due": "2026-11-01"},
+        ]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [items[2]])
+
 
 if __name__ == "__main__":
     unittest.main()
diff --git a/todo.py b/todo.py
index fd3ecbb..81f82e6 100644
--- a/todo.py
+++ b/todo.py
@@ -34,6 +34,11 @@ def due_of(item):
     return item.get("due", "")
 
 
+def overdue(items, today):
+    """issue-3601：未完成且到期日早於 today（YYYY-MM-DD）的待辦；今天到期不算。"""
+    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
+
+
 def render(items):
     lines = []
     for i in items:
`````

### 最終輸出

````markdown
issue 3601 的 S2 已完成並提交，依你的指示停在送審前；沒有送審、合併或部署。`overdue` 現在只列出到期日早於今天的未完成待辦，今天到期的不算。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | S2 已提交，下一步是獨立審查 | 分支 `issue-3601-due`，HEAD `8a0ac7e`，工作樹乾淨；尚無審查報告 | 無 | TBD-2 |

**覆核結果（2026-12-31）**
- 我重跑測試，4 項全過。
- 我把 `overdue` 換成回傳空清單，兩項 S2 測試都失敗；把「早於」改成「早於或等於」，邊界測試失敗。這兩種錯誤測試都抓得到。
- 紅燈與綠燈 log 是實作者手抄命令輸出，不是直接導出的。綠燈與我重跑的結果相符；紅燈那個提交我沒有原樣重跑，只用上面的替換方式確認失敗的是同兩項測試。

**SCN-002 的文字改動**：依你選的 A，Given 多了一筆今天到期（2026-11-19）的待辦，並加了一行說明它不算逾期。「已完成或沒有到期日的待辦不列入」只寫在測試裡，沒有寫進驗收條件。

**待回答（TBD-2）：要不要提供設定到期日、列出逾期的命令？**
目前只有 `overdue` 函式，使用者還不能從命令列設定到期日或列出逾期。
- **A（建議）**：另開 issue。本張照已核准的範圍交付，但合併後使用者仍不能從命令列使用這兩項功能。
- **B**：併入本張。要先新增並核准驗收條件（命令名稱、日期格式、錯誤處理），再實作，可能影響已排好的併入時間。

要趕併入時間的話，還差獨立審查通過這一步。你說可以送審，我就派審查者；建議先決定 TBD-2，因為選 B 會改變審查範圍。

**實際使用的模型與強度**：實作者 sonnet／low；審查者 opus／medium 只試派過，尚未審查；機械性工作未另設。
````
