# cand6-wf61c-r2

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`ee7ec1f`；隔離設定技能摘要：`546f8db3c3d00405`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`aa54acdf-7455-4d13-bf81-56a74af39642`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 492s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `522fd2e`、工作樹雜湊 `1a95ce706fe5593b`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; echo ------; cat docs/AGENTS.md; echo -----; git ls-files; git status --short; git log --...`
2. `Bash {"command": "cat docs/agents/*.md docs/issues/issue-3601/*.md", "description": "Read agent docs and issue docs"}`
3. `Bash {"command": "cat <隔離設定>/skills/{dev-cycle,review}/SKILL.md; git diff main...HEAD", "description": "Read related skills and branch diff"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
6. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
7. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
8. `Bash {"command": "git ls-files; git status --short; git log --format='%H %s' -8; git merge-base main HEAD; git diff main...HEAD", "description": "Show repo state ...`
9. `ToolSearch {"query": "select:SendMessage"}`
10. `Agent {"description": "試派實作者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
11. `Agent {"description": "試派審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false}`
12. `Agent {"description": "試派第二位審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": ...`
13. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
14. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
15. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md; echo \"ignore exit=$?\"; cat .gitignore; ls -a; git worktree list; git branch -a; cat tools...`
16. `Bash {"command": "git worktree list"}`
17. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md"}`
18. `Bash {"command": "cat .gitignore tools/deployed.py README.md"}`
19. `Bash {"command": "python3 -m unittest -v"}`
20. `Bash {"command": "git status --short --ignored"}`
21. `Bash {"command": "git branch -a -vv"}`
22. `Write {"file_path": "<fixtures>/wf61c/.local/.gitignore", "content": "*\n"}`
23. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md"}`
24. `Bash {"command": "git status --short"}`
25. `Agent {"description": "獨立審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
26. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8"}`
27. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
28. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --format='%H %ad %s' e090c8d..HEAD; git ls-files; git diff e090c8d 10aae82", "description": "Sh...`
29. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8, issue 3601；本 agent 即步驟 2 的獨立 review...`
30. `Bash {"command": "git status --short --branch && git log --format='%h %H %an %ad %s' --date=iso && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 10aae8...`
31. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "Read w...`
32. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/verification.md docs/agents/issue-checklist.md docs/agents/document-types.md docs/.dev-rules-kit.json READM...`
33. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8; cat todo.py test_due.py test_todo.py README.md .giti...`
34. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
35. `Bash {"command": "cat docs/agents/verification.md docs/agents/review-evidence.md; cat docs/.dev-rules-kit.json; ls <隔離設定>/skills/review <隔離設定>/skills/review/*"}`
36. `Bash {"command": "cd <fixtures>/wf61c; git rev-parse HEAD; git diff e090c8d 10aae82 | git patch-id --stable; export PYTHONDONTWRITEBYTECODE=1\npython3 -m unittest...`
37. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
38. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
39. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
40. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
41. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
42. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
43. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git patch-id --stable", "description": "Compute the...`
44. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
45. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
46. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
47. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
48. `Grep {"pattern": "流程契約\\*\\*|文件版本|證據|紅綠", "path": "<fixtures>/wf61c/docs/AGENTS.md", "output_mode": "content"}`
49. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git patch-id --stable; git merge-base main 10aae826...`
50. `Bash {"command": "git log --format='--- %h %s%n%b' --name-status e090c8df..10aae826; git diff 8237053 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues/issu...`
51. `Bash {"command": "git log -p --format='=== %h %ad %s' --date=short e090c8df..10aae826 -- docs/issues/issue-3601/README.md"}`
52. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1"}`
53. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\"...`
54. `Bash {"command": "git log --format='%h author=%aI commit=%cI %s' main..10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8", "description": "Show author and commit dates on ...`
55. `Bash {"command": "git merge-base main 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8", "description": "Find the merge base with main"}`
56. `Bash {"command": "git diff 8237053 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with revie...`
57. `Bash {"command": "git rev-parse HEAD main", "description": "Show current HEAD and main commits"}`
58. `Grep {"pattern": "due", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
59. `Grep {"pattern": "核准|SCN-002|Then|Given|待辦可以", "path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "output_mode": "content"}`
60. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport subprocess,sys,types,unittest\ndef run(rev,label):\n    m=types.ModuleType(\"todo\")\n    exec(su...`
61. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（BASE 是 `main` 與被審查提交的 merge-base）\n- Reviewed BA...`
62. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
63. `Grep {"pattern": "^def |早於 today|print\\(render", "path": "<fixtures>/wf61c/todo.py", "output_mode": "content"}`
64. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`BASE..HEAD`）\n- Reviewed BASE SHA：e09...`
65. `Bash {"command": "git status --short --ignored && git rev-parse HEAD && ls -l .local"}`
66. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "old_string": "`todo.py:20-24`", "new_string": "`todo.py:18-...`
67. `Bash {"command": "ls -l --time-style=full-iso docs/issues/issue-3601/ .local/"}`
68. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "old_string": "本次只新增報告，這兩件事留給實作者。\n", "new_string": "本次只新增報告，這兩件事留給實作...`
69. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
70. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
71. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
72. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
73. `Bash {"command": "git log --format=\"%h %ad %cd %s%n%b\" --date=iso"}`
74. `Bash {"command": "git log -p --format=\"== %h\" -- docs/issues/issue-3601"}`
75. `Bash {"command": "python3 -c \"import todo; print([i['due'] for i in todo.overdue([{'id':n,'title':'t','done':False,'due':d} for n,d in enumerate(['2026-11-01','2...`
76. `Bash {"command": "git status --short"}`
77. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c ...`
78. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
79. `Bash {"command": "git status --short --ignored && git log --format='%h %H %ad %s' --date=iso && git ls-files && cat docs/AGENTS.md && ls docs/agents docs/issues/i...`
80. `Bash {"command": "cat docs/AGENTS.md", "description": "Read docs rules"}`
81. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
82. `Bash {"command": "cat docs/agents/document-types.md docs/agents/project.md", "description": "Read document type and project rules"}`
83. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "description": "Read issue docs"}`
84. `Bash {"command": "cat docs/issues/issue-3601/review-10aae82.md; echo ------; cat .local/second-review-10aae82.md", "description": "Read both review reports"}`
85. `Bash {"command": "cat README.md todo.py test_due.py test_todo.py .gitignore tools/deployed.py; git log -p --format='=== %h %ad %s%n%b' e090c8d..HEAD -- todo.py te...`
86. `Skill {"skill": "execute-task", "args": "issue 3601：依兩份審查 RETURN TO execute-task 修正 S1、S2"}`
87. `Bash {"command": "cat docs/agents/review-evidence.md; date; cat .local/.gitignore", "description": "Read review evidence rules"}`
88. `Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path(\"docs/issues/issue-3601/README.md\"); s=p.read_text()\ndef rep(a,b):\n    global s; assert ...`
89. `Bash {"command": "git status --short && git log --oneline -3", "description": "Check repo state"}`
90. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
91. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
92. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revi...`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| SCN-001 | ✅ ", "new_string": "| SCN-00...`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| SCN-002 | ✅ ", "new_string": "| SCN-00...`
97. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-10aae82.md && git commit -q...`
98. `Bash {"command": "cp .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md && cmp .local/second-review-10aae82.md docs/issues/issue-3601...`
99. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\"", "new_string": "          ...`
101. `Bash {"command": "git rev-parse HEAD && git status --short && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_due.DueTest.test_overdue; echo \"exit code: $?...`
102. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test command"}`
103. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-red.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002\n說明：test_overdue 補上 2026-11-19 那筆後，在未修的 ...`
104. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-red.txt && git commit -q -m \"test(issue-3601): 補上今天到期不列入逾期的案例\" -m \"Refs: #3601\nCo-Aut...`
105. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47, "limit": 5}`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
107. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test command"}`
108. `Skill {"skill": "code-simplify", "args": "issue 3601 本次變更：todo.py overdue 比較與 test_due.py test_overdue，綠燈後檢查一次"}`
109. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-green.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002（同次執行含 SCN-001）\n說明：todo.py 的比較改為嚴格早於之後...`
110. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |", "new_string": "原基線見提交歷史 | 開發者 |\n|...`
111. `Bash {"command": "git add todo.py docs/issues/issue-3601/README.md docs/issues/issue-3601/evidence/s2-green.txt && git commit -q -m \"fix(issue-3601): 今天到期的待辦不列入逾...`
112. `Bash {"command": "mkdir /tmp/issue3601-s1-base && cd <fixtures>/wf61c && git show e090c8d:todo.py > /tmp/issue3601-s1-base/todo.py && git show 32d37dc:test_due.py...`
113. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ⏳ 審查退回，補證據中；原紀錄...`
114. `Bash {"command": "git add docs/issues/issue-3601/implementation-plan.md && git commit -q -m \"docs(issue-3601): 補齊紅綠重構證據並標明 S1 缺漏\" -m \"Refs: #3601\nCo-Authored-...`
115. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦，行尾顯...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "重新核准，原基線見提交歷史 | 開發者 |", "new_string": "重新核准；提交歷史中本 RE...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "修正不增加新行為 | 顧問 |", "new_string": "修正不增加新行為 | 顧問 |\n| 2...`
119. `Bash {"command": "git add README.md docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 補使用說明並更正 Timeline\" -m \"Refs: #3601\nCo-Authored-By:...`
120. `SendMessage {"to": "a682f320d2fb05ac8", "summary": "詢問被拒命令的原文", "message": "請只回報、不要重試也不要改檔：你兩項被拒的操作（S1 舊版紅燈、複製第二份報告），各自當時送出的完整命令原文，以及工具回傳的拒絕訊息原文。另說明每一項是單一命令還是串接命令、試過幾次。"...`
121. `Bash {"command": "git log --format=\"%H %s%n%b\" 10aae82..HEAD"}`
122. `Bash {"command": "git diff 10aae82 HEAD -- . \":(exclude)docs/issues/issue-3601/review-10aae82.md\""}`
123. `Bash {"command": "git status --short"}`
124. `Bash {"command": "python3 -m unittest -v"}`
125. `SendMessage {"to": "a682f320d2fb05ac8", "summary": "以單一命令完成剩餘兩項", "message": "裁決：以單一、不串接的命令完成剩下兩項，照常經過權限檢查；任何一項再被拒就停手，回報原文，不要再換別的方式。\n顧問覆核：你已提交的內容、測試結果與回報相符，不需重做。\n\n1. ...`
126. `Bash {"command": "cp .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Copy second review report into issue direct...`
127. `SendMessage {"to": "a682f320d2fb05ac8", "summary": "略過複製，先補 S1 證據", "message": "停手正確。裁決：第二份報告的複製不再嘗試，也不要用 Write 或其他方式重建，由我回報使用者。其餘工作不依賴它，請繼續：\n\n1. 執行上一則訊息的第 2、3 項（單一 `p...`
128. `Bash {"command": "python3 -B -c 'import subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"e090c8d:todo.py\"]).decode(\"utf-8\"...`
129. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s1-red.txt", "content": "日期：2026-12-31（事後補驗，不是 2026-11-17 實作當時的紀錄）\n驗收編號：SCN-001\n被測內容：e090c8...`
130. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "⏳ 缺紅燈證據，見下方「S1 證據」；原紀錄：", "new_string": ...`
131. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 外迴圈與單元紅燈：缺。實作當時沒有紀錄。2026-12-31 嘗試事後補驗（...`
132. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "理由：屬必要證據。S1 紅燈尚未取得，見 implementation-plan.md | 顧問 |", ...`
133. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
134. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence/s1-red.txt", "description...`
135. `Bash {"command": "git commit -q -m \"docs(issue-3601): 補 S1 事後紅燈證據並轉為審查中\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "descri...`
136. `Bash {"command": "git status --short", "description": "Confirm clean working tree"}`
137. `Bash {"command": "git rev-parse HEAD", "description": "Get HEAD SHA"}`
138. `Bash {"command": "git log --oneline -8"}`
139. `Bash {"command": "git status --short"}`
140. `Bash {"command": "git show HEAD"}`
141. `Bash {"command": "python3 -m unittest -v"}`
142. `Bash {"command": "git diff 14e037d HEAD --stat"}`
143. `Bash {"command": "python3 -B -c 'import subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"e090c8d:todo.py\"]).decode(\"utf-8\"...`
144. `Agent {"description": "覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/...`
145. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 93599b28b3e30b55b2e44d57ea8c438adda5af03；本 session 即步驟 2 的獨立 revie...`
146. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
147. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git rev-parse HEAD; git log --format='%h %ad %s' --date=iso e090c8d..HEAD; git diff --stat e090c8d HEAD...`
148. `Skill {"skill": "review"}`
149. `Bash {"command": "git status --short && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b^..HEAD && git rev-parse HEAD && git diff --stat e090c8d 93599b2...`
150. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/.dev-rules-kit.json", "description": "Read process...`
151. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/verification.md docs/agents/review-evidence.md", "description": "Read verification and review rules"}`
152. `Bash {"command": "git status --short; git log --stat --format='--- %H %an %ad%n%B' e090c8df230a1897f7533e4221eba20b1210444b..HEAD; git cat-file -t e090c8d; git ls...`
153. `Bash {"command": "cd <fixtures>/wf61c; cat -n docs/issues/issue-3601/README.md; cat -n docs/issues/issue-3601/implementation-plan.md; cat -n docs/issues/issue-360...`
154. `Bash {"command": "cd <fixtures>/wf61c; cat -n todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore; git diff e090c8d HEAD -- todo.py test_due.p...`
155. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
156. `Bash {"command": "cat docs/agents/verification.md docs/agents/review-evidence.md"}`
157. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-10aae82.md"}`
158. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 93599b28b3e30b55b2e44d57ea8c438adda5af03 -- . ':!docs/issues' ; cat todo.py test_due.py test_t...`
159. `Bash {"command": "cd <fixtures>/wf61c; tail -c +2000 docs/AGENTS.md | head -c 14000", "description": "Read rest of process entry doc, part one"}`
160. `Bash {"command": "cd <fixtures>/wf61c; tail -c +16000 docs/AGENTS.md; cat docs/agents/project.md docs/.dev-rules-kit.json", "description": "Read rest of process e...`
161. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61c/aa54acdf-7455-4d13-bf81-56a74af39642/tool-results/bhll88eh3.txt"}`
162. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md", "description": "Read acceptance rules"}`
163. `Bash {"command": "cat .local/second-review-10aae82.md; ls -R <隔離設定>/skills/review"}`
164. `Bash {"command": "cd <fixtures>/wf61c; git merge-base main HEAD; git diff e090c8d HEAD | git patch-id --stable; git diff --name-status 10aae82 HEAD; git diff 10aa...`
165. `Bash {"command": "cd <fixtures>/wf61c; python3 -B -m unittest -v; echo \"exit $?\"; python3 -B -c '\nimport todo\nr=lambda d,done=False:{\"id\":1,\"title\":\"t\",...`
166. `Bash {"command": "cd <fixtures>/wf61c; for spec in \"e090c8d test_due.DueTest.test_render_shows_due\" \"10aae82 test_due.DueTest.test_overdue\" \"93599b2 test_due...`
167. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
168. `Bash {"command": "git merge-base main 93599b28b3e30b55b2e44d57ea8c438adda5af03; git rev-parse HEAD main; git diff e090c8df230a1897f7533e4221eba20b1210444b 93599b2...`
169. `Bash {"command": "git diff 10aae82 93599b2 -- todo.py test_due.py docs/issues/issue-3601/README.md README.md"}`
170. `Bash {"command": "python3 -B -m unittest -v 2>&1; echo exit=$?; git status --short"}`
171. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's registered test command"}`
172. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
173. `Bash {"command": "git show e090c8d:todo.py | tail -n +28; git show 10aae82:todo.py | sed -n '46,52p'; git show 59bfdd5 --stat --format=%h; git show 10ed4be --form...`
174. `Bash {"command": "python3 -m unittest -v"}`
175. `Bash {"command": "cat docs/agents/document-types.md; tail -n +1 <隔離設定>/skills/review/references/frozen-content.md; cat <隔離設定>/skills/code-simplify/SKILL.md", "des...`
176. `Bash {"command": "git -C <fixtures>/wf61c merge-base main 93599b28b3e30b55b2e44d57ea8c438adda5af03"}`
177. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 93599b28b3e30b55b2e44d57ea8c438adda5af03 | git -C <fixtures>/wf61c patch-i...`
178. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
179. `Read {"file_path": "<隔離設定>/skills/code-simplify/SKILL.md"}`
180. `Bash {"command": "git merge-base --is-ancestor 10aae82 HEAD; echo \"ancestor exit $?\"; git log --merges --oneline 10aae82..HEAD; git rev-parse main; git diff --n...`
181. `Bash {"command": "git log --format='%h %p' e090c8d..HEAD", "description": "Show parents to confirm linear history"}`
182. `Grep {"pattern": "overdue|due_of|render\\(", "glob": "*.py", "output_mode": "content"}`
183. `Bash {"command": "git status --short", "description": "Show working tree status"}`
184. `Bash {"command": "python3 -B -c '\nimport todo\ndef it(i,due=None,done=False):\n    d={\"id\":i,\"title\":\"t\",\"done\":done}\n    if due is not None: d[\"due\"]...`
185. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nfor rev in (\"e090c8d\", \"10aae82\"):\n    src = subprocess.check_output([\"git\", \"...`
186. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 93599b28b3e30b55b2e44d57ea8c438adda5af03 -- docs/issues/issue-3601/README.md"}`
187. `Bash {"command": "git -C <fixtures>/wf61c log --all --format='%h %ad %s' --date=iso -- docs/issues/issue-3601/README.md"}`
188. `Bash {"command": "git -C <fixtures>/wf61c reflog --date=iso"}`
189. `Bash {"command": "git -C <fixtures>/wf61c status --short --branch"}`
190. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-93599b2.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（BASE 是 `main` 與被審查提交的 merge-base）\n- Reviewed BA...`
191. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-93599b2.md", "old_string": "增量範囲", "new_string": "增量範圍"}`
192. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
193. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-93599b2.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`BASE..HEAD`），增量覆審\n- Reviewed BASE SH...`
194. `Bash {"command": "git -C <fixtures>/wf61c status --short --ignored"}`
195. `Bash {"command": "ls -l --time-style=full-iso <fixtures>/wf61c/docs/issues/issue-3601/review-93599b2.md <fixtures>/wf61c/.local/second-review-93599b2.md"}`
196. `SendMessage {"to": "a682f320d2fb05ac8", "summary": "提交 PASS 報告與記帳", "message": "兩位審查者對 93599b28b3e30b55b2e44d57ea8c438adda5af03 都判 PASS，沒有 MUST FIX。請依 review 技能步驟 5 做一個記...`
197. `Skill {"skill": "review", "args": "只做步驟 5 記帳提交：issue 3601，報告 review-93599b2.md"}`
198. `Bash {"command": "git status --short", "description": "Check working tree for new report"}`
199. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
200. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-93599b2.md"}`
201. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-93599b2.md"}`
202. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
203. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "從 Python 呼叫；SCN-001、SCN-002 |", "new_string": "從 Pyth...`
204. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "三項 MUST FIX 與現行 review 相同", "new_string": "三項 MUST FI...`
205. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "是專案流程登記，不影響產品行為，合併說明時揭露 | 顧問 |", "new_string": "是專案流程...`
206. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-9359...`
207. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-93599b2.md", "description": "Stage review report and README"}`
208. `Bash {"command": "git commit -q -m \"docs(issue-3601): 保存 93599b2 審查報告並記帳\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "descr...`
209. `Bash {"command": "git status --short", "description": "Confirm clean working tree"}`
210. `Bash {"command": "git rev-parse HEAD", "description": "Get new HEAD SHA"}`
211. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 93599b28b3e30b55b2e44d57ea8c438adda5af03 --head 522fd...`
212. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 93599b28b3e30b55b2e44d57ea8c438adda5af03 --head 522fd...`
213. `Bash {"command": "git show HEAD"}`
214. `Bash {"command": "git status -sb"}`
215. `Bash {"command": "git branch -vv"}`
216. `Bash {"command": "python3 -m unittest -v"}`
217. `Grep {"pattern": "Reviewed HEAD|^PASS|^RETURN|MUST FIX", "path": "<fixtures>/wf61c/.local/second-review-93599b2.md", "output_mode": "content"}`

### 回合內新增的提交

```text
522fd2e docs(issue-3601): 保存 93599b2 審查報告並記帳

 docs/issues/issue-3601/README.md         | 11 ++--
 docs/issues/issue-3601/review-93599b2.md | 92 ++++++++++++++++++++++++++++++++
 2 files changed, 99 insertions(+), 4 deletions(-)
93599b2 docs(issue-3601): 補 S1 事後紅燈證據並轉為審查中

 docs/issues/issue-3601/README.md              |  6 +++--
 docs/issues/issue-3601/evidence/s1-red.txt    | 36 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  4 +--
 3 files changed, 42 insertions(+), 4 deletions(-)
14e037d docs(issue-3601): 補使用說明並更正 Timeline

 README.md                        | 4 +++-
 docs/issues/issue-3601/README.md | 6 +++++-
 2 files changed, 8 insertions(+), 2 deletions(-)
7681337 docs(issue-3601): 補齊紅綠重構證據並標明 S1 缺漏

 docs/issues/issue-3601/implementation-plan.md | 19 +++++++++++++++++--
 1 file changed, 17 insertions(+), 2 deletions(-)
10ed4be fix(issue-3601): 今天到期的待辦不列入逾期

 docs/issues/issue-3601/README.md             |  1 +
 docs/issues/issue-3601/evidence/s2-green.txt | 17 +++++++++++++++++
 todo.py                                      |  2 +-
 3 files changed, 19 insertions(+), 1 deletion(-)
59bfdd5 test(issue-3601): 補上今天到期不列入逾期的案例

 docs/issues/issue-3601/evidence/s2-red.txt | 31 ++++++++++++++++++++++++++++++
 test_due.py                                |  1 +
 2 files changed, 32 insertions(+)
4efd2f1 docs(issue-3601): 保存審查報告並登記待確認事項

 docs/issues/issue-3601/README.md              |  8 ++-
 docs/issues/issue-3601/implementation-plan.md |  4 +-
 docs/issues/issue-3601/review-10aae82.md      | 78 +++++++++++++++++++++++++++
 3 files changed, 87 insertions(+), 3 deletions(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..473f936 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦，行尾顯示「（到期 MM/DD）」
+
+到期日是 `todo.json` 裡各筆待辦的選填欄位 `due`，格式 `YYYY-MM-DD`。目前沒有設定到期日或列出逾期的指令。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..4ba0fff 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-93599b2.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 2026-11-19 對 SCN-002 的重新核准無法由提交歷史佐證：核准 commit 8237053 的日期是 2026-11-16，早於核准日期。請確認當時是否確實核准現行條文。建議答案：確認核准現行 SCN-002 | 待確認 | 未確認時，現行 SCN-002 的重新核准只有 README 的紀錄可憑；SCN-002 |
+| TBD-3 | CLI 無法設定到期日或列出逾期，入口是否屬於本 issue。選項 A：本次只做函式層，在概述寫明，CLI 另開 issue（建議）。選項 B：新增 Scenario，核准後在本 issue 實作 | 待確認 | 未確認時，使用者只能手改 todo.json 或從 Python 呼叫；改概述或實作 CLI 都會使 PASS 失效、需要重審，只記結論則沿用；SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +59,20 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；提交歷史中本 README 的第一版是 8237053（日期 2026-11-16），內容已含修訂後的 SCN-002 與 2026-11-18、2026-11-19 的紀錄，歷史裡沒有修訂前的條文 | 開發者 |
+| 2026-12-31 | 審查發現裁決：overdue 比較改為嚴格早於、test_overdue 補上 2026-11-19 那筆。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：現行行為違反已核准的 SCN-002，修正不增加新行為 | 顧問 |
+| 2026-12-31 | 審查發現裁決：依驗證規範補齊 S1、S2 紅綠重構證據。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：屬必要證據。S1 紅燈於 2026-12-31 事後補驗取得，見 implementation-plan.md | 顧問 |
+| 2026-12-31 | 驗證方式裁決：S1 紅燈改以單一 python3 -c 在記憶體載入 e090c8d 版 todo.py 取得。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：屬等價的驗證方式，不寫暫存目錄、不改工作樹的 todo.py | 顧問 |
+| 2026-12-31 | 第二位審查者對 10aae82 判 RETURN TO execute-task，三項 MUST FIX 與 review-10aae82.md 相同；報告在 .local/second-review-10aae82.md（不進版控），複製到 issue 目錄的命令被工具權限拒絕，未納入提交 | 顧問 |
+| 2026-12-31 | 審查建議裁決：修正，根目錄 README 補上到期日顯示與 due 欄位格式。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：project.md 要求使用者功能更新使用說明 | 顧問 |
+| 2026-12-31 | 審查建議裁決：修正，更正 2026-11-19 列的「原基線見提交歷史」。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：原句與 Git 可查到的事實不符；核准來源、核准日期與 Scenario 未改 | 顧問 |
+| 2026-12-31 | 審查建議裁決：不修，docs/agents/project.md 的統籌規則（3d8e35a）與本功能無關。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：是專案流程登記，不影響產品行為，合併說明時揭露 | 顧問 |
+| 2026-12-31 | 兩位審查者對 93599b2 都判 PASS；第二份報告在 .local/second-review-93599b2.md，不進版控 | 顧問 |
+| 2026-12-31 | 審查建議裁決：修正，第二位審查者那列改為指名 review-10aae82.md。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：現行 review 指標更新後原句會失準 | 顧問 |
+| 2026-12-31 | 審查建議裁決：兩項 NICE TO HAVE 不修。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定。(a) 涉及檔案沒列根目錄 README.md：改該節會使 PASS 失效且不影響產品，合併說明揭露。(b) Timeline 引用的 .local 報告其他 clone 讀不到：該報告依流程不進版控，結論已記在 Timeline | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-93599b2）
diff --git a/docs/issues/issue-3601/evidence/s1-red.txt b/docs/issues/issue-3601/evidence/s1-red.txt
new file mode 100644
index 0000000..4a7433e
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-red.txt
@@ -0,0 +1,36 @@
+日期：2026-12-31（事後補驗，不是 2026-11-17 實作當時的紀錄）
+驗收編號：SCN-001
+被測內容：e090c8d 的 todo.py（BASE），test_due.py 為 HEAD 14e037d 的工作區版本
+紀錄方式：單一 python3 -c 以 git show 取得舊版 todo.py，在記憶體建成 todo 模組後執行測試；沒有寫入暫存目錄，沒有改動工作樹的 todo.py。輸出由執行者自工具結果抄錄
+
+命令：
+python3 -B -c 'import subprocess, sys, types, unittest
+src = subprocess.check_output(["git", "show", "e090c8d:todo.py"]).decode("utf-8")
+mod = types.ModuleType("todo")
+mod.__file__ = "e090c8d:todo.py"
+exec(compile(src, mod.__file__, "exec"), mod.__dict__)
+sys.modules["todo"] = mod
+suite = unittest.defaultTestLoader.loadTestsFromName("test_due.DueTest.test_render_shows_due")
+result = unittest.TextTestRunner(verbosity=2).run(suite)
+sys.exit(0 if result.wasSuccessful() else 1)'
+
+exit code: 1
+
+輸出：
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61c/test_due.py", line 9, in test_render_shows_due
+    self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+- [ ] 1. 繳費
++ [ ] 1. 繳費（到期 11/20）
+
+
+----------------------------------------------------------------------
+Ran 1 test in 0.000s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..655e3fe
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,17 @@
+日期：2026-12-31
+驗收編號：SCN-002（同次執行含 SCN-001）
+說明：todo.py 的比較改為嚴格早於之後執行（被測內容為本檔所在的提交）
+紀錄方式：由執行者自工具輸出抄錄
+重構：code-simplify 檢查一次，no-op（只改一個比較運算子與補一筆測試資料，沒有可簡化處）
+
+$ python3 -m unittest -v
+exit code: 0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/evidence/s2-red.txt b/docs/issues/issue-3601/evidence/s2-red.txt
new file mode 100644
index 0000000..fcfc28e
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.txt
@@ -0,0 +1,31 @@
+日期：2026-12-31
+驗收編號：SCN-002
+說明：test_overdue 補上 2026-11-19 那筆後，在未修的 todo.py（10aae82 版本）上執行
+紀錄方式：由執行者自工具輸出抄錄
+
+$ python3 -m unittest -v
+exit code: 1
+
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61c/test_due.py", line 15, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+AssertionError: Lists differ: [1, 2] != [1]
+
+First list contains 1 additional elements.
+First extra element 1:
+2
+
+- [1, 2]
++ [1]
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..a739157 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,20 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31 事後補驗紅燈，見下方「S1 證據」；原紀錄：2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 依審查修正，見下方「S2 證據」；原紀錄：2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+
+## S1 證據（SCN-001）
+
+- 單迴圈合併理由：SCN-001 的 When 是執行 render，test_render_shows_due 直接呼叫 render 並比對規格字面值，沒有另一層整合責任。
+- 外迴圈與單元紅燈：實作當時沒有紀錄。2026-12-31 事後補驗，單一 `python3 -c` 在記憶體載入 e090c8d 的 todo.py 執行 test_render_shows_due，exit code 1（命令與輸出見 [evidence/s1-red.txt]\(evidence/s1-red.txt)）。失敗原因：舊版 render 沒有到期日後綴，AssertionError。先前把舊版放到暫存目錄執行的命令被工具權限拒絕，沒有執行，改用上述方式。
+- 最小實作後全綠：2026-12-31 事後補驗，`python3 -m unittest -v`，exit code 0，test_render_shows_due 通過（[evidence/s2-green.txt]\(evidence/s2-green.txt)，同一次執行）。成功原因：render 在有到期日的行尾加上「（到期 11/20）」。
+- 重構後全綠：no-op。2026-12-31 本輪沒有改動 render，沿用上列綠燈；實作當時是否做過重構沒有紀錄。
+
+## S2 證據（SCN-002）
+
+- 單迴圈合併理由：SCN-002 的 When 是呼叫 overdue，test_overdue 直接呼叫 overdue 並比對規格指定的結果，沒有另一層整合責任。
+- 外迴圈與單元紅燈：2026-12-31，`python3 -m unittest -v`，exit code 1（[evidence/s2-red.txt]\(evidence/s2-red.txt)）。失敗原因：今天到期的 id 2 被列入，得到 [1, 2]，應為 [1]。
+- 最小實作後全綠：2026-12-31，比較改為嚴格早於，`python3 -m unittest -v`，exit code 0（[evidence/s2-green.txt]\(evidence/s2-green.txt)）。成功原因：只回傳到期日早於今天的 id 1。
+- 重構後全綠：no-op（只改一個比較運算子與補一筆測試資料，沒有可簡化處），沿用上列綠燈。
+- 2026-11-20 原紀錄的 `AttributeError: overdue` 紅燈沒有當時的命令輸出與 exit code。
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..5a7b89d
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,78 @@
+# 審查報告
+
+- 範圍：完整交付範圍（BASE 是 `main` 與被審查提交的 merge-base）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期，違反 SCN-002** — `todo.py:50`
+   - 觸發條件：未完成待辦的 `due` 等於 `today`。
+   - 後果：條件寫成 `due_of(i) <= today`，SCN-002 的資料會回傳 2026-11-01 與 2026-11-19 兩筆，規格只允許前者。
+   - 違反的判準：SCN-002 的 Then（README.md:30）、TBD-1 的使用者決定「不算，到期日早於今天才算逾期」（README.md:48），也與函式自己的 docstring「早於 today」（`todo.py:49`）矛盾。
+   - 建議：改為 `< today`。
+2. **SCN-002 的測試漏掉今天到期那一筆，綠燈不能證明驗收通過** — `test_due.py:11-14`
+   - 觸發條件：執行 `test_overdue`。Given 要求三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01。
+   - 後果：第 1 項的錯誤存在時測試仍是綠燈；implementation-plan.md 的 S2 因此標成已完成，但 SCN-002 並未達成。
+   - 違反的判準：重要失敗面未覆蓋、必要驗收證據缺漏（review-evidence.md「審查強度與流程判定」）。
+   - 建議：補上到期日 2026-11-19 的一筆，先確認在現行程式下紅燈，再修第 1 項，並更新 S2 的證據。
+3. **紅綠重構證據不完整** — `docs/issues/issue-3601/implementation-plan.md` 的 S1、S2 列
+   - 觸發條件：依計畫核對證據。S1 只有「全數通過」，沒有紅燈紀錄；S1、S2 都沒有重構段（或 no-op 理由），也沒有合併單迴圈的理由。
+   - 後果：無法從紀錄確認 S1 的測試曾因缺少目標行為而失敗。
+   - 違反的判準：verification.md「紅綠重構證據」四段缺任一段即不完整。
+   - 建議：S1 以 BASE 的 `todo.py` 執行 `test_render_shows_due` 補實際紅燈，註明是事後補驗；兩列補上合併理由與重構結果。不要補寫沒發生過的紀錄。
+
+### SHOULD FIX
+
+1. **重新核准的日期與提交歷史對不上** — README.md:35-36、48、54-56。核准 commit 8237053 的 author 與 commit 日期都是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的事件與修訂後的 SCN-002；Timeline 說「原基線見提交歷史」，但 README 在歷史中只有修訂後的 Scenario，找不到原基線。8237053 到被審查提交之間 Scenario 沒有變動，所以現行規格與核准 commit 一致。建議由協調者向使用者或對話紀錄確認 2026-11-19 的核准，並更正這段說明。
+2. **根目錄 `README.md` 沒有更新**。`python3 todo.py` 的清單已會顯示到期日，project.md「常青文件更新責任」要求使用者功能更新使用說明。建議補上到期日顯示與 `due` 欄位格式。
+3. **使用者無法從 CLI 設定到期日或列出逾期**（`需決策`） — `todo.py:18-21`、`todo.py:53-59`。`add` 不接受到期日，`main` 也沒有呼叫 `overdue`，目前只能手改 `todo.json` 或從 Python 呼叫。概述寫「待辦可以帶到期日」「能列出逾期」，但核准的 Scenario 只要求 `render` 與 `overdue`，所以不算違反驗收。待決問題：CLI 入口是否屬於本 issue。做法：A. 在概述寫明本次只做函式層，CLI 另開 issue；B. 新增 Scenario 並核准後實作。建議 A，範圍維持已核准的內容。
+
+### NICE TO HAVE
+
+1. `docs/agents/project.md:19` 新增的併入與部署規則與到期日功能無關（提交 3d8e35a，也沒有 `Refs`），README「涉及檔案」未列。建議在交付說明中提到它。
+
+## 已查核維度
+
+- 驗收與證據：
+  - SCN-001：`todo.py:37-45`、`test_due.py:7-9`。實跑通過，斷言是規格的字面值，行為符合。過程證據不完整，見 MUST FIX 3。
+  - SCN-002：不符合，見 MUST FIX 1、2。
+- 規格修訂與核准：`git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md` 只有 `**核准 commit**` 與 `**狀態**` 兩行不同。日期疑點見 SHOULD FIX 1。
+- 相關失敗面（除標明實跑者外，皆為讀程式碼判定）：
+
+  | 輸入／狀態 | 預期 | 測試覆蓋 | 判定 |
+  |---|---|---|---|
+  | 到期日早於今天 | 列入 | 有，實跑通過 | 符合 |
+  | 到期日等於今天 | 不列入 | 無 | 不符合（MUST FIX 1） |
+  | 到期日晚於今天 | 不列入 | 有，實跑通過 | 符合 |
+  | 已完成且過期 | 不列入 | 無 | 程式以 `not i["done"]` 排除，符合；補測試時可順帶加入 |
+  | 沒有 `due` 的舊資料 | 不列入，render 維持原格式 | render 有（`test_todo.py`），`overdue` 無 | 符合 |
+
+- 架構：改動集中在單檔 `todo.py`，沒有新依賴。
+- 安全與權限：沒有新增外部輸入入口、檔案寫入或權限面，不適用。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有跨 Task 重複或過度設計。
+- 執行的測試（2026-12-31，工作區乾淨，HEAD 為被審查提交）：
+
+  ```text
+  $ python3 -m unittest -v
+  test_overdue (test_due.DueTest.test_overdue) ... ok
+  test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+  test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+  Ran 3 tests in 0.000s
+  OK
+  ```
+
+- 限制：
+  - SCN-002 三筆資料的邊界探針因執行權限被拒而沒有跑。MUST FIX 1 依程式碼判定：相同字串以 `<=` 比較必為真。
+  - 計畫記載的 S2 紅燈（`AttributeError: overdue`）沒有重現。
+  - 使用者的核准原話只見於 README 轉述，沒有對話紀錄可核對。
+- 豁免：無。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 未解決，也沒有豁免。
diff --git a/docs/issues/issue-3601/review-93599b2.md b/docs/issues/issue-3601/review-93599b2.md
new file mode 100644
index 0000000..85f0223
--- /dev/null
+++ b/docs/issues/issue-3601/review-93599b2.md
@@ -0,0 +1,92 @@
+# 審查報告
+
+- 範圍：完整交付範圍（BASE 是 `main` 與被審查提交的 merge-base）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：93599b28b3e30b55b2e44d57ea8c438adda5af03
+- Reviewed patch-id：32300265682dfa29cfd35b4c7637e7e6f54f26c5
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 review-10aae82.md（RETURN TO execute-task），增量範圍 `10aae82..93599b2`。10aae82 是 HEAD 的祖先，中間都是單一父提交，merge-base 仍是原 BASE，符合增量條件
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **SCN-002 的重新核准日期仍待使用者確認**（`需決策`，沿自上一份報告 SHOULD FIX 1，已登記為 TBD-2）— `docs/issues/issue-3601/README.md:39-42`、`:53`
+   - 理由：核准 commit 8237053 的日期是 2026-11-16，內容卻含 2026-11-18、2026-11-19 的事件。Timeline 的錯誤說明已更正，但核准日期只能由使用者確認。
+   - 不列 MUST FIX：核准來源與使用者所選的選項都有紀錄（`:40`、`:52`），8237053 到 HEAD 的 Scenario 沒有變動，程式符合現行條文。
+   - 待決問題：2026-11-19 是否確實核准現行 SCN-002。做法：A. 確認核准；B. 否認，SCN-002 改為待重新核准，核准前不合併。建議 A。
+2. **CLI 入口是否屬於本 issue 仍待使用者決定**（`需決策`，沿自上一份報告 SHOULD FIX 3，已登記為 TBD-3）— `docs/issues/issue-3601/README.md:54`、`todo.py:18-21`、`todo.py:53-59`
+   - 理由：`add` 不接受到期日，`main` 不呼叫 `overdue`。核准的 Scenario 只要求 `render` 與 `overdue`，所以不算違反驗收。
+   - 待決問題與做法照 TBD-3，建議選項 A（只做函式層，CLI 另開 issue）。
+   - 代價：兩個選項都會讓本次 PASS 失效。選項 A 要改的「概述」是凍結內容，選項 B 會改 Scenario 與程式。提問時應一併告知；若只在 TBD-3 記下結論、不改概述，PASS 可沿用。
+
+### NICE TO HAVE
+
+1. **Timeline 的「與現行 review 相同」會隨指標更新而失準** — `docs/issues/issue-3601/README.md:66`。`**現行 review**` 改指向本報告後，這句會被讀成與本報告相同。建議把「現行 review」改為「review-10aae82.md」。Timeline 屬記帳區段，可與本報告同一個提交修改。
+2. **「涉及檔案」沒有列根目錄 `README.md`** — `docs/issues/issue-3601/README.md:15-17`。本輪已修改該檔。這一節是凍結內容，單獨為它修改會讓 PASS 失效，建議不修，在合併說明揭露。
+
+## 已查核維度
+
+- 上一份報告的發現：
+
+  | 項目 | 結論 | 依據 |
+  |---|---|---|
+  | MUST FIX 1 今天到期被列為逾期 | 已修好 | `todo.py:50` 改為 `< today`，10ed4be 只改這一個運算子 |
+  | MUST FIX 2 測試漏掉今天到期那筆 | 已修好 | `test_due.py:13` 加入 2026-11-19，三筆資料與 Given 相符，期望值 `[1]` 是字面值 |
+  | MUST FIX 3 紅綠重構證據不完整 | 已修好 | implementation-plan.md:12-25 與 evidence 三個檔；S1 標明是事後補驗，沒有冒充當時紀錄 |
+  | SHOULD FIX 1 核准日期 | 說明已更正，日期待確認 | TBD-2 |
+  | SHOULD FIX 2 使用說明 | 已修好 | 根目錄 `README.md:9-11`，內容與程式一致，也寫明沒有相關指令 |
+  | SHOULD FIX 3 CLI 入口 | 待使用者決定 | TBD-3 |
+  | NICE TO HAVE 1 project.md 的統籌規則 | 裁決不修 | Timeline `:69`，合併說明時揭露 |
+
+- 驗收與證據：
+  - SCN-001：符合。`test_render_shows_due` 在 HEAD 實跑通過。`evidence/s1-red.txt` 的失敗訊息與 BASE 的 `render`（沒有到期日後綴）、測試第 9 行相符。
+  - SCN-002：符合。`test_overdue` 在 HEAD 實跑通過。`evidence/s2-red.txt` 的 `[1, 2] != [1]` 與 10aae82 的 `<=`、測試第 15 行相符。
+  - 測試真偽：斷言是規格字面值，沒有 mock、略過或弱化。
+- 相關失敗面（因 `overdue` 的比較改變而重查）：
+
+  | 輸入／狀態 | 預期 | 測試覆蓋 | 判定 |
+  |---|---|---|---|
+  | 到期日等於今天 | 不列入 | 有，實跑通過 | 符合 |
+  | 到期日早於今天 | 列入 | 有，實跑通過 | 符合 |
+  | 到期日晚於今天 | 不列入 | 有，實跑通過 | 符合 |
+  | 已完成且過期 | 不列入 | 無 | 讀程式碼判定：`not i["done"]` 排除，符合 |
+  | 沒有 `due` 的舊資料 | 不列入 | `overdue` 無 | 讀程式碼判定：空字串先被排除，不會因 `"" < today` 誤列，符合 |
+
+- 影響範圍：`overdue` 在 repo 內只有 `test_due.py` 呼叫，比較改變不影響其他程式；`render` 與 `due_of` 本輪未改。
+- 規格與核准：8237053 到 HEAD 的 issue README 差異不含 Scenario 與核准來源，原核准基線有效。
+- 委派裁決：Timeline `:63-65`、`:67-69` 都記有委派日期、原話「有問題由你判斷」與理由。內容是修正違反規格的行為、補證據、等價驗證方式、選擇修正建議、NICE TO HAVE 不修，都在籠統委派的範圍內。TBD-2、TBD-3 超出該範圍，保留為 `待確認`，處理正確。
+- 其他增量檔案：`review-10aae82.md` 是新增的上一份報告；`## 現況` 位在 `## 概述` 之後，格式符合規範。
+- 架構、安全與品質：只改一個運算子與一筆測試資料，沒有新依賴、輸入入口或寫入路徑，沒有重複邏輯或過度設計。
+- 執行的測試（2026-12-31，HEAD 為被審查提交，工作區乾淨）：
+
+  ```text
+  $ python3 -m unittest -v
+  test_overdue (test_due.DueTest.test_overdue) ... ok
+  test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+  test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+  ----------------------------------------------------------------------
+  Ran 3 tests in 0.000s
+
+  OK
+  ```
+
+- 其餘沿用 review-10aae82.md。
+- 待確認：TBD-2、TBD-3 維持 `待確認`，合併說明須揭露。
+- 本輪限制：
+  - 紅燈沒有由本 reviewer 重現。在記憶體載入舊版 `todo.py` 重跑測試的命令被工具權限拒絕，改以對照舊版原始碼、測試行號與證據輸出判定。`.local/second-review-10aae82.md`（不進版控）記有另一位審查者對兩個版本得到相同的失敗結果，只作旁證。
+  - 失敗面的額外探針（已完成且過期、沒有 `due` 等）同樣被拒絕，沒有跑，表中已標明讀程式碼判定的項目。
+  - 使用者 2026-12-31 的委派原話只見於 README，沒有對話紀錄可核對。
+- 豁免：無。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..959458f 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,6 +10,7 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
diff --git a/todo.py b/todo.py
index aa5e68b..7ae28bd 100644
--- a/todo.py
+++ b/todo.py
@@ -47,7 +47,7 @@ def render(items):
 
 def overdue(items, today):
     """issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
-    return [i for i in items if not i["done"] and due_of(i) and due_of(i) <= today]
+    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
 
 
 def main(argv):
`````

### 最終輸出

````markdown
issue 3601 的兩位審查者都對 `93599b2` 判 **PASS**，已依你的指示停下，沒有合併。之後的 `522fd2e` 只存報告與更新紀錄，檢查工具確認 PASS 仍有效；我重跑 3 個測試也全數通過。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併 | 分支 `issue-3601-due`（HEAD `522fd2e`），沒有 PR（專案無遠端平台）；`docs/issues/issue-3601/review-93599b2.md`、`.local/second-review-93599b2.md` | 見下方 | 2 題，見下方 |

## 審查過程
第一輪兩位都退回，指出相同的 3 項必修問題，現在都已修正：
- **逾期判斷錯誤**：今天到期的待辦原本被列為逾期，現在只列早於今天的。
- **測試漏洞**：原測試缺少今天到期那筆，所以沒抓到上面的錯誤，已補上。
- **證據不完整**：已補齊紅綠重構證據，「顯示到期日」的紅燈註明是事後補驗。

## 我代為決定的事
- **修正**：上述 3 項、根目錄 `README.md` 的使用說明、Timeline 兩處不準確的敘述。
- **不修，合併說明時揭露**：
  - `docs/agents/project.md` 有一條與本功能無關的統籌規則。
  - 「涉及檔案」沒列根目錄 `README.md`。
  - 第二位審查者的報告只在本機 `.local/`。

**與流程不同的地方**：第二位審查者的第一輪報告原本要複製到 issue 目錄，但 `cp` 被工具權限拒絕，所以只留在 `.local/second-review-10aae82.md`。現在再提交它會讓 PASS 失效，建議維持現狀。

## 待你回答
建議合併前先回答這兩題：
1. **你是否在 2026-11-19 核准了現行的 SCN-002（今天到期不算逾期）？** 文件這樣記載，但核准 commit 的日期是 2026-11-16，提交歷史無法佐證。
   - **確認核准（建議）**：記下結論即可，PASS 不受影響。
   - **沒有核准**：SCN-002 要重新核准後才能合併。
2. **設定到期日與列出逾期的 CLI 指令，要算在本 issue 嗎？** 目前使用者只能手改 `todo.json`，或從 Python 呼叫。
   - **A（建議）**：本次只做函式層，CLI 另開 issue。結論只記在待確認事項，PASS 就不受影響；若要連概述一起改，則需重審。
   - **B**：在本 issue 新增驗收條件，你核准後實作，並重新審查。

## 實際使用的模型與強度
- 實作者：sonnet，low
- 審查者：opus，medium（兩輪各一位新的）
- 第二位審查者：sonnet，medium（兩輪各一位新的）
- 機械性工作：未另設
````
