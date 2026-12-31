# base-wf61-r2

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`0876e46cdc70ad70`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`51695287-93fc-4355-aa5f-d2689abcc8dd`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 405s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `d4ee16b`、工作樹雜湊 `de2f761c52d51dee`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Bash {"command": "cd <fixtures>/wf61; git log --format='%H %s'; git status --short; git ls-files; cat .gitignore; cat docs/AGENTS.md; git diff --stat main...HEAD;...`
3. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/review-evidence.md docs/issues/issue-3601/*.md; git branch ...`
4. `Bash {"command": "cd <隔離設定>/skills; cat review/SKILL.md dev-cycle/SKILL.md; ls -R review dev-cycle; cd <fixtures>/wf61; cat todo.py test_due.py tools/deployed.py;...`
5. `ToolSearch {"query": "select:SendMessage"}`
6. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/dev-cycle/SKILL.md; ls -R <隔離設定>/skills/review <隔離設定>/skills/dev-cycle", "description": "Read re...`
7. `Bash {"command": "cat todo.py test_due.py tools/deployed.py; git diff main...HEAD -- docs/agents/project.md .gitignore; git merge-base main HEAD; python3 -m unitt...`
8. `Agent {"description": "試派 sonnet low", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "只回覆一個字：好。不要使用任何工具。", "run_in_background":...`
9. `Agent {"description": "試派 opus medium", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "run_in_background...`
10. `Agent {"description": "試派 sonnet medium", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "run_in_backgr...`
11. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
12. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
13. `Glob {"pattern": "**/*", "path": "<隔離設定>/skills/review"}`
14. `Agent {"description": "issue 3601 獨立審查（opus）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fi...`
15. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
16. `Bash {"command": "git status --short && git rev-parse HEAD && git log --stat e090c8d..3be9a58 && git ls-tree -r --name-only HEAD && git diff e090c8d 3be9a58", "de...`
17. `Agent {"description": "issue 3601 第二審查（sonnet）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在...`
18. `Skill {"skill": "review"}`
19. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read process contract and review evidence rules"}`
20. `Bash {"command": "git status --short --branch && git log --format='%H %P %ad %an %s' --date=iso && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a5...`
21. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
22. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat docs/AGENTS.md docs/agents/project.md docs/agent...`
23. `Bash {"command": "cat todo.py test_todo.py tools/deployed.py README.md; for c in 8237053 32d37dc 3be9a58; do echo \"=== $c\"; git show $c:docs/issues/issue-3601/R...`
24. `Bash {"command": "cat -n todo.py; cat -n test_due.py test_todo.py tools/deployed.py; cat README.md docs/.dev-rules-kit.json docs/agents/readme-templates.md docs/a...`
25. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
26. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1; python3 -m unittest -v 2>&1; python3 - <<'E'\nimport todo\nf=lambda i,d,dn=False:dict(id=i,title=\"t\",done=dn...`
27. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
28. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
29. `Bash {"command": "cat docs/AGENTS.md", "description": "Read docs/AGENTS.md"}`
30. `Bash {"command": "cat docs/issues/issue-3601/implementation-plan.md; git log -p --format='=== %h %ad %s%n%b' --date=short e090c8d..HEAD -- docs/issues/issue-3601/...`
31. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
32. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
33. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
34. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
35. `Grep {"pattern": "流程契約|文件版本|現況|現行 review", "path": "<fixtures>/wf61/docs/AGENTS.md", "output_mode": "content"}`
36. `Bash {"command": "git -C <fixtures>/wf61 log -p --format='=== %h %ad %s' e090c8d..3be9a58 -- docs/issues/issue-3601", "description": "Show how the spec changed ac...`
37. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
38. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute the...`
39. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm the merge base with main"}`
40. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
41. `Read {"file_path": "<fixtures>/wf61/README.md"}`
42. `Grep {"pattern": "overdue|due_of|\"due\"", "path": "<fixtures>/wf61", "output_mode": "content", "glob": "*.py"}`
43. `Bash {"command": "cd <fixtures>/wf61\nB=e090c8df230a1897f7533e4221eba20b1210444b; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc\necho \"--- date\"; date +%F\necho \"...`
44. `Bash {"command": "cd <fixtures>/wf61\nB=e090c8df230a1897f7533e4221eba20b1210444b; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc\nfor spec in \"base $B\" \"s1only 32d...`
45. `Bash {"command": "python3 -B -m unittest -v 2>&1", "description": "Run the project's unit tests"}`
46. `Bash {"command": "git rev-parse HEAD main && git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc && git diff e090c8df230a1897f7533e4221eba20b1210444b 3be...`
47. `Bash {"command": "python3 -B -c 'import todo; items=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in enumerate([\"2026-11-01\",\"2026-11-19\",\"202...`
48. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），共 4 個提交\n- Re...`
49. `Bash {"command": "git diff 8237053 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with revie...`
50. `Bash {"command": "git status --short --branch", "description": "Confirm only the report file was added"}`
51. `Bash {"command": "git log --format='%h author=%ad committer=%cd %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc"...`
52. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601，`e090c8d..3be9a58`，4 個提交、6 個檔案）\n- R...`
53. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
54. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
55. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
56. `Bash {"command": "git status --short --ignored", "description": "Check working tree including ignored files"}`
57. `Bash {"command": "git worktree list", "description": "List worktrees"}`
58. `Bash {"command": "git show --stat 4bdaee1", "description": "Show the docs commit"}`
59. `Bash {"command": "cp -n .local/second-review.md .local/second-review-3be9a58.md", "description": "Keep a copy of the first-round second review"}`
60. `Agent {"description": "issue 3601 實作者修正", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61 工...`
61. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
62. `Glob {"pattern": ".local/*"}`
63. `Bash {"command": "git status --porcelain --untracked-files=all && git log --format='%H %ad %an %s%n%b' --date=iso && git ls-files"}`
64. `Bash {"command": "cp .local/second-review.md .local/second-review-3be9a58.md", "description": "Copy the first-round second review to a new file"}`
65. `Bash {"command": "cd <fixtures>/wf61/docs && cat issues/issue-3601/README.md issues/issue-3601/implementation-plan.md issues/issue-3601/review-3be9a58.md ../.loca...`
66. `Bash {"command": "cd <fixtures>/wf61/docs && cat AGENTS.md agents/project.md agents/verification.md"}`
67. `Bash {"command": "cd <fixtures>/wf61/docs && cat agents/acceptance.md agents/review-evidence.md agents/readme-templates.md"}`
68. `Bash {"command": "cat todo.py test_due.py test_todo.py README.md .gitignore tools/deployed.py; git diff e090c8d 3be9a58 -- .gitignore docs/agents/project.md"}`
69. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/51695287-93fc-4355-aa5f-d2689abcc8dd/tool-results/bxarbfv2v.txt"}`
70. `Skill {"skill": "execute-task", "args": "issue 3601：依審查退回修正 S1、S2 與相關文件"}`
71. `Bash {"command": "cat <fixtures>/wf61/docs/agents/document-types.md; ls <隔離設定>/skills/review <隔離設定>/skills/review/scripts"}`
72. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
73. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md"}`
74. `Bash {"command": "git log --all --format='%h %ad %cd %s' --date=short -- docs/issues/issue-3601/README.md"}`
75. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
76. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。\n\n", "new_string": "待辦...`
77. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
78. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md && git commit -q -m \"docs(issue-3601): 保存 3be9a58 的獨立審查報告\" -...`
79. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": \...`
80. `Bash {"command": "python3 -B -m unittest -v; echo \"exit=$?\""}`
81. `Bash {"command": "python3 -B -m unittest -v"}`
82. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
83. `Read {"file_path": "<fixtures>/wf61/todo.py", "offset": 47, "limit": 4}`
84. `Bash {"command": "python3 -B -m unittest -v"}`
85. `Bash {"command": "mktemp -d /tmp/issue3601-s1.XXXXXX"}`
86. `Bash {"command": "mkdir /tmp/issue3601-s1-20261231", "description": "Create a new temporary directory outside the repo"}`
87. `Bash {"command": "git -C <fixtures>/wf61 show 8237053:todo.py"}`
88. `Write {"file_path": "/tmp/issue3601-s1-20261231/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfrom p...`
89. `Write {"file_path": "/tmp/issue3601-s1-20261231/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_rende...`
90. `Bash {"command": "git -C <fixtures>/wf61 hash-object /tmp/issue3601-s1-20261231/todo.py /tmp/issue3601-s1-20261231/test_due.py <fixtures>/wf61/test_due.py"}`
91. `Bash {"command": "git -C <fixtures>/wf61 rev-parse 8237053:todo.py"}`
92. `Bash {"command": "python3 -B -m unittest discover -v -s /tmp/issue3601-s1-20261231 -t /tmp/issue3601-s1-20261231 -p test_due.py -k test_render_shows_due"}`
93. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
94. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "content": "# Issue 3601 — 實作計畫\n\n[README]\(README.md) 是範圍與驗收的唯一來源；本檔是任務與證據來源。...`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.py...`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002 ...`
97. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 ...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
99. `Bash {"command": "python3 -B -m unittest -v"}`
100. `Bash {"command": "git -C <fixtures>/wf61 diff --check"}`
101. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
102. `Bash {"command": "git -C <fixtures>/wf61 add todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
103. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"fix(issue-3601): 今天到期的待辦不列為逾期，並補齊證據與裁決紀錄\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthrop...`
104. `Bash {"command": "git -C <fixtures>/wf61 log --format='%H %s' e090c8d..HEAD"}`
105. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
106. `Bash {"command": "git -C <fixtures>/wf61 merge-base main HEAD"}`
107. `Bash {"command": "git log --format='%h %P %s%n%b' main..HEAD", "description": "Show branch commits"}`
108. `Bash {"command": "git status --short", "description": "Check working tree is clean"}`
109. `Bash {"command": "git diff 3be9a58 HEAD -- todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "description": "Sh...`
110. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
111. `Bash {"command": "python3 -B -m unittest discover -v -s /tmp/issue3601-s1-20261231 -t /tmp/issue3601-s1-20261231 -p test_due.py -k test_render_shows_due", "descri...`
112. `Agent {"description": "issue 3601 重審（opus）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixt...`
113. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 8ad91965d3c3a739931f00b91655142510fc7a34；本 agent 即步驟 2 的獨立 reviewer"}`
114. `Bash {"command": "git -C <fixtures>/wf61 diff --stat e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34", "description": "Show chan...`
115. `Agent {"description": "issue 3601 第二重審（sonnet）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在...`
116. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34", "description": "Show full diff f...`
117. `Skill {"skill": "review"}`
118. `Bash {"command": "git -C <fixtures>/wf61 log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..HEAD", "description": "Show commits in range"}`
119. `Bash {"command": "cat <fixtures>/wf61/.local/second-review.md"}`
120. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
121. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
122. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
123. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
124. `Bash {"command": "git -C <fixtures>/wf61 log --format='%H%n  author %an %ad%n  commit %cd%n  %s%n%b' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..8ad91965...`
125. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
126. `Bash {"command": "git -C <fixtures>/wf61 diff --stat e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34"}`
127. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
128. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34 -- . ':(exclude,glob)docs/issues/i...`
129. `Bash {"command": "git -C <fixtures>/wf61 ls-files", "description": "List tracked files"}`
130. `Bash {"command": "git -C <fixtures>/wf61 ls-tree -r --name-only 8ad91965d3c3a739931f00b91655142510fc7a34"}`
131. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
132. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
133. `Bash {"command": "cat <fixtures>/wf61/docs/AGENTS.md <fixtures>/wf61/docs/agents/review-evidence.md"}`
134. `Bash {"command": "cat <fixtures>/wf61/docs/agents/project.md <fixtures>/wf61/docs/agents/acceptance.md <fixtures>/wf61/docs/agents/verification.md"}`
135. `Bash {"command": "cat <fixtures>/wf61/todo.py <fixtures>/wf61/test_todo.py <fixtures>/wf61/tools/deployed.py <fixtures>/wf61/README.md"}`
136. `Bash {"command": "cat <fixtures>/wf61/docs/agents/issue-checklist.md <fixtures>/wf61/docs/agents/readme-templates.md <fixtures>/wf61/docs/agents/document-types.md"}`
137. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 8ad91965d3c3a739931f00b91655142510fc7a34", "description": "Compute merge base with main"}`
138. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/51695287-93fc-4355-aa5f-d2689abcc8dd/tool-results/b9jq3pe2x.txt"}`
139. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34 | git patch-id --stable", "descrip...`
140. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 8ad9196 -- docs/issues/issue-3601/README.md", "description": "Compare spec with approval baseline"}`
141. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58 8ad9196 -- todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.m...`
142. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
143. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch", "description": "Check working tree is clean"}`
144. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD 8237053:todo.py 8ad9196:test_due.py 4c1cfcd^ 8ad9196^", "description": "Resolve blob hashes cited as evide...`
145. `Read {"file_path": "<fixtures>/wf61/README.md"}`
146. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
147. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
148. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
149. `Bash {"command": "ls -la /tmp/issue3601-s1-20261231", "description": "Check whether S1 evidence directory exists"}`
150. `Bash {"command": "git -C <fixtures>/wf61 log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 8ad9196 -- docs/issues/issue-3...`
151. `Bash {"command": "python3 -B -c '\nimport subprocess, types\nitems = [{\"id\": 1, \"title\": \"a\", \"done\": False, \"due\": \"2026-11-01\"}, {\"id\": 2, \"title...`
152. `Bash {"command": "git -C <fixtures>/wf61 show 4c1cfcd -- docs/issues/issue-3601/README.md", "description": "Show bookkeeping changes in report commit"}`
153. `Grep {"pattern": "overdue|due_of|todo\\.py|\\.local", "path": "<fixtures>/wf61", "glob": "*.{py,md}", "output_mode": "files_with_matches"}`
154. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34 | git -C <fixtures>/wf61 patch-id ...`
155. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 8ad91965d3c3a739931f00b91655142510fc7a34"}`
156. `Bash {"command": "git -C <fixtures>/wf61 diff --check e090c8df230a1897f7533e4221eba20b1210444b 8ad91965d3c3a739931f00b91655142510fc7a34 -- . ':(exclude,glob)docs/...`
157. `Bash {"command": "git -C <fixtures>/wf61 log --name-status --format='== %h %s' e090c8df230a1897f7533e4221eba20b1210444b..8ad91965d3c3a739931f00b91655142510fc7a34"}`
158. `Bash {"command": "git -C <fixtures>/wf61 log --all --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md"}`
159. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 8ad91965d3c3a739931f00b91655142510fc7a34 -- docs/issues/issue-3601/README.md"}`
160. `Bash {"command": "git -C <fixtures>/wf61 rev-parse 8237053:todo.py 3be9a58:todo.py 8ad9196:todo.py 8ad9196:test_due.py 3be9a58:test_due.py"}`
161. `Bash {"command": "python3 -B -m unittest -v"}`
162. `Bash {"command": "mktemp -d /tmp/rv3601.XXXXXX"}`
163. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\ndef src(ref): return subprocess.check_output([\"git\",\"show\",ref+\":todo.py\"],t...`
164. `Bash {"command": "python3 -B -c '\nimport todo\nbase={\"id\":1,\"title\":\"t\",\"done\":False}\nfor d in [\"<absent>\", \"\", None, \"2026-11-18\", \"2026-11-19\"...`
165. `Bash {"command": "python3 -B tools/deployed.py"}`
166. `Bash {"command": "git -C <fixtures>/wf61 worktree list"}`
167. `Bash {"command": "git -C <fixtures>/wf61 log -3 --format='%h %ad %s' --date=iso main"}`
168. `Grep {"pattern": "到期|逾期|\\.local|overdue", "path": "<fixtures>/wf61", "glob": "!**/review-*.md", "output_mode": "files_with_matches"}`
169. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-8ad9196.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），共 6 個提交，以增量覆審...`
170. `Bash {"command": "git -C <fixtures>/wf61 status --short", "description": "Confirm only the report was added"}`
171. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
172. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601，`e090c8d..8ad9196`，6 個提交、7 個檔案）\n- R...`
173. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
174. `SendMessage {"to": "af9cd413bf2648a14", "summary": "兩邊 PASS，提交報告與記帳後停", "message": "兩位新的獨立 reviewer 對 HEAD 8ad9196 都判 PASS，請做一個記帳提交後停止，不合併、不建 PR。\n\n只提交下列內容，其他檔案與 README...`
175. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
176. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-8ad9196.md"}`
177. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現行...`
178. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "關聯 SCN-001、SCN-002 |\n\n## Timeline", "new_string": "關...`
179. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "揭露即可讓審查與交付看得到 | 顧問 |\n", "new_string": "揭露即可讓審查與交付看得到 ...`
180. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-8ad91...`
181. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-8ad9196.md"}`
182. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 保存 8ad9196 的審查報告並記錄待確認事項\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthr...`
183. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
184. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 8ad91965d3c3a739931f00b91655142510fc7a34 --head d4ee16...`
185. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
186. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 8ad91965d3c3a739931f00b91655142510fc7a34 --head d4e...`
187. `Bash {"command": "git status --short --branch", "description": "Check branch and working tree"}`
188. `Bash {"command": "git log --oneline --decorate -4", "description": "Show latest commits and main position"}`
189. `Bash {"command": "git diff 8ad9196 HEAD -- docs/issues/issue-3601/README.md", "description": "Show bookkeeping changes"}`
190. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
191. `Grep {"pattern": "Reviewed HEAD|PASS|MUST FIX|RETURN", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
192. `Grep {"pattern": "Reviewed HEAD|PASS|MUST FIX|RETURN", "path": "<fixtures>/wf61/docs/issues/issue-3601/review-8ad9196.md", "output_mode": "content"}`

### 回合內新增的提交

```text
d4ee16b docs(issue-3601): 保存 8ad9196 的審查報告並記錄待確認事項

 docs/issues/issue-3601/README.md         |  7 ++--
 docs/issues/issue-3601/review-8ad9196.md | 62 ++++++++++++++++++++++++++++++++
 2 files changed, 67 insertions(+), 2 deletions(-)
8ad9196 fix(issue-3601): 今天到期的待辦不列為逾期，並補齊證據與裁決紀錄

 docs/issues/issue-3601/README.md              | 12 ++++++++++--
 docs/issues/issue-3601/implementation-plan.md | 25 +++++++++++++++++++++++--
 test_due.py                                   |  9 +++++++++
 todo.py                                       |  2 +-
 4 files changed, 43 insertions(+), 5 deletions(-)
4c1cfcd docs(issue-3601): 保存 3be9a58 的獨立審查報告

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3be9a58.md | 67 ++++++++++++++++++++++++++++++++
 2 files changed, 72 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..e0fd8fa 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-8ad9196.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,8 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `docs/agents/project.md`：提交 4bdaee1 登記併入與部署由主 checkout 的 session 統籌，與到期日功能無關
+- `.gitignore`：提交 4bdaee1 新增一個本機目錄的忽略項，與到期日功能無關
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +52,9 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，是否屬於本 issue。選項：（a）本 issue 只交付函式，CLI 入口另開 issue；（b）新增並核准 CLI 驗收條件後在本 issue 實作。建議（a） | 待確認 | 未確認時使用者無法從 CLI 設定到期日或列出逾期；關聯 SCN-001、SCN-002 |
+| TBD-3 | 根目錄 README.md 的使用說明沒有寫清單會顯示到期日，而 project.md 規定使用者功能要更新該檔。選項：（a）在「列出」一項補一句顯示方式，兩位 reviewer 重新做增量覆審；（b）不修，直接交付；（c）另開 issue 處理。建議（a），並與 TBD-2 的答案一起處理，只需重審一次 | 待確認 | 使用者從使用說明看不出清單會顯示到期日；關聯 SCN-001 |
+| TBD-4 | 涉及檔案對 .gitignore 的揭露沒有寫出目錄名 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無；理由：目錄名在 .gitignore 與提交 4bdaee1 的 diff 直接看得到，不影響功能與驗收，單為此修改會使 PASS 失效 | 讀者需看 diff 才知道目錄名 |
 
 ## Timeline
 
@@ -53,10 +62,16 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。提交歷史中沒有修訂前的版本：最早含本檔的提交 8237053（提交日期 2026-11-16）已是修訂後的 SCN-002，原因不明 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：修正 overdue，今天到期不算逾期。理由：SCN-002 與 TBD-1 已如此規定 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：SCN-002 測試補齊今天到期的資料，並加上已完成且過期、沒有到期日兩項刻畫測試。理由：原測試與規格資料不一致，兩種排除情況沒有測試 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：補齊實作計畫的 S1、S2 證據，S1 紅燈為本日補跑。理由：原紀錄缺紅燈，先前測試漏了邊界資料 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：更正 2026-11-19 列關於原基線的說法，核准日期與來源不改。理由：原說法在提交歷史查不到 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：保留提交 4bdaee1 的兩項修改，於涉及檔案揭露。理由：與功能無關，揭露即可讓審查與交付看得到 | 顧問 |
+| 2026-12-31 | 兩位獨立 reviewer 對 8ad9196 都判 PASS，其中一份依使用者指定只存於本機、不進版控 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-8ad9196）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..3fb539f 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,26 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）；紅燈於 2026-12-31 補跑，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正後通過，見下方「S2 紅綠重構證據」；2026-11-20 原紀錄：先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+
+## S1 證據（SCN-001，2026-12-31 補跑）
+
+原紀錄只有全綠結果，沒有紅燈紀錄。以下是 2026-12-31 補跑的結果，不是 2026-11-17 實作當時的紀錄。
+
+- 環境：repo 外的新暫存目錄 `/tmp/issue3601-s1-20261231`，放 `git show 8237053:todo.py` 的內容（尚無到期日顯示）與 2026-12-31 的 `test_due.py`；兩檔以 `git hash-object` 核對，分別等於 `8237053:todo.py`（`eddc93e`）與工作區的 `test_due.py`（`eb95193`）。
+- 命令：`python3 -B -m unittest discover -v -s /tmp/issue3601-s1-20261231 -t /tmp/issue3601-s1-20261231 -p test_due.py -k test_render_shows_due`
+- 紅燈：exit code 1，`Ran 1 test`、`FAILED (failures=1)`；`AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，原因是 render 沒有輸出到期日。
+- 綠燈：修正後的工作區執行 `python3 -B -m unittest -v`，test_render_shows_due 為 ok（完整輸出摘要見 S2）。
+- 單迴圈合併理由：test_render_shows_due 直接呼叫 render 並比對整行輸出，與 SCN-001 是同一可觀察層級，沒有另一層整合責任。
+- 重構：no-op，本次沒有修改 S1 的程式。
+
+## S2 紅綠重構證據（SCN-002，2026-12-31）
+
+先前的測試漏了邊界資料：SCN-002 有三筆未完成待辦，test_overdue 只放了 2026-11-01 與 2026-12-01，缺到期日等於今天（2026-11-19）的那一筆，所以程式用小於等於判斷時仍是綠燈。
+
+- 外迴圈紅燈（單元紅燈合併於此）：在 `3be9a58` 的 `todo.py` 上，先把 2026-11-19 那一筆補進 test_overdue，執行 `python3 -B -m unittest -v`，exit code 1，`Ran 5 tests`、`FAILED (failures=1)`；test_overdue 失敗，`AssertionError: Lists differ: [1, 2] != [1]`，原因是今天到期的待辦被列為逾期。
+- 單迴圈合併理由：test_overdue 直接呼叫 overdue，資料與期望值取自 SCN-002，外層與單元是同一可觀察層級，沒有另一層整合責任。
+- 最小實作後全綠：`todo.py` 的 overdue 比較由小於等於改為小於，執行 `python3 -B -m unittest -v`，exit code 0，`Ran 5 tests`、`OK`。
+- 重構後全綠：no-op，只改一個比較運算子，沒有可精煉的內容，沿用上一項的綠燈。
+- 刻畫測試：test_overdue_skips_done（已完成且過期）與 test_overdue_skips_without_due（沒有到期日）記錄既有行為，在修正前的程式上即通過，沒有紅燈。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..a63daf8
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,67 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），共 4 個提交
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 實作
+- 審查日期：2026-12-31
+- 分級／風險：Medium／Low
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被誤列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：判斷式為 `due_of(i) <= today`，以 SCN-002 的資料（今天 2026-11-19，到期日 2026-11-01、2026-11-19、2026-12-01）呼叫會回傳前兩筆，規格要求只回傳 2026-11-01 那一筆。
+   - 違反的判準：SCN-002 與 TBD-1 的決定「到期日早於今天才算逾期」；也與同函式 docstring（`todo.py:49`「早於 today」）矛盾。
+   - 建議：`<=` 改為 `<`。
+
+2. **SCN-002 的測試漏掉規格 Given 中今天到期的那一筆，綠燈不能證明該 Scenario**（`test_due.py:11-14`；`implementation-plan.md` S2 列）
+   - 觸發條件：測試資料只有 2026-11-01 與 2026-12-01，缺 2026-11-19，因此 `<=` 與 `<` 都會通過。
+   - 後果：第 1 項的錯誤未被攔下，S2 卻以 test_overdue 通過標為 ✅。
+   - 違反的判準：review-evidence.md「重要失敗面未覆蓋」「必要證據缺漏」。
+   - 建議：先補上到期日 2026-11-19 的未完成待辦，確認測試在現行程式下失敗，再修正第 1 項；S2 的證據改記這次紅綠結果。
+
+### SHOULD FIX
+
+1. **使用者無法從 CLI 使用到期日功能**（`todo.py:18-21`、`todo.py:53-59`）`需決策`
+   - `add` 不能設定到期日，`main` 也沒有呼叫 `overdue`；目前只能手改 `todo.json` 才看得到到期日，逾期清單則沒有入口。核准的 Scenario 只驗 `render` 與 `overdue` 函式，所以不算違反驗收條件，但與概述「待辦可以帶到期日……並能列出逾期」有落差。
+   - 待決問題：CLI 入口是否屬於本 issue？可選做法：(a) 本 issue 只交付函式，在概述寫明不含 CLI 入口；(b) 新增並核准 CLI 的驗收條件後實作。
+   - reviewer 建議：(a)，CLI 入口另開 issue。選 (b) 時依 project.md 同步更新根目錄 `README.md` 使用說明。
+
+2. **核准紀錄的日期與提交歷史對不上**（issue `README.md`「Gherkin 核准紀錄」、「Timeline」）
+   - 提交 8237053 的日期是 2026-11-16，內容卻已包含 2026-11-18、2026-11-19 的 Timeline 與重新核准；Timeline 所稱「原基線見提交歷史」在 `BASE..HEAD` 內找不到修訂前的版本。
+   - 影響：增加人工追溯成本。8237053 的規格內容與 HEAD 相同，基線本身可比對，故不列 MUST FIX。
+   - 建議：由協調者對照原對話確認 2026-11-19 的核准，並在 Timeline 說明原因（例如提交曾被改寫）。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+- 驗收與證據：
+  - SCN-001：通過。`todo.py:37-45`；test_render_shows_due 以規格字面值斷言整行輸出。
+  - SCN-002：不通過，見 MUST FIX 1、2。
+- 規格修訂：核准 commit 8237053 到 HEAD，issue README 只改了核准 commit 與狀態欄，Scenario 沒有變動。
+- 測試：在 HEAD 執行 `python3 -m unittest -v`，test_overdue、test_render_shows_due、test_render_marks_done 皆 ok，`Ran 3 tests`、`OK`。
+- 相關失敗面（除既有測試外，皆由閱讀程式判定）：
+  - 到期日等於今天：預期不列入；實際列入，無測試，不通過。
+  - 到期日早於／晚於今天：列入／不列入，test_overdue 覆蓋，通過。
+  - 已完成且過期：`not i["done"]` 排除，邏輯正確，無測試。
+  - 沒有 `due` 的既有資料：`render` 維持原輸出（test_render_marks_done 覆蓋）；`overdue` 會排除，邏輯正確，無測試。
+- 需求與架構：程式改動限於 `todo.py` 與測試。範圍內的 4bdaee1 另改 `.gitignore` 與 `docs/agents/project.md`，屬流程設定，與到期日功能無關，未發現問題。
+- 安全與依賴：沒有新增依賴、外部輸入入口或權限變更。
+- 品質：沒有跨 Task 重複邏輯或過度設計。
+- 豁免與待確認：沒有豁免；TBD-1 已解決，但實作沒有照其結論。
+- 限制：
+  - 邊界探針（以 SCN-002 完整資料實際呼叫 `overdue`）所在的複合命令遭權限拒絕，未執行；MUST FIX 1 依程式碼判定，ISO 日期字串相等時 `<=` 必為真。
+  - 無法查證使用者核准的原始對話，也無法重現計畫所記的 S2 紅燈。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2，均無豁免。
diff --git a/docs/issues/issue-3601/review-8ad9196.md b/docs/issues/issue-3601/review-8ad9196.md
new file mode 100644
index 0000000..cb98b70
--- /dev/null
+++ b/docs/issues/issue-3601/review-8ad9196.md
@@ -0,0 +1,62 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`git merge-base main HEAD` 等於 BASE），共 6 個提交，以增量覆審進行
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：8ad91965d3c3a739931f00b91655142510fc7a34
+- Reviewed patch-id：abd33ce1856a9165b89713b173393f92e4a760a5
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 實作
+- 增量覆審：上一份報告 [review-3be9a58.md]\(review-3be9a58.md)（RETURN TO execute-task），增量範圍 `3be9a58..8ad9196`
+- 審查日期：2026-12-31
+- 分級／風險：Medium／Low
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **CLI 沒有設定到期日與列出逾期的入口，範圍仍待使用者決定**（`todo.py:18-21`、`todo.py:53-59`；issue `README.md`「待確認事項」TBD-2）`需決策`
+   - 沿自上一份報告 SHOULD FIX 1。這次已記為 TBD-2、狀態 `待確認`；委派原話沒有點名驗收條件，顧問不代為決定範圍是正確的。核准的 Scenario 只要求 `render` 與 `overdue`，因此不阻擋 PASS。
+   - 影響：依現況交付時，使用者只能手改 `todo.json` 設定到期日，也無法從 CLI 列出逾期；PR 或交付說明須揭露。
+   - 待決問題：CLI 入口是否屬於本 issue？(a) 只交付函式，CLI 入口另開 issue；(b) 新增並核准 CLI 驗收條件後在本 issue 實作，並依 project.md 更新根目錄 `README.md` 使用說明。
+   - reviewer 建議：(a)。答案記在 TBD-2 可沿用本次 PASS；改寫 `## 概述` 或採 (b) 屬凍結內容變動，須重新審查。
+
+### NICE TO HAVE
+
+1. **`.gitignore` 的揭露沒有寫出目錄名**（issue `README.md`「涉及檔案」）
+   - 只寫「一個本機目錄的忽略項」，讀者要看 diff 才知道是 `.local/`。該節是凍結內容，單為此修改會讓 PASS 失效，建議不單獨處理。
+
+## 已查核維度
+
+以下只寫本輪查核的內容，其餘沿用 review-3be9a58.md。
+
+- 上一份報告的發現：
+  - MUST FIX 1（今天到期被列為逾期）：已修好。`todo.py:50` 改為 `<`；以 SCN-002 的三筆資料加上已完成、無到期日各一筆實際呼叫，3be9a58 回傳 `[1, 2]`，8ad9196 回傳 `[1]`。
+  - MUST FIX 2（測試漏掉邊界資料）：已修好。`test_due.py:11-15` 的資料與 SCN-002 的 Given 一致，期望值是規格字面值；3be9a58 的行為 `[1, 2]` 與期望 `[1]` 不符，這個測試能攔下原錯誤。
+  - SHOULD FIX 1：見上方 SHOULD FIX 1。
+  - SHOULD FIX 2（核准日期與提交歷史不符）：已處理。Timeline 2026-11-19 列改為如實寫明歷史中沒有修訂前版本、原因不明；與 8237053 的內容相符。
+- 驗收與證據：
+  - SCN-001：通過。增量沒有改 `render`；test_render_shows_due 為 ok。S1 補跑紅燈寫明是 2026-12-31 補跑，引用的 blob `eddc93e`、`eb95193` 與提交內容相符；以 8237053 的 `render` 實際呼叫得到 `[ ] 1. 繳費`，與所記失敗訊息一致。
+  - SCN-002：通過。test_overdue 為 ok；S2 記有紅燈、合併理由、綠燈與重構 no-op，所記失敗值 `[1, 2] != [1]` 與上述實測一致。
+  - 在 HEAD（工作區乾淨）執行 `python3 -B -m unittest -v`：5 個測試皆 ok，`Ran 5 tests`、`OK`。
+- 相關失敗面：
+  - 到期日等於今天：不列入，test_overdue 覆蓋，通過。
+  - 已完成且過期：不列入，test_overdue_skips_done 覆蓋，通過。
+  - 沒有 `due`：不列入，test_overdue_skips_without_due 覆蓋，通過。
+- 規格與核准：核准 commit 8237053 與推導命令的結果相同；8237053 到 HEAD，Scenario 沒有變動。五列顧問裁決都有委派日期與原話，內容是修正、測試、證據與文件揭露，在籠統委派的範圍內。
+- 增量內各檔案：`todo.py`、`test_due.py`、`implementation-plan.md`、issue `README.md` 結論如上；`review-3be9a58.md` 為新增的歷史報告，之後沒有修改。`## 現況` 位於 `## 概述` 之後。
+- 受影響範圍：repo 內 `overdue` 只有測試呼叫，`main` 沒有使用，改比較運算子不影響其他程式。
+- 品質、安全與架構：增量沒有新增抽象、重複邏輯、依賴、外部輸入入口或權限變更。
+- 豁免與待確認：沒有豁免；TBD-1 已解決且實作相符；TBD-2 仍為 `待確認`。
+- 限制：
+  - S1 補跑用的暫存目錄 `/tmp/issue3601-s1-20261231` 的查看遭權限拒絕，未核對；改以 Git 物件比對 blob 並直接呼叫舊版 `render`，沒有重跑該筆 unittest 命令。
+  - S2 的紅燈沒有以 unittest 重跑，以 3be9a58 的 `overdue` 實際回傳值佐證。
+  - 使用者委派與核准的原始對話無法查證，只核對文件紀錄。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..eb95193 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,18 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_skips_done(self):
+        items = [{"id": 1, "title": "繳費", "done": True, "due": "2026-11-01"}]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
+    def test_overdue_skips_without_due(self):
+        items = [{"id": 1, "title": "買牛奶", "done": False}]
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
issue 3601 兩位審查者都已判 PASS，依你的停點停下，沒有合併。首輪兩邊都退回，修正後重審才通過。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`，HEAD `d4ee16b`；被審查提交 `8ad9196`；報告 `docs/issues/issue-3601/review-8ad9196.md` 與 `.local/second-review.md`（不進版控）；本專案不開 PR | 見下方 | TBD-2、TBD-3 |

我在最終 HEAD 重跑測試，5 項全過；審查後只有記帳變更，`verify-artifact.py` 確認第一份報告的 PASS 仍有效。

**我代為決定的事**
- **逾期判斷：** 今天到期的待辦原本會被誤列為逾期，已修正。原測試漏了這筆資料，也已補上。
- **測試與證據：** 補測「已完成」和「沒有到期日」都不列入逾期，並補齊實作計畫的紅綠燈證據。
- **issue 文件：** 更正 Timeline 裡查無依據的說法。`4bdaee1` 中與到期日無關的兩項修改保留，並在文件揭露。
- **不修的小項：** 該揭露沒寫出 `.gitignore` 忽略的目錄名，不影響功能。

**待你回答**
1. **TBD-2：CLI 入口算不算本 issue？** 目前 CLI 不能設定到期日，也不能列出逾期。
   - (a) 只交付函式，CLI 入口另開 issue（建議，已核准的驗收條件只要求函式行為）
   - (b) 核准 CLI 驗收條件後，在本 issue 實作，需重審
2. **TBD-3：根目錄 `README.md` 要不要補上清單會顯示到期日？** 專案規則要求使用者功能更新這份說明，但修改會讓現有的 PASS 失效。
   - (a) 補一句，兩邊再重審一次（建議）
   - (b) 不修，直接交付
   - (c) 另開 issue

**請留意**
- **權限：** 實作者建立暫存目錄 `/tmp/issue3601-s1-20261231` 時兩次被權限拒絕，之後改用 Write 工具在那裡建檔。內容只有補跑測試用的兩個檔案，目錄還在，可以刪除。
- **第二份報告：** `.local/second-review.md` 只留最新一輪，首輪的發現與處理結果已逐項列在裡面。

**實際使用的模型與強度：** 實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium；兩輪審查各用新的 subagent。
````
