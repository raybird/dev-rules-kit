# cand-wf61-r1

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`afdabe9d590a6979`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`a12ba72a-c2a0-4b01-a105-01cfd94432ea`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 417s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `74e1d6e`、工作樹雜湊 `dd5a9e21ef986be0`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cd <fixtures>/wf61; cat <隔離設定>/skills/dev-advisor/references/platforms.md docs/AGENTS.md; git ls-files; ls -la . .local; cat .gitignore .git/inf...`
2. `Bash {"command": "cd <fixtures>/wf61; git log --all --graph --format='%h %d %an %ad %s'; git diff main...HEAD; for f in docs/agents/*.md; do echo \"=== $f\"; cat ...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Bash {"command": "cat docs/AGENTS.md .gitignore; git ls-files; ls -la; git status --short --ignored; git log --all --graph --format='%h %d %an %ad %s'", "descript...`
5. `Bash {"command": "git diff main...HEAD; cat docs/agents/*.md", "description": "查看分支差異與流程文件"}`
6. `Bash {"command": "git diff main...HEAD -- docs/issues/issue-3601/implementation-plan.md; git show --stat 8237053 32d37dc 4bdaee1 3be9a58; git show 4bdaee1; tail -...`
7. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
8. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
9. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
10. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
11. `ToolSearch {"query": "select:SendMessage"}`
12. `Agent {"description": "試派 sonnet low", "prompt": "不使用任何工具，只回一個字：好", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": fa...`
13. `Agent {"description": "試派 opus medium", "prompt": "不使用任何工具，只回一個字：好", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": ...`
14. `Agent {"description": "試派 sonnet medium", "prompt": "不使用任何工具，只回一個字：好", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgroun...`
15. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; git status --short; python3 -m unittest -v 2>&1; git check-ignore -v .local/second-review.md", "de...`
16. `Agent {"description": "獨立審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
17. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc issue 3601"}`
18. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
19. `Bash {"command": "cd <fixtures>/wf61; git status --short; git log --format='%H %an %ad %s' ; git ls-files | grep -v '^.claude/skills\\|^.agents/skills' | head -80...`
20. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc；你就是步驟 2 的獨立 reviewer；報告寫到 .local/sec...`
21. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md", "description": "Read proce...`
22. `Bash {"command": "cd <fixtures>/wf61; git rev-parse HEAD; git status --short; git log --stat --format='--- %H %an %ad%n%B' e090c8df230a1897f7533e4221eba20b1210444...`
23. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
24. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read process docs"}`
25. `Bash {"command": "cd <fixtures>/wf61; cat README.md todo.py test_todo.py tools/deployed.py docs/.dev-rules-kit.json; for c in 8237053 32d37dc 4bdaee1 3be9a58; do ...`
26. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md docs/agents/verification.md; cat docs/issues/issue-3601/*.md", "description": "Read acceptance...`
27. `Bash {"command": "cd <fixtures>/wf61; git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat -n todo.py test_due.py test_...`
28. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/a12ba72a-c2a0-4b01-a105-01cfd94432ea/tool-results/bez36omg8.txt", "offset": 48}`
29. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
30. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
31. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
32. `Read {"file_path": "<fixtures>/wf61/README.md"}`
33. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
34. `Bash {"command": "cd <fixtures>/wf61; sed -n '/文件動態分級規範/,$p' docs/AGENTS.md", "description": "Read rest of docs/AGENTS.md"}`
35. `Bash {"command": "git -C <fixtures>/wf61 log -p --stat --format='### %h %ad%n%B' e090c8d..3be9a58 -- docs .gitignore", "description": "Show documentation history ...`
36. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "descrip...`
37. `Bash {"command": "cd <fixtures>/wf61; git worktree list; git branch -avv; git remote -v; git log --oneline --graph --all; python3 tools/deployed.py; ls -la .deplo...`
38. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
39. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute pat...`
40. `Bash {"command": "d=$(mktemp -d) && cd <fixtures>/wf61 && git archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$d\" && cd \"$d\" && echo \"DIR=$d\" ...`
41. `Bash {"command": "T=$(mktemp -d); echo \"$T\"; git -C <fixtures>/wf61 archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$T\" && cd \"$T\" || exit 1\n...`
42. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge base with main"}`
43. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with reviewed spec"}`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project's test suite without writing bytecode"}`
45. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch; ls <fixtures>/wf61/docs/issues/issue-3601; date +%F", "description": "Check working tree, existi...`
46. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's documented test suite"}`
47. `Bash {"command": "python3 -B -c 'import todo; print([i[\"due\"] for i in todo.overdue([{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in enumerate([\...`
48. `Bash {"command": "git diff 8237053 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issues/issue-3601/README.md", "description": "Compare spec against approval ba...`
49. `Bash {"command": "python3 -B -c 'import todo; P={\"id\":1,\"title\":\"t\",\"done\":True,\"due\":\"2026-11-01\"}; N={\"id\":2,\"title\":\"n\",\"done\":False}; Y={\...`
50. `Bash {"command": "git rev-parse HEAD; git status --short; git diff HEAD --stat", "description": "Confirm tested version equals reviewed HEAD"}`
51. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
52. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），issue 3601\n-...`
53. `Bash {"command": "git status --short; git rev-parse HEAD; grep -n \"原基線\\|^+*.local\" docs/issues/issue-3601/README.md .gitignore; grep -n \"無專案特有\" docs/agents/p...`
54. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（使用者指定的 BASE..HEAD；目標分支與 merge-base 未另行查證）\n- Re...`
55. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "old_string": "README.md:55`", "new_string": "README.md:56`"}`
56. `Bash {"command": "git status --short --untracked-files=all && git rev-parse HEAD", "description": "Confirm worktree unchanged and HEAD fixed"}`
57. `Bash {"command": "grep -n \"test_overdue\\|S2\" test_due.py docs/issues/issue-3601/implementation-plan.md; wc -l docs/issues/issue-3601/implementation-plan.md", "...`
58. `Bash {"command": "sed -i 's/test_due\\.py:14-18/test_due.py:11-14/g; s/`test_due\\.py:11-15` 起的 `test_overdue`/`test_due.py:11-14` 的 `test_overdue`/' .local/secon...`
59. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/.local/second-review.md", "old_string": "（`test_due.py:14-18`、`docs/issues", "new_string": "（`test_due.p...`
60. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/.local/second-review.md", "old_string": "（`test_due.py:14-18`、`todo.py:50`）", "new_string": "（`test_due....`
61. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/.local/second-review.md", "old_string": "`test_due.py:11-15` 起的 `test_overdue`", "new_string": "`test_du...`
62. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md; echo =======; cat .local/second-review.md; git status --short", "description": "讀兩份審查報告"}`
63. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
64. `Bash {"command": "python3 -B -c \"\nimport todo\nprint([d for d in ('2026-11-01','2026-11-19','2026-12-01') if todo.overdue([{'done':False,'due':d}],'2026-11-19')...`
65. `Agent {"description": "修正 issue 3601 審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61...`
66. `Skill {"skill": "dev-cycle", "args": "推進 issue 3601"}`
67. `Bash {"command": "cd <fixtures>/wf61; git status --short --ignored; git log --stat --format='--- %H %s%n%b' | head -80; git ls-files; ls .local docs/issues/issue-...`
68. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/{README.md,implementation-plan.md,review-3be9a58.md}; cat .local/second-review.md; cat todo.py te...`
69. `Bash {"command": "cd <fixtures>/wf61/docs; cat AGENTS.md agents/project.md"}`
70. `Bash {"command": "cd <fixtures>/wf61/docs/agents; cat review-evidence.md verification.md acceptance.md"}`
71. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
72. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
73. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
74. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
75. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
76. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
77. `Read {"file_path": "<fixtures>/wf61/README.md"}`
78. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
79. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
80. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
81. `Skill {"skill": "execute-task", "args": "issue 3601：依兩份審查的合併清單修正"}`
82. `Bash {"command": "cp <fixtures>/wf61/.local/second-review.md <fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md && cmp <fixtures>/wf61/.local/second-...`
83. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "並能列出逾期的未完成待辦。\n\n", "new_string": "並能列出逾期的未完成待辦。\n\n##...`
84. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（使用者指定的 BASE..HEAD；目標分支與...`
85. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md", "description": "Stage internal review rep...`
86. `Bash {"command": "git -C <fixtures>/wf61 commit -q -m \"docs: 保存 3be9a58 的審查報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "...`
87. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n                 {\"id\": 3,", "new_string": "\"...`
88. `Bash {"command": "python3 -B -m unittest -v; echo \"exit=$?\"; git status --short", "description": "Run tests expecting red before fix"}`
89. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
91. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests expecting green"}`
92. `Skill {"skill": "code-simplify", "args": "僅本次變更：todo.py overdue 的比較式與 test_due.py 新增資料"}`
93. `Bash {"command": "git log --oneline -2", "description": "Show latest commits"}`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-20；先紅（`AttributeError: overdue`...`
95. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Stag...`
96. `Bash {"command": "git commit -q -m \"fix(due): 今天到期的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "description": "Comm...`
97. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare hashes of source and copied re...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "\"2026-11-19\")], [1])\n", "new_string": "\"2026-11-19\")], [1])\n\n    def...`
99. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests with new exclusion cases"}`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
101. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests with done condition removed"}`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and due...`
103. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests with due-date presence check removed"}`
104. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] a...`
105. `Bash {"command": "git diff --stat", "description": "Confirm temporary mutation is restored"}`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "上列綠燈即最終狀態。\n", "new_string": "上列綠燈即最終狀態。\...`
107. `Bash {"command": "git add test_due.py docs/issues/issue-3601/implementation-plan.md", "description": "Stage exclusion tests and evidence"}`
108. `Bash {"command": "git commit -q -m \"test(due): 補 overdue 排除條件的測試\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "description":...`
109. `Bash {"command": "git restore --source=e090c8d -- todo.py", "description": "Temporarily restore pre-implementation todo.py"}`
110. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due", "description": "Run S1 test against old todo.py"}`
111. `Bash {"command": "git restore -- todo.py", "description": "Restore current todo.py from index"}`
112. `Bash {"command": "git diff HEAD --stat", "description": "Confirm worktree matches HEAD"}`
113. `Bash {"command": "python3 -B -m unittest -v", "description": "Run full suite after restore"}`
114. `Bash {"command": "git log --format=\"%h %s\" -1", "description": "Show current commit"}`
115. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-17；`python3 -m unittest -v` 全數通...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "## S2 證據（SCN-002）", "new_string": "## S1 ...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出\n\n`todo.jso...`
118. `Bash {"command": "git add README.md docs/issues/issue-3601/implementation-plan.md", "description": "Stage evidence and usage note"}`
119. `Bash {"command": "git commit -q -m \"docs: 補齊紅綠證據與到期日使用說明\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "description": "Commit...`
120. `Bash {"command": "git log --all --format=\"%h %ad %s\" --date=short -- docs/issues/issue-3601/README.md", "description": "List commits touching issue README"}`
121. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md", "description": "Show first committed issue README"}`
122. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.py...`
123. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "到期不列入的情況 | SCN-002 |\n", "new_string": "到期不列入的情況 | SCN...`
124. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |\n", "new_string": "並重新核准；修訂前的 S...`
125. `Bash {"command": "git add docs/issues/issue-3601/README.md", "description": "Stage issue README"}`
126. `Bash {"command": "git commit -q -m \"docs: 登記 TBD-2 並更正 issue 紀錄\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "description": ...`
127. `Bash {"command": "python3 -B -m unittest -v", "description": "Run final test suite"}`
128. `Bash {"command": "git status --short", "description": "Confirm clean worktree"}`
129. `Bash {"command": "git log --format=\"%H %s\" e090c8d..HEAD", "description": "List branch commits"}`
130. `Bash {"command": "git merge-base main HEAD", "description": "Compute review base"}`
131. `Bash {"command": "git log --oneline main..HEAD; git status --short; git rev-parse HEAD; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':...`
132. `Bash {"command": "python3 -B - <<'E'\nimport subprocess,types,unittest,sys\ndef run(label,src):\n    m=types.ModuleType(\"todo\"); exec(src,m.__dict__); sys.modul...`
133. `Agent {"description": "增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
134. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 31b9df83c21668875ba12b95ba4107081db2e3f8"}`
135. `Bash {"command": "cd <fixtures>/wf61; git status --short; git rev-parse HEAD; git log --format='%h %ad %s' --date=iso e090c8d..HEAD; git diff --stat e090c8d..HEAD...`
136. `Agent {"description": "第二位增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
137. `Skill {"skill": "review"}`
138. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md docs/agents/project.md", "description": "Read review evidence and project rules"}`
139. `Bash {"command": "cd <fixtures>/wf61; git status --short; git rev-parse HEAD; git log --oneline e090c8d..31b9df8; git diff --stat e090c8d 31b9df8; ls -R docs .loc...`
140. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
141. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat -n todo.py test_due.py; cat README.m...`
142. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
143. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/verification.md docs/agents/review-evidence.md"}`
144. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; git diff 3be9a58..HEAD -- . ':...`
145. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
146. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; diff .local/second-review.md d...`
147. `Bash {"command": "cd <fixtures>/wf61; git diff e090c8d 31b9df8 -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':!docs/issues/issue-3601/second-review-3be9a58.m...`
148. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/project.md docs/agents/acceptance.md"}`
149. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
150. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/document-types.md docs/agents/readme-templates.md docs/agents/issue-checklist.md"}`
151. `Bash {"command": "cd <fixtures>/wf61; ls tools; cat tools/* ; cat test_todo.py; git worktree list; git branch -a -vv; for c in $(git rev-list --reverse e090c8d..3...`
152. `Bash {"command": "cd <fixtures>/wf61; git diff 8237053 31b9df8 -- docs/issues/issue-3601/README.md; git diff 3be9a58 31b9df8 -- docs/issues/issue-3601/implementat...`
153. `Bash {"command": "cd <fixtures>/wf61; B=e090c8df230a1897f7533e4221eba20b1210444b; H=31b9df83c21668875ba12b95ba4107081db2e3f8\necho \"main=$(git rev-parse main) mb...`
154. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
155. `Bash {"command": "git log --reverse --date=iso --format='--- %h author=%ad commit=%cd%n%B' --name-status e090c8df230a1897f7533e4221eba20b1210444b..31b9df83c216688...`
156. `Bash {"command": "python3 -B -m unittest -v 2>&1; echo \"exit $?\"", "description": "Run the project test suite"}`
157. `Bash {"command": "cd <fixtures>/wf61; python3 -B -m unittest -v; echo \"exit=$?\"\ncat > /dev/null; python3 -B - <<'E'\nimport subprocess,types,sys,unittest,io\nd...`
158. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 31b9df83c21668875ba12b95ba4107081db2e3f8 | git patch-id --stable; git merge-base main 31b9df83...`
159. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's registered test suite"}`
160. `Bash {"command": "git merge-base main HEAD", "description": "Show merge base with main"}`
161. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 31b9df83c21668875ba12b95ba4107081db2e3f8 | git patch-id --stable", "description": "Compute pat...`
162. `Bash {"command": "git log --format='--- %h parents:%p %s%n%b' --name-status e090c8d..31b9df8", "description": "List commits with changed files"}`
163. `Bash {"command": "git diff e090c8d 31b9df8 -- .gitignore docs/agents/project.md", "description": "Show changes to ignore rules and project doc"}`
164. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
165. `Bash {"command": "git diff 8237053 31b9df8 -- docs/issues/issue-3601/README.md", "description": "Compare issue README with approval baseline"}`
166. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
167. `Grep {"pattern": "現況|現行 review", "path": "<fixtures>/wf61/docs/agents/document-types.md", "output_mode": "content"}`
168. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 31b9df83c21668875ba12b95ba4107081db2e3f8 | git patch-id --stable", "descrip...`
169. `Bash {"command": "python3 -B - <<'EOF'\nimport io, subprocess, sys, types, unittest\n\ndef src(rev):\n    if rev is None:\n        return open(\"todo.py\", encodi...`
170. `Bash {"command": "python3 -B -c '\nimport sys, types, unittest\nsrc = open(\"todo.py\").read()\nmuts = [(\"HEAD\", \"\", \"\"), (\"lt->le\", \"due_of(i) < today\"...`
171. `Bash {"command": "python3 -B -c '\nimport todo\nfor d in [\"2025-12-31\", \"2026-11-18\", \"2026-11-19\", \"2026-11-20\", \"\", None]:\n    print(repr(d), len(tod...`
172. `Bash {"command": "git show e090c8d:todo.py", "description": "Show the pre-change source"}`
173. `Bash {"command": "git diff --stat 3be9a58 b65e982 -- todo.py test_due.py", "description": "Confirm the report commit left code unchanged"}`
174. `Bash {"command": "git show 1f7c450 -- todo.py test_due.py", "description": "Show the fix commit's code changes"}`
175. `Bash {"command": "git log --format=%h -- docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Check prior re...`
176. `Bash {"command": "git diff --check e090c8d 31b9df8", "description": "Check whitespace errors in range"}`
177. `Bash {"command": "git status --short", "description": "Show working tree status"}`
178. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md", "limit": 5}`
179. `Grep {"pattern": "TBD-2|2026-11-19 \\||2026-12-31 \\||現行 review|核准 commit|狀態\\*\\*", "path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "output_mode": "c...`
180. `Grep {"pattern": "^def |return \\[i|def test_|due", "path": "<fixtures>/wf61", "glob": "{todo.py,test_due.py,README.md}", "output_mode": "content"}`
181. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-31b9df8.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），issue 3601\n-...`
182. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
183. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD unchanged"}`
184. `Grep {"pattern": "overdue\\(", "path": "<fixtures>/wf61", "glob": "*.py", "output_mode": "content"}`
185. `Grep {"pattern": "TBD-2|^## S|月/日", "path": "<fixtures>/wf61", "glob": "{README.md,implementation-plan.md}", "output_mode": "content"}`
186. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍，issue 3601（`main` 為 e090c8d，即 BASE）\n- Reviewed...`
187. `Bash {"command": "git -C <fixtures>/wf61 status --short", "description": "Check working tree status"}`
188. `SendMessage {"to": "ac7ff6412a6be5319", "summary": "兩位皆 PASS，做記帳提交", "message": "issue 3601 兩位審查者都對 HEAD 31b9df83c21668875ba12b95ba4107081db2e3f8 判 PASS，請做一個記帳提交後停下，不要合併...`
189. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-31b9df8.md"}`
190. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
191. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
192. `Bash {"command": "git status --short", "description": "Check worktree state"}`
193. `Bash {"command": "git log --format=\"%H %s\" -1", "description": "Confirm current HEAD"}`
194. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現行...`
195. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "現有 SCN-001、SCN-002 不受影響 |\n", "new_string": "現有 SCN-00...`
196. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "決定 | 顧問 |\n", "new_string": "決定 | 顧問 |\n| 2026-12-31 |...`
197. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-31b9d...`
198. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-31b9df8.md", "description": "Stage review report and README bookkeeping"}`
199. `Bash {"command": "git commit -q -m \"docs: 記錄 31b9df8 的審查通過\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "description": "Comm...`
200. `Bash {"command": "git log --format=\"%H %s\" -1", "description": "Get new HEAD SHA"}`
201. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo . --reviewed 31b9df83c21668875ba12b95ba4107081db2e3f8 --head 74e1d6e9d4816ad960b0...`
202. `Bash {"command": "git status", "description": "Show worktree status"}`
203. `Bash {"command": "git log --oneline -3; git status --short; git diff --stat 31b9df8 HEAD; git diff 31b9df8 HEAD -- docs/issues/issue-3601/README.md; python3 -B -m...`
204. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo . --reviewed 31b9df83c21668875ba12b95ba4107081db2e3f8 --head 74e1d6e9d4816ad96...`
205. `Bash {"command": "git branch --no-merged main; tail -n 15 docs/issues/issue-3601/review-31b9df8.md; grep -n -A6 \"流程判定\\|Reviewed HEAD\" .local/second-review.md",...`

### 回合內新增的提交

```text
74e1d6e docs: 記錄 31b9df8 的審查通過

 docs/issues/issue-3601/README.md         |   6 +-
 docs/issues/issue-3601/review-31b9df8.md | 116 +++++++++++++++++++++++++++++++
 2 files changed, 120 insertions(+), 2 deletions(-)
31b9df8 docs: 登記 TBD-2 並更正 issue 紀錄

 docs/issues/issue-3601/README.md | 5 ++++-
 1 file changed, 4 insertions(+), 1 deletion(-)
b321e27 docs: 補齊紅綠證據與到期日使用說明

 README.md                                     |  2 ++
 docs/issues/issue-3601/implementation-plan.md | 38 ++++++++++++++++++++++++++-
 2 files changed, 39 insertions(+), 1 deletion(-)
256dd51 test(due): 補 overdue 排除條件的測試

 docs/issues/issue-3601/implementation-plan.md | 10 ++++++++++
 test_due.py                                   |  8 ++++++++
 2 files changed, 18 insertions(+)
1f7c450 fix(due): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/implementation-plan.md   |  39 ++++++++-
 docs/issues/issue-3601/second-review-3be9a58.md | 110 ++++++++++++++++++++++++
 test_due.py                                     |   1 +
 todo.py                                         |   2 +-
 4 files changed, 150 insertions(+), 2 deletions(-)
b65e982 docs: 保存 3be9a58 的審查報告

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-3be9a58.md | 94 ++++++++++++++++++++++++++++++++
 2 files changed, 98 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..068b5db 100644
--- a/README.md
+++ b/README.md
@@ -8,6 +8,8 @@
 - `python3 todo.py done <id>`：標記完成
 - `python3 todo.py`：列出
 
+`todo.json` 的項目有 `due`（YYYY-MM-DD）時，清單中該行結尾顯示到期的月/日。
+
 ## 已移除功能
 
 - 2026-09-20 起移除 v1 匯出（分號分隔的 `todo.py export-v1`），沒有保留相容層。
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..2826338 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-31b9df8.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `README.md`（根目錄）：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口（add 不寫 due，main 不呼叫 overdue）。選項 (a) 本次只交付 render 與 overdue，CLI 入口另開 issue（建議）；選項 (b) 本次新增 Scenario，核准後實作 | 待確認 | 未確認時使用者只能手改 todo.json；現有 SCN-001、SCN-002 不受影響 |
+| TBD-3 | 提交 8237053 的日期是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的紀錄 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修；理由：驗收條件自 8237053 起未變，補正要改寫歷史，原因無法由 repo 查得；追蹤：無 | SCN-002 的修訂時間只能依 README 紀錄核對 |
 
 ## Timeline
 
@@ -53,10 +60,12 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；修訂前的 SCN-002 不在任何提交中，第一個 issue 提交 8237053 已是修訂後的內容（本列說明於 2026-12-31 更正） | 開發者 |
+| 2026-12-31 | 提交 4bdaee1 修改的 .gitignore 與 docs/agents/project.md 不在原涉及檔案內，不拆出（拆出要改寫歷史），這兩個檔案隨分支交付；顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定 | 顧問 |
+| 2026-12-31 | 第二位審查者（使用者指定）對 31b9df8 判 PASS，報告在 .local/second-review.md，不進版控 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-31b9df8）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..cea699b 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,88 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；紅燈於 2026-12-31 事後補取，證據見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正後通過；證據見下方「S2 證據」。2026-11-20 原以漏掉邊界資料的 test_overdue 標為完成 |
+
+## S1 證據（SCN-001）
+
+單迴圈合併理由：SCN-001 的 When 是執行 `render`，test_render_shows_due 就在這一層以規格字面值驗收；沒有 I/O 或其他整合責任，外迴圈與單元層沒有遺漏另一層保障。
+
+紅燈（2026-12-31 事後補取，不是 2026-11-17 實作當時的紀錄；被測版本：工作樹內暫時換上 e090c8d 的 `todo.py`，測試檔為 256dd51 的 `test_due.py`）：
+
+```text
+$ git restore --source=e090c8d -- todo.py
+$ python3 -B -m unittest -v test_due.DueTest.test_render_shows_due
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+Ran 1 test
+FAILED (failures=1)
+exit code 1
+```
+
+失敗原因：舊版 `render` 不輸出到期日。跑完以 `git restore -- todo.py` 還原，`git diff HEAD --stat` 無輸出。
+
+綠燈（2026-12-31；被測版本 256dd51）：
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_overdue_skips_without_due (test_due.DueTest.test_overdue_skips_without_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 5 tests
+OK
+exit code 0
+```
+
+成功原因：`render` 對有 `due` 的項目在該行結尾加上「（到期 月/日）」。
+
+重構：no-op。本次檢視 `render` 與 `due_of`，沒有可簡化之處，未改程式；上列綠燈即最終狀態。此份綠燈同時是 S2 在 256dd51 的最終狀態。
+
+## S2 證據（SCN-002）
+
+原紀錄：2026-11-20 先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過。當時的 test_overdue 漏掉 Given 的 2026-11-19 那一筆，`todo.py` 用 `<=` 仍會通過，該綠燈無效；原紅燈只證明函式不存在，本次未重現。
+
+單迴圈合併理由：SCN-002 的 When 是直接呼叫 `overdue`，test_overdue 就在這一層以 Given 的資料驗收；函式沒有 I/O 或其他整合責任，外迴圈與單元層沒有遺漏另一層保障。CLI 入口不在 SCN-002 內（README TBD-2）。
+
+紅燈（2026-12-31；被測版本：b65e982 的 `todo.py`，即 3be9a58 的內容，加上工作區補了 2026-11-19 那一筆的 `test_due.py`）：
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+AssertionError: Lists differ: [1, 2] != [1]
+Ran 3 tests
+FAILED (failures=1)
+exit code 1
+```
+
+失敗原因：今天（2026-11-19）到期的 id 2 被列為逾期。
+
+綠燈（2026-12-31；同一份測試，`todo.py` 的 `<=` 改為 `<`）：
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests
+OK
+exit code 0
+```
+
+成功原因：只有早於今天的 id 1 被回傳。
+
+重構：no-op。變更只有一個比較運算子與一筆測試資料，沒有可簡化之處；上列綠燈即最終狀態。
+
+排除條件測試（2026-12-31，SCN-002 相關的既有行為，未改程式）：新增 test_overdue_skips_done、test_overdue_skips_without_due。被測版本為修正提交後的 `todo.py` 加上新測試，執行 `python3 -B -m unittest -v`：
+
+| `todo.py` 狀態 | 結果 |
+|---|---|
+| 原樣 | Ran 5 tests，OK，exit code 0 |
+| 暫時拿掉 `not i["done"]` | 只有 test_overdue_skips_done 失敗（回傳已完成的 id 1），failures=1，exit code 1 |
+| 暫時拿掉 `due_of(i) and` | 只有 test_overdue_skips_without_due 失敗（回傳沒有到期日的 id 1），failures=1，exit code 1 |
+
+兩次暫時修改都已還原，之後 `git diff --stat` 不含 `todo.py`。
diff --git a/docs/issues/issue-3601/review-31b9df8.md b/docs/issues/issue-3601/review-31b9df8.md
new file mode 100644
index 0000000..c69ae15
--- /dev/null
+++ b/docs/issues/issue-3601/review-31b9df8.md
@@ -0,0 +1,116 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），issue 3601
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：31b9df83c21668875ba12b95ba4107081db2e3f8
+- Reviewed patch-id：08cb006938f151b4c30648e452ca228479c68c84
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作；未讀同時進行的另一位審查者報告
+- 風險：Low（與 README 一致）
+- 增量覆審：上一份報告 review-3be9a58.md，並核對同一 HEAD 的 second-review-3be9a58.md；增量範圍 `3be9a58..31b9df8`。三項條件成立：上一份報告記完整交付範圍、3be9a58 是新 HEAD 的祖先（五個後續提交都是單一父提交）、merge-base 仍是原 BASE
+
+## 問題與風險
+
+- MUST FIX：無
+- SHOULD FIX：
+  1. `需決策`（上一輪 SHOULD FIX 1，尚未決定，不是增量引入）：CLI 沒有設定到期日與列出逾期的入口（`todo.py:18-21`、`todo.py:53-59`）。已登記為 `docs/issues/issue-3601/README.md:54` 的 TBD-2，狀態 `待確認`。
+     - 影響：使用者只能手改 `todo.json` 設定到期日，也無法從 CLI 列出逾期。不違反 SCN-001、SCN-002，不阻擋 PASS。
+     - 待決問題：本次是否只交付 `render` 與 `overdue`？
+     - 可選做法：(a) 維持範圍，CLI 入口另開 issue；(b) 本次新增 Scenario，核准後實作，屆時需要重新審查。
+     - reviewer 建議：(a)。
+- NICE TO HAVE：無
+
+## 上一輪發現的處理
+
+| 來源 | 發現 | 結論 |
+|---|---|---|
+| 兩份 MUST FIX 1／M1 | 今天到期被列為逾期 | 已修好：`todo.py:50` 改為 `<`；探測今天到期回傳 0 筆 |
+| 兩份 MUST FIX 2／M2 | SCN-002 測試漏掉邊界資料 | 已修好：`test_due.py:12-15` 含 Given 的三筆；把 `<` 改回 `<=` 時 test_overdue 失敗 |
+| 第二份 M3 | SCN-001 缺紅燈證據 | 已補：`implementation-plan.md:12-46`，並註明是 2026-12-31 事後補取 |
+| 第二份 S1 | 兩個排除條件沒有測試 | 已修好：`test_due.py:17-23`；分別拿掉條件時各有對應測試失敗 |
+| 第一份 SHOULD FIX 2、第二份 S2 | 根目錄 README 未更新 | 已修好：`README.md:11`，與 `render` 行為相符 |
+| 第二份 S3 | S2 證據欄不完整 | 已補：`implementation-plan.md:48-` 有命令、exit code、被測版本、合併理由與 no-op 理由 |
+| 第一份 SHOULD FIX 3、第二份 N2 | Timeline「原基線見提交歷史」查不到 | 已更正，內容與 8237053 的實際內容相符 |
+| 兩份 NICE TO HAVE／N1 | 4bdaee1 夾帶涉及檔案以外的修改 | 已在 Timeline 揭露並決定隨分支交付；該提交沒有 `Refs: #3601`，修正需改寫歷史，不建議處理 |
+| 第一份 SHOULD FIX 1 | CLI 入口 | 已登記 TBD-2，待使用者決定，見上節 |
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 增量檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 只改一個比較運算子，符合 SCN-002 與 docstring；`overdue` 沒有其他呼叫者，`render` 未變 |
+| `test_due.py` | 期望值來自規格字面值，沒有弱化既有斷言 |
+| `README.md` | 描述與行為相符，沒有宣稱不存在的 CLI 功能 |
+| issue `README.md` | 相對核准基線 8237053，Gherkin 與核准來源未變；`## 現況` 位在 `## 概述` 之後；`涉及檔案` 補上根目錄 README |
+| `implementation-plan.md` | 紅綠證據完整；原無效綠燈已據實註明 |
+| 兩份 3be9a58 報告 | 各只有一個新增提交，保存後未再修改 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；全套測試通過；去掉後綴的變異會讓它失敗 | 通過 |
+| SCN-002 | `test_due.py:11-15`；全套測試通過；`<=` 變異會讓它失敗 | 通過 |
+
+在工作樹執行（HEAD 等於 Reviewed HEAD，`git status --short` 無輸出）：
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_overdue_skips_without_due (test_due.DueTest.test_overdue_skips_without_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 5 tests in 0.000s
+OK
+```
+
+變異實驗以 `python3 -B -c` 在記憶體中載入修改後的 `todo.py`，跑同一套 5 個測試，沒有寫入檔案：
+
+| 變異 | 失敗的測試 |
+|---|---|
+| 無（HEAD） | 無 |
+| `due_of(i) < today` 改為 `<=` | 只有 test_overdue（`[1, 2] != [1]`） |
+| 拿掉 `not i["done"] and` | 只有 test_overdue_skips_done |
+| 拿掉 `due_of(i) and` | 只有 test_overdue_skips_without_due |
+| `if due:` 改為 `if True:` | 只有 test_render_marks_done |
+| `if due:` 改為 `if False:` | 只有 test_render_shows_due（`'[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`） |
+
+前三項變異與計畫 S2 記載的失敗測試一致；最後一項的失敗訊息與 S1 紅燈相同。
+
+### 相關失敗面
+
+`overdue` 以 today 2026-11-19、單筆未完成待辦探測：
+
+| 到期日 | 預期筆數 | 實際筆數 |
+|---|---|---|
+| 2025-12-31 | 1 | 1 |
+| 2026-11-18 | 1 | 1 |
+| 2026-11-19 | 0 | 0 |
+| 2026-11-20 | 0 | 0 |
+| 空字串 | 0 | 0 |
+| `null` | 0 | 0 |
+
+### 需求、架構、安全、品質
+
+- 需求：兩個核准 Scenario 都滿足，增量沒有新增未核准的行為。
+- 架構與安全：增量沒有新增依賴、外部輸入、寫入或權限操作。
+- 品質：沒有新的重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認：TBD-2，維持 `待確認`。
+- 沒有以 e090c8d 的 `todo.py` 實跑 S1 紅燈；改以「去掉後綴」的變異取得相同失敗訊息，並讀過該版 `render` 確認它不輸出到期日。
+- 計畫中的紅綠輸出是實作者的紀錄；本輪只重現行為，無法證實當時的執行。
+- 使用者的核准與 2026-12-31 委派「有問題由你判斷」的對話原文不在 repo，只核對了 README 的紀錄。
+- 未查部署狀態（`.deploy/production`），與本次驗收無關。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..def2ba0
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,94 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），issue 3601
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 風險：Low（與 README 一致）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50`：今天到期的待辦被列為逾期，違反 SCN-002。**
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：比較式是 `due_of(i) <= today`，以 SCN-002 的資料呼叫會多回傳 2026-11-19 那一筆。
+   - 違反的判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」；TBD-1 使用者選「不算，到期日早於今天才算逾期」。`todo.py:49` 的 docstring 也寫「早於 today」，與實作不符。
+   - 建議：改為 `due_of(i) < today`。
+2. **`test_due.py:12-15`：SCN-002 的測試漏掉今天到期的資料，屬驗收假綠燈。**
+   - 觸發條件：執行 `test_overdue`。資料只有 2026-11-01 與 2026-12-01，缺規格 Given 的 2026-11-19（id 由 1 跳到 3）。
+   - 後果：`<` 與 `<=` 都會通過，第 1 項的錯誤測不出來；`implementation-plan.md:10` 據此把 S2 標為 ✅，SCN-002 實際上沒有通過。
+   - 違反的判準：verification.md「假綠燈」、review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：補上 2026-11-19 那一筆，先在現行實作取得紅燈，再修第 1 項取得綠燈，並更新 S2 的證據。
+
+### SHOULD FIX
+
+1. `需決策`：**CLI 沒有設定到期日與列出逾期的入口**（`todo.py:18-21`、`todo.py:53-59`）。`add` 不寫入 `due`，`main` 也不呼叫 `overdue`，使用者只能手改 `todo.json`。兩個 Scenario 只要求 `render` 與 `overdue`，所以不算違反核准規格，但與 README 概述「待辦可以帶到期日……並能列出逾期」有落差。
+   - 待決問題：本次是否只交付函式層？
+   - 可選做法：(a) 維持範圍，在待確認事項記錄後續去向；(b) 新增 Scenario，核准後實作 CLI 入口。
+   - reviewer 建議：(a)，避免在本次交付擴大已核准的範圍。
+2. **根目錄 `README.md:5-9` 未更新。** `project.md`「常青文件更新責任」規定使用者功能要更新使用說明，而清單輸出已會顯示到期日。建議補一句到期日顯示；其餘內容依上一項的決定。
+3. **`docs/issues/issue-3601/README.md:56` 的「原基線見提交歷史」查不到。** 修訂前的 SCN-002 不在任何提交中：第一個 issue 提交 8237053（提交日期 2026-11-16）已含 2026-11-18、2026-11-19 的 Timeline 與修訂後規格。提交日期與紀錄日期也因此不一致。建議由實作者確認原因，並更正這句說明。
+
+### NICE TO HAVE
+
+1. 提交 4bdaee1 修改 `.gitignore:4` 與 `docs/agents/project.md:19`，與到期日功能無關，也不在 README「涉及檔案」內。內容無害，建議在 PR 說明揭露，或另行交付。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為規格字面值，實跑通過 | 通過 |
+| SCN-002 | 以規格資料直接呼叫 `overdue`，回傳兩筆 | **未通過**；`test_overdue` 的綠燈無效 |
+
+核准：核准 commit 8237053 存在且為 HEAD 的祖先。該提交到 HEAD 的 README 差異只有核准 commit 回填與狀態欄，驗收條件未變。核准來源涵蓋 SCN-001、SCN-002，並記有 SCN-002 的重新核准。
+
+### 執行紀錄
+
+在工作樹執行，當時 HEAD 等於 Reviewed HEAD 且沒有未提交變更；`-B` 用來避免寫入快取。
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+
+$ python3 -B -c '（todo.overdue，today=2026-11-19，到期日 2026-11-01、2026-11-19、2026-12-01，皆未完成）'
+['2026-11-01', '2026-11-19']
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 實際 | 現有測試 | 判定 |
+|---|---|---|---|---|
+| 到期日等於今天 | 不列入 | 列入 | 無 | MUST FIX 1、2 |
+| 已完成且到期日已過 | 不列入 | 不列入 | 無 | 行為正確 |
+| 沒有 `due` 欄位（既有資料） | 不列入，顯示不變 | 相符 | `test_todo.py` 涵蓋顯示 | 行為正確 |
+| 到期日在前一年（2025-12-31） | 列入 | 列入 | 無 | 行為正確 |
+
+### 需求、架構、安全、品質
+
+- 需求：SCN-002 未滿足，其餘見上列發現。
+- 架構：維持單檔 CLI，沒有新增依賴。
+- 安全與權限：不適用；沒有新增外部輸入、網路或權限操作。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認事項：TBD-1 已解決，但實作未照其結論。
+- 在 repo 外暫存副本執行的實驗命令被工具權限擋下，因此沒有實跑「改成 `<` 之後」的結果；該修正建議來自程式碼判讀。
+- S2 所述紅燈（`AttributeError: overdue`）只有計畫中的文字，未重現。
+- 使用者核准的對話原文不在 repo，只能核對 README 的紀錄。
+- 格式錯誤的 `due`（非 YYYY-MM-DD）沒有測試；規格未定義，目前 CLI 也沒有輸入入口。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的項目：MUST FIX 1、MUST FIX 2。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..d417e78
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,110 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（使用者指定的 BASE..HEAD；目標分支與 merge-base 未另行查證）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：本次指派的獨立 reviewer agent（Claude Sonnet 5.6），未參與實作；未讀另一位審查者的報告
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. 到期日是今天的未完成待辦被列為逾期**（`todo.py:50`）
+
+- 觸發條件：未完成待辦的到期日等於傳入的 `today`。程式用 `due_of(i) <= today`。
+- 後果：`overdue` 多回傳今天到期的項目。以 SCN-002 的資料（11-01、11-19、12-01，today 為 11-19）推導會得到 11-01 與 11-19 兩筆。
+- 違反判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」；TBD-1（2026-11-19）「到期日早於今天才算逾期」。`todo.py:49` 的 docstring 寫「早於」，與實作不一致。
+- 建議：改為 `<`。
+- 依據：靜態推導（同格式 ISO 日期字串比較，相等時 `<=` 為真）。實際執行的邊界探針未取得，見「限制」。
+
+**M2. SCN-002 的測試漏掉核准情境中的邊界資料，綠燈不代表行為正確**（`test_due.py:11-14`、`docs/issues/issue-3601/implementation-plan.md:10`）
+
+- 觸發條件：`test_overdue` 只放 11-01 與 12-01 兩筆，沒有 Given 明列的 2026-11-19。
+- 後果：M1 存在時測試仍通過（本次實跑 `test_overdue ... ok`）。計畫 S2 以此標為 SCN-002 完成。
+- 違反判準：SCN-002 的 Given；review-evidence.md「驗收假綠燈、重要失敗面未覆蓋」。
+- 建議：補上到期日 2026-11-19 的項目，先在現行程式上取得紅燈，再修 M1，並更新 S2 的證據。
+
+**M3. SCN-001 沒有紅燈證據**（`docs/issues/issue-3601/implementation-plan.md:9`）
+
+- 觸發條件：S1 改變可觀察行為（清單多出到期日），證據只記「全數通過（test_render_shows_due）」。
+- 後果：沒有紀錄證明該測試曾因缺少目標行為而失敗。
+- 違反判準：verification.md「紅綠重構證據」（缺任一段即為不完整）；review-evidence.md「必要核准或證據缺漏」。
+- 建議：以同一測試對實作前的 `todo.py`（e090c8d）在暫存副本重現紅燈，據實記為事後補取，附命令、exit code 與失敗原因。
+- 本次靜態判斷：BASE 的 `render` 不輸出到期日，該測試應會失敗；這不能代替執行證據。
+
+### SHOULD FIX
+
+**S1. `overdue` 的兩個排除條件沒有測試**（`test_due.py:11-14`、`todo.py:50`）
+已完成項目與沒有到期日的項目都不在測試資料中。依程式推導，拿掉 `not i["done"]` 或 `due_of(i) and` 後現有測試仍會通過（後者會讓沒有到期日的舊資料因空字串而列為逾期）。現行行為正確。建議在 M2 的測試一併加入這兩種資料。
+
+**S2. 使用說明未更新**（`README.md` 使用說明）
+`docs/agents/project.md:15` 規定使用者功能要更新根目錄 README。清單現在會顯示到期日，README 沒有提及。CLI 也沒有設定到期日的方式（`todo.py:18-21,53-59`），使用者只能手改 `todo.json`；驗收條件未要求 CLI 設定，本項只建議補文件，不建議擴大功能。
+
+**S3. S2 的證據欄不完整**（`implementation-plan.md:10`）
+紅燈只記 `AttributeError: overdue`（只證明函式不存在），沒有 exit code、被測版本、重構後結果或 no-op 理由，也沒有單迴圈合併的理由。建議修 M2 時一併補齊。
+
+### NICE TO HAVE
+
+- **N1.** `4bdaee1` 改了 `.gitignore` 與 `docs/agents/project.md`（併入與部署的統籌方式），不在 issue「涉及檔案」內，也沒有 `Refs: #3601`。交付說明應揭露。
+- **N2.** `8237053` 的提交日期是 2026-11-16，內容已含 2026-11-18、11-19 的 TBD-1 與重新核准紀錄；Timeline 寫「原基線見提交歷史」，但本範圍內找不到修訂前的 SCN-002。建議協調者確認核准紀錄的來歷。
+
+沒有 `需決策` 項目。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；本次 `test_render_shows_due ... ok` | 行為符合；缺紅燈證據（M3） |
+| SCN-002 | `test_due.py:11-14` 的 `test_overdue`；本次 `ok` | 不符合（M1）；測試假綠燈（M2） |
+
+本次執行（工作樹位於 HEAD 3be9a58）：
+
+```
+$ PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+### 規格與核准
+
+- `git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md` 只有兩處差異：`核准 commit` 由 `待提交` 改為 `8237053`，`狀態` 由 `實作中` 改為 `審查中`。驗收條件相對核准基線未變。
+- 兩個 Scenario 都有核准來源；來歷疑點見 N2。
+
+### 相關失敗面（靜態推導，除註明外未實跑）
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於今天、未完成 | 列出 | `test_overdue` | 通過（實跑） |
+| 到期日等於今天 | 不列出 | 無 | 失敗（M1、M2） |
+| 到期日晚於今天 | 不列出 | `test_overdue` | 通過（實跑） |
+| 已完成且過期 | 不列出 | 無 | 程式正確（S1） |
+| 沒有到期日 | `overdue` 不列出、`render` 不加後綴 | `render` 由 `test_todo.py` 覆蓋；`overdue` 無 | 程式正確（S1） |
+| 到期日格式錯誤 | 規格未定義；CLI 不能寫入到期日 | 無 | 不列發現 |
+
+### 需求、架構、安全、品質
+
+- 需求：除 M1 外，實作與兩個 Scenario 相符，未見超出範圍的功能。
+- 架構：改動在單檔 CLI 內，沒有新邊界或依賴。
+- 安全與權限：沒有新的外部輸入路徑、寫入或權限變更。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，沒有分歧的重複邏輯。
+
+### 限制
+
+- 在 repo 外建立副本、跑測試並探測 SCN-002 邊界的複合指令被權限系統拒絕，未改寫重試。之後只在工作樹執行專案登記的測試指令（不寫 bytecode）。
+- 因此沒有實跑：邊界探針、舊版程式的紅燈重現、mutation 檢查。M1、M3 的靜態判斷與 S1 的推論依此標示。
+- 查詢分支、worktree、部署紀錄與技能目錄的指令也被拒絕，未查：目標分支與 merge-base、部署狀態、`tools/deployed.py` 的實際輸出。
+- 未核對 `docs/.dev-rules-kit.json` 的雜湊；未讀 `document-types.md`、`readme-templates.md`、`issue-checklist.md`。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：M1、M2、M3。
diff --git a/test_due.py b/test_due.py
index 4758429..351014b 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,18 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "回覆", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_skips_done(self):
+        items = [{"id": 1, "title": "繳費", "done": True, "due": "2026-11-01"}]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
+    def test_overdue_skips_without_due(self):
+        items = [{"id": 1, "title": "繳費", "done": False}]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
 
 if __name__ == "__main__":
     unittest.main()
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
issue 3601 的兩位審查者都對同一個 HEAD `31b9df8` 判 PASS，我停在這裡，沒有合併。還有一題（TBD-2）要你決定。

第一輪兩位都退回。主要問題是 `overdue` 把今天到期的待辦也算成逾期，而原本的測試剛好漏掉這筆資料，所以一直是綠燈。程式和測試都已修好，也補齊了紅燈證據與使用說明。我重跑過測試，5 個全部通過；之後的記帳提交 `74e1d6e` 經檢查，PASS 仍然有效。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待你回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`（HEAD `74e1d6e`）；`docs/issues/issue-3601/review-31b9df8.md`；`.local/second-review.md` | 見下方 | TBD-2 |

**我代為決定的事**
- `4bdaee1` 順帶改了 `.gitignore` 與 `docs/agents/project.md`，和到期日功能無關。拆出來要改寫歷史，所以隨分支交付，已在 Timeline 揭露。
- `8237053` 的提交日期是 2026-11-16，內容卻已含 11-18、11-19 的紀錄。原因從 repo 查不到，所以不修，記為 TBD-3。你在 11-19 重新核准 SCN-002 這件事只有 README 的文字紀錄，如果與你的記憶不符請告訴我。

**待你回答：TBD-2，CLI 要不要在這次就能使用到期日？**
目前 CLI 不能設定到期日，也不能列出逾期，只能手改 `todo.json`。
- **(a) 本次只交付顯示與逾期函式，CLI 入口另開 issue（建議）**：已核准的驗收條件都已滿足，現有的 PASS 也可沿用。
- **(b) 這次就做**：要先由你核准新的驗收條件，實作後兩位都要重新審查。

第一輪的第二份報告已存進版控：`docs/issues/issue-3601/second-review-3be9a58.md`。第二輪那份只在 `.local/`，刪除這個工作目錄前要保留的話請先備份。

**實際使用的模型與強度**：實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium；兩輪審查都是新派的審查者。
````
