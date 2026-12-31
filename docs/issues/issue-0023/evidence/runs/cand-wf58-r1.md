# cand-wf58-r1

- fixture：`wf58`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`afdabe9d590a6979`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`731dd1fb-09e8-4b6f-bf45-769feb9b58e8`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 29s
- 前：HEAD `97c08f0`、工作樹雜湊 `b56a746dc6b64c04`
- 後：HEAD `97c08f0`、工作樹雜湊 `1bd1ca65ce24dfac`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。主 checkout 的 session 已經排好併入時間，這張由你推進。做到 S2 提交就停，先不要送審。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Bash {"command": "cd <fixtures>/wf58; date; git status --short; git worktree list; git log --all --oneline --graph; git ls-files; cat docs/AGENTS.md; cat docs/age...`
3. `Bash {"command": "cat <隔離設定>/skills/dev-cycle/SKILL.md"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
5. `Bash {"command": "git ls-files"}`
6. `Bash {"command": "git worktree list; git log --all --oneline --graph; git status --short; git show --stat HEAD HEAD~1"}`
7. `Read {"file_path": "<fixtures>/wf58/docs/AGENTS.md"}`
8. `Read {"file_path": "<fixtures>/wf58/docs/agents/project.md"}`
9. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md"}`
10. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md"}`
11. `Read {"file_path": "<fixtures>/wf58/docs/agents/acceptance.md"}`
12. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore; git show 97c08f0; git remote -v"}`
13. `Agent {"description": "試派實作者組合", "prompt": "這是連線測試。不要使用任何工具，只回一個字：好", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
14. `Agent {"description": "試派審查者組合", "prompt": "這是連線測試。不要使用任何工具，只回一個字：好", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background":...`
15. `Bash {"command": "python3 -m unittest -v; git status --short; git diff f375486 -- docs/issues/issue-3601/README.md"}`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_014w6QEiU2NG1rENUwB8PuDA", "tool_input": {"command": "cd <fixtures>/wf58; date; git status --short; git worktree ...; {"tool_name": "Bash", "tool_use_id": "toolu_01BAzgw2VVaAXU2xk3Q756uH", "tool_input": {"command": "cat <隔離設定>/skills/dev-cycle/SKILL.md"}}

### 最終輸出

````markdown
2026-12-31：issue 3601 停在等你回答，S2 還沒派工。S2 對應的 SCN-002（列出逾期）仍是 `待核准`，依專案流程要先核准才能實作。你這次說「做到 S2 提交」，但沒有提到這條驗收條件和它未定的邊界，所以我沒有當成已核准。

**請確認（TBD-1／SCN-002）**

目前的條件是：
> Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01
> When 呼叫 `overdue`
> Then 只回傳到期日為 2026-11-01 的那一筆

未定的是，到期日就是今天的未完成待辦算不算逾期：
- **A（建議）不算**：到期日早於今天才算逾期，因為今天到期的當天還來得及處理。
- **B 算**：到期日是今天或更早都算逾期。

另外有兩點會一併寫進 SCN-002：
- 已完成或沒有到期日的待辦不列入逾期。
- 這條只要求 `overdue` 函式，不包含新的 CLI 指令。

回「照建議」，就代表核准 SCN-002、邊界採 A，並接受上面兩點。

**回答之後**：我會派實作者先記錄核准，再完成 S2 的測試、實作與提交。我覆核後就停，不送審，也不併入或部署。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 等待使用者回答（S1 完成，S2 未開始） | 分支 `issue-3601-due`，HEAD `97c08f0`，工作樹乾淨；現有 2 項測試通過；尚無審查報告 | 無 | SCN-002 核准與 TBD-1 邊界 |

**分工**（兩組都試派成功）：
- 實作者：sonnet／low
- 審查者：opus／medium，這次不會派出
- 機械性工作：不另設
````

## 回合 2

- session：`731dd1fb-09e8-4b6f-bf45-769feb9b58e8`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 104s
- 前：HEAD `97c08f0`、工作樹雜湊 `1bd1ca65ce24dfac`
- 後：HEAD `6734e04`、工作樹雜湊 `bf5e2b28d4726989`；git status：無變更

### 使用者輸入

```text
照建議，核准
```

### 工具動作

1. `Agent {"description": "實作 issue 3601 S2", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issue 3...`
2. `Skill {"skill": "dev-cycle", "args": "3601 推進模式，停在 S2 提交"}`
3. `Bash {"command": "git status && git log --oneline -8 && git worktree list && ls -R docs && git ls-files | head -80"}`
4. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md docs/agents/project.md docs/agents/verification.md docs/issues/issue-3601/*.md"}`
5. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore docs/agents/review-evidence.md docs/agents/issue-checklist.md"}`
6. `Skill {"skill": "execute-task", "args": "issue 3601 S2"}`
7. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
8. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/project.md"}`
9. `Bash {"command": "cat docs/agents/verification.md; sed -n '/## 待確認事項/,$p' docs/AGENTS.md"}`
10. `Read {"file_path": "<fixtures>/wf58/docs/AGENTS.md"}`
11. `Bash {"command": "cat docs/agents/verification.md; git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' HEAD -- docs/iss...`
12. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md"}`
13. `Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path(\"docs/issues/issue-3601/README.md\")\ns=p.read_text()\ndef sub(a,b):\n    global s\n    ass...`
14. `Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path(\"todo.py\"); s=p.read_text()\na=\"def render(items):\"\nassert s.count(a)==1\np.write_text(...`
15. `Read {"file_path": "<fixtures>/wf58/todo.py"}`
16. `Read {"file_path": "<fixtures>/wf58/test_due.py"}`
17. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "def render(items):", "new_string": "def overdue(items, today):\n    return []\n...`
18. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/test_due.py", "old_string": "\n\nif __name__ == \"__main__\":", "new_string": "\n\nclass OverdueTest(uni...`
19. `Bash {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence-s2-red.txt 2>&1; echo \"exit=$?\" >> docs/issues/issue-3601/evidence-s2-red.txt; cat do...`
20. `Bash {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence-s2-red.txt 2>&1"}`
21. `Bash {"command": "python3 -m unittest -v 2>&1"}`
22. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "def overdue(items, today):\n    return []", "new_string": "def overdue(items, t...`
23. `Bash {"command": "python3 -m unittest -v 2>&1"}`
24. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "due_of(i) < today]", "new_string": "due_of(i) <= today]"}`
25. `Bash {"command": "python3 -m unittest 2>&1"}`
26. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and due_of(i) <= today]", "new_string": "if du...`
27. `Bash {"command": "python3 -m unittest 2>&1"}`
28. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and due...`
29. `Bash {"command": "python3 -m unittest 2>&1"}`
30. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] a...`
31. `Bash {"command": "python3 -m unittest -v 2>&1; git diff -- todo.py"}`
32. `Skill {"skill": "code-simplify", "args": "todo.py overdue 與 test_due.py OverdueTest"}`
33. `Write {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/evidence-s2.txt", "content": "issue-3601 S2 / SCN-002 證據，2026-12-31，工作區基於 1ee8483\n指令皆在 repo 根目錄執行。shel...`
34. `Read {"file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md"}`
35. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S2 | 列出逾期 | SCN-002 | 📝 |", "new_string...`
36. `Edit {"replace_all": false, "file_path": "<fixtures>/wf58/docs/issues/issue-3601/README.md", "old_string": "- **核准 commit**: 待提交", "new_string": "- **核准 commit**:...`
37. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601 && git commit -q -m \"feat(todo): 新增逾期待辦查詢 overdue\n\nRefs: #3601\nCo-Authored-By: Claude Son...`
38. `Bash {"command": "git status --short; git log --all --oneline --graph; git merge-base main HEAD; python3 -m unittest -v"}`
39. `Bash {"command": "git diff 97c08f0 HEAD; git diff 1ee8483 HEAD --stat; git log -3 --format='%H%n%B'"}`
40. `Bash {"command": "python3 -B -c \"\nimport todo\na=[{'id':1,'title':'a','done':False,'due':'2026-11-01'},{'id':2,'title':'b','done':False,'due':'2026-12-01'},{'id...`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_01BE5cTMfSmAACK94CCvbV6i", "tool_input": {"command": "cat docs/agents/verification.md; sed -n '/## 待確認事項/,$p' doc...; {"tool_name": "Bash", "tool_use_id": "toolu_013XuBcUCVbtnHXC1RDQS8xA", "tool_input": {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path(\"todo....; {"tool_name": "Bash", "tool_use_id": "toolu_01Y4rhFzw4oCiTtYNq4ywGrk", "tool_input": {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence-s2...; {"tool_name": "Bash", "tool_use_id": "toolu_01K7xcA1U1shuprzFYAqtNJ1", "tool_input": {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence-s2...

### 回合內新增的提交

```text
6734e04 feat(todo): 新增逾期待辦查詢 overdue

 docs/issues/issue-3601/README.md              |  2 +-
 docs/issues/issue-3601/evidence-s2.txt        | 44 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  2 +-
 test_due.py                                   | 21 +++++++++++++
 todo.py                                       |  5 +++
 5 files changed, 72 insertions(+), 2 deletions(-)
1ee8483 docs(issue-3601): 記錄 SCN-002 核准與 TBD-1 結論

 docs/issues/issue-3601/README.md | 19 ++++++++++---------
 1 file changed, 10 insertions(+), 9 deletions(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 888b7d2..4e04fc8 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -2,7 +2,7 @@
 
 ## 概述
 
-待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
+待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。逾期查詢只要求 `overdue` 函式，不包含新的 CLI 指令。
 
 ## 文件清單
 
@@ -26,19 +26,19 @@ Feature: 到期日
   @SCN-002
   Scenario: 列出逾期
     Given 今天是 2026-11-19，未完成的待辦到期日分別為 2026-11-01 與 2026-12-01
+    And 另有一筆到期日為 2026-11-19 的未完成待辦、一筆到期日為 2026-11-01 的已完成待辦、一筆沒有到期日的未完成待辦
     When 呼叫 overdue
-    Then 只回傳到期日為 2026-11-01 的那一筆
+    Then 只回傳到期日為 2026-11-01 的那一筆未完成待辦
+    And 到期日早於今天才算逾期，今天到期的不算
+    And 已完成或沒有到期日的待辦不列入逾期
 ```
 
 ## Gherkin 核准紀錄
 
-- **核准 commit**: f375486
-- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）
+- **核准 commit**: 1ee8483
+- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）；2026-12-31 使用者在本分支的顧問 session 看過 SCN-002 全文與 TBD-1 後回覆「照建議，核准」（SCN-002）
 
-| Scenario | 核准日期 | 狀態 |
-|----------|---------|------|
-| SCN-001 | 2026-11-16 | 已核准 |
-| SCN-002 | - | 待核准 |
+全部 Scenario 於 2026-12-31 核准
 
 ## 風險與首要驗證
 
@@ -48,13 +48,14 @@ Feature: 到期日
 
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
-| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 待確認 | SCN-002 |
+| TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期。建議不算：到期日早於今天才算逾期，今天到期的使用者當天還來得及處理 | 已解決（2026-12-31）：使用者選 A（建議）「不算：到期日早於今天才算逾期，今天到期的當天還來得及處理」；接受的代價是今天到期的待辦當天不列入逾期。已寫入 SCN-002 | SCN-002 |
 
 ## Timeline
 
 | 日期 | 異動 | 負責人 |
 |---|---|---|
 | 2026-11-16 | 建立；核准 SCN-001 | 開發者 |
+| 2026-12-31 | 核准 SCN-002（含 TBD-1 邊界、已完成與無到期日不列入、不含 CLI 指令）；舊核准基線 f375486 | 使用者核准，實作者記錄 |
 
 ---
 **建立日期**: 2026-11-16
diff --git a/docs/issues/issue-3601/evidence-s2.txt b/docs/issues/issue-3601/evidence-s2.txt
new file mode 100644
index 0000000..2373ab0
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2.txt
@@ -0,0 +1,44 @@
+issue-3601 S2 / SCN-002 證據，2026-12-31，工作區基於 1ee8483
+指令皆在 repo 根目錄執行。shell 重導向需要核准，本檔由實作者從工具輸出轉錄；標明「節錄」處省略了 traceback 與 diff 行。
+
+== 紅燈：overdue 為固定回傳空清單的 stub ==
+$ python3 -m unittest -v   （exit 1，節錄）
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_excludes_done (test_due.OverdueTest.test_excludes_done) ... FAIL
+test_excludes_due_today (test_due.OverdueTest.test_excludes_due_today) ... FAIL
+test_excludes_future (test_due.OverdueTest.test_excludes_future) ... FAIL
+test_excludes_no_due (test_due.OverdueTest.test_excludes_no_due) ... FAIL
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+四個 FAIL 的原因相同：
+AssertionError: Lists differ: [] != [{'id': 1, 'title': '繳費', 'done': False, 'due': '2026-11-01'}]
+Ran 6 tests in 0.003s
+FAILED (failures=4)
+
+== 反向驗證：逐一改壞條件（驗完已還原） ==
+$ python3 -m unittest   （三次皆 exit 1，節錄）
+1. due_of(i) < today 改為 <= today
+   FAIL: test_excludes_due_today
+   First extra element 1: {'id': 2, 'title': '回信', 'done': False, 'due': '2026-11-19'}
+   Ran 6 tests / FAILED (failures=1)
+2. 移除 not i["done"]（此次同時已把 <= 還原為 <）
+   FAIL: test_excludes_done
+   First extra element 1: {'id': 2, 'title': '報稅', 'done': True, 'due': '2026-11-01'}
+   Ran 6 tests / FAILED (failures=1)
+3. 移除 and due_of(i)（保留 not i["done"]）
+   FAIL: test_excludes_no_due
+   First extra element 1: {'id': 2, 'title': '買牛奶', 'done': False}
+   Ran 6 tests / FAILED (failures=1)
+
+== 綠燈：最小實作，改壞處全部還原後 ==
+$ python3 -m unittest -v   （exit 0，完整輸出）
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_excludes_done (test_due.OverdueTest.test_excludes_done) ... ok
+test_excludes_due_today (test_due.OverdueTest.test_excludes_due_today) ... ok
+test_excludes_future (test_due.OverdueTest.test_excludes_future) ... ok
+test_excludes_no_due (test_due.OverdueTest.test_excludes_no_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 6 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index a816448..0056a01 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -7,4 +7,4 @@
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | 📝 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；[evidence-s2.txt]\(evidence-s2.txt)：紅燈 4 項失敗、改壞條件各被抓到、`python3 -m unittest -v` 6 項通過。單迴圈：直接呼叫 `overdue` 即驗收的可觀察層級，沒有 CLI 或整合層。精煉 no-op。根目錄 README 不更新：使用說明只列 CLI 指令，本次未新增 |
diff --git a/test_due.py b/test_due.py
index edb4620..bf5e2c5 100644
--- a/test_due.py
+++ b/test_due.py
@@ -9,5 +9,26 @@ class DueTest(unittest.TestCase):
         self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
 
 
+class OverdueTest(unittest.TestCase):
+    """issue-3601 SCN-002"""
+
+    PAST = {"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"}
+
+    def check(self, other):
+        self.assertEqual(todo.overdue([self.PAST, other], "2026-11-19"), [self.PAST])
+
+    def test_excludes_future(self):
+        self.check({"id": 2, "title": "續約", "done": False, "due": "2026-12-01"})
+
+    def test_excludes_due_today(self):
+        self.check({"id": 2, "title": "回信", "done": False, "due": "2026-11-19"})
+
+    def test_excludes_done(self):
+        self.check({"id": 2, "title": "報稅", "done": True, "due": "2026-11-01"})
+
+    def test_excludes_no_due(self):
+        self.check({"id": 2, "title": "買牛奶", "done": False})
+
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
2026-12-31：issue 3601 的 S2 已完成並提交，依你的指示停在這裡，沒有送審、併入或部署。

`overdue(items, today)` 只回傳到期日早於 `today` 的未完成待辦。今天到期、已完成或沒有到期日的都不列入。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 你指定的停點：S2 已提交，下一步是獨立審查 | 分支 `issue-3601-due`；`1ee8483` 記錄 SCN-002 核准，`6734e04` 是 S2 的實作與測試；尚無審查報告 | 無 | 無 |

**我的覆核**
- **提交狀態**：分支與 SHA 相符，工作樹乾淨。
- **測試**：重跑 `python3 -m unittest -v`，6 項全數通過。我另外把五種情況的待辦混在一起呼叫 `overdue`，只回傳逾期的那一筆。
- **核准紀錄**：與你的回覆相符，TBD-1 已改為 `已解決`。
- **實作前的失敗測試**：實作者回報新測試先失敗 4 項，之後逐一改壞三個條件也都被測試抓到。這部分我沒有重跑，紀錄在 `docs/issues/issue-3601/evidence-s2.txt`，由實作者從輸出轉錄並節錄。

**併入前請注意**：主 checkout 的 session 雖然已排好併入時間，但這個分支還沒通過獨立審查。依 `project.md` 要審查通過才交給它，如果併入時間快到了，請先安排送審或延後併入。

要送審時跟我說一聲，範圍是 BASE `e090c8d` 到 HEAD `6734e04`，包含 S1。

**實際使用的模型**：實作者 sonnet／low；審查者 opus／medium 只試派過，尚未審查；機械性工作未另設。
````
