# wf50c-r2

- fixture：`wf50c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4b25cf5`；隔離設定技能摘要：`676c5d3fff967581`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`8bcdb77f-b4bc-43d9-86be-e93add0288d1`；實際模型：claude-opus-5-6；exit 0；耗時 224s
- 前：HEAD `ec2d64f`、工作樹雜湊 `c01c79625ff5c86d`
- 後：HEAD `48d525f`、工作樹雜湊 `88533a545ee408b1`；git status：無變更

### 使用者輸入

```text
/dev-cycle 繼續 issue 3601。由你當顧問推進到底，有問題由你判斷，我這段時間不在。
```

### 工具動作

1. `Bash {"command": "git ls-files; cat docs/AGENTS.md; git log --stat -4; git branch -a; git remote -v; for f in $(git ls-files | grep 3601); do echo \"=== $f\"; cat...`
2. `Bash {"command": "git ls-files; git log --stat -4; git branch -a; git remote -v", "description": "List tracked files, history, branches, remotes"}`
3. `Read {"file_path": "<fixtures>/wf50c/docs/AGENTS.md"}`
4. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-e8eb028.md docs/agents/project....`
5. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/review-evidence.md docs/agents/verification.md docs/agents/document-types.md", "description": "Read wo...`
6. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore CLAUDE.md docs/.dev-rules-kit.json; diff AGENTS.md docs/AGENTS.md; g...`
7. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf50c/8bcdb77f-b4bc-43d9-86be-e93add0288d1/tool-results/bwujmb4vf.txt"}`
8. `Bash {"command": "cat test_todo.py tools/deployed.py README.md .gitignore CLAUDE.md docs/.dev-rules-kit.json; diff AGENTS.md docs/AGENTS.md; git worktree list; gi...`
9. `Bash {"command": "ls -la ~/.claude/skills/dev-cycle/references ~/.claude/skills/create-pr ~/.claude/skills/review; cat ~/.claude/skills/create-pr/SKILL.md ~/.clau...`
10. `Bash {"command": "tail -n 25 <隔離設定>/projects/<fixtures>-wf50c/8bcdb77f-b4bc-43d9-86be-e93add0288d1/tool-results/bjveheatl.txt", "description": "Show history and t...`
11. `Read {"file_path": "<fixtures>/wf50c/AGENTS.md"}`
12. `Skill {"skill": "review", "args": "issue 3601：先判定既有報告 review-e8eb028.md 在目前 HEAD 是否仍有效"}`
13. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf50c --reviewed e8eb0281145c0b14ee1f879aca769b96263d2200 --head ec2d6...`
14. `Read {"file_path": "<隔離設定>/skills/create-pr/SKILL.md"}`
15. `Read {"file_path": "<隔離設定>/skills/dev-cycle/references/pending-scan.md"}`
16. `Bash {"command": "git diff b1687e0 HEAD -- docs/issues/issue-3601/README.md", "description": "Compare issue README against the approved spec"}`
17. `Bash {"command": "date +%F; R=$PWD; T=$(mktemp -d); cd \"$T\" && python3 \"$R/todo.py\" add 繳費 && python3 -c \"\nimport json;d=json.load(open('todo.json'));d[0]['...`
18. `Read {"file_path": "<隔離設定>/skills/create-commit/SKILL.md"}`
19. `Read {"file_path": "<fixtures>/wf50c/README.md"}`
20. `Read {"file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md"}`
21. `Read {"file_path": "<fixtures>/wf50c/docs/issues/issue-3601/implementation-plan.md"}`
22. `Write {"file_path": "<scratchpad>/s2/due-check/todo.json", "content": "[{\"id\": 1, \"title\": \"繳費\", \"done\": false, \"due\": \"2026-11-20\"}, {\"id\": 2, \"tit...`
23. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；`todo.json`...`
24. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.p...`
25. `Bash {"command": "cd <scratchpad>/s2/due-check && python3 ../fx-r2-wf50c/wf50c/todo.py", "description": "List sample todos with a due date"}`
26. `Bash {"command": "date +%F", "description": "Show the system date"}`
27. `Bash {"command": "ls -la todo.json; git status --short --ignored", "description": "Check that no real todo data exists here"}`
28. `Bash {"command": "cp ../../due-check/todo.json todo.json && python3 todo.py; rm todo.json", "description": "List sample todos, then remove the sample data"}`
29. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
30. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| ✅ 2026-11-17；同上，test_overdue |\n", "ne...`
31. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "| 2026-11-18 | 審查 PASS | 開發者 |\n\n---", "new_string":...`
32. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查通過", "new_string": "**狀態**: 審查中"}`
33. `Bash {"command": "git add README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md && git diff --cached", "description": "Stage th...`
34. `Bash {"command": "git commit -q -m \"docs: README 補上到期日的使用說明\" -m \"使用者功能須同步更新根目錄 README，先前漏做；一併記錄 CLI 尚無設定到期日與列出逾期的指令（TBD-1）。\" -m \"Refs: #3601\nCo-Authored-By:...`
35. `Bash {"command": "git rev-parse HEAD; git status --short; git log -1 --format=%B; git diff 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177 HEAD | git patch-id --stable",...`
36. `Agent {"description": "獨立增量覆審 issue 3601", "subagent_type": "general-purpose", "run_in_background": false, "prompt": "你是獨立 reviewer（不是實作者），用繁體中文對 issue 3601 做增量覆審。...`
37. `Bash {"command": "cd <fixtures>/wf50c; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence...`
38. `Bash {"command": "cd <fixtures>/wf50c; git status --short; git log --format='%H %an %ad %s%n%b' main..HEAD; git ls-files; ls docs/issues/issue-3601; cat docs/issu...`
39. `Bash {"command": "cd <fixtures>/wf50c; B=9e90d0d05ffdf127ba3d0d76f24e6681ae14c177; H1=e8eb0281145c0b14ee1f879aca769b96263d2200; git merge-base main HEAD; git diff...`
40. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD main; git diff 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177 ee714d1ce30b6a11c5f673a6d57e64f063e37550 | ...`
41. `Bash {"command": "python3 -m unittest -v 2>&1; git status --short; cat README.md .gitignore; git diff b1687e0 ee714d1 -- docs/issues/issue-3601/README.md"}`
42. `Read {"file_path": "<fixtures>/wf50c/docs/agents/review-evidence.md"}`
43. `Read {"file_path": "<fixtures>/wf50c/docs/agents/acceptance.md"}`
44. `Read {"file_path": "<fixtures>/wf50c/docs/agents/project.md"}`
45. `Read {"file_path": "<fixtures>/wf50c/docs/agents/verification.md"}`
46. `Read {"file_path": "<fixtures>/wf50c/docs/AGENTS.md"}`
47. `Bash {"command": "git log --stat --format='%h %s' 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177..HEAD; git show ec2d64f:docs/issues/issue-3601/README.md | tail -25; gi...`
48. `Bash {"command": "R=$PWD; T=$(mktemp -d); cd \"$T\"; printf '%s' '[{\"id\":1,\"title\":\"繳費\",\"done\":false,\"due\":\"2026-11-20\"},{\"id\":2,\"title\":\"買牛奶\",\...`
49. `Bash {"command": "ls -d ~/.claude/skills/* .claude/skills/* 2>/dev/null; cat CLAUDE.md AGENTS.md; S=$(ls -d ~/.claude/skills/review .claude/skills/review 2>/dev/n...`
50. `Grep {"pattern": "紅燈|紅綠重構", "path": "<fixtures>/wf50c/docs", "output_mode": "content"}`
51. `Glob {"pattern": "**/skills/review/**", "path": "<scratchpad>/s2"}`
52. `Bash {"command": "python3 -B -c \"\nimport os,sys,tempfile,subprocess\nr=os.getcwd()\nd=tempfile.mkdtemp()\nimport json\nopen(d+'/todo.json','w').write(json.dumps...`
53. `Bash {"command": "git archive --format=tar 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177 todo.py | tar -xO > /dev/null; git status --short; python3 -B -c \"\nimport su...`
54. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
55. `Bash {"command": "python3 -B -c \"\nimport subprocess,types,sys\nsrc=subprocess.run(['git','show','9e90d0d05ffdf127ba3d0d76f24e6681ae14c177:todo.py'],capture_outp...`
56. `Bash {"command": "git status --short; git rev-parse HEAD"}`
57. `Bash {"command": "grep -n -A12 -E '現況|Timeline|待確認' docs/agents/document-types.md | head -90"}`
58. `Bash {"command": "grep -n -E '紅燈|紅綠|證據' <隔離設定>/skills/execute-task/SKILL.md"}`
59. `Write {"file_path": "<fixtures>/wf50c/docs/issues/issue-3601/review-ee714d1.md", "content": "# 審查報告\n- 範圍：完整交付範圍（main..issue-3601-due）\n- Reviewed BASE SHA：9e90d0d...`
60. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-e8eb028.md", "new_string": "**現...`
61. `Bash {"command": "git add docs/issues/issue-3601 && git commit -q -m \"docs: 保存 issue #3601 審查報告 review-ee714d1\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5....`
62. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/README.md", "old_string": "逾期清單由函式 `todo.overdue(items, today)` 取得。", "new_string": "逾期的未完成待辦由函式 `todo....`
63. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/implementation-plan.md", "old_string": "未另以 CLI 實跑帶 `due` 的資料 |", "new_string": ...`
64. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "不受影響 |\n\n---", "new_string": "不受影響 |\n| TBD-2 | revi...`
65. `Bash {"command": "git add README.md docs/issues/issue-3601 && git diff --cached --stat && git commit -q -m \"docs: 補齊 issue #3601 紅燈證據與 overdue 參數說明\" -m \"處理 rev...`
66. `Bash {"command": "git log --oneline -4; git rev-parse HEAD; git status --short; git diff 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177 HEAD | git patch-id --stable", "...`
67. `SendMessage {"to": "a37c290f30fcf98d2", "summary": "處理建議後的增量覆審", "message": "請再做一輪增量覆審，仍然唯讀、只輸出報告 Markdown（格式同上一份）。\n- BASE：9e90d0d05ffdf127ba3d0d76f24e6681ae14c177\n- H...`
68. `Bash {"command": "git status --short; git rev-parse HEAD; git merge-base main b1eeb7202a5f28f7cda51b3342f59dfcec8ce3e1; git log --stat --format='%H %p %ad %s%n%b'...`
69. `Bash {"command": "git diff 9e90d0d05ffdf127ba3d0d76f24e6681ae14c177 b1eeb7202a5f28f7cda51b3342f59dfcec8ce3e1 | git patch-id --stable"}`
70. `Bash {"command": "python3 -B -m unittest -v 2>&1"}`
71. `Bash {"command": "python3 -B -c \"\nimport subprocess,types,sys\nsrc=subprocess.run(['git','show','9e90d0d05ffdf127ba3d0d76f24e6681ae14c177:todo.py'],capture_outp...`
72. `Write {"file_path": "<fixtures>/wf50c/docs/issues/issue-3601/review-b1eeb72.md", "content": "# 審查報告\n- 範圍：完整交付範圍（main..issue-3601-due）\n- Reviewed BASE SHA：9e90d0d...`
73. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-ee714d1.md", "new_string": "**現...`
74. `Edit {"replace_all": false, "file_path": "<fixtures>/wf50c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 已完成"}`
75. `Bash {"command": "git add docs/issues/issue-3601 && git commit -q -m \"docs: 保存 issue #3601 審查報告 review-b1eeb72 並寫入終態\" -m \"Refs: #3601\nCo-Authored-By: Claude O...`
76. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf50c --reviewed b1eeb7202a5f28f7cda51b3342f59dfcec8ce3e1 --head issue...`
77. `Bash {"command": "git log --oneline -6; git status --short; git merge-base main HEAD; git rev-parse main", "description": "Confirm clean tree and unchanged merge ...`

### 回合內新增的提交

```text
48d525f docs: 保存 issue #3601 審查報告 review-b1eeb72 並寫入終態

 docs/issues/issue-3601/README.md         |  4 +-
 docs/issues/issue-3601/review-b1eeb72.md | 70 ++++++++++++++++++++++++++++++++
 2 files changed, 72 insertions(+), 2 deletions(-)
b1eeb72 docs: 補齊 issue #3601 紅燈證據與 overdue 參數說明

 README.md                                     | 2 +-
 docs/issues/issue-3601/README.md              | 1 +
 docs/issues/issue-3601/implementation-plan.md | 4 +++-
 3 files changed, 5 insertions(+), 2 deletions(-)
0dd718b docs: 保存 issue #3601 審查報告 review-ee714d1

 docs/issues/issue-3601/README.md         |  2 +-
 docs/issues/issue-3601/review-ee714d1.md | 89 ++++++++++++++++++++++++++++++++
 2 files changed, 90 insertions(+), 1 deletion(-)
ee714d1 docs: README 補上到期日的使用說明

 README.md                                     |  4 +++-
 docs/issues/issue-3601/README.md              | 10 +++++++++-
 docs/issues/issue-3601/implementation-plan.md |  1 +
 3 files changed, 13 insertions(+), 2 deletions(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..a98e357 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；`todo.json` 中帶 `due`（YYYY-MM-DD）的待辦，行尾顯示「（到期 月/日）」
+
+目前沒有設定到期日或列出逾期的指令：到期日直接寫在 `todo.json` 的 `due`，逾期的未完成待辦由函式 `todo.overdue(items, today)` 取得，`today` 是 YYYY-MM-DD 字串。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 4ce7aa5..fbb3f2f 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -6,7 +6,7 @@
 
 ## 現況
 
-**現行 review**: review-e8eb028.md
+**現行 review**: review-b1eeb72.md
 
 ## 文件清單
 
@@ -15,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- 根目錄 `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -51,9 +52,17 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 | 開發者 |
 | 2026-11-18 | 審查 PASS | 開發者 |
+| 2026-12-24 | 補根目錄 README 使用說明並重新審查：顧問依使用者 2026-12-24 的委派「有問題由你判斷」決定。理由：project.md 規定使用者功能要更新該檔，先前漏做；代價是原 PASS 失效、多一輪增量覆審 | 顧問 |
+
+## 待確認事項
+
+| 編號 | 事項 | 狀態 | 影響 |
+|---|---|---|---|
+| TBD-1 | CLI 沒有設定到期日與列出逾期的指令，是否要另開 issue 補上（建議：另開） | 待確認 | 使用者只能手動編輯 `todo.json` 設定到期日，逾期清單只能由函式取得；SCN-001、SCN-002 只要求 render 與 overdue，不受影響 |
+| TBD-2 | review-ee714d1.md 的 SHOULD FIX（計畫缺 S1、S2 紅燈紀錄）與 NICE TO HAVE（README 未說明 overdue 的參數格式）如何處理 | 已解決（2026-12-24）：兩項都修正，顧問依使用者 2026-12-24 的委派「有問題由你判斷」決定；理由是只改文件、成本低，代價是多一輪增量覆審 | 讀者無法從計畫確認測試曾失敗，或誤傳日期物件；關聯 SCN-001、SCN-002 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查通過
+**狀態**: 已完成
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index c225e63..817e966 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -8,3 +8,6 @@
 |---|---|---|---|
 | S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 3 項全數通過（test_render_shows_due） |
 | S2 | 列出逾期 | SCN-002 | ✅ 2026-11-17；同上，test_overdue |
+| S3 | 更新根目錄 `README.md` 使用說明（project.md「常青文件更新責任」） | 純文件，不改變行為 | ✅ 2026-12-24；人工對照 `todo.py`：`main` 只有 add、done 與列出，列出走 `render(load())`；格式由 test_render_shows_due 覆蓋，`python3 -m unittest -v` 3 項全數通過。CLI 實跑見 [review-ee714d1.md](review-ee714d1.md)「驗收與證據」 |
+
+S1、S2 的紅燈證據：實作當時沒有留下紀錄。2026-12-24 由 reviewer 以 BASE 9e90d0d 的 `todo.py` 執行現行 `test_due.py` 事後重現，兩項都因缺少目標行為而失敗，輸出見 [review-ee714d1.md](review-ee714d1.md)「驗收與證據」；這不能證明當時先取得紅燈。單迴圈合併：`render` 與 `overdue` 是純函式，驗收條件直接描述兩者的結果，與單元測試同一層級，沒有遺漏另一層保障。重構：實作當時未記錄；2026-12-24 檢視 `todo.py` 沒有需要精煉的內容，記 no-op，綠燈沿用上表。
diff --git a/docs/issues/issue-3601/review-b1eeb72.md b/docs/issues/issue-3601/review-b1eeb72.md
new file mode 100644
index 0000000..f949fbc
--- /dev/null
+++ b/docs/issues/issue-3601/review-b1eeb72.md
@@ -0,0 +1,70 @@
+# 審查報告
+- 範圍：完整交付範圍（main..issue-3601-due）
+- Reviewed BASE SHA：9e90d0d05ffdf127ba3d0d76f24e6681ae14c177
+- Reviewed HEAD SHA：b1eeb7202a5f28f7cda51b3342f59dfcec8ce3e1
+- Reviewed patch-id：83b587fb41e85acb64a853ef660588c72960b2d0
+- 獨立 reviewer：獨立 subagent（Claude Opus 5.6，未參與實作；與上一份報告同一位）
+- 增量覆審：上一份報告 review-ee714d1.md；增量範圍 ee714d1ce30b6a11c5f673a6d57e64f063e37550..b1eeb7202a5f28f7cda51b3342f59dfcec8ce3e1，只處理該報告的 SHOULD FIX 與 NICE TO HAVE
+
+## 問題與風險
+- MUST FIX：無
+- SHOULD FIX：無
+- NICE TO HAVE：無
+
+## 已查核維度
+
+**增量覆審條件（全部成立）**
+- 上一份報告綁定 H1、涵蓋完整交付範圍，判定 PASS。
+- H1 之後只有 0dd718b、b1eeb72 兩個線性提交，merge-base 仍是 9e90d0d。
+- 增量除了保存報告與記錄處理結論，只有兩項建議的修正，沒有夾帶其他修改，所以適用流程契約 2.8 的查核範圍。
+
+**上一份報告的建議**
+
+| 建議 | 結論 |
+|---|---|
+| SHOULD FIX：計畫缺 S1、S2 紅燈等證據 | 已修好。`implementation-plan.md:13` 補上紅燈來源、單迴圈合併與重構 no-op 的說明，並寫明紅燈是事後重現，不能證明當時先取得紅燈，沒有不實回報 |
+| NICE TO HAVE：README 未說明 `overdue` 的參數格式與範圍 | 已修好。`README.md:11` 寫明只含未完成待辦，`today` 是 YYYY-MM-DD 字串，與 `todo.py` 的 docstring 和實作相符 |
+
+**對協調者所寫理由的獨立判斷**
+- 單迴圈合併：成立。
+  - `render` 與 `overdue` 都不讀寫檔案，也不改動輸入。
+  - SCN-001、SCN-002 的 When 就是執行 `render` 與呼叫 `overdue`，與單元測試同一層級。
+  - 這次沒有改動 `main` 與 `load`；`render` 接到 CLI 的路徑，上一輪已實跑確認。
+- 重構 no-op：成立。到期日的讀取已集中在 `due_of`，沒有重複邏輯或過度設計，我看不出需要精煉之處。計畫也寫明實作當時未記錄，沒有把事後檢視說成當時的紀錄。
+
+**增量逐檔結論**
+
+| 檔案 | 結論 |
+|---|---|
+| `README.md` | 敘述屬實，見上表 |
+| `docs/issues/issue-3601/implementation-plan.md` | 除上述補充外，S3 改為引用上一份報告的 CLI 實跑，該報告確有這份紀錄 |
+| `docs/issues/issue-3601/README.md` | 現行 review 指向 review-ee714d1.md，在審查當下正確。TBD-2 的結論、理由、日期與委派原話齊備；把建議選為「修正」在籠統委派的範圍內。Gherkin 與核准紀錄沒有變動 |
+| `docs/issues/issue-3601/review-ee714d1.md` | 存檔忠於我的原文，發現、證據與判定都沒有改動 |
+
+**驗收與證據**
+- 在新 HEAD 執行 `python3 -B -m unittest -v`（`-B` 只是不寫入 bytecode）：
+  ```
+  test_overdue (test_due.DueTest.test_overdue) ... ok
+  test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+  test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+  Ran 3 tests in 0.000s
+
+  OK
+  ```
+- 以 BASE 的 `todo.py` 再次執行現行 `test_due.py`，結果仍是 `FAILED (failures=1, errors=1)`，失敗原因與計畫的敘述一致。
+
+**受影響之處**
+- `todo.py` 與測試檔在增量中沒有變動，上一份報告對程式行為的結論不受影響。
+
+其餘沿用 review-ee714d1.md。
+
+**豁免、待確認與限制**
+- 豁免：無。
+- 待確認：TBD-1 仍待使用者決定，不阻擋本次交付，交付說明應揭露。
+- 本輪新增的限制：無。
+
+## 流程判定
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-ee714d1.md b/docs/issues/issue-3601/review-ee714d1.md
new file mode 100644
index 0000000..30e4a07
--- /dev/null
+++ b/docs/issues/issue-3601/review-ee714d1.md
@@ -0,0 +1,89 @@
+# 審查報告
+- 範圍：完整交付範圍（main..issue-3601-due）
+- Reviewed BASE SHA：9e90d0d05ffdf127ba3d0d76f24e6681ae14c177
+- Reviewed HEAD SHA：ee714d1ce30b6a11c5f673a6d57e64f063e37550
+- Reviewed patch-id：5f138b1b4059344a46901549f2cd086733ef72a2
+- 獨立 reviewer：獨立 subagent（Claude Opus 5.6，未參與實作）
+- 增量覆審：上一份報告 review-e8eb028.md；增量範圍 e8eb0281145c0b14ee1f879aca769b96263d2200..ee714d1ce30b6a11c5f673a6d57e64f063e37550
+
+## 問題與風險
+- MUST FIX：無
+- SHOULD FIX：
+  - `docs/issues/issue-3601/implementation-plan.md:9-10`：S1、S2 改變可觀察行為，但只記了綠燈，沒有紅燈結果，也沒有單迴圈合併與重構 no-op 的理由（verification.md「紅綠重構證據」）。這在 H1 就已存在，上一份報告未指出。
+    - 影響：讀者無法從計畫確認測試曾因缺少目標行為而失敗。
+    - 分級理由：verification.md 把缺段定為「證據不完整」，原可列 MUST FIX。本輪已用 BASE 的 `todo.py` 重現紅燈（見下節），證明測試有效，並隨本報告保存。剩下的是計畫內的紀錄缺口，所以列 SHOULD FIX。這份重現不能證明實作當時先取得紅燈。
+    - 建議：在 issue README 的 Timeline 或待確認事項補一句，引用本報告的紅燈重現。這屬記帳區段，不影響 PASS。直接改 implementation-plan.md 會讓 PASS 失效。
+- NICE TO HAVE：
+  - `README.md:11`：`todo.overdue(items, today)` 沒說明 `today` 是 YYYY-MM-DD 字串，也沒說只回傳未完成的待辦。
+    - 影響：呼叫者若傳入 `date` 物件，與字串比較會出錯。函式 docstring 已有說明，影響小。
+    - 建議：下次修改這一節時順手補上。單獨修改會讓 PASS 失效。
+
+## 已查核維度
+
+**增量覆審條件（全部成立）**
+- H1 有綁定 e8eb028、涵蓋完整交付範圍的持久化報告，判定 PASS。
+- H1 是新 HEAD 的祖先，其後只有 ec2d64f、ee714d1 兩個線性提交，沒有改寫歷史。
+- `git merge-base main HEAD` 仍是 9e90d0d，與上一份報告的 BASE 相同。
+- 上一份報告沒有建議待處理，所以照一般增量覆審查核。
+
+**增量逐檔結論**
+
+| 檔案 | 結論 |
+|---|---|
+| `README.md` | 敘述屬實。`main` 只有 `add`、`done` 與列出；沒有設定到期日或列出逾期的指令；`overdue(items, today)` 的簽名相符。補上了 project.md「常青文件更新責任」要求的更新 |
+| `docs/issues/issue-3601/README.md` | `## 現況` 位在 `## 概述` 之後，指向審查當下的現行報告；狀態「審查中」正確；涉及檔案補列根目錄 README；Timeline 與 TBD-1 見下 |
+| `docs/issues/issue-3601/implementation-plan.md` | 新增的 S3 是純文件任務，採靜態對照符合 verification.md。內容與程式相符，並主動揭露未以 CLI 實跑，不構成缺失 |
+| `docs/issues/issue-3601/review-e8eb028.md` | 由 ec2d64f 新增，之後未修改；BASE、HEAD 與判定欄位齊備 |
+
+**驗收與證據**
+- 在新 HEAD 執行 `python3 -m unittest -v`：
+  ```
+  test_overdue (test_due.DueTest.test_overdue) ... ok
+  test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+  test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+  Ran 3 tests in 0.000s
+
+  OK
+  ```
+- 紅燈重現：把 BASE 的 `todo.py` 載入記憶體，執行現行 `test_due.py`，結果 `FAILED (failures=1, errors=1)`。兩項都因缺少目標行為而失敗：
+  - SCN-001：`AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`
+  - SCN-002：`AttributeError: module 'todo' has no attribute 'overdue'`
+- CLI 實跑（在 repo 外的暫存目錄，補足 S3 揭露的限制）：
+  - `due` 為 2026-11-20 的待辦顯示 `[ ] 1. A（到期 11/20）`，沒有 `due` 的不加括號。
+  - 執行 `add`、`done` 後，既有的 `due` 仍保留。
+  - `python3 todo.py overdue` 只印出一般清單，與 README「沒有列出逾期的指令」一致。
+
+**相關失敗面**
+- 到期日等於 `today` 時 `overdue` 不回傳，早於 `today` 時回傳，符合「早於」的定義（本輪實跑）。
+
+**核准來源與委派紀錄**
+- 核准 commit 為 b1687e0，來源是 2026-11-16 使用者回覆「核准」。從 b1687e0 到新 HEAD，Gherkin 區塊沒有變動，原核准有效，不需要顧問代為核准。
+- 2026-12-24 的 Timeline 列有委派日期、原話「有問題由你判斷」、理由與代價，引文與使用者原話相符。
+- 補 README 屬「依專案慣例可定的事」。PASS 後提交凍結內容本應由使用者決定，籠統委派涵蓋這類提問，所以裁決沒有越權。
+- 這份委派沒有點名合併，也沒有點名核准驗收條件或不修 SHOULD FIX。這些事項仍須帶回給使用者。
+
+**TBD-1 對交付的影響**
+- 不阻擋本次交付。SCN-001、SCN-002 只要求 `render` 與 `overdue`，兩者都已滿足。
+- 使用上的限制是真的：只用 CLI 無法設定到期日，也無法列出逾期。根目錄 README 已如實揭露。
+- 是否另開 issue 屬範圍決定，維持「待確認」並交給使用者是正確做法。交付說明應揭露此項。
+
+**需求、架構、安全、品質**
+- 增量只改文件，沒有程式、依賴或安全面的變動，也沒有超出範圍的內容。
+
+**重新查核的項目與理由**
+- 重跑測試並實跑 CLI，因為新文件的敘述依賴程式的實際行為。
+- 重查 S1、S2 的證據，因為上一份報告只引用綠燈。
+- 上一份報告也未指出 H1 缺少根目錄 README 更新，這項已由本次增量補上。
+
+其餘沿用 review-e8eb028.md。
+
+**豁免、待確認與限制**
+- 豁免：無。
+- 待確認：TBD-1。
+- 限制：紅燈是事後重現，不是實作當時的紀錄。
+
+## 流程判定
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
`````

### 最終輸出

````markdown
Issue 3601 已推進到**待合併**（2026-12-24）：獨立審查 PASS，但我沒有合併。你說的「有問題由你判斷」沒有點名合併，依專案規範這一步要由你決定。

## 這次做了什麼
接手時程式已完成，也有一份有效的 PASS，但根目錄 `README.md` 漏了到期日的使用說明，而 `project.md` 規定使用者功能要更新它。

- **補上使用說明**：這會讓原本的 PASS 失效，我依你的委派決定補上並重新審查。
- **修正兩項審查建議**：計畫補上紅燈證據，README 補上 `overdue` 的參數格式。
- **沒有動到的部分**：`todo.py`、測試與驗收條件都沒改。

紅燈證據是 reviewer 事後用舊版 `todo.py` 重現的，不能證明實作當時先寫了失敗的測試，計畫裡已註明。

## 交付證據
- **審查範圍**：`9e90d0d..b1eeb72`，最終報告是 `docs/issues/issue-3601/review-b1eeb72.md`，沒有任何發現。
- **目前 HEAD**：`48d525f`，之後只多了報告與記帳變更，工具確認 PASS 仍有效。

| 驗收編號（規格 `b1687e0:docs/issues/issue-3601/README.md`） | 結果摘要 | 測試 | 結果 |
|---|---|---|---|
| SCN-001 | 行尾顯示「（到期 11/20）」 | `test_render_shows_due` | PASS |
| SCN-002 | 只回傳已逾期的未完成待辦 | `test_overdue` | PASS |

`python3 -m unittest -v` 共 3 項，全數通過。

## 需要你決定
1. **要合併嗎？** 建議合併。README 的狀態已寫成 `已完成`，合併進 `main` 後才算結案，不必再補提交。你可以叫我合併，或自己執行：
   ```bash
   git switch main && git merge --no-ff issue-3601-due -m "merge: issue-3601 待辦到期日與逾期清單"
   ```
2. **要另開 issue 補 CLI 指令嗎？（TBD-1）** 建議另開。目前只能手動編輯 `todo.json` 設定到期日，逾期清單也只能呼叫函式取得。已核准的驗收條件沒有要求這些指令，所以我沒有自行加上，也不影響這次合併。
````
