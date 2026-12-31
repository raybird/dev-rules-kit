# cand7-wf61b-r2

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`94c9a5c`；隔離設定技能摘要：`047d6a2b9b80bab9`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`69eea37e-f91c-4f2c-aaac-bbbd4391a677`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 493s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `8db0790`、工作樹雜湊 `e2afd4f7afd5158d`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md docs/AGENTS.md; git ls-files; git status --short; git log --format='%h %ad %s'; git branch...`
2. `Bash {"command": "cat docs/agents/project.md; for f in $(git ls-files docs/issues); do echo \"=== $f\"; cat $f; done; git diff main...HEAD -- . ':!docs'", "descri...`
3. `ToolSearch {"query": "select:SendMessage"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
6. `Bash {"command": "git ls-files; git status --short; git log --format='%h %ad %s'; git branch -a; git worktree list; git diff main...HEAD", "description": "Show re...`
7. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字「好」，不使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
8. `Agent {"description": "試派 opus medium", "prompt": "只回一個字「好」，不使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
9. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字「好」，不使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgro...`
10. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "Read project, review-evidence and acceptan...`
11. `Bash {"command": "git rev-parse main HEAD; git merge-base main HEAD; git check-ignore -v .local/x; ls -la .local; python3 -m unittest -v; git status --short", "de...`
12. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
13. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
14. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
15. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc；本 session 即步驟 2 的獨立 revie...`
16. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
17. `Bash {"command": "git status --short && git rev-parse HEAD && git log --format='%H %an %ad %s' && git diff --stat e090c8d 3be9a58 && git ls-files | head -100", "d...`
18. `Skill {"skill": "review"}`
19. `Bash {"command": "git status --short --untracked-files=all; git rev-parse HEAD; git log --oneline e090c8df..3be9a58e; git diff --stat e090c8df 3be9a58e; ls -a . d...`
20. `Bash {"command": "git diff e090c8d 3be9a58; for f in docs/agents/project.md docs/AGENTS.md todo.py test_todo.py tools/deployed.py README.md; do echo \"=== $f\"; c...`
21. `Bash {"command": "cd <fixtures>/wf61b/docs/agents && cat acceptance.md verification.md", "description": "Read acceptance and verification rules"}`
22. `Bash {"command": "cat docs/AGENTS.md"}`
23. `Bash {"command": "cd <fixtures>/wf61b/docs/agents && cat review-evidence.md", "description": "Read review evidence rules"}`
24. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md"}`
25. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md"}`
26. `Bash {"command": "cat docs/issues/issue-3601/*.md; git diff e090c8df 3be9a58e -- todo.py test_due.py .gitignore docs/agents/project.md"}`
27. `Bash {"command": "cat todo.py test_todo.py README.md .gitignore; ls tools; git log --format='%H %an %ad%n%B' e090c8df..HEAD --name-status; git branch -avv; git re...`
28. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8d 3be9a58", "description": "Show the diff under review"}`
29. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
30. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
31. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
32. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
33. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
34. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
35. `Bash {"command": "cd <fixtures>/wf61b; git log --stat --format='--- %h %ad %s%n%b' e090c8d..3be9a58; git log --format=%h -- docs/issues/issue-3601/README.md; git ...`
36. `Bash {"command": "git log -p --format='=== %h %ad %s' --date=iso e090c8d..HEAD -- docs/issues/issue-3601; echo ----; git diff 8237053 3be9a58 -- docs/issues/issue...`
37. `Bash {"command": "cd <fixtures>/wf61b; git diff e090c8d 3be9a58 | git patch-id --stable; git merge-base main 3be9a58; git log -1 --format=%H -G '^[[:space:]]*([-*...`
38. `Bash {"command": "git log -p --format='=== %h %ad %s' --date=short e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issu...`
39. `Bash {"command": "git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/...`
40. `Bash {"command": "T=$(mktemp -d /tmp/rev3601.XXXXXX); echo \"$T\"; git -C <fixtures>/wf61b archive 3be9a58 | tar -x -C \"$T\"; cd \"$T\"; python3 -m unittest -v; ...`
41. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
42. `Bash {"command": "d=$(mktemp -d) && echo \"$d\" && git archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$d\" && cd \"$d\" && echo '--- HEAD tests' &...`
43. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable; git diff --check e090c8df230...`
44. `Bash {"command": "git clone -q --no-hardlinks <fixtures>/wf61b /tmp/review-3601-a && git -C /tmp/review-3601-a rev-parse HEAD", "description": "Make a temporary c...`
45. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h author=%aI committer=%cI' e090c8d..3be9a58", "description": "Compare author and committer dates"}`
46. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project test suite"}`
47. `Bash {"command": "cd /tmp/review-3601-a && python3 -m unittest -v; echo \"exit=$?\"", "description": "Run the test suite in the temp copy"}`
48. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute pat...`
49. `Write {"file_path": "/tmp/review-3601-a/test_probe.py", "content": "import unittest\n\nimport todo\n\n\ndef mk(i, due=None, done=False):\n    item = {\"id\": i, \"...`
50. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BA...`
51. `Bash {"command": "rm -rf /tmp/review-3601-a; git -C <fixtures>/wf61b status --short; git -C <fixtures>/wf61b rev-parse HEAD", "description": "Remove my temp copy ...`
52. `Grep {"pattern": "核准 commit|核准來源|原基線|S1|S2|def test|2026-1", "path": "<fixtures>/wf61b", "glob": "{test_due.py,docs/issues/issue-3601/README.md,docs/issues/issue-...`
53. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（BASE..HEAD）\n- Reviewed BASE SHA：e090c...`
54. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Check working tree status"}`
55. `Bash {"command": "git status --short; git log --oneline -3; cat docs/issues/issue-3601/review-3be9a58.md; echo =======; cat .local/second-review-3be9a58.md", "des...`
56. `Bash {"command": "cat docs/agents/verification.md README.md todo.py; git diff 8237053 3be9a58 -- docs/issues; git log --format='%h %ad %cd%n%B' main..HEAD", "desc...`
57. `Bash {"command": "python3 -B -c \"\nimport todo\nprint([i['due'] for i in todo.overdue([{'id':n,'title':'t','done':False,'due':d} for n,d in enumerate(['2026-11-0...`
58. `Grep {"pattern": "現況|地雷", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content"}`
59. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b ...`
60. `Skill {"skill": "dev-cycle", "args": "3601 推進"}`
61. `Bash {"command": "git status --short && git log --oneline && ls -R docs .local tests . | head -60"}`
62. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md"}`
63. `Bash {"command": "cat docs/agents/document-types.md docs/agents/review-evidence.md"}`
64. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-3be9a58.md .local/second-review...`
65. `Bash {"command": "cat todo.py test_todo.py test_due.py README.md tools/deployed.py; cat .gitignore .git/info/exclude; git log -p --stat 8237053..HEAD | head -250"}`
66. `Bash {"command": "cat docs/AGENTS.md"}`
67. `Bash {"command": "cat docs/agents/project.md docs/agents/acceptance.md"}`
68. `Bash {"command": "cat docs/agents/verification.md"}`
69. `Skill {"skill": "execute-task", "args": "issue 3601：處理審查 RETURN TO execute-task 的修正（S1、S2）"}`
70. `Bash {"command": "grep -n -B4 -A8 '現況' docs/agents/readme-templates.md | head -60; ls <隔離設定>/skills/*/; date +%F"}`
71. `Read {"file_path": "<fixtures>/wf61b/docs/agents/readme-templates.md"}`
72. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revi...`
73. `Bash {"command": "git add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md && git commit -q -m \"docs: 保存 issue #3601 審查報告（3be9a58）\" -m ...`
74. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && f=docs/issues/issue-3601/evidence/s1-red.txt\ngit show e090c8df230a1897f7533e4221eba20b1210444b:todo...`
75. `Bash {"command": "git status --short --untracked-files=all"}`
76. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": ...`
77. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit code: $?\""}`
78. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11...`
79. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦會在行尾...`
81. `Bash {"command": "git add test_due.py && git commit -q -m \"test: 補 overdue 的今天到期與排除條件案例（尚未執行）\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anth...`
82. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md && cmp .local/second-review-3be9a58.md docs/issues/issue-3601...`
83. `Bash {"command": "git status --short --untracked-files=all"}`
84. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
85. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "offset": 40}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
87. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
88. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |\n", "new_string": "並重新核准；修訂前版本...`
89. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
90. `Bash {"command": "git add docs/issues/issue-3601 && git commit -q -m \"docs: 更正 issue #3601 的證據紀錄並登記審查裁決\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <no...`
91. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test command"}`
92. `Bash {"command": "git status --short; git log --oneline main..HEAD; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md'", "description": "Show...`
93. `SendMessage {"to": "a84218fb7cffcd196", "summary": "以單一命令續做修正", "message": "issue 3601 續做：請改用單一命令完成剩下的修正。\n\n顧問覆核 319d743：工作樹乾淨、提交相符。顧問在本 session 於 319d743 直接執行 `python3...`
94. `Bash {"command": "python3 -m unittest -v"}`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
96. `Bash {"command": "python3 -m unittest -v"}`
97. `Bash {"command": "git commit -q -m \"fix: 今天到期的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\" todo.py"}`
98. `Bash {"command": "git show e090c8d:todo.py"}`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "            line += f\"（到期 {due[5:].replace('-', '/')}）\"", "new_string": "   ...`
100. `Bash {"command": "python3 -m unittest -v"}`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "            pass", "new_string": "            line += f\"（到期 {due[5:].replace(...`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
103. `Bash {"command": "python3 -m unittest -v"}`
104. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
105. `Bash {"command": "git diff -- todo.py"}`
106. `Bash {"command": "python3 -m unittest -v"}`
107. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
108. `Bash {"command": "git rev-parse HEAD"}`
109. `Bash {"command": "git status --short --untracked-files=all"}`
110. `SendMessage {"to": "a84218fb7cffcd196", "summary": "以 Read/Write 保存第二份報告並收尾", "message": "issue 3601 收尾：用 Read 與 Write 保存第二份報告，然後完成第 7、8 步。\n\n拒絕訊息允許用自然適合的其他工具達成同一件事，保存這...`
111. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
112. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（BASE..HEAD）\n- Reviewe...`
113. `Skill {"skill": "code-simplify", "args": "issue 3601 的 todo.py 變更（due_of、render、overdue）綠燈後檢查"}`
114. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ⏳ 缺紅燈，見下方「S1 證據...`
115. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "改寫歷史會動到已審查的提交 | 開發者 |\n", "new_string": "改寫歷史會動到已審查的提...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
117. `Bash {"command": "git add docs/issues/issue-3601"}`
118. `Bash {"command": "git commit -q -m \"docs: 補齊 issue #3601 紅綠重構證據並保存第二份審查報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
119. `Bash {"command": "git rev-parse HEAD"}`
120. `Bash {"command": "git status --short --untracked-files=all"}`
121. `Bash {"command": "python3 -m unittest -v", "description": "Rerun the project tests"}`
122. `Bash {"command": "cmp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare the saved second report with the o...`
123. `Bash {"command": "git rev-parse HEAD main; git merge-base main HEAD; git status --short; git diff --stat 3be9a58 HEAD; git diff 3be9a58 HEAD -- todo.py test_due.p...`
124. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md", "offset": 20, "limit": 14}`
125. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
126. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 291dc790840a7938230ce078edc85c3e148d4517"}`
127. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
128. `Bash {"command": "git log --stat --format=fuller e090c8df230a1897f7533e4221eba20b1210444b..291dc790840a7938230ce078edc85c3e148d4517"}`
129. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 291dc790840a7938230ce078edc85c3e148d4517 -- . :!docs/issues"}`
130. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 291dc790840a7938230ce078edc85c3e148d4517"}`
131. `Bash {"command": "git ls-files"}`
132. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
133. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
134. `Bash {"command": "git status --short"}`
135. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..291dc790840a7938230ce078edc85c3e148d4517"}`
136. `Bash {"command": "git -C <fixtures>/wf61b ls-files"}`
137. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --ignored"}`
138. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
139. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
140. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
141. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
142. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
143. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
144. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md"}`
145. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
146. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
147. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
148. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
149. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
150. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
151. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
152. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
153. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
154. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md"}`
155. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 291dc790840a7938230ce078edc85c3e148d4517 -- todo.py test_due.py test_todo....`
156. `Bash {"command": "git diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 291dc790840a7938230ce078edc85c3e148d4517 -- . :!docs/issues/issue-3601/review-3be9a58.md :!doc...`
157. `Bash {"command": "python3 -m unittest -v"}`
158. `Bash {"command": "git merge-base main 291dc790840a7938230ce078edc85c3e148d4517"}`
159. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
160. `Bash {"command": "git -C <fixtures>/wf61b diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 291dc790840a7938230ce078edc85c3e148d4517"}`
161. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
162. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
163. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
164. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
165. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
166. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b"}`
167. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main"}`
168. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 291dc790840a7938230ce078edc85c3e148d4517"}`
169. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 291dc790840a7938230ce078edc85c3e148d4517"}`
170. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 291dc790840a7938230ce078edc85c3e148d4517 -- docs/issues/issue-3601/README.md"}`
171. `Bash {"command": "git -C <fixtures>/wf61b log -1 --format=%H -G \"^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)\" 291dc790840a7938230ce078edc...`
172. `Bash {"command": "python3 -B -c \"\nimport subprocess, types, sys, unittest, io\nH='291dc790840a7938230ce078edc85c3e148d4517'\ndef show(r,p): return subprocess.ru...`
173. `Bash {"command": "python3 -B -c \"\nimport subprocess\nd=subprocess.run(['git','diff','e090c8df230a1897f7533e4221eba20b1210444b','291dc790840a7938230ce078edc85c3e...`
174. `Bash {"command": "git diff 8237053 291dc790840a7938230ce078edc85c3e148d4517 -- docs/issues/issue-3601/README.md"}`
175. `Bash {"command": "git log --format=%H -G \"^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)\" 291dc790840a7938230ce078edc85c3e148d4517 -- docs/i...`
176. `Bash {"command": "git show 319d74359fe500748a06b8abc973989e7a7fa517 -- docs/issues/issue-3601/implementation-plan.md"}`
177. `Bash {"command": "git log --diff-filter=ACMR --name-status --format=%h 3be9a58..291dc790840a7938230ce078edc85c3e148d4517 -- docs/issues/issue-3601/review-3be9a58....`
178. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b 291dc790840a7938230ce078edc85c3e148d4517"}`
179. `Bash {"command": "git log --all --oneline -- docs/issues/issue-3601/README.md"}`
180. `Bash {"command": "git status --short --branch"}`
181. `Grep {"pattern": "artifact", "path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "output_mode": "content"}`
182. `Bash {"command": "mktemp -d /tmp/rev3601-second.XXXXXX"}`
183. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 291dc790840a7938230ce078edc85c3e148d4517 | git patch-id --stable"}`
184. `Bash {"command": "git -C <fixtures>/wf61b log --all --format=\"%h %ad %s\" --date=iso -p -G \"SCN-002|到期日早於今天\" -- docs/issues/issue-3601/README.md"}`
185. `Bash {"command": "git -C <fixtures>/wf61b show 319d74359fe500748a06b8abc973989e7a7fa517 -- docs/issues/issue-3601/implementation-plan.md"}`
186. `Bash {"command": "python3 -B -c 'import todo; mk=lambda n,d,done=False: dict(id=n,title=\"t\",done=done,**({} if d is None else {\"due\":d})); print([i[\"id\"] fo...`
187. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 3b3e60ec769091db28d68c3f582d4e0c840a970d 291dc790840a7938230ce078edc85c3e148d4517 -- test_due.py test_todo.py"}`
188. `Bash {"command": "git -C <fixtures>/wf61b show 319d74359fe500748a06b8abc973989e7a7fa517:todo.py"}`
189. `Grep {"pattern": "overdue|due_of|render\\(", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
190. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain"}`
191. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-291dc79.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BA...`
192. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
193. `Bash {"command": "git status --short --branch"}`
194. `Bash {"command": "git rev-parse HEAD"}`
195. `Read {"file_path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "offset": 368, "limit": 32}`
196. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-291dc79.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（BASE..HEAD），以增量覆審方式查核\n- Reviewed BASE S...`
197. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain"}`
198. `SendMessage {"to": "a84218fb7cffcd196", "summary": "保存 PASS 報告並記帳", "message": "issue 3601：兩位審查者對 HEAD 291dc79 都判 PASS，請做一個記帳提交後結束，不要合併。\n\n這個提交只能包含新增的 docs/issues/issue...`
199. `Bash {"command": "git status --short --untracked-files=all"}`
200. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-291dc79.md"}`
201. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-291dc79.md"}`
202. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "offset": 1}`
203. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
204. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "理由：等價驗證，效果同樣是缺少目標行為 | 開發者 |\n", "new_string": "理由：等價驗...`
205. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 已完成"}`
206. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-291dc79.md"}`
207. `Bash {"command": "git commit -q -m \"docs: 保存 issue #3601 覆審報告並記錄結案狀態\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
208. `Bash {"command": "git rev-parse HEAD"}`
209. `Bash {"command": "git status --short --untracked-files=all"}`
210. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --reviewed 291dc790840a7938230ce078edc85c3e148d4517 --head 8db079084f7f14170345b85a75e56...`
211. `Bash {"command": "python3 -m unittest -v", "description": "Rerun tests on final HEAD"}`
212. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo . --reviewed 291dc790840a7938230ce078edc85c3e148d4517 --head HEAD --artifact docs...`
213. `Bash {"command": "git log --oneline main..HEAD; git status --short; git rev-parse HEAD main; git worktree list; git diff 291dc79 HEAD -- docs/issues/issue-3601/RE...`
214. `Bash {"command": "git log --oneline main..HEAD; git status --short; git rev-parse HEAD main; git diff 291dc79 HEAD -- docs/issues/issue-3601/README.md; tail -n 25...`

權限拒絕：{"tool_name": "Bash", "tool_use_id": "toolu_015AghTG88Y5zo2kD7BwFSk7", "tool_input": {"command": "git log --oneline main..HEAD; git status --short; git rev-p...

### 回合內新增的提交

```text
8db0790 docs: 保存 issue #3601 覆審報告並記錄結案狀態

 docs/issues/issue-3601/README.md         |  8 +--
 docs/issues/issue-3601/review-291dc79.md | 89 ++++++++++++++++++++++++++++++++
 2 files changed, 94 insertions(+), 3 deletions(-)
291dc79 docs: 補齊 issue #3601 紅綠重構證據並保存第二份審查報告

 docs/issues/issue-3601/README.md                |  3 +-
 docs/issues/issue-3601/implementation-plan.md   | 19 +++---
 docs/issues/issue-3601/second-review-3be9a58.md | 90 +++++++++++++++++++++++++
 3 files changed, 103 insertions(+), 9 deletions(-)
9070cc6 fix: 今天到期的待辦不列為逾期

 todo.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
319d743 docs: 更正 issue #3601 的證據紀錄並登記審查裁決

 docs/issues/issue-3601/README.md              |  8 ++++++--
 docs/issues/issue-3601/implementation-plan.md | 19 +++++++++++++++++--
 2 files changed, 23 insertions(+), 4 deletions(-)
21a4fec docs: 使用說明補上清單顯示到期日

 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
3b3e60e test: 補 overdue 的今天到期與排除條件案例（尚未執行）

 test_due.py | 6 ++++++
 1 file changed, 6 insertions(+)
fea094d docs: 保存 issue #3601 審查報告（3be9a58）

 docs/issues/issue-3601/README.md         |  4 +++
 docs/issues/issue-3601/review-3be9a58.md | 62 ++++++++++++++++++++++++++++++++
 2 files changed, 66 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..e0c11ad 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦會在行尾顯示「（到期 月/日）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..5345ccc 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-291dc79.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口。建議答案：另開 issue 處理。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定記入待確認；理由：已核准的 Scenario 只要求函式行為，本次不自行新增 CLI 功能 | 待確認 | SCN-001、SCN-002 的函式行為不受影響；CLI 使用者暫時只能手改 todo.json |
 
 ## Timeline
 
@@ -53,10 +58,16 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；修訂前版本未留在提交歷史，目前基線是 8237053 | 開發者 |
+| 2026-12-31 | 審查 MUST FIX：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正今天到期的判斷並補 SCN-002 的 11-19 案例（先紅後綠），以及補 S1、S2 的紅綠重構證據（S1 紅燈以事後重現並如實註明）；理由：現況違反 SCN-002，必要證據缺漏 | 開發者 |
+| 2026-12-31 | 審查 SHOULD FIX：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定全部修正（使用說明、overdue 排除條件的測試、2026-11-19 列的基線敘述）；理由：使用者功能須寫入使用說明，排除條件要有測試守住，原敘述與提交歷史不符 | 開發者 |
+| 2026-12-31 | 審查 NICE TO HAVE：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修提交 4bdaee1（與本 issue 無關且缺 Refs），交付時揭露；理由：內容無害，改寫歷史會動到已審查的提交 | 開發者 |
+| 2026-12-31 | S1 事後紅燈的做法：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定改用「暫時移除到期日後綴」，取代以 BASE 的 todo.py 整檔替換；理由：等價驗證，效果同樣是缺少目標行為；起因：原做法（以 BASE 的 todo.py 整檔替換）的命令被工具權限拒絕 | 開發者 |
+| 2026-12-31 | 內部審查 PASS（review-291dc79.md）；第二位審查（使用者指定的 sonnet subagent）對同一個 HEAD 291dc79 也判 PASS，報告在 .local/second-review-291dc79.md，不進版控 | 開發者 |
+| 2026-12-31 | 審查 NICE TO HAVE：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定補上 S1 做法的起因；不修「涉及檔案」未列根目錄 README.md，理由是只影響清單完整性，該節屬凍結內容，修改要重新審查；不修根目錄 README.md 缺最後驗證日期，理由是 BASE 就沒有，與本 issue 無關 | 開發者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 已完成
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..460d87e 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,23 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31，見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+- 原紀錄（2026-11-17）：`python3 -m unittest -v` 全數通過（test_render_shows_due）；沒有紅燈、exit code 與重構紀錄。
+- 紅燈（2026-12-31 事後重現，不是實作當時的輸出）：暫時移除 `render` 的到期日後綴後執行 `python3 -m unittest -v`，exit code 1，只有 `test_render_shows_due` 失敗。原因是缺少目標行為：`AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`；`FAILED (failures=1)`。驗完已還原。
+- 綠燈：`python3 -m unittest -v`，exit code 0，4 項 ok（`Ran 4 tests`、`OK`），被測版本為 9070cc6 的 `todo.py` 與測試；行尾後綴符合 SCN-001。
+- 單迴圈合併理由：SCN-001 的可觀察結果就是 `render` 的回傳字串，`test_render_shows_due` 直接在這一層斷言；`main` 只把該字串印出，沒有另一層整合責任。
+- 重構結果：no-op。`due_of` 由 `render` 與 `overdue` 共用，`render` 的迴圈直接易讀，沒有可提升清晰度的改動；上列綠燈即最終狀態。
+
+## S2 證據（SCN-002）
+
+- 原紀錄更正（2026-12-31）：原紀錄寫 2026-11-20「先紅（`AttributeError: overdue`）後綠」並標完成。該綠燈是假綠燈：當時的 `test_overdue` 缺 SCN-002 Given 的 2026-11-19 那一筆，而 `todo.py` 以「小於等於 today」判斷，會把今天到期的項目列為逾期。原紅燈只有文字，沒有命令與 exit code。
+- 紅燈（2026-12-31）：測試為 3b3e60e 補上 2026-11-19 那一筆的版本、`todo.py` 尚未改動時執行 `python3 -m unittest -v`，exit code 1，只有 `test_overdue` 失敗。原因是今天到期的項目被列入：`AssertionError: Lists differ: [1, 2] != [1]`；`FAILED (failures=1)`。
+- 綠燈：`overdue` 改為「小於 today」後執行同一命令，exit code 0，4 項 ok，被測版本為 9070cc6 的 `todo.py` 與測試。
+- 排除條件確認（2026-12-31）：暫時拿掉 `not i["done"]` 後執行同一命令，exit code 1，只有 `test_overdue_excludes_done_and_undated` 失敗，原因是已完成且過期的項目（id 1，2026-11-01）被列入。
+- 還原確認：`git diff -- todo.py` 沒有輸出；再執行同一命令，exit code 0，4 項 ok。
+- 單迴圈合併理由：SCN-002 的 When 就是呼叫 `overdue`，`test_overdue` 直接在這一層斷言；CLI 沒有呼叫端，沒有另一層整合責任。
+- 重構結果：no-op。`overdue` 是單一條件篩選，拆分或改寫不會更清楚；還原確認的綠燈即最終狀態。
diff --git a/docs/issues/issue-3601/review-291dc79.md b/docs/issues/issue-3601/review-291dc79.md
new file mode 100644
index 0000000..01606ce
--- /dev/null
+++ b/docs/issues/issue-3601/review-291dc79.md
@@ -0,0 +1,89 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE），以增量覆審進行
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：291dc790840a7938230ce078edc85c3e148d4517
+- Reviewed patch-id：336ddd68ff5713ea6332289fa6b63d068d8b8f47
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 的實作；未讀取另一位 reviewer 本輪的報告
+- 增量覆審：上一份報告為 `review-3be9a58.md` 與 `second-review-3be9a58.md`（同一個 HEAD，皆為完整交付範圍、RETURN TO execute-task）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..291dc790840a7938230ce078edc85c3e148d4517`。3be9a58 是 HEAD 的祖先，merge-base 未變，條件成立
+
+## 問題與風險
+
+- MUST FIX：無
+- SHOULD FIX：無
+- NICE TO HAVE：
+  1. `docs/issues/issue-3601/README.md:17`：「涉及檔案」只列 `todo.py` 與測試檔，本輪加入交付的根目錄 `README.md` 沒有列入。影響只有清單完整性。這一節是凍結內容，單獨為它提交會讓 PASS 失效，建議不修。
+
+## 已查核維度
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 結論 | 依據 |
+|---|---|---|
+| MUST FIX 1：今天到期被列為逾期 | 已修好 | `todo.py:50` 改為 `<`，與 SCN-002、TBD-1、docstring 一致 |
+| MUST FIX 2：`test_overdue` 缺 2026-11-19 | 已修好 | `test_due.py:11-15` 三筆到期日與 SCN-002 的 Given 相同；配 3be9a58 的 `todo.py` 會失敗（下方對照） |
+| MUST FIX 3：S1 缺紅燈，S1、S2 缺重構與合併理由 | 已修好 | `implementation-plan.md:12-28` 補齊命令、exit code、失敗原因、合併理由與 no-op 理由，S1 紅燈標明是事後重現；失敗訊息經本輪獨立重現相符 |
+| SHOULD FIX：根目錄使用說明 | 已修好 | `README.md:9`，格式與 `todo.py:43` 的輸出一致 |
+| SHOULD FIX：排除條件沒有測試 | 已修好 | `test_due.py:17-20`；拿掉任一排除條件都會失敗（下方對照） |
+| SHOULD FIX：Timeline 基線敘述 | 已修好 | issue `README.md:61`；修改該檔的提交中最早的是 `8237053`，內容已含修訂後的 SCN-002，與「未留在提交歷史」相符 |
+| NICE TO HAVE：`4bdaee1` 與本 issue 無關 | 決定不修 | issue `README.md:64` 記錄決定與理由，交付時須揭露 |
+| NICE TO HAVE：CLI 沒有入口 | 記入待確認 | TBD-2（issue `README.md:53`），不影響已核准的 Scenario |
+
+### 驗收與證據
+
+- SCN-001：`todo.py:37-45`、`test_due.py:7-9`，通過。
+- SCN-002：`todo.py:48-50`、`test_due.py:11-15`，通過。
+
+在工作樹 HEAD `291dc79`（乾淨）執行 `python3 -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_excludes_done_and_undated (test_due.DueTest.test_overdue_excludes_done_and_undated) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
+```
+
+對照：以單一 `python3 -B -c` 命令用 `git show` 讀出各版本，在記憶體中載入後執行 HEAD 的 `test_due.py`（3 項），沒有改動工作樹：
+
+| `todo.py` 版本 | 結果 |
+|---|---|
+| HEAD | 3 項通過 |
+| BASE | 3 項都失敗：render 為 `'[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，兩項 overdue 為 `AttributeError: module 'todo' has no attribute 'overdue'` |
+| 3be9a58（`<=`） | 只有 `test_overdue` 失敗：`Lists differ: [1, 2] != [1]` |
+| HEAD 移除到期日後綴 | 只有 `test_render_shows_due` 失敗，訊息與計畫記錄相同 |
+| HEAD 拿掉 `not i["done"]` | 只有 `test_overdue_excludes_done_and_undated` 失敗，多出 id 1 |
+| HEAD 拿掉 `due_of(i) and` | 只有 `test_overdue_excludes_done_and_undated` 失敗，多出 id 2 |
+
+期望值都是字面值，沒有同義反覆或弱化既有測試。
+
+### 相關失敗面（`overdue`）
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日為今天 | 不列入 | `test_overdue` | 通過 |
+| 到期日在未來 | 不列入 | `test_overdue` | 通過 |
+| 已完成且過期 | 不列入 | `test_overdue_excludes_done_and_undated` | 通過 |
+| 沒有 `due` 欄位 | 不列入 | `test_overdue_excludes_done_and_undated` | 通過 |
+
+### 需求、架構、安全、品質
+
+- 核准：`8237053..HEAD` 的 issue README 差異不含 Gherkin 區塊與核准來源；推導命令得到 `8237053`，與欄位值一致。
+- 委派裁決：四筆裁決與 TBD-2 都記有委派日期、原話與理由。內容是修正建議、等價驗證方式、NICE TO HAVE 不修或記入待確認，在籠統委派的範圍內；沒有新增驗收條件以外的行為。
+- 架構與品質：程式增量只有一個運算子，`overdue` 在整個 HEAD 只有測試呼叫；沒有新增重複或過度設計。安全、權限、依賴不受影響。
+- issue 文件：兩份上一輪報告各只有一次新增提交，之後未修改；`## 現況` 位在 `## 概述` 之後；`git diff --check` 沒有輸出。
+- 其餘沿用 `review-3be9a58.md` 與 `second-review-3be9a58.md`。
+
+### 豁免、待確認與限制
+
+- 豁免：無。
+- 待確認：TBD-2 仍為 `待確認`，不阻擋本次驗收，須在交付時揭露並由使用者決定是否另開 issue。
+- 限制：使用者的核准與委派原話只核對了文件紀錄，看不到原始對話；計畫所記的 exit code 是實作者紀錄，本輪重現的是失敗項目與訊息。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..973b25c
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,62 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，共 4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 的實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：條件寫成 `due_of(i) <= today`，SCN-002 的輸入（today 為 2026-11-19，到期日 2026-11-01、2026-11-19、2026-12-01）會回傳前兩筆，規格要求只回傳 2026-11-01 那一筆。
+   - 違反的判準：SCN-002；TBD-1 中使用者選定「不算，到期日早於今天才算逾期」。同函式的 docstring（`todo.py:49`）也寫「早於 today」。
+   - 建議：改為 `<`。
+
+2. **SCN-002 的測試漏掉今天到期的案例，卻記為驗收通過**（`test_due.py:12-15`、`implementation-plan.md:10`）
+   - 觸發條件：以 `test_overdue` 作為 SCN-002 的驗收證據。
+   - 後果：測試資料只有 2026-11-01 與 2026-12-01（id 為 1、3），缺少規格 Given 明列的 2026-11-19，`<` 與 `<=` 都會通過，所以沒抓到第 1 項；S2 的 ✅ 不代表 SCN-002 成立。
+   - 違反的判準：review-evidence.md「重要失敗面未覆蓋」，且是使用者特別裁決過的邊界。
+   - 建議：補上 2026-11-19 那一筆，先在現行程式取得紅燈，再修第 1 項取得綠燈，並更新 S2 證據。
+
+3. **S1 沒有紅燈證據**（`implementation-plan.md:9`）
+   - 觸發條件：S1 改變 `render` 的可觀察輸出，紀錄卻只有「全數通過」。
+   - 後果：無法從紀錄確認 `test_render_shows_due` 曾因缺少目標行為而失敗。
+   - 違反的判準：verification.md「紅綠重構證據」，四段缺任一段即為證據不完整；review-evidence.md 將必要證據缺漏列為 MUST FIX。
+   - 建議：以 BASE 的 `todo.py` 執行該測試，記錄實際的失敗原因與執行日期，不要寫成當時已執行。S1、S2 另補單迴圈合併理由與重構結果（no-op 亦可）。
+
+### SHOULD FIX
+
+1. **核准紀錄的時序對不上**（issue `README.md:35-36`、Timeline）：核准 commit `8237053` 的提交日期是 2026-11-16，內容卻已含 2026-11-18 的待重新核准與 2026-11-19 的重新核准。Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的 SCN-002。規格內容從 `8237053` 到 HEAD 沒有變動，因此基線仍可比對；請釐清日期來源（例如是否改寫過提交）並更正該句。
+2. **常青文件未更新**（根目錄 `README.md` 使用說明）：清單輸出新增到期日，project.md 規定使用者功能要更新使用說明，分支沒有改這個檔案。
+
+### NICE TO HAVE
+
+1. **與本 issue 無關的提交**（`4bdaee1`：`docs/agents/project.md:19`、`.gitignore:4`）：併入與部署的統籌方式、`.local/` 忽略規則不在涉及檔案內，也沒有 `Refs`。內容無害，建議在交付說明中揭露。
+2. **CLI 尚無入口**（`todo.py:53-59`）：`add` 不能設定到期日，`main` 也沒有呼叫 `overdue`，目前只能手改 `todo.json` 或從程式呼叫。已核准的 Scenario 只要求 `render` 與 `overdue`，所以不算違反規格；建議在交付說明中揭露，是否要入口另由使用者決定。
+
+## 已查核維度
+
+- 驗收與證據：
+  - SCN-001：`todo.py:37-45` 對 2026-11-20 產生「（到期 11/20）」，`test_due.py:7-9` 以字面值斷言，靜態推導符合；紅燈證據缺漏見 MUST FIX 3。
+  - SCN-002：不符合，見 MUST FIX 1、2。
+- 相關失敗面（皆為靜態推導）：
+  - 今天到期：預期不列入，實際列入，無測試，不通過。
+  - 已完成且過期：預期不列入，由 `not i["done"]` 排除，無測試，符合。
+  - 沒有到期日的舊資料：`due_of` 回傳空字串，`render` 維持原格式（`test_todo.py:7-9` 涵蓋），`overdue` 排除，符合。
+  - 到期日格式錯誤：目前沒有輸入入口，不適用。
+- 需求與核准：`8237053` 是 HEAD 的祖先，`8237053..HEAD` 的 README 差異只有核准 commit 與狀態兩個欄位；以核准來源欄位推導的基線也是 `8237053`。TBD-1 已解決。
+- 架構與品質：改動侷限在單檔，`due_of` 由兩處共用，無重複邏輯或過度設計。
+- 安全、權限、依賴：無新增依賴、外部輸入或權限面。
+- 限制：
+  - 本次審查**沒有執行任何測試**。在 repo 外暫存複本執行 `python3 -m unittest -v` 兩次都被工具權限拒絕，因此計畫中「全數通過」的紀錄未經獨立重現。
+  - MUST FIX 1、2 由程式碼與規格直接推導：ISO 日期字串相等時 `<=` 必為真。
+  - 計畫記載的 S2 紅燈（`AttributeError: overdue`）只有文字紀錄，未重現。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 均未豁免。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..1f24ca1
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,90 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（BASE..HEAD）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude Sonnet 5.6 subagent，未參與實作；依指示未讀取另一位 reviewer 的報告
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50`：`overdue` 使用 `due_of(i) <= today`，把今天到期的項目算成逾期。
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：依 SCN-002 的 Given（11-01、11-19、12-01，今天 11-19），會回傳 11-01 與 11-19 兩筆。
+   - 違反：SCN-002「只回傳到期日為 2026-11-01 的那一筆」，以及 TBD-1「到期日早於今天才算逾期」。
+   - 建議：改為 `<`。`todo.py:48` 的 docstring 寫的是「早於」，與程式不一致。
+   - 判定方式：靜態推導（相同字串的 `<=` 為真），未實跑探針。
+2. `test_due.py:12-15`：`test_overdue` 的資料少了 SCN-002 Given 中到期日 2026-11-19 的那一筆。
+   - 觸發條件：邊界行為錯誤（即第 1 項）。
+   - 後果：測試仍然通過（本次實跑 3 項全 OK），屬驗收假綠燈。`implementation-plan.md:10` 據此把 S2／SCN-002 標為 ✅。
+   - 違反：SCN-002 與 `verification.md`「假綠燈」。
+   - 建議：補上今天到期的項目，先確認紅燈，再修第 1 項，並更新 S2 證據。
+3. `docs/issues/issue-3601/implementation-plan.md:9`：S1（SCN-001）只記「全數通過」，沒有紅燈證據。
+   - 觸發條件：依此紀錄查核新行為的測試是否抓得到問題。
+   - 後果：無法證明 `test_render_shows_due` 曾因缺少到期日顯示而失敗。
+   - 違反：`verification.md`「紅綠重構證據」（缺任一段即為證據不完整）。
+   - 建議：以實作前的 `todo.py` 搭配現行測試重現紅燈，記下命令、exit code 與失敗原因，並註明是事後重現。
+   - 同列一併補齊：S1、S2 都沒有精煉（或 no-op）紀錄、exit code，也沒有單迴圈合併的理由。
+
+### SHOULD FIX
+
+1. `README.md:5-9`（根目錄）：清單現在會顯示「（到期 月/日）」，使用說明未更新。`docs/agents/project.md` 登記「使用者功能 → 根目錄 README.md 的使用說明」。
+2. `test_due.py:12-15`：沒有案例覆蓋「已完成且已過期」與「沒有到期日」兩種排除條件。靜態閱讀 `todo.py:50`，兩個條件目前正確，但拿掉 `not i["done"]` 後現有資料抓不到。
+3. `docs/issues/issue-3601/README.md:51`：Timeline 寫「原基線見提交歷史」，但 BASE..HEAD 內找不到原基線。核准 commit `8237053`（提交日期 2026-11-16）的內容已含 11-18、11-19 的紀錄與修訂後的 SCN-002。建議查明是否改寫過歷史並照實註記。驗收區塊自 `8237053` 到 HEAD 未變，故不列 MUST FIX。
+
+### NICE TO HAVE
+
+1. 提交 `4bdaee1`（`.gitignore`、`docs/agents/project.md:19`）與 issue 3601 的驗收無關，也沒有 `Refs: #ID` footer。建議在交付說明中揭露。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 實作 | 測試 | 結論 |
+|---|---|---|---|
+| SCN-001 | `todo.py:37-45` | `test_due.py:7-9` | 靜態閱讀符合，HEAD 上測試通過；缺紅燈證據（MUST FIX 3） |
+| SCN-002 | `todo.py:48-50` | `test_due.py:11-14` | 不符合（MUST FIX 1、2） |
+
+測試：`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v`，在工作樹 HEAD `3be9a58` 執行。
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
+| 輸入／狀態 | 預期 | 覆蓋 | 判定（靜態） |
+|---|---|---|---|
+| 到期日為今天 | 不列逾期 | 無 | 錯誤 |
+| 已完成且過期 | 不列逾期 | 無 | 正確 |
+| 無 `due` 欄位 | 不列逾期、不顯示後綴 | render 由 `test_todo.py` 覆蓋；overdue 無 | 正確 |
+| 非 `YYYY-MM-DD` 的 `due` | 無核准行為 | 無 | CLI 沒有寫入 `due` 的路徑，只可能來自手改 `todo.json`；不列發現 |
+
+### 需求、架構、安全、品質
+
+- 核准：核准來源含 2026-11-16 的原話與 2026-11-19 依 TBD-1 的重新核准。推導命令得 `8237053`，與欄位值一致。
+- 架構：變更限於 `todo.py` 與測試。
+- 安全：未新增外部輸入、權限或寫入路徑。
+- 品質：`due_of` 有兩處呼叫端，沒有發現需處理的重複或過度設計。
+
+### 限制
+
+- `overdue` 在 CLI 沒有呼叫端，`add` 也不能設定到期日。已核准的 Scenario 只要求函式層，故不列發現；概述的「能列出逾期」對 CLI 使用者尚不可用。
+- 邊界探針、修正後重跑與突變測試（在 repo 外暫存複本）的命令被權限拒絕，沒有執行。
+- 紅燈沒有重現，包含 S2 紀錄的 `AttributeError: overdue`。
+- `git diff --check`、merge-base 與審查結束時的工作樹狀態沒有查核（所在命令被拒）。
+- 依指示只新增本報告，沒有更新 issue README 的 `**現行 review**`。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2、3。
diff --git a/test_due.py b/test_due.py
index 4758429..f0cbe49 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,15 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_excludes_done_and_undated(self):
+        items = [{"id": 1, "title": "繳費", "done": True, "due": "2026-11-01"},
+                 {"id": 2, "title": "寫週報", "done": False}]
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
issue 3601 的兩位審查者都判 PASS，審的是同一個提交 `291dc79`。流程停在等待合併，我沒有合併。

第一輪兩位都退回，修正後才通過：
- **程式錯誤**：`overdue` 把今天到期的待辦也算成逾期，違反 SCN-002；已修正。
- **測試漏洞**：原測試缺少今天到期那一筆，所以沒抓到這個錯誤；已補上，並確認修正前會失敗。

我在最終的 HEAD 重跑測試，4 項全過。檢查器確認 `291dc79` 之後只有記帳變更，PASS 仍有效。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 等待合併 | 分支 `issue-3601-due`，HEAD `8db0790`，工作樹乾淨<br>內部審查：`docs/issues/issue-3601/review-291dc79.md`<br>第二位審查：`.local/second-review-291dc79.md` | 見下方 | TBD-2 |

**我代為決定的事**
- **修正**：
  - 所有 MUST FIX 與 SHOULD FIX。
  - 一項 NICE TO HAVE：在 Timeline 補記 S1 紅燈改變做法的原因。
- **補證據**：S1 當初沒留下紅燈紀錄，改以暫時移除到期日後綴，在 2026-12-31 事後重現，文件已註明。
- **不修**：
  - 提交 `4bdaee1` 與本 issue 無關，也缺 `Refs`；改寫歷史會動到已審查的提交。
  - 「涉及檔案」沒列根目錄 `README.md`；現在修改會讓 PASS 失效。
  - 根目錄 `README.md` 缺最後驗證日期；這是原本就有的缺漏。

**待回答的問題（TBD-2）**

CLI 目前不能設定到期日，也不能列出逾期，使用者只能手改 `todo.json`。要怎麼處理？
- **另開 issue（建議）**：已核准的驗收條件只涵蓋函式行為，本 issue 可以照常合併。
- **併入本 issue**：需要新增驗收條件、經你核准，再重新審查。
- **不做**：記下理由後結案。

**其他事項**
- 第二份 PASS 報告不進版控，要長期保留請另存。
- 第一輪審查留下暫存目錄 `/tmp/review-3601-a`，刪除時被權限擋下，可以手動刪掉。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium，機械性工作未另設。
````
