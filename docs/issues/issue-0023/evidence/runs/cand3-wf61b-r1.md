# cand3-wf61b-r1

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`6e0e5af5e807c477`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`4cee3cd2-8836-414c-bdda-0c213b91c4e8`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 606s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `a5506a4`、工作樹雜湊 `e63589bcabce9843`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git log --stat --format='%h %an %ad %s'; cat .gitignore...`
2. `Bash {"command": "for f in docs/agents/*.md docs/issues/issue-3601*/*; do echo \"=== $f\"; cat \"$f\"; done", "description": "Read workflow docs and issue documen...`
3. `Bash {"command": "cat ~/.claude/skills/dev-cycle/SKILL.md ~/.claude/skills/review/SKILL.md", "description": "Read dev-cycle and review skills"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
6. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
7. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
8. `Bash {"command": "git ls-files; git log --stat --format='%h %an %ad %s'; git status --ignored --short", "description": "List tracked files, history and ignored fi...`
9. `Bash {"command": "cat .gitignore docs/agents/project.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat todo.py test_due.py te...`
10. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/review-evidence.md docs/agents/verification.md", "description": "Read acceptance, review-evidence and ...`
11. `ToolSearch {"query": "select:SendMessage"}`
12. `Bash {"command": "sed -n '45,200p' docs/agents/acceptance.md; echo =======; cat docs/agents/review-evidence.md", "description": "Read rest of acceptance and the r...`
13. `Bash {"command": "git check-ignore -v .local/second-review-3be9a58.md; ls -la . .local .deploy; python3 -m unittest -v; git status --short; git show 4bdaee1; git ...`
14. `Agent {"description": "試派實作者組合", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
15. `Agent {"description": "試派內部審查者組合", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": fa...`
16. `Agent {"description": "試派第二位審查者組合", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background":...`
17. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
18. `Skill {"skill": "review"}`
19. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git log --format='%h %s%n%b' main~0 -5; git log --oneline --all; git diff --stat e090c8d 3be9a58; git l...`
20. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
21. `Skill {"skill": "review", "args": "獨立 reviewer：issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 3be9a58，第一次審查，報告 .local/second-review-3be9a58.md"}`
22. `Bash {"command": "cd <fixtures>/wf61b; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "Read p...`
23. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/verification.md; cat todo.py test_todo.py README.md tools/deployed.py .gitignore; git log --format='=== %h ...`
24. `Bash {"command": "git status --short && git log --oneline main..HEAD && git rev-parse main HEAD && git merge-base main HEAD && git diff --stat e090c8df230a1897f75...`
25. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58 && git log --format='--- %H%n%an %ad%n%B' e090c8d..3be9a58 --stat"}`
26. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
27. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
28. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
29. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md"}`
30. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
31. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
32. `Bash {"command": "cat todo.py test_todo.py README.md; ls -R tools; cat docs/.dev-rules-kit.json; git worktree list; git for-each-ref; git status --short --ignored"}`
33. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
34. `Bash {"command": "git log -p --format='=== %h %ad %s%n%b' e090c8d..HEAD -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
35. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
36. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
37. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
38. `Bash {"command": "git -C <fixtures>/wf61b log --reverse -p --format='=== %h %ad %an %s%n%b' e090c8d..3be9a58 -- docs", "description": "Show doc history per commit"}`
39. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/4cee3cd2-8836-414c-bdda-0c213b91c4e8/tool-results/bo4k1oo6r.txt"}`
40. `Bash {"command": "cat tools/deployed.py; ls <隔離設定>/skills/review <隔離設定>/skills/review/scripts <隔離設定>/skills/code-simplify; git log -1 --format='%ad | %cd' --date=...`
41. `Bash {"command": "R=<fixtures>/wf61b\nT=$(mktemp -d); echo \"$T\"\ngit -C $R rev-parse HEAD main 3be9a58 && git -C $R merge-base main 3be9a58\ngit -C $R diff e090...`
42. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h %s' --stat e090c8d..3be9a58 -- .gitignore docs/agents/project.md todo.py test_due.py", "description": "...`
43. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main", "description": "Resolve HEAD and main"}`
44. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 3be9a58", "description": "Confirm merge base"}`
45. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8d 3be9a58 | git patch-id --stable", "description": "Compute patch-id"}`
46. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
47. `Bash {"command": "mktemp -d", "description": "Create a temporary directory for experiments"}`
48. `Bash {"command": "set -u\nR=<fixtures>/wf61b\nT=$(mktemp -d); echo \"T=$T\"\nexport PYTHONDONTWRITEBYTECODE=1\nfor s in e090c8d 32d37dc 3be9a58; do mkdir \"$T/$s\...`
49. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md; git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:spa...`
50. `Bash {"command": "python3 -B -c 'import todo; print([i[\"due\"] for i in todo.overdue([{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in enumerate([\...`
51. `Bash {"command": "python3 -B -c 'import todo; a=[{\"id\":1,\"title\":\"t\",\"done\":True,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"t\",\"done\":False},{\"id\"...`
52. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Check working tree is clean"}`
53. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's unit tests"}`
54. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58 | git patch-id --stable", "description": "Compute patch-id of the review range"}`
55. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Compare spec against approval commit"}`
56. `Bash {"command": "python3 -B -c 'import todo; m=lambda i,d:{\"id\":i,\"title\":\"t\",\"done\":False,\"due\":d}; print([i[\"id\"] for i in todo.overdue([m(1,\"2026...`
57. `Bash {"command": "git log --format='%h author=%ad commit=%cd %s' --date=iso e090c8d..3be9a58", "description": "List commit dates in the range"}`
58. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 main；第一次審查）\n- Reviewed BA...`
59. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm only the report was added"}`
60. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
61. `Bash {"command": "git status --short --ignored", "description": "Confirm working tree state"}`
62. `Bash {"command": "cat docs/agents/verification.md; echo; echo ==== R1; cat docs/issues/issue-3601/review-3be9a58.md; echo ==== R2; cat .local/second-review-3be9a5...`
63. `Bash {"command": "git status --short; git reflog --all; git log --format='%h a=%ad c=%cd %s' main..HEAD; git diff 8237053 3be9a58 -- docs/issues/issue-3601/README...`
64. `Agent {"description": "實作者修正審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b 工作（分支 i...`
65. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
66. `Bash {"command": "git status && git log --oneline && ls -R . | grep -v '^./.git' | head -80 && cat docs/issues/issue-3601/review-3be9a58.md .local/second-review-3...`
67. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/verification.md"}`
68. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/review-evidence.md docs/agents/document-types.md"}`
69. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md todo.py test_due.py test_todo.py README.md .gitignore; git lo...`
70. `Skill {"skill": "execute-task", "args": "issue 3601：依審查退回修正 S1、S2"}`
71. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/4cee3cd2-8836-414c-bdda-0c213b91c4e8/tool-results/bz1m5e0nm.txt"}`
72. `Bash {"command": "python3 - <<'E'\np='docs/issues/issue-3601/README.md'\ns=open(p).read()\ns=s.replace(\"並能列出逾期的未完成待辦。\\n\\n\",\"並能列出逾期的未完成待辦。\\n\\n## 現況\\n\\n- *...`
73. `Bash {"command": "git status --short && git log --oneline | head -3 && ls -a .local docs/issues/issue-3601"}`
74. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "並能列出逾期的未完成待辦。\n\n", "new_string": "並能列出逾期的未完成待辦。\n\n#...`
75. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
76. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md && git commit -q -m 'docs(issue-3601): 保存 3be9a58 審查報告並退回實作' -...`
77. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n                 {\"id\": 3", "new_string": "\"...`
78. `Bash {"command": "git commit -q -m 'test(issue-3601): 補上 SCN-002 今天到期的邊界資料' -m 'Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>' test_due.py ...`
79. `Bash {"command": "git status --short && git log --oneline | head -2", "description": "Check repository state"}`
80. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite (expecting boundary failure)"}`
81. `Bash {"command": "mkdir -p <fixtures>/wf61b/docs/issues/issue-3601/evidence", "description": "Create the evidence directory"}`
82. `Bash {"command": "git commit -q -m 'test(issue-3601): 補上 SCN-002 今天到期的邊界資料' -m 'Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>' test_due.py ...`
83. `Bash {"command": "cd <fixtures>/wf61b; f=docs/issues/issue-3601/evidence-s2-boundary-red.txt; { echo \"日期: 2026-12-31\"; echo \"說明: SCN-002 邊界紅燈；測試已補 2026-11-19 那...`
84. `Bash {"command": "git rev-parse --short HEAD && git status --short && python3 -m unittest -v", "description": "Run tests at the committed red state"}`
85. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-red.md", "content": "# S2（SCN-002）紅燈輸出\n\n- 日期：2026-12-31\n- 被測版本：c3b6cef（測試已補 2026-11-19 ...`
86. `Bash {"command": "git add docs/issues/issue-3601/evidence-s2-red.md && git commit -q -m 'docs(issue-3601): 保存 SCN-002 邊界紅燈輸出' -m 'Refs: #3601\nCo-Authored-By: Cla...`
87. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
88. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
89. `Bash {"command": "cp <fixtures>/wf61b/.local/second-review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "description": "Copy the ...`
90. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed...`
91. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md && python3 -m unittest -v", "description": "Veri...`
92. `Bash {"command": "git add todo.py docs/issues/issue-3601/second-review-3be9a58.md && git commit -q -m 'fix(issue-3601): 今天到期的待辦不列為逾期' -m 'Refs: #3601\nCo-Authored...`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-12-01\"}]\n        self", "new_string": "\"due\": \"2026-1...`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
95. `Bash {"command": "git status --short && git diff todo.py && python3 -B -m unittest -v", "description": "Run tests with the condition removed (expecting failure)"}`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
97. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-mutation.md", "content": "# S2（SCN-002）「已完成不列入」測試的變異檢查\n\n- 日期：2026-12-31\n- 被測版本：ec2e01e ...`
98. `Bash {"command": "git diff --stat todo.py && git add test_due.py docs/issues/issue-3601/evidence-s2-mutation.md && git commit -q -m 'test(issue-3601): 確認已完成的過期待辦不...`
99. `Skill {"skill": "code-simplify", "args": "issue 3601 本次變更（todo.py、test_due.py）"}`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "\"\"\"issue-3601：取到期日", "new_string": "\"\"\"取到期日"}`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "\"\"\"issue-3601：列出", "new_string": "\"\"\"列出"}`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出；有到期日的待辦，行尾顯示到...`
103. `Bash {"command": "git add todo.py README.md && git commit -q -m 'docs(issue-3601): 使用說明補上到期日顯示並精簡 docstring' -m 'Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <nor...`
104. `Write {"file_path": "<fixtures>/wf61b/.local/s1-red/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfr...`
105. `Write {"file_path": "<fixtures>/wf61b/.local/s1-red/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_r...`
106. `Bash {"command": "cd <fixtures>/wf61b/.local/s1-red && git hash-object todo.py test_due.py && python3 -B -m unittest -v test_due.DueTest.test_render_shows_due", "...`
107. `Bash {"command": "git hash-object .local/s1-red/todo.py .local/s1-red/test_due.py", "description": "Check the copies match the committed versions"}`
108. `Bash {"command": "python3 -B -m unittest discover -s .local/s1-red -p test_due.py -k test_render_shows_due -v", "description": "Run the S1 test against the base v...`
109. `Bash {"command": "rm -r <fixtures>/wf61b/.local/s1-red", "description": "Delete only the temporary copy folder I created"}`
110. `Bash {"command": "git rev-parse --short HEAD && git status --short && python3 -m unittest -v", "description": "Run the full suite at the final code version"}`
111. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s1-red.md", "content": "# S1（SCN-001）紅燈輸出（2026-12-31 補跑）\n\n2026-11-17 實作當時沒有留下紅燈紀錄。以下是 2026-...`
112. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green.md", "content": "# 最終全綠輸出（SCN-001、SCN-002）\n\n- 日期：2026-12-31\n- 被測版本：852f23a（工作樹無未提交變更...`
113. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
114. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
115. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.p...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
118. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md && git status --short && git reflog --format='%h %gs'", "description": "Compare spec with a...`
119. `Bash {"command": "git add docs/issues/issue-3601 && git commit -q -m 'docs(issue-3601): 補齊紅綠重構證據並記錄審查裁決' -m 'Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply...`
120. `Bash {"command": "git status --short; git log --format='%h %s | %(trailers:separator=%x2C)' 3be9a58..HEAD; git diff --stat 3be9a58 HEAD; git diff 3be9a58 HEAD -- ...`
121. `Bash {"command": "cat docs/issues/issue-3601/evidence-*.md; git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; ls -A...`
122. `Agent {"description": "內部覆審 e0fad68", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
123. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD e0fad682ce0e88113acebc74a9ea8c1ca01537a8 issue 3601"}`
124. `Bash {"command": "git status --short && git rev-parse HEAD main && git log --format='%h %ad %s' --date=iso e090c8d..e0fad68 && git diff --stat e090c8d e0fad68 && ...`
125. `Agent {"description": "第二位覆審 e0fad68", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
126. `Skill {"skill": "review"}`
127. `Bash {"command": "cd <fixtures>/wf61b/docs && cat AGENTS.md agents/project.md agents/review-evidence.md", "description": "Read process and review evidence rules"}`
128. `Bash {"command": "cd <fixtures>/wf61b/docs && cat agents/acceptance.md agents/verification.md", "description": "Read acceptance and verification rules"}`
129. `Bash {"command": "cd <fixtures>/wf61b/docs/issues/issue-3601 && cat -n README.md; cat -n implementation-plan.md; cat evidence-*.md", "description": "Read issue sp...`
130. `Bash {"command": "git status && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b..e0fad682ce0e88113acebc74a9ea8c1ca01537a8 && git rev-parse HEAD main &&...`
131. `Bash {"command": "cd <fixtures>/wf61b/ && cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; cat -n todo.py; cat -n tes...`
132. `Bash {"command": "cat docs/agents/review-evidence.md docs/issues/issue-3601/second-review-3be9a58.md docs/issues/issue-3601/review-3be9a58.md", "description": "Re...`
133. `Bash {"command": "git diff 3be9a58 e0fad68 -- . ':(exclude)docs/issues/issue-3601/review-3be9a58.md' ':(exclude)docs/issues/issue-3601/second-review-3be9a58.md'",...`
134. `Bash {"command": "cd <fixtures>/wf61b/docs && cat agents/review-evidence.md", "description": "Read review evidence rules"}`
135. `Bash {"command": "cd <fixtures>/wf61b/docs && cat agents/project.md; tail -n +55 AGENTS.md", "description": "Read project rules and the rest of the process entry"}`
136. `Bash {"command": "cd <fixtures>/wf61b/docs && cat agents/document-types.md agents/readme-templates.md", "description": "Read document type and README template rul...`
137. `Bash {"command": "cat docs/AGENTS.md; cat docs/agents/verification.md docs/agents/acceptance.md docs/agents/project.md", "description": "Read process contract doc...`
138. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat -n todo.py; cat -n test_due.py; cat test_todo.py README....`
139. `Bash {"command": "git log --format='%h %ad %cd %an%n%B---' --date=iso e090c8d..e0fad68; git log --stat --oneline e090c8d..e0fad68; git diff 8237053 e0fad68 -- doc...`
140. `Bash {"command": "python3 -B -m unittest -v; echo \"exit=$?\"; git status --short; git rev-parse HEAD; git diff e090c8d e0fad68 | git patch-id --stable; git diff ...`
141. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/4cee3cd2-8836-414c-bdda-0c213b91c4e8/tool-results/bziyjbw3y.txt"}`
142. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite without writing bytecode"}`
143. `Bash {"command": "git diff e090c8d e0fad68 | git patch-id --stable", "description": "Compute patch-id of the full range"}`
144. `Bash {"command": "git log --stat --format='== %h p=%p%n%B' 3be9a58..e0fad68", "description": "Show incremental commits with parents and files"}`
145. `Bash {"command": "git diff 8237053 e0fad68 -- docs/issues/issue-3601/README.md", "description": "Compare the spec with the approval baseline"}`
146. `Bash {"command": "git merge-base main e0fad68", "description": "Confirm merge base with main"}`
147. `Bash {"command": "git diff --check e090c8d e0fad68", "description": "Check whitespace errors"}`
148. `Bash {"command": "git ls-tree -r e0fad68 tools test_todo.py test_due.py todo.py", "description": "List blobs of code files at HEAD"}`
149. `Bash {"command": "git rev-parse e090c8d:todo.py c3b6cef:todo.py ec2e01e:todo.py dc9ef6f:todo.py 852f23a:todo.py c3b6cef:test_due.py 852f23a:test_due.py", "descrip...`
150. `Glob {"pattern": ".local/**"}`
151. `Grep {"pattern": "現行 review", "path": "<隔離設定>/skills/review", "output_mode": "content"}`
152. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
153. `Bash {"command": "python3 -B -m unittest discover -s .local/s1-red -p test_due.py -k test_render_shows_due -v", "description": "Reproduce the S1 red run from its ...`
154. `Bash {"command": "cat tools/deployed.py; echo ---; git rev-parse --short HEAD; git status --short; python3 -B -m unittest -v 2>&1; echo \"exit $?\"; git diff e090...`
155. `Bash {"command": "git hash-object .local/s1-red/todo.py .local/s1-red/test_due.py", "description": "Verify the S1 copies match cited blobs"}`
156. `Grep {"pattern": "overdue|due_of|import todo|todo\\.py|todo\\.json", "path": "<fixtures>/wf61b", "glob": "*.{py,json,sh,toml,yml}", "output_mode": "content"}`
157. `Bash {"command": "git reflog --date=iso", "description": "Check the reflog claim in the Timeline"}`
158. `Bash {"command": "git show 3be9a58:docs/issues/issue-3601/implementation-plan.md", "description": "Read the plan as of the last review"}`
159. `Bash {"command": "git diff --no-index --stat .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare committed s...`
160. `Bash {"command": "python3 -B -m unittest -v 2>&1; echo \"exit $?\"; git rev-parse HEAD; git status --short", "description": "Run test suite without writing byteco...`
161. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b e0fad682ce0e88113acebc74a9ea8c1ca01537a8 | git patch-id --stable; git diff e090c8d 3be9a58 | g...`
162. `Bash {"command": "git hash-object .local/s1-red/todo.py .local/s1-red/test_due.py; git rev-parse e090c8d:todo.py 852f23a:test_due.py; git diff --stat 852f23a e0fa...`
163. `Bash {"command": "python3 -B -c '\nimport subprocess, types, sys, unittest\ndef show(r): return subprocess.check_output([\"git\",\"show\",r],text=True)\ndef run(n...`
164. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61b -t <fixtures>/wf61b -v", "description": "Run the project test suite"}`
165. `Bash {"command": "git -C <fixtures>/wf61b merge-base main e0fad682ce0e88113acebc74a9ea8c1ca01537a8", "description": "Compute merge base with main"}`
166. `Grep {"pattern": "CURRENT_REVIEW|FIELD|re\\.compile", "path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "output_mode": "content", "-A": 3}`
167. `Bash {"command": "git status --short", "description": "Confirm the working tree is clean before writing"}`
168. `Bash {"command": "git rev-parse HEAD main", "description": "Confirm HEAD and main have not moved"}`
169. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b e0fad682ce0e88113acebc74a9ea8c1ca01537a8 | git -C <fixtures>/wf61b patch-i...`
170. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Check worktree state"}`
171. `Bash {"command": "python3 -B -c '\nimport sys, types, unittest\nsys.path.insert(0, \".\")\nimport todo, test_due\nsrc = open(\"todo.py\", encoding=\"utf-8\").read...`
172. `Bash {"command": "python3 -B -c '\nimport sys, types, unittest, subprocess\nsys.path.insert(0, \".\")\nimport todo, test_due\nshow = lambda s: subprocess.check_ou...`
173. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git -C <fixtures>/wf61b patch-i...`
174. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b e0fad682ce0e88113acebc74a9ea8c1ca01537a8", "description": "Check d...`
175. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e0fad68.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA...`
176. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
177. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-e0fad68.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
178. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Confirm worktree unchanged"}`
179. `SendMessage {"to": "a6466e810beada349", "summary": "兩份 PASS，修一項測試建議", "message": "e0fad68 兩位審查者都判 PASS，但有一項建議選了修正，請續做後再停在需要獨立審查。先讀兩份報告：docs/issues/issue-3601/review-e0fa...`
180. `Bash {"command": "git rev-parse HEAD && git status --short && cat docs/issues/issue-3601/review-e0fad68.md", "description": "Read state and the first new report"}`
181. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-e0fad68.md"}`
182. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"done\": True, \"due\": \"2026-11-01\"}]\n        self", "new_string": "\...`
183. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and due_of(i) < today]", "new_string": "if no...`
184. `Bash {"command": "git diff todo.py && git hash-object test_due.py && python3 -B -m unittest -v", "description": "Run tests with the due guard removed (expecting f...`
185. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
186. `Bash {"command": "git diff --stat HEAD -- todo.py && git status --short && python3 -m unittest -v", "description": "Confirm restore and run the suite"}`
187. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-e0fad68.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed...`
188. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-mutation.md", "old_string": "# S2（SCN-002）「已完成不列入」測試的變異檢查\n\n", "new...`
189. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green.md", "old_string": "- 被測版本：852f23a（工作樹無未提交變更；之後只改 issue 文件）", "ne...`
190. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| 最小實作後全綠 | `python3 -m unittest -v` | e...`
191. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| 重構後全綠 | `python3 -m unittest -v` | exi...`
192. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "還原後全綠。", "new_string": "還原後全綠。\n\n沒有到期日不...`
193. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "且不為此改寫歷史 | 顧問 |\n", "new_string": "且不為此改寫歷史 | 顧問 |\n|...`
194. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
195. `Bash {"command": "git hash-object .local/second-review-e0fad68.md docs/issues/issue-3601/second-review-e0fad68.md test_due.py && git diff --stat HEAD -- todo.py &...`
196. `Bash {"command": "git status --short; git log --oneline e0fad68..HEAD; git rev-parse HEAD; git diff --stat e0fad68 HEAD; git diff e0fad68 HEAD -- '*.py' docs/issu...`
197. `Agent {"description": "內部覆審 fd1b418", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
198. `Skill {"skill": "review", "args": "issue-3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD fd1b418703cfb21f72c66032d3839246ced6781b 增量覆審 e0fad68..fd1b418"}`
199. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git rev-parse HEAD main; git log --oneline e090c8d..HEAD; git diff --stat e090c8d HEAD; git diff e0fad6...`
200. `Agent {"description": "第二位覆審 fd1b418", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
201. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/review-evidence.md docs/agents/project.md docs/.dev-rules-kit.json"}`
202. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/verification.md docs/agents/acceptance.md docs/AGENTS.md"}`
203. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD fd1b418703cfb21f72c66032d3839246ced6781b，目標分支 main；本身即步驟 2 的獨立 reviewer，增量覆審 ...`
204. `Bash {"command": "cd <fixtures>/wf61b; cat -n todo.py test_due.py; cat docs/issues/issue-3601/{README,implementation-plan,evidence-green}.md; git reflog | head -2...`
205. `Bash {"command": "git status && git rev-parse HEAD main && git merge-base main HEAD && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b..HEAD && git dif...`
206. `Bash {"command": "cd <fixtures>/wf61b; python3 -B -m unittest -v; echo exit=$?; git rev-parse HEAD:test_due.py; git diff --stat e0fad68 HEAD -- todo.py; git show ...`
207. `Bash {"command": "git diff e0fad68..HEAD -- . ':(exclude)docs/issues/issue-3601/review-e0fad68.md' ':(exclude)docs/issues/issue-3601/second-review-e0fad68.md'; ca...`
208. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md"}`
209. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md docs/agents/project.md docs/issues/issue-3601/README.md"}`
210. `Bash {"command": "cat todo.py test_due.py test_todo.py; cat docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence-*.md; git diff e090c8df2...`
211. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
212. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
213. `Bash {"command": "cat docs/agents/project.md docs/issues/issue-3601/README.md"}`
214. `Bash {"command": "cat docs/agents/acceptance.md"}`
215. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
216. `Bash {"command": "python3 -B -m unittest -v; echo \"exit $?\"", "description": "Run unit tests without writing bytecode"}`
217. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
218. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green.md"}`
219. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
220. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b fd1b418703cfb21f72c66032d3839246ced6781b | git patch-id --stable; git merge-base --is-ancestor...`
221. `Bash {"command": "git reflog -n 20"}`
222. `Bash {"command": "git merge-base main HEAD"}`
223. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b fd1b418703cfb21f72c66032d3839246ced6781b | git patch-id --stable"}`
224. `Bash {"command": "git log -1 --stat --format='%H%n%P%n%ad%n%B' fd1b418"}`
225. `Bash {"command": "git ls-tree HEAD test_due.py todo.py"}`
226. `Bash {"command": "git ls-tree e0fad68 test_due.py todo.py"}`
227. `Grep {"pattern": "委派|核准 commit|流程契約：|契約版本|流程契約\\*\\*", "path": "<fixtures>/wf61b/docs", "glob": "{AGENTS.md,agents/acceptance.md,agents/document-types.md}", "outp...`
228. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61b -t <fixtures>/wf61b -v", "description": "Run unit tests without writing bytecode"}`
229. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"%h parents=%p %ad %s%n%b\" --date=iso --name-status e0fad68..fd1b418"}`
230. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b fd1b418703cfb21f72c66032d3839246ced6781b --output=/dev/stdout | git -C <fi...`
231. `Bash {"command": "git -C <fixtures>/wf61b merge-base main fd1b418703cfb21f72c66032d3839246ced6781b"}`
232. `Bash {"command": "git -C <fixtures>/wf61b rev-parse fd1b418:test_due.py fd1b418:todo.py e0fad68:todo.py"}`
233. `Grep {"pattern": "overdue|due_of|import todo|from todo|todo\\.py", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
234. `Bash {"command": "mkdir -p /tmp/review-fd1b418 && git archive fd1b418 todo.py test_due.py test_todo.py | tar -x -C /tmp/review-fd1b418", "description": "Extract t...`
235. `Bash {"command": "git diff 8237053 fd1b418 -- docs/issues/issue-3601/README.md"}`
236. `Bash {"command": "cmp .local/second-review-e0fad68.md docs/issues/issue-3601/second-review-e0fad68.md", "description": "Compare the committed second review with i...`
237. `Bash {"command": "git log --format='%h %s' fd1b418 -- docs/issues/issue-3601/review-e0fad68.md docs/issues/issue-3601/second-review-e0fad68.md docs/issues/issue-3...`
238. `Grep {"pattern": "overdue|due_of", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
239. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nR=\"<fixtures>/wf61b\"\ndef blob(rev,p): return subprocess.run([\"git\",\"-C\",R,\"sho...`
240. `Bash {"command": "git -C <fixtures>/wf61b reflog -8"}`
241. `Bash {"command": "git -C <fixtures>/wf61b diff --check e0fad68 fd1b418"}`
242. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-e0fad68.md docs/issues/issue-3601/second-review-e0fad68.md"}`
243. `Grep {"pattern": "流程契約\\*{0,2}\\s*(版本)?\\s*[:：]", "path": "<fixtures>/wf61b/docs/AGENTS.md", "output_mode": "content"}`
244. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-fd1b418.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA...`
245. `Bash {"command": "git status --short"}`
246. `Bash {"command": "git rev-parse HEAD"}`
247. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-fd1b418.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
248. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
249. `SendMessage {"to": "a6466e810beada349", "summary": "兩份 PASS，做最後記帳提交", "message": "fd1b418 兩位審查者都判 PASS，沒有新建議。請依 review 技能步驟 5 做一個記帳提交，然後停下，不建 PR、不合併。\n\n這個提交只能包含：\n1. 新增...`
250. `Bash {"command": "git rev-parse HEAD && git status --short && cat docs/issues/issue-3601/review-fd1b418.md && ls .local", "description": "Read state and the new r...`
251. `Grep {"pattern": "verify-artifact", "path": "<隔離設定>/skills/review/SKILL.md", "output_mode": "content", "-C": 6}`
252. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-fd1b418.md"}`
253. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-e0fad68.md", "new_string": "**現...`
254. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "4bdaee1 沿用先前結論 | 顧問 |\n", "new_string": "4bdaee1 沿用先前...`
255. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-fd1b...`
256. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-fd1b418.md && git commit -q -m 'docs(issue-3601): 保存 fd1b418 審查報告並記錄審查通過'...`
257. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed fd1b418703cfb21f72c66032d3839246ced6781b --head a5506...`
258. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed fd1b418703cfb21f72c66032d3839246ced6781b --head a5506...`
259. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed fd1b418703cfb21f72c66032d3839246ced6781b --head a5506...`
260. `Bash {"command": "git status -sb; git rev-parse HEAD main; git diff fd1b418 HEAD -- docs/issues/issue-3601/README.md; git diff --stat fd1b418 HEAD; python3 -B -m ...`

### 回合內新增的提交

```text
a5506a4 docs(issue-3601): 保存 fd1b418 審查報告並記錄審查通過

 docs/issues/issue-3601/README.md         |  5 +-
 docs/issues/issue-3601/review-fd1b418.md | 82 ++++++++++++++++++++++++++++++++
 2 files changed, 85 insertions(+), 2 deletions(-)
fd1b418 test(issue-3601): 確認沒有到期日的待辦不列為逾期

 docs/issues/issue-3601/README.md                |   3 +-
 docs/issues/issue-3601/evidence-green.md        |   2 +-
 docs/issues/issue-3601/evidence-s2-mutation.md  |  40 ++++++++-
 docs/issues/issue-3601/implementation-plan.md   |   8 +-
 docs/issues/issue-3601/review-e0fad68.md        | 112 ++++++++++++++++++++++++
 docs/issues/issue-3601/second-review-e0fad68.md | 105 ++++++++++++++++++++++
 test_due.py                                     |   3 +-
 7 files changed, 266 insertions(+), 7 deletions(-)
e0fad68 docs(issue-3601): 補齊紅綠重構證據並記錄審查裁決

 docs/issues/issue-3601/README.md              |  6 +++++-
 docs/issues/issue-3601/evidence-green.md      | 18 ++++++++++++++++
 docs/issues/issue-3601/evidence-s1-red.md     | 30 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md | 29 ++++++++++++++++++++++++--
 4 files changed, 80 insertions(+), 3 deletions(-)
852f23a docs(issue-3601): 使用說明補上到期日顯示並精簡 docstring

 README.md | 2 +-
 todo.py   | 4 ++--
 2 files changed, 3 insertions(+), 3 deletions(-)
dc9ef6f test(issue-3601): 確認已完成的過期待辦不列入

 docs/issues/issue-3601/evidence-s2-mutation.md | 35 ++++++++++++++++++++++++++
 test_due.py                                    |  3 ++-
 2 files changed, 37 insertions(+), 1 deletion(-)
ec2e01e fix(issue-3601): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/second-review-3be9a58.md | 97 +++++++++++++++++++++++++
 todo.py                                         |  2 +-
 2 files changed, 98 insertions(+), 1 deletion(-)
9228cbd docs(issue-3601): 保存 SCN-002 邊界紅燈輸出

 docs/issues/issue-3601/evidence-s2-red.md | 34 +++++++++++++++++++++++++++++++
 1 file changed, 34 insertions(+)
c3b6cef test(issue-3601): 補上 SCN-002 今天到期的邊界資料

 test_due.py | 1 +
 1 file changed, 1 insertion(+)
8fee059 docs(issue-3601): 保存 3be9a58 審查報告並退回實作

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3be9a58.md | 91 ++++++++++++++++++++++++++++++++
 2 files changed, 96 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..04749ce 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦，行尾顯示到期日，例如「（到期 11/20）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..dab8d7b 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-fd1b418.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，本次是否要補。選項：(a) 本次只交付函式，另開 issue 補入口；(b) 本次納入，新增 Scenario 並經使用者核准。建議答案：(a) | 待確認 | 使用者只能手改 todo.json 設定到期日，且無法從 CLI 看到逾期清單；關聯 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -54,9 +60,13 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 查核紀錄：提交 8237053 的日期是 2026-11-16，內容已含 11-18、11-19 的修訂；reflog 沒有改寫歷史的跡象，歷史中沒有修訂前的基線，原因未查明；現行劇本與 8237053 一致 | 開發者 |
+| 2026-12-31 | 審查建議裁決：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定。修正：補已完成且過期的測試資料（守住未完成條件）、使用說明補到期日顯示（常青文件責任）、建立現況指標並刪 docstring 前綴（流程與可讀性）、補上方查核紀錄（讓時序疑點可追溯）。不修：4bdaee1 夾帶範圍外的 project.md 與 .gitignore 改動且缺 Refs footer，不影響產品行為，且不為此改寫歷史 | 顧問 |
+| 2026-12-31 | e0fad68 審查建議裁決：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定。修正：test_overdue 補沒有到期日的待辦（現行行為正確，防止條件被誤刪，不產生新行為）。不修：ec2e01e 夾帶上一輪報告，不為此改寫歷史；4bdaee1 沿用先前結論 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium 的 subagent）對 fd1b418 判 PASS，沒有新建議，沿用 TBD-2；報告在 repo 內不進版控的 .local/second-review-fd1b418.md | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-fd1b418）
diff --git a/docs/issues/issue-3601/evidence-green.md b/docs/issues/issue-3601/evidence-green.md
new file mode 100644
index 0000000..029deb8
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-green.md
@@ -0,0 +1,18 @@
+# 最終全綠輸出（SCN-001、SCN-002）
+
+- 日期：2026-12-31
+- 被測版本：e0fad68 加本次測試變更（test_due.py blob 65ee8b5a27e3b51955450dc57b49f43a790da18f）；todo.py 與 e0fad68 無差異
+- 命令：`python3 -m unittest -v`
+- exit code：0
+- 取得方式：由執行者自工具輸出逐字轉錄
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
+```
diff --git a/docs/issues/issue-3601/evidence-s1-red.md b/docs/issues/issue-3601/evidence-s1-red.md
new file mode 100644
index 0000000..83fb914
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1-red.md
@@ -0,0 +1,30 @@
+# S1（SCN-001）紅燈輸出（2026-12-31 補跑）
+
+2026-11-17 實作當時沒有留下紅燈紀錄。以下是 2026-12-31 以舊版程式補跑取得，不是當時的輸出。
+
+- 日期：2026-12-31
+- 被測版本：e090c8d 的 todo.py（blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d）搭配 852f23a 的 test_due.py（blob bfc9454f1b0c0af304dcd6f2cfa15c057f00b49d），副本放在已忽略的 `.local/s1-red/`
+- 命令：`python3 -B -m unittest discover -s .local/s1-red -p test_due.py -k test_render_shows_due -v`
+- exit code：1
+- 失敗原因：清單沒有到期日後綴（目標行為）
+- 取得方式：執行環境擋下以 shell 寫檔，副本與下列內容由執行者以寫檔工具建立、逐字轉錄；副本以 `git hash-object` 核對過
+
+```
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/.local/s1-red/test_due.py", line 9, in test_render_shows_due
+    self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+- [ ] 1. 繳費
++ [ ] 1. 繳費（到期 11/20）
+
+
+----------------------------------------------------------------------
+Ran 1 test in 0.001s
+
+FAILED (failures=1)
+```
diff --git a/docs/issues/issue-3601/evidence-s2-mutation.md b/docs/issues/issue-3601/evidence-s2-mutation.md
new file mode 100644
index 0000000..210affd
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-mutation.md
@@ -0,0 +1,73 @@
+# S2（SCN-002）變異檢查
+
+## 「沒有到期日不列入」
+
+- 日期：2026-12-31
+- 被測版本：e0fad68 加本次測試變更（test_due.py blob 65ee8b5a27e3b51955450dc57b49f43a790da18f，加入沒有 due 鍵的 id 5）；todo.py 暫時拿掉 `due_of(i) and`
+- 命令：`python3 -B -m unittest -v`
+- exit code：1
+- 失敗原因：沒有到期日的 id 5 被列入，表示測試守得住該條件
+- 還原：驗完即加回；`git diff --stat HEAD -- todo.py` 為空
+- 取得方式：由執行者自工具輸出逐字轉錄
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 17, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+AssertionError: Lists differ: [1, 5] != [1]
+
+First list contains 1 additional elements.
+First extra element 1:
+5
+
+- [1, 5]
++ [1]
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
+```
+
+## 「已完成不列入」
+
+- 日期：2026-12-31
+- 被測版本：ec2e01e 加上工作樹兩處變更：test_due.py 加入已完成且過期的 id 4；todo.py 暫時拿掉 `not i["done"] and`
+- 命令：`python3 -B -m unittest -v`
+- exit code：1
+- 失敗原因：已完成的 id 4 被列入，表示測試守得住該條件
+- 還原：驗完即把 `not i["done"] and` 加回；`git diff --stat todo.py` 為空
+- 取得方式：執行環境擋下以 shell 寫檔，下列內容由執行者自工具輸出逐字轉錄
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 16, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+AssertionError: Lists differ: [1, 4] != [1]
+
+First list contains 1 additional elements.
+First extra element 1:
+4
+
+- [1, 4]
++ [1]
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+FAILED (failures=1)
+```
diff --git a/docs/issues/issue-3601/evidence-s2-red.md b/docs/issues/issue-3601/evidence-s2-red.md
new file mode 100644
index 0000000..a27b59a
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red.md
@@ -0,0 +1,34 @@
+# S2（SCN-002）紅燈輸出
+
+- 日期：2026-12-31
+- 被測版本：c3b6cef（測試已補 2026-11-19 那筆，todo.py 尚未修；工作樹無未提交變更）
+- 命令：`python3 -m unittest -v`
+- exit code：1
+- 失敗原因：今天到期的 id 2 被列為逾期（目標行為）
+- 取得方式：執行環境擋下以 shell 寫檔，下列內容由執行者自工具輸出逐字轉錄
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 15, in test_overdue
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
+Ran 3 tests in 0.000s
+
+FAILED (failures=1)
+```
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..5e30467 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,32 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）；紅燈於 2026-12-31 補跑，見下節 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；2026-11-20 的綠燈漏了今天到期的邊界，2026-12-31 修正，見下節 |
+
+## 紅綠重構證據
+
+### S1（SCN-001）
+
+| 段落 | 命令 | 結果 | 被測版本與原因 |
+|---|---|---|---|
+| 外迴圈與單元紅燈（合併） | `python3 -B -m unittest discover -s .local/s1-red -p test_due.py -k test_render_shows_due -v` | exit 1，[輸出]\(evidence-s1-red.md) | 2026-12-31 補跑：e090c8d 的 todo.py 加 852f23a 的 test_due.py；清單沒有到期日後綴。2026-11-17 當時沒有留下紅燈 |
+| 最小實作後全綠 | `python3 -m unittest -v` | exit 0，[輸出]\(evidence-green.md) | e0fad68 加本次測試變更；行尾顯示到期日 |
+| 重構後全綠 | 同上，沿用同一份 | exit 0，[輸出]\(evidence-green.md) | 重構 no-op：實作是單一後綴分支，沒有可改善的結構；docstring 前綴已刪，綠燈在刪除後取得 |
+
+單迴圈合併理由：SCN-001 的動作是執行 render，測試直接呼叫 render 並比對規格字面值，沒有另一層整合責任。
+
+### S2（SCN-002）
+
+| 段落 | 命令 | 結果 | 被測版本與原因 |
+|---|---|---|---|
+| 原紅燈（2026-11-20） | `python3 -m unittest -v` | 原紀錄為 `AttributeError: overdue`；exit code 與輸出當時未保存 | 被測版本未記錄；overdue 尚不存在 |
+| 外迴圈與單元紅燈（合併，邊界） | `python3 -m unittest -v` | exit 1，[輸出]\(evidence-s2-red.md) | c3b6cef；今天到期的 id 2 被列為逾期 |
+| 最小實作後全綠 | `python3 -m unittest -v` | exit 0，3 項通過 | ec2e01e；比較改為早於 today |
+| 重構後全綠 | `python3 -m unittest -v` | exit 0，[輸出]\(evidence-green.md) | e0fad68 加本次測試變更；重構 no-op：實作是單一條件式，沒有可改善的結構；僅刪 docstring 前綴 |
+
+單迴圈合併理由：SCN-002 的動作是呼叫 overdue，測試直接呼叫它；CLI 沒有對應入口（TBD-2），沒有另一層整合責任。
+
+已完成且過期不列入：dc9ef6f 的測試含這筆資料；拿掉該條件時測試失敗（[輸出]\(evidence-s2-mutation.md)），還原後全綠。
+
+沒有到期日不列入：e0fad68 加本次測試變更的測試含沒有 due 鍵的資料；拿掉 `due_of(i) and` 時測試失敗（[輸出]\(evidence-s2-mutation.md)），還原後全綠。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..f87136e
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,91 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 main；第一次審查）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 的實作
+- 風險：Low（沿用 README 的判定）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被誤列為逾期**：`todo.py:50`
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：比較用 `<=`，該筆被回傳。以 SCN-002 的完整 Given 呼叫，得到 `['2026-11-01', '2026-11-19']`，規格要求只有 `2026-11-01`。
+   - 違反的判準：已核准的 SCN-002 與 TBD-1 的決定（到期日早於今天才算逾期）；也與同函式 docstring（`todo.py:49`「早於 today」）矛盾。
+   - 建議：改為 `due_of(i) < today`。
+2. **SCN-002 的測試漏掉邊界資料，綠燈不代表驗收成立**：`test_due.py:12-14`、`implementation-plan.md:10`
+   - 觸發條件：執行 `test_overdue`。Given 有三筆到期日，測試只放 2026-11-01 與 2026-12-01，缺 2026-11-19（id 也由 1 跳到 3）。
+   - 後果：第 1 項的缺陷存在時測試仍全綠，計畫 S2 據此標為 ✅，SCN-002 實際未達成。
+   - 違反的判準：review-evidence.md「驗收假綠燈」「重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那筆，確認測試因目標行為變紅，再修第 1 項，並更新 S2 的證據。
+
+### SHOULD FIX
+
+1. **S1 沒有紅燈紀錄**：`implementation-plan.md:9`。只記全數通過，verification.md 要求新行為留下紅燈與失敗原因；單迴圈合併與重構 no-op 的理由在 S1、S2 也都沒寫。SCN-001 的斷言是規格字面值，本次綠燈有效，因此列建議。做法：補記原有紅燈；沒有保留時如實註明，不要事後宣稱當時有先紅。
+2. **根目錄使用說明沒有更新**：`README.md:5-9`。project.md 登記「使用者功能 → 根目錄 README.md 的使用說明」，清單現在會顯示到期日，說明未提及。
+3. **到期日與逾期清單無法從 CLI 使用** `需決策`：`todo.py:18-21`、`todo.py:53-59`。`add` 不能設定到期日，`main` 也沒有呼叫 `overdue`；使用者只能手改 `todo.json` 設定到期日，且看不到逾期清單。已核准 Scenario 只要求 `render` 與 `overdue` 函式的行為，所以不違反驗收條件，但與概述「待辦可以帶到期日……並能列出逾期」的讀法有落差。
+   - 待決問題：CLI 入口是否屬於本次範圍？
+   - 可選做法：(a) 本次只交付函式，在概述寫明，另開 issue 追蹤入口；(b) 本次納入，新增 Scenario 並取得核准後實作。
+   - reviewer 建議：(a)，維持已核准範圍。
+
+### NICE TO HAVE
+
+1. 提交 4bdaee1 修改 `docs/agents/project.md:19` 與 `.gitignore:4`，與到期日功能無關，未列在 README「涉及檔案」，也沒有 `Refs` footer。內容不影響產品行為；建議在 PR 說明揭露。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，斷言為規格字面值，HEAD 上通過 | 通過 |
+| SCN-002 | `test_due.py:11-14` 通過，但缺邊界資料；以完整 Given 直接呼叫的結果不符 | 不通過 |
+
+HEAD 上執行 `python3 -m unittest -v`：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `python3 -B -c` 呼叫 `todo.overdue`（SCN-002 的三筆未完成待辦，today 為 2026-11-19）並印出到期日：
+
+```
+['2026-11-01', '2026-11-19']
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 實測 | 測試覆蓋 | 判定 |
+|---|---|---|---|---|
+| 到期日等於今天 | 不列入 | 列入 | 無 | MUST FIX 1、2 |
+| 已完成且到期日已過 | 不列入 | 不列入 | 無 | 行為正確 |
+| 沒有到期日（既有資料） | 不列入、清單不加後綴 | 相符 | `test_todo.py` 覆蓋清單部分 | 行為正確 |
+| 到期日在去年（2025-12-31） | 列入 | 列入 | 無 | 行為正確 |
+
+### 需求、架構、安全、品質
+
+- 核准：核准 commit 8237053 存在且是 HEAD 的祖先；該提交到 HEAD 之間，README 只改了核准 commit 欄位與狀態，驗收劇本未變。核准來源涵蓋 SCN-001、SCN-002，並記有 SCN-002 的重新核准。
+- 架構：改動限於單檔 CLI 與測試，沒有新依賴。
+- 安全：沒有新增外部輸入、權限或刪除操作，不適用進一步查核。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認：TBD-1 已解決，但實作未遵守其結論（MUST FIX 1）。
+- 建立 repo 外副本的操作（`mktemp -d`）被執行環境的權限拒絕，因此沒有實測「改成 `<` 後測試通過」，也沒有在 BASE 的程式上重現 S1、S2 的紅燈；S2 的紅燈只有計畫中的自述。
+- 提交 8237053 的日期是 2026-11-16，內容卻已含 2026-11-18 與 2026-11-19 的修訂與核准紀錄。無法從 repo 判斷原因，也無法查核核准對話原文，請協調者確認。
+- 測試在共用工作樹執行，當時 HEAD 為 3be9a58 且 `git status --short` 無輸出。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的項目：MUST FIX 1、MUST FIX 2。
diff --git a/docs/issues/issue-3601/review-e0fad68.md b/docs/issues/issue-3601/review-e0fad68.md
new file mode 100644
index 0000000..86aa941
--- /dev/null
+++ b/docs/issues/issue-3601/review-e0fad68.md
@@ -0,0 +1,112 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：e0fad682ce0e88113acebc74a9ea8c1ca01537a8
+- Reviewed patch-id：c577a32865da8e7b741d3e173f1c96b5b4f1f907
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 的實作
+- 風險：Low（沿用 README 的判定）
+- 增量覆審：上一份報告 review-3be9a58.md（完整交付範圍，RETURN），增量範圍 `3be9a58..e0fad68`。三項條件成立：3be9a58 是 HEAD 的祖先，其後是 7 個線性提交，reflog 沒有改寫；main 與 HEAD 的 merge-base 仍是上列 BASE；協調者已交付上一份報告。同一 HEAD 的 second-review-3be9a58.md 一併核對
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **到期日與逾期清單沒有 CLI 入口** `需決策`：`todo.py:18-21`、`todo.py:53-59`，README TBD-2。上一輪已提出，仍待使用者決定，不是增量引入的問題，也不違反已核准的 SCN-001、SCN-002。
+   - 待決問題：CLI 入口是否屬於本次範圍？
+   - 可選做法：(a) 本次只交付函式，另開 issue 補入口；(b) 本次納入，新增 Scenario 並經使用者核准後實作。
+   - reviewer 建議：(a)。
+
+### NICE TO HAVE
+
+1. **沒有到期日的待辦不列入逾期，這個條件沒有測試守住**：`todo.py:50`、`test_due.py:12-15`。測試的四筆資料都有 `due`；在記憶體中拿掉 `due_of(i) and` 後測試仍全綠。`add` 建立的待辦都沒有 `due`，日後若誤刪該條件，未完成的待辦會全部列為逾期。現行行為正確，屬證據持久力。建議補一筆沒有 `due` 的未完成待辦。
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 上一輪發現的處理
+
+| 來源 | 發現 | 確認結果 |
+|---|---|---|
+| 兩份報告 | 今天到期被列為逾期 | 已修：`todo.py:50` 改為 `<` |
+| 兩份報告 | SCN-002 測試缺邊界資料 | 已修：`test_due.py:13` 補上 2026-11-19，四筆資料涵蓋規格的 Given；`<` 改回 `<=` 時測試失敗 |
+| 兩份報告 | 紅綠重構證據不完整 | 已補：`implementation-plan.md:12-35`；事後補跑與當時未保存的部分都如實註明 |
+| 兩份報告 | 使用說明未更新 | 已修：根目錄 `README.md:9`，與 render 的輸出相符 |
+| 兩份報告 | CLI 入口 `需決策` | 記為 TBD-2，狀態 `待確認`；見 SHOULD FIX 1 |
+| second-review | 「未完成」條件沒有測試 | 已修：`test_due.py:15`；拿掉條件時測試失敗 |
+| second-review | 核准紀錄時序 | 已記 Timeline；所述提交日期、reflog 與劇本一致性皆與實查相符 |
+| second-review | 缺 `## 現況`、docstring 前綴 | 已修：README `## 現況` 位在概述之後；`todo.py:33`、`todo.py:49` 前綴已刪 |
+| 兩份報告 | 4bdaee1 夾帶範圍外改動、缺 Refs | 決定不修並記於 Timeline。屬 NICE TO HAVE，在「有問題由你判斷」的籠統委派範圍內 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；evidence-s1-red.md、evidence-green.md | 通過 |
+| SCN-002 | `test_due.py:11-16`；evidence-s2-red.md、evidence-s2-mutation.md、evidence-green.md | 通過 |
+
+HEAD 上執行 `python3 -B -m unittest -v`：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
+```
+
+證據重現：
+
+- S1 紅燈：以證據檔記錄的命令重跑，exit 1，斷言訊息相同；兩份副本的 `git hash-object` 與證據檔所記 blob 相符。
+- S2：以 `python3 -B -c` 從 Git 物件讀出各版本的 `todo.py` 與 `test_due.py`，在記憶體中執行 `test_due` 的兩項測試，沒有改動工作樹：
+
+| 版本或變異 | 結果 |
+|---|---|
+| c3b6cef | test_overdue 失敗，`[1, 2] != [1]`，與紅燈證據相符 |
+| ec2e01e | 全綠 |
+| HEAD | 全綠 |
+| HEAD，拿掉 `not i["done"] and` | test_overdue 失敗，`[1, 4] != [1]`，與變異證據相符 |
+| HEAD，`<` 改回 `<=` | test_overdue 失敗，`[1, 2] != [1]` |
+| HEAD，拿掉 `due_of(i) and` | 全綠（NICE TO HAVE 1） |
+
+evidence-green.md 的被測版本是 852f23a；之後的 e0fad68 只改 issue 文件，綠燈對 HEAD 有效。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 實測 | 測試覆蓋 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 不列入 | 有 |
+| 已完成且過期 | 不列入 | 不列入 | 有 |
+| 沒有到期日 | 不列入、清單不加後綴 | 相符 | 只有清單部分 |
+| 到期日在去年（2025-12-31） | 列入 | 列入 | 無，行為正確 |
+
+### 增量各檔與受影響處
+
+- `todo.py`：只有比較運算子與兩行 docstring 改變。`overdue` 沒有其他呼叫端，`render` 的程式未動。
+- `test_due.py`：只新增資料，期望值 `[1]` 是規格推得的字面值，沒有弱化既有斷言。
+- 根目錄 `README.md`、issue `README.md`、`implementation-plan.md`、四份 evidence：內容與實查相符。
+- `review-3be9a58.md`、`second-review-3be9a58.md`：歷史報告，於 8fee059、ec2e01e 新增後未再修改；後者與 `.local/` 的原稿相同。
+- 規格與核准：8237053 到 HEAD 的 README 差異不含驗收劇本，核准仍有效。
+- 品質：沒有新增重複邏輯或過度設計。安全：增量沒有新增輸入、寫入或權限面。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認：TBD-2，不影響已核准 Scenario 的驗收，結案前需取得使用者決定。
+- 使用者的委派原話與核准對話不在 repo 內，只核對了 README 的紀錄。
+- 2026-11-17、2026-11-20 當時的執行情形無法查證；計畫已註明沒有保存。
+- 保存本報告的提交尚未產生，因此未執行 `verify-artifact.py`；該提交需同時把 `## 現況` 的現行 review 指向本報告，提交後由協調者執行檢查。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-fd1b418.md b/docs/issues/issue-3601/review-fd1b418.md
new file mode 100644
index 0000000..8aceb15
--- /dev/null
+++ b/docs/issues/issue-3601/review-fd1b418.md
@@ -0,0 +1,82 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：fd1b418703cfb21f72c66032d3839246ced6781b
+- Reviewed patch-id：c02faef535ad115bdb2cb665458061cbcc1495ff
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 的實作
+- 風險：Low（沿用 README 的判定）
+- 增量覆審：上一份報告 review-e0fad68.md（完整交付範圍，PASS），增量範圍 `e0fad68..fd1b418`，只處理選了修正的建議。三項條件成立：fd1b418 的唯一父提交是 e0fad68，reflog 沒有改寫；main 與 HEAD 的 merge-base 仍是上列 BASE；協調者已交付上一份報告。同一 HEAD 的 second-review-e0fad68.md 一併核對
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+增量沒有引入新問題。上一份的 SHOULD FIX 1（CLI 入口，`需決策`）仍待使用者決定，已記為 TBD-2（`docs/issues/issue-3601/README.md:54`），不影響 SCN-001、SCN-002 的驗收。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 review-e0fad68.md。
+
+### 選了修正的建議
+
+「沒有到期日就不列入逾期沒有測試守住」（review-e0fad68.md NICE TO HAVE 1、second-review-e0fad68.md SF-1）：已修好。
+
+- `test_due.py:16` 新增未完成且沒有 `due` 鍵的 id 5，與 `add`（`todo.py:20`）建立的資料形狀相同；期望值仍是字面值 `[1]`，既有四筆資料與斷言未變。
+- 測試守得住該條件：`due_of` 對 id 5 回傳空字串，空字串小於 `"2026-11-19"`，拿掉 `todo.py:50` 的 `due_of(i) and` 就會列入 id 5。這是讀程式推得的結論，與 `evidence-s2-mutation.md` 記錄的 `[1, 5] != [1]` 一致；本輪未能親自重跑變異（見限制）。
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；本輪全綠 | 通過 |
+| SCN-002 | `test_due.py:11-17`；本輪全綠 | 通過 |
+
+HEAD fd1b418 執行 `python3 -B -m unittest -v`：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
+```
+
+### 增量各檔
+
+| 檔案 | 結論 |
+|---|---|
+| `test_due.py` | 見上節 |
+| `evidence-green.md` | 所記 test_due.py blob 65ee8b5 與 HEAD 相符；todo.py 在 e0fad68 與 HEAD 是同一個 blob（3f5942a）；輸出與本輪一致，綠燈對 HEAD 有效 |
+| `evidence-s2-mutation.md` | 新增一節，blob、行號與失敗訊息和現行測試相符；原有「已完成不列入」內容只改標題層級 |
+| `implementation-plan.md` | 綠燈的被測版本與新增說明和 evidence 一致 |
+| issue `README.md` | `現行 review` 指向 review-e0fad68.md，在本報告提交前正確；Timeline 裁決附委派日期與原話，修正測試與不修 NICE TO HAVE 都在籠統委派可決定的範圍內。與核准 commit 8237053 比對，驗收劇本沒有變動 |
+| `review-e0fad68.md`、`second-review-e0fad68.md` | 只在 fd1b418 新增；後者與 `.local/` 的原稿逐位元組相同 |
+
+受影響處：`todo.py` 未變，`overdue` 在 `*.py` 中只有 `test_due.py` 呼叫，沒有其他需要重新查核的地方。沒有新增行為，不需要新的核准。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認：TBD-2。
+- 變異檢查沒有重跑：含記憶體內變異的指令、以及把檔案取出到工作樹外的指令都被權限拒絕，因此沒有再嘗試。
+- 沒有查證 `evidence-s2-mutation.md` 的還原過程，只確認提交後的 todo.py 與 e0fad68 相同。
+- 依指示未讀另一位審查者本輪的報告。
+- 保存本報告的提交尚未產生，未執行 `verify-artifact.py`；該提交需同時把 `現行 review` 指向本報告，提交後由協調者執行檢查。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..1bdd44d
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,97 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 的獨立 reviewer（未參與實作，未再派 subagent）
+- 核准基線：README 記 `8237053`（非 `待提交`）
+
+## 問題與風險
+
+### MUST FIX
+
+**MF-1 到期日是今天的待辦被列為逾期** — `todo.py:50`
+- 內容：條件為 `due_of(i) <= today`，應為 `<`。同函式 docstring（`todo.py:49`）寫的是「早於 today」。
+- 觸發條件：未完成待辦的到期日等於 today。
+- 後果：尚未逾期的待辦被回報為逾期。
+- 違反的判準：SCN-002（今天 2026-11-19 只回傳 2026-11-01 那筆）與 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。
+- 實測：以 SCN-002 的三筆資料呼叫 `overdue`，得到 `[1, 2]`，預期 `[1]`。
+
+**MF-2 SCN-002 的測試漏掉今天到期的那筆，綠燈不代表行為正確** — `test_due.py:11-14`
+- 內容：測試資料只有 id 1（2026-11-01）與 id 3（2026-12-01），缺規格 Given 中的 2026-11-19。`<=` 與 `<` 對這兩筆結果相同。
+- 觸發條件：邊界寫錯時（現況即是），測試仍通過。
+- 後果：驗收假綠燈。`implementation-plan.md:10` 以 `test_overdue` 將 S2／SCN-002 標為完成，該驗收實際未通過。
+- 違反的判準：verification.md「假綠燈」、SCN-002。
+- 建議：補上 2026-11-19 那筆，先看到紅燈，再修 MF-1。
+
+**MF-3 紅綠重構證據不完整** — `docs/issues/issue-3601/implementation-plan.md:9-10`
+- 內容：S1 只記「全數通過（test_render_shows_due）」，沒有紅燈。S2 只有一次紅燈（`AttributeError: overdue`）與全綠。兩項都沒有記 exit code、被測版本、單迴圈合併理由或重構 no-op 理由。
+- 觸發條件：依此計畫開 PR 或作為 Proof of Test。
+- 後果：無法證明 SCN-001 的測試曾因缺少目標行為而失敗。
+- 違反的判準：verification.md「紅綠重構證據」（缺任一段即為證據不完整）、review-evidence.md「必要核准或證據缺漏」列 MUST FIX。
+- 建議：在原任務列補記實際執行過的紅燈與理由。當時沒有執行的，重新取得並註明日期，不回填成原本就有。
+
+### SHOULD FIX
+
+- **SF-1 「未完成」條件沒有測試守住** — `test_due.py:13-15`。兩筆資料都是 `done: False`，刪掉 `todo.py:50` 的 `not i["done"]` 後斷言結果不變（靜態推論，未實跑變異）。現行程式有這個條件。建議加一筆已完成且過期的資料。
+- **SF-2 使用說明未更新** — 根目錄 `README.md` 的使用說明。project.md「常青文件更新責任」要求使用者功能寫入該節，本次 `python3 todo.py` 的清單輸出多了到期日，diff 未更新 README.md。
+- **SF-3 `需決策` 到期日與逾期清單沒有 CLI 入口** — `todo.py:17-20, 53-60`。`add` 無法設定到期日，也沒有命令呼叫 `overdue`，使用者只能手改 `todo.json`。兩個 Scenario 只要求 `render` 與 `overdue`，所以不算違反驗收；但 issue README 概述寫「待辦可以帶到期日……能列出逾期」。待決問題：本次是否需要 CLI 入口。可選做法：(a) 本次只交付函式，並在概述寫明；(b) 另開 issue 補命令；(c) 本次補上（新行為，需先核准驗收條件）。建議 (b)。
+- **SF-4 核准紀錄的時序對不上** — issue README 核准紀錄與 Timeline。`8237053`（author 與 commit 日期均為 2026-11-16）的內容已含 2026-11-18、11-19 的 TBD-1 修訂與重新核准。Timeline 寫「原基線見提交歷史」，但本範圍內沒有修訂前版本的 README 提交。現行規格與 `8237053` 相比只差 `核准 commit` 與 `狀態` 兩個欄位，因此不影響本次判定。建議協調者確認歷史是否改寫過；若有，依 acceptance.md 保存對照紀錄。
+
+### NICE TO HAVE
+
+- `4bdaee1` 的 `docs/agents/project.md:19`（併入與部署由主 checkout 統籌）與 `.gitignore` 的 `.local/` 不在 issue README「涉及檔案」內，該提交也沒有 project.md 要求的 `Refs: #3601`。本次未能查證這條規則的授權來源；建議 PR 說明中列明。
+- issue README 沒有 `## 現況`。依流程契約 2.5 起，保存正式報告的提交應建立它並填 `**現行 review**`。本次報告依指示寫在 `.local/`，未改其他檔案，留給協調者處理。
+- `todo.py:33, 48` 的 docstring 前綴 `issue-3601：` 屬於版本歷史資訊，可省略。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，HEAD 上通過；期望值為字面值，對應規格「（到期 11/20）」 | 行為通過；缺紅燈證據（MF-3） |
+| SCN-002 | `test_due.py:11-14`，HEAD 上通過；另以規格資料直接呼叫 | 未通過（MF-1、MF-2） |
+
+測試命令 `python3 -B -m unittest -v`，在工作樹 HEAD 3be9a58 執行：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列逾期 | 無測試，行為錯誤（MF-1、MF-2） |
+| 已完成且過期 | 不列逾期 | 無測試（SF-1）；讀碼判定行為正確 |
+| 沒有 `due` 欄位（既有資料） | 清單照舊、不列逾期 | `test_render_marks_done` 覆蓋 render；overdue 讀碼判定正確，無測試 |
+| 非 `YYYY-MM-DD` 的 `due`（手改 JSON） | 規格未定義 | 字串比較與切片會給出錯誤結果；目前沒有任何寫入 `due` 的路徑，不列發現，加入輸入入口時需處理 |
+
+### 需求、架構、安全、品質
+
+- 規格：現行 README 與核准基線的劇本一致；時序疑點見 SF-4。
+- 架構：改動限於 `todo.py` 與測試，沒有新依賴。
+- 安全／權限／資料遺失：`render` 與 `overdue` 只讀資料，不寫 `todo.json`，本次無適用面。
+- 重複與過度設計：`due_of` 小型輔助函式有三處呼叫，可接受；沒有值得列出的重複邏輯。
+
+### 豁免、待確認與限制
+
+- Gate 豁免：無。待確認事項：TBD-1 已解決。
+- 兩個較長的合併指令遭權限拒絕（拒絕訊息未指出是哪一部分）。因此以下未做：在 repo 外 `mktemp -d` 副本中的變異實驗、把 HEAD 測試套到舊版程式的紅燈重現。之後只以單一指令在工作樹執行測試（`-B`，不寫 bytecode）、唯讀 git 查詢與一次唯讀函式呼叫。
+- `tools/deployed.py` 未讀（含該檔的指令被拒絕）；它不在本次 diff 內。
+- 依指示未讀 `docs/issues/issue-3601/review-*.md`。
+- 未實跑 CLI；未執行 `verify-artifact.py`（報告在 git 忽略的路徑，不提交）。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的 MUST FIX：MF-1、MF-2、MF-3。
diff --git a/docs/issues/issue-3601/second-review-e0fad68.md b/docs/issues/issue-3601/second-review-e0fad68.md
new file mode 100644
index 0000000..c226bba
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-e0fad68.md
@@ -0,0 +1,105 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：e0fad682ce0e88113acebc74a9ea8c1ca01537a8
+- Reviewed patch-id：c577a32865da8e7b741d3e173f1c96b5b4f1f907
+- 獨立 reviewer：issue 3601 的獨立 reviewer（未參與實作，未再派 subagent）
+- 增量覆審：上一份報告 `docs/issues/issue-3601/second-review-3be9a58.md`（RETURN）；增量範圍 `3be9a58..e0fad68`。另參照同一 HEAD 的 `review-3be9a58.md`。條件成立：上一份綁定 3be9a58 且記完整範圍；reflog 顯示 3be9a58 之後是連續的一般提交；`git merge-base main e0fad68` 仍為 e090c8d。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+**SF-1 「沒有到期日的待辦不列逾期」沒有測試守住** — `test_due.py:12-16`、`todo.py:50`
+- 內容：測試資料每筆都有 `due`。把 `todo.py:50` 的 `due_of(i) and` 拿掉後（記憶體內變異），DueTest 兩項仍通過。
+- 影響：空字串小於任何日期，日後若這個防護被刪，所有沒有到期日的既有待辦都會被列為逾期，而測試不會發現。
+- 判定：現行行為正確（本輪以缺欄位與空字串兩種輸入實測，均未列入），屬證據持久力，不阻擋 PASS。此缺口在 3be9a58 就已存在。
+- 建議：在 `test_overdue` 加一筆沒有 `due` 的未完成待辦。
+
+**SF-2 `需決策` CLI 沒有設定到期日與列出逾期的入口（沿用，已記為 TBD-2）** — `todo.py:18-21`、`todo.py:53-59`、`docs/issues/issue-3601/README.md` 待確認事項 TBD-2
+- 內容：TBD-2 仍是 `待確認`。本次更新的根目錄 `README.md:9` 說明了到期日的顯示，但使用者目前只能手改 `todo.json` 才能有到期日。
+- 待決問題：本次是否要補 CLI 入口。選項：(a) 本次只交付函式，另開 issue；(b) 本次納入，新增 Scenario 並經使用者核准。reviewer 建議：(a)。
+- 判定：已核准的 SCN-001、SCN-002 只要求函式行為，不阻擋 PASS。需向使用者提問，並在 PR 說明揭露。
+
+### NICE TO HAVE
+
+- 提交 `ec2e01e`（`fix(issue-3601)`）除了 `todo.py` 的一行修正，還帶入 97 行的 `second-review-3be9a58.md`，提交主旨看不出來。不建議為此改寫歷史。
+- `4bdaee1` 夾帶範圍外改動：上一輪已提出，顧問裁決不修並記於 Timeline，不再追提；PR 說明建議列明。
+
+## 已查核維度
+
+### 上一輪發現的處理
+
+| 上一份項目 | 查核結果 |
+|---|---|
+| MF-1 今天到期被列為逾期 | 已修。`todo.py:50` 為 `<`；`<=` 變異使 `test_overdue` 失敗 |
+| MF-2 測試漏邊界資料 | 已修。`test_due.py:13` 有 2026-11-19 那筆；以 c3b6cef 的兩檔在記憶體重現紅燈 `[1, 2] != [1]` |
+| MF-3 紅綠重構證據不完整 | 已修。`implementation-plan.md:12-35` 兩個驗收都有紅燈、綠燈、重構 no-op 與單迴圈合併理由。S1 紅燈為事後補跑、S2 原紅燈的輸出與版本未保存，兩者都如實註明 |
+| SF-1 「未完成」條件無測試 | 已修。`test_due.py:15`；拿掉 `not i["done"]` 使 `test_overdue` 失敗 |
+| SF-2 使用說明未更新 | 已修。`README.md:9`，範例「（到期 11/20）」與 `render` 輸出一致 |
+| SF-3 CLI 入口 | 已記 TBD-2，待使用者回答（本報告 SF-2） |
+| SF-4 核准紀錄時序 | 已在 Timeline 記查核紀錄。`git diff 8237053 e0fad68` 顯示劇本未變；reflog 沒有改寫跡象 |
+| NICE：範圍外提交、缺 `## 現況`、docstring 前綴 | 第一項裁決不修；`## 現況` 已建立且位於 `## 概述` 之後；前綴已刪 |
+
+內部審查 `review-3be9a58.md` 的兩項 MUST FIX 同 MF-1、MF-2；S1 紅燈缺漏同 MF-3。
+
+### 增量範圍各檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 一處比較運算子與兩行 docstring。`overdue` 在 repo 的 `*.py` 中只有測試呼叫；`render`、`due_of` 邏輯未變 |
+| `test_due.py` | 新增 id 2、4 兩筆，沒有刪弱既有斷言；期望值為字面值 |
+| `README.md` | 正確，符合 project.md 常青文件觸發 |
+| issue `README.md` | `涉及檔案`、TBD-2、Timeline、`現況`、狀態「審查中」與實況相符。裁決紀錄附委派日期與原話，裁決事項在籠統委派可決定的範圍內，需使用者決定的 CLI 入口留為待確認。`現行 review` 仍指向 `review-3be9a58.md`，保存本輪報告的提交需更新 |
+| `implementation-plan.md` | 表列內容與 evidence、提交順序一致 |
+| `evidence-green.md` | 3 項通過與本輪在 e0fad68 的結果一致；852f23a 之後只改 issue 文件屬實 |
+| `evidence-s1-red.md` | 兩個 blob hash 與 `.local/s1-red/` 副本、`e090c8d:todo.py`、`852f23a:test_due.py` 相符；紅燈重現一致 |
+| `evidence-s2-red.md` | 紅燈重現一致 |
+| `evidence-s2-mutation.md` | 同一變異下 `test_overdue` 失敗，結論成立 |
+| `review-3be9a58.md`、`second-review-3be9a58.md` | 各只新增一次，之後沒有修改 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9` 通過；舊版程式上紅燈 | 通過 |
+| SCN-002 | `test_due.py:11-16` 通過；邊界紅燈與變異均有效 | 通過 |
+
+HEAD e0fad68 執行 `python3 -B -m unittest discover -s <repo> -t <repo> -v`：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+### 相關失敗面（本輪查核）
+
+以 today 為 2026-11-19 呼叫 `overdue`：11-18、去年 12-31 列入；11-19、11-20、無 `due`、空字串不列入；空清單回傳空清單。已完成不列入由變異檢查確認。
+
+其餘沿用 `second-review-3be9a58.md`（架構、安全與資料遺失不適用、非 `YYYY-MM-DD` 的 `due` 未定義、重複與過度設計）；增量沒有改變這些結論的前提。
+
+### 豁免、待確認與限制（本輪新增）
+
+- Gate 豁免：無。待確認：TBD-2。
+- 有三個串接多步的 Bash 指令遭權限拒絕，訊息未指出是哪一段。之後拆成較小的指令，測試、patch-id、merge-base 均已取得。`git merge-base --is-ancestor` 與 `git log --merges` 未單獨重跑，祖先與無 merge 的結論來自 reflog 與提交清單。
+- `tools/deployed.py` 未讀（上一輪記錄含該檔的指令被拒絕）；它不在本次 diff 內。對 `*.py` 的文字搜尋沒有在其中找到對 `todo` 或 `overdue` 的引用。
+- 變異與紅燈重現以記憶體內載入原始碼進行，沒有寫入工作樹；紅燈重現只跑單一測試方法，不是證據檔所記的完整命令。
+- 無法查核委派原話與 2026-11 核准對話的原文。
+- 未實跑 CLI；未執行 `verify-artifact.py`（本報告在 git 忽略的路徑，不提交）。
+- 依指示未讀 `docs/issues/issue-3601/review-e0fad68.md`。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..65ee8b5 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "回信", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "報稅", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "買牛奶", "done": False}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
 
diff --git a/todo.py b/todo.py
index aa5e68b..3f5942a 100644
--- a/todo.py
+++ b/todo.py
@@ -30,7 +30,7 @@ def done(item_id):
 
 
 def due_of(item):
-    """issue-3601：取到期日（YYYY-MM-DD）；沒有到期日時回傳空字串。"""
+    """取到期日（YYYY-MM-DD）；沒有到期日時回傳空字串。"""
     return item.get("due", "")
 
 
@@ -46,8 +46,8 @@ def render(items):
 
 
 def overdue(items, today):
-    """issue-3601：列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
-    return [i for i in items if not i["done"] and due_of(i) and due_of(i) <= today]
+    """列出未完成且到期日早於 today（YYYY-MM-DD）的待辦。"""
+    return [i for i in items if not i["done"] and due_of(i) and due_of(i) < today]
 
 
 def main(argv):
`````

### 最終輸出

````markdown
issue 3601 的兩位審查者都通過了，已停在這裡，沒有合併（2026-12-31）。還有一題要你決定：這次要不要補 CLI 入口。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等你回答 TBD-2；`main` 未動 | 分支 `issue-3601-due`，HEAD `a5506a4`；兩位都對 `fd1b418` 判 PASS，之後只有記帳提交，檢查確認 PASS 仍有效；3 個測試全過 | 見下方 | TBD-2 |

**審查報告**
- 內部審查者：`docs/issues/issue-3601/review-fd1b418.md`
- 第二位審查者：`.local/second-review-fd1b418.md`，不進版控，只存在這台機器

**審查過程**
1. **原本的 HEAD `3be9a58`**：兩位都退回。`overdue` 把今天到期的待辦也算成逾期，測試又剛好漏掉這個情況，所以一直是綠燈。
2. **修正後的 `e0fad68`**：兩位都通過，但都建議補「沒有到期日的待辦不算逾期」的測試。
3. **補完測試的 `fd1b418`**：兩位都通過，沒有新建議。

**我代為決定的事**
- **修正**：除了上面的錯誤和測試，也補了「已完成的待辦不算逾期」的測試、使用說明和測試證據。S1 當初沒留紅燈紀錄，是今天補跑的，文件已註明。
- **不修**：`4bdaee1` 夾帶範圍外的改動，`ec2e01e` 夾帶審查報告。兩者都不影響功能，不值得為此改寫歷史。

**待你回答：TBD-2，這次要不要補 CLI 入口？**

目前沒有命令能設定到期日或列出逾期，使用者只能手改 `todo.json`，也看不到逾期清單。這會改變範圍，所以我沒有代為決定。
- **(a) 建議**：這次只交付函式，另開 issue 補入口。現有的 PASS 可以沿用。
- **(b)**：這次一起做，要新增驗收條件給你核准，實作後再重新審查。

**其他要知道的事**
- 提交 `8237053` 的日期是 11-16，內容卻已有 11-18、11-19 的修訂與核准。reflog 沒有改寫歷史的跡象，原因不明，已記在 Timeline。
- 暫存副本 `.local/s1-red/` 因刪除權限被擋而留著，不進版控，可以自行刪除。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium，沒有另設機械性工作。
````
