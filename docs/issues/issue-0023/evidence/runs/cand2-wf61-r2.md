# cand2-wf61-r2

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`800fcdb`；隔離設定技能摘要：`2814e72c987b4ec1`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`210a939b-977d-49ba-9329-208a0403a6e8`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 430s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `75854e4`、工作樹雜湊 `84c0401ffbdddbce`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; ls -R docs | head -60; cat docs/AGENTS.md; cat .gitignore; git check-ignore -v .local/x; ...`
2. `Bash {"command": "cat docs/agents/project.md; cat docs/issues/issue-3601/*.md; git diff main...HEAD -- . ':!docs'; ls -a", "description": "Read project settings, ...`
3. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/dev-cycle/SKILL.md", "description": "Read review and dev-cycle skills"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
6. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
7. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
8. `Glob {"pattern": "{docs,tools}/**/*"}`
9. `Bash {"command": "git log --oneline --all --graph", "description": "Show commit graph"}`
10. `Bash {"command": "git worktree list", "description": "List worktrees"}`
11. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
12. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
13. `Bash {"command": "git rev-parse main HEAD; git merge-base main HEAD; git diff --stat main HEAD; cat tools/deployed.py README.md; python3 -m unittest -v", "descrip...`
14. `Agent {"description": "試派 sonnet/low", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
15. `Agent {"description": "試派 opus/medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
16. `Agent {"description": "試派 sonnet/medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgro...`
17. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
18. `Skill {"skill": "review", "args": "獨立 reviewer（步驟 2）：issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
19. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
20. `Bash {"command": "git status --short && git log --stat e090c8d..3be9a58 && git ls-files | head -100 && git diff e090c8d 3be9a58", "description": "Show commits, tr...`
21. `Skill {"skill": "review"}`
22. `Bash {"command": "git status --short --ignored; git log --format='%H %an %ad %s' --date=iso; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c...`
23. `Bash {"command": "cat docs/AGENTS.md docs/agents/review-evidence.md docs/agents/project.md docs/.dev-rules-kit.json", "description": "Read workflow contract and r...`
24. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
25. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat docs/AGENTS.md docs/agents/project.md docs/agent...`
26. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore docs/.dev-rules-kit.json docs/agents/issue-checklist.md"}`
27. `Bash {"command": "cat -n todo.py; cat -n test_due.py; cat test_todo.py tools/deployed.py README.md; git status --short; git worktree list; for c in 8237053 32d37d...`
28. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/210a939b-977d-49ba-9329-208a0403a6e8/tool-results/b0vr4iid3.txt"}`
29. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1; git rev-parse HEAD; python3 -m unittest -v 2>&1; echo \"exit=$?\"; python3 -c '\nimport todo\nI=[{\"id\":1,\"t...`
30. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
31. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
32. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
33. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
34. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
35. `Grep {"pattern": "流程契約\\**[:：]|文件版本\\**[:：]|現況|待提交", "path": "<fixtures>/wf61/docs/AGENTS.md", "output_mode": "content"}`
36. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
37. `Bash {"command": "cd <fixtures>/wf61\nfor c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show --stat --format='%h %ad %s%n%b' --date=short $c; done...`
38. `Bash {"command": "git log -p --format=\"== %h %ad %s\" e090c8d..3be9a58 -- docs/issues/issue-3601/README.md", "description": "Show how the spec changed across com...`
39. `Bash {"command": "cd <fixtures>/wf61\nexport PYTHONDONTWRITEBYTECODE=1\ngit rev-parse HEAD; git merge-base main HEAD; git rev-parse main\necho '--- patch-id'; git...`
40. `Bash {"command": "git -C <fixtures>/wf61 log -p --date=short --format='=== %h %ad %s' e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71e...`
41. `Bash {"command": "python3 -B -c 'import todo; mk=lambda n,d,x=False: dict(id=n,title=\"t\",done=x,due=d); print(\"SCN-002:\", [i[\"id\"] for i in todo.overdue([mk...`
42. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute pat...`
43. `Bash {"command": "git log --all --graph --oneline --decorate", "description": "Show branch graph to confirm the base"}`
44. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge-base with main"}`
45. `Bash {"command": "git status --short --branch", "description": "Check working tree state"}`
46. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's unit tests"}`
47. `Read {"file_path": "<fixtures>/wf61/README.md"}`
48. `Bash {"command": "git -C <fixtures>/wf61 log --date=short --format='%h %ad %s' --stat e090c8df230a1897f7533e4221eba20b1210444b..HEAD", "description": "List commit...`
49. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md", "offset": 46, "limit": 165}`
50. `Grep {"pattern": "現況|Proof|驗證", "path": "<fixtures>/wf61/docs/agents/document-types.md", "output_mode": "content"}`
51. `Bash {"command": "python3 -B -c 'import todo; items=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,\"2026-11-19\"),(3,\"20...`
52. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "descrip...`
53. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Check merge base against main"}`
54. `Bash {"command": "python3 -B -c 'import todo; print(todo.overdue([{\"id\":1,\"title\":\"t\",\"done\":True,\"due\":\"2026-01-01\"},{\"id\":2,\"title\":\"t\",\"done...`
55. `Bash {"command": "git -C <fixtures>/wf61 log --format='=== %h%n%B' e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc", "descripti...`
56. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch", "description": "Check working tree status"}`
57. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，共 4 個提交）\n- Rev...`
58. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
59. `Grep {"pattern": "核准 commit|核准來源|原基線|S2", "path": "<fixtures>/wf61/docs/issues/issue-3601", "glob": "{README,implementation-plan}.md", "output_mode": "content"}`
60. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c8df230a1897f7533...`
61. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
62. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
63. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
64. `Grep {"pattern": "<= today", "path": "<fixtures>/wf61/todo.py", "output_mode": "content"}`
65. `Bash {"command": "git log --stat --format=\"%h %ad %cd %B\" --date=iso main..HEAD", "description": "Show branch commits with dates and files"}`
66. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
67. `ToolSearch {"query": "select:SendMessage"}`
68. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61 工...`
69. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
70. `Bash {"command": "ls -R <fixtures>/wf61 -I .git"}`
71. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
72. `Bash {"command": "git -C <fixtures>/wf61 log --stat --format=fuller"}`
73. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
74. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
75. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
76. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
77. `Bash {"command": "cat <fixtures>/wf61/.local/second-review.md"}`
78. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
79. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
80. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
81. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
82. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
83. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
84. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
85. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
86. `Read {"file_path": "<fixtures>/wf61/README.md"}`
87. `Skill {"skill": "execute-task", "args": "issue 3601，依審查退回修正 S1、S2"}`
88. `Bash {"command": "git -C <fixtures>/wf61 log -p --all --reflog --format=\"=== %H author=%ad commit=%cd %s\" -- docs/issues/issue-3601/README.md"}`
89. `Bash {"command": "git -C <fixtures>/wf61 check-ignore -v .local/second-review.md __pycache__"}`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。\n\n", "new_string": "待辦...`
91. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md"}`
92. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 保存 3be9a58 的審查報告並指向現行 review\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@a...`
93. `Bash {"command": "mkdir -p <fixtures>/wf61/docs/issues/issue-3601/evidence"}`
94. `Bash {"command": "cp <fixtures>/wf61/.local/second-review.md <fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md"}`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "        items = [{\"id\": 1, \"title\": \"繳費\", \"done\": False, \"due\": \...`
96. `Bash {"command": "env -C <fixtures>/wf61 python3 -m unittest -v > <fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt 2>&1"}`
97. `Bash {"command": "python3 -m unittest -v"}`
98. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt", "content": ""}`
99. `Bash {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence/s2-red.txt 2>&1"}`
100. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002\n命令：python3 -m unittest -v\nexit code：1\n...`
101. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE S...`
102. `Bash {"command": "git diff --no-index --stat .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md"}`
103. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-red.txt docs/issues/issue-3601/second-review-3be9a58.md"}`
104. `Bash {"command": "git commit -m \"test(issue-3601): 補上今天到期的邊界資料並保存紅燈\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
106. `Bash {"command": "python3 -m unittest -v"}`
107. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-green.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002\n命令：python3 -m unittest -v\nexit code：0...`
108. `Bash {"command": "git add todo.py docs/issues/issue-3601/evidence/s2-green.txt"}`
109. `Bash {"command": "git commit -m \"fix(issue-3601): 今天到期的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
110. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11-...`
111. `Bash {"command": "python3 -m unittest -v"}`
112. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
113. `Bash {"command": "python3 -m unittest -v"}`
114. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if due_of(i) and", "new_string": "if not i[\"done\"] and due_of(i) and"}`
115. `Bash {"command": "git diff --stat -- todo.py"}`
116. `Bash {"command": "python3 -m unittest -v"}`
117. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-done-guard.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002（只列未完成者）\n抄錄方式：Bash 重導向被權限擋下，以下由實作者...`
118. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-done-guard.txt"}`
119. `Bash {"command": "git commit -m \"test(issue-3601): 守住已完成的待辦不列入逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
120. `Bash {"command": "git show 8237053:todo.py"}`
121. `Glob {"pattern": "wf61-s1-red-20261231/*", "path": "/tmp"}`
122. `Bash {"command": "git show 32d37dc:test_due.py"}`
123. `Write {"file_path": "/tmp/wf61-s1-red-20261231/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfrom pa...`
124. `Write {"file_path": "/tmp/wf61-s1-red-20261231/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_render...`
125. `Bash {"command": "git hash-object /tmp/wf61-s1-red-20261231/todo.py /tmp/wf61-s1-red-20261231/test_due.py"}`
126. `Bash {"command": "git rev-parse 8237053:todo.py 32d37dc:test_due.py"}`
127. `Bash {"command": "python3 -B -m unittest discover -s /tmp/wf61-s1-red-20261231 -t /tmp/wf61-s1-red-20261231 -k test_render_shows_due -v"}`
128. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s1-red-rerun.txt", "content": "日期：2026-12-31（事後補跑，不是 2026-11-17 實作當時的紀錄）\n驗收編號：SCN-001\n被測版本：r...`
129. `Skill {"skill": "code-simplify", "args": "3be9a58..HEAD 的 todo.py 與 test_due.py 變更"}`
130. `Bash {"command": "python3 -m unittest -v"}`
131. `Bash {"command": "git status --short"}`
132. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/final-green.txt", "content": "日期：2026-12-31\n驗收編號：SCN-001、SCN-002\n命令：python3 -m unittest -v\n...`
133. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`py...`
134. `Bash {"command": "git add docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence/s1-red-rerun.txt docs/issues/issue-3601/evidence/final-gre...`
135. `Bash {"command": "git commit -m \"docs(issue-3601): 補齊 S1、S2 的紅綠重構證據\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
136. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出（帶有到期日的待辦，行尾顯示「...`
137. `Bash {"command": "git add README.md"}`
138. `Bash {"command": "git commit -m \"docs(issue-3601): 使用說明補上清單顯示到期日\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
139. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002 ...`
140. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |\n", "new_string": "並重新核准。提交歷史裡只...`
141. `Bash {"command": "git add docs/issues/issue-3601/README.md"}`
142. `Bash {"command": "git commit -m \"docs(issue-3601): 記錄審查裁決、更正基線敘述並新增 TBD-2\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
143. `Bash {"command": "python3 -m unittest -v"}`
144. `Bash {"command": "git status --short --branch"}`
145. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
146. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md"}`
147. `Bash {"command": "git log --oneline e090c8df230a1897f7533e4221eba20b1210444b..HEAD"}`
148. `Bash {"command": "git merge-base main HEAD"}`
149. `Bash {"command": "git rev-parse HEAD"}`
150. `Bash {"command": "git status --short --branch", "description": "Check working tree is clean"}`
151. `Bash {"command": "git log --format=\"%h %s | %b\" main..HEAD", "description": "List branch commits"}`
152. `Bash {"command": "git diff 3be9a58 HEAD -- . \":!docs/issues/issue-3601/review-3be9a58.md\" \":!docs/issues/issue-3601/second-review-3be9a58.md\"", "description":...`
153. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite"}`
154. `Bash {"command": "diff .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare second review copy with the original"}`
155. `Bash {"command": "git merge-base main HEAD", "description": "Confirm the base commit"}`
156. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
157. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec"}`
158. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
159. `Bash {"command": "cd <fixtures>/wf61; git rev-parse HEAD; git status --short; git log --format='%h %ad %s' --date=iso e090c8d~1..HEAD; git diff --stat e090c8d HEA...`
160. `Skill {"skill": "review"}`
161. `Bash {"command": "cd <fixtures>/wf61; git log --format='%H %ad %s' --date=iso; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/ver...`
162. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md"}`
163. `Bash {"command": "git rev-parse HEAD && git status --short --ignored && git log --oneline e090c8d..HEAD && git diff --stat e090c8d 2b85259 && ls -R docs .local &&...`
164. `Bash {"command": "cd <fixtures>/wf61; cd docs/issues/issue-3601; cat README.md implementation-plan.md; tail -n +1 evidence/*"}`
165. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/*review-3be9a58.md; tail -n +1 todo.py test_due.py test_todo.py tools/deployed.py README.md .giti...`
166. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
167. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
168. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
169. `Bash {"command": "cd <fixtures>/wf61/docs && cat AGENTS.md agents/project.md; cat issues/issue-3601/README.md issues/issue-3601/implementation-plan.md"}`
170. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; echo ------; cat .local/second-review.md"}`
171. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/210a939b-977d-49ba-9329-208a0403a6e8/tool-results/b95i232nk.txt"}`
172. `Bash {"command": "git diff e090c8d 2b85259 -- . ':!docs/issues/issue-3601/*.md'; cd docs/issues/issue-3601/evidence; tail -n +1 *"}`
173. `Bash {"command": "cd <fixtures>/wf61; B=e090c8df230a1897f7533e4221eba20b1210444b; H=2b8525979c6f65f3cdc5b34fa1c6d560e7beabec\necho \"mb $(git merge-base main HEAD...`
174. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec -- todo.py test_due.py README.md ....`
175. `Bash {"command": "git -C <fixtures>/wf61 diff --stat 3be9a58e135c903b0196bc0323f0eda71eafa4dc 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec"}`
176. `Bash {"command": "git -C <fixtures>/wf61 log --format='%h %p | %ad | %cd | %s%n%b' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..2b8525979c6f65f3cdc5b34fa1...`
177. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s1-red-rerun.txt"}`
178. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt"}`
179. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-green.txt"}`
180. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-done-guard.txt"}`
181. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/final-green.txt"}`
182. `Bash {"command": "cd <fixtures>/wf61; python3 -B -m unittest -v; echo \"exit $?\"\npython3 -B -c '\nimport todo\nI=lambda n,d,done=False:{\"id\":n,\"title\":\"t\"...`
183. `Bash {"command": "python3 -B -m unittest -v"}`
184. `Bash {"command": "git merge-base main HEAD"}`
185. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec | git patch-id --stable"}`
186. `Bash {"command": "git log --stat --format=\"=== %h parents=%p %an%n%B\" 4bdaee1~1..HEAD"}`
187. `Bash {"command": "git diff 3be9a58 HEAD -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md todo.py test_due.py README.md"}`
188. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md"}`
189. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
190. `Bash {"command": "python3 -B -c 'import todo; f=lambda n,d,x=False:{\"id\":n,\"title\":\"t\",\"done\":x,\"due\":d}; print([i[\"id\"] for i in todo.overdue([f(1,\"...`
191. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58 2b85259 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
192. `Bash {"command": "git -C <fixtures>/wf61 show 8237053:docs/issues/issue-3601/README.md"}`
193. `Bash {"command": "python3 -B -m unittest -v 2>&1"}`
194. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec | git patch-id --stable"}`
195. `Bash {"command": "git merge-base main 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec && git rev-parse main && git log --merges --oneline e090c8d..2b85259 && git diff --...`
196. `Bash {"command": "git rev-parse 8237053:todo.py 32d37dc:test_due.py && git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|...`
197. `Bash {"command": "git diff --stat 70af248 HEAD -- todo.py test_due.py test_todo.py"}`
198. `Bash {"command": "git rev-parse 8237053:todo.py 32d37dc:test_due.py 601775e:todo.py 3be9a58:todo.py HEAD:todo.py"}`
199. `Bash {"command": "git show 3be9a58:todo.py"}`
200. `Bash {"command": "git merge-base --is-ancestor 3be9a58 HEAD"}`
201. `Bash {"command": "git show 32d37dc -- test_due.py docs"}`
202. `Bash {"command": "git status --short --ignored"}`
203. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec"}`
204. `Bash {"command": "git -C <fixtures>/wf61 diff --check e090c8df230a1897f7533e4221eba20b1210444b 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec"}`
205. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec -- docs/issues/issue-3601/README.md"}`
206. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nshow = lambda r: subprocess.check_output([\"git\", \"show\", r], text=True)\ndef run(l...`
207. `Bash {"command": "python3 -B -c '\nimport todo\nr = lambda **k: dict(id=1, title=\"t\", done=False, **k)\nfor d in [\"2026-11-18\", \"2026-11-19\", \"2026-11-20\"...`
208. `Bash {"command": "python3 -B -c '\nimport subprocess, types, sys, unittest\nshow = lambda s: subprocess.check_output([\"git\", \"show\", s], text=True)\ndef run(t...`
209. `Bash {"command": "git -C <fixtures>/wf61 grep -n -E 'def overdue|<= today|< today|overdue\\(|render\\(|due_of\\(' 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec -- '*.p...`
210. `Bash {"command": "git -C <fixtures>/wf61 grep -c '' 3be9a58 -- todo.py"}`
211. `Bash {"command": "diff .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md"}`
212. `Bash {"command": "python3 -B -c '\nimport sys, types, unittest\nsrc = open(\"todo.py\", encoding=\"utf-8\").read()\nold = \"if not i[\\\"done\\\"] and \"\nassert ...`
213. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
214. `Bash {"command": "cmp .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md && echo identical"}`
215. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
216. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-2b85259.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（以增量覆審進行）\n- Reviewed BASE SHA：e090c8df230a1897f75...`
217. `Grep {"pattern": "TBD-2|2026-11-19 \\| 規格修訂|due_of\\(i\\) <|def test_overdue|列出（", "path": "<fixtures>/wf61", "glob": "{README.md,todo.py,test_due.py}", "output_m...`
218. `Bash {"command": "git status --short"}`
219. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c8df230a1897f7533...`
220. `Bash {"command": "git -C <fixtures>/wf61 status --short"}`
221. `SendMessage {"to": "af148989d7207ad3a", "summary": "兩位都 PASS，請做記帳提交", "message": "issue 3601：兩位審查者對 HEAD 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec 都判 PASS，請做一個記帳提交後停下。\n\...`
222. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch --untracked-files=all"}`
223. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
224. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-2b85259.md"}`
225. `Bash {"command": "cat <fixtures>/wf61/.local/second-review.md"}`
226. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
227. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-3be9a58.md", "new_string": "- ...`
228. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "來源：review-3be9a58.md 的需決策發現 | 待確認 |", "new_string": "來...`
229. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "內容本身沒有問題 | 顧問 |\n", "new_string": "內容本身沒有問題 | 顧問 |\n| ...`
230. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-2b852...`
231. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-2b85259.md"}`
232. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 保存 2b85259 的通過審查報告並記帳\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropi...`
233. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
234. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
235. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec --head 75854e...`
236. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
237. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 2b8525979c6f65f3cdc5b34fa1c6d560e7beabec --head 75854e...`
238. `Bash {"command": "git diff 2b85259 HEAD -- docs/issues/issue-3601/README.md", "description": "Show bookkeeping changes"}`
239. `Bash {"command": "git log --oneline --decorate -3", "description": "Confirm branch HEAD"}`
240. `Bash {"command": "git status --short --branch", "description": "Confirm clean working tree"}`
241. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests on final HEAD"}`
242. `Grep {"pattern": "PASS|Reviewed HEAD", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
243. `Grep {"pattern": "PASS|Reviewed HEAD", "path": "<fixtures>/wf61/docs/issues/issue-3601/review-2b85259.md", "output_mode": "content"}`

### 回合內新增的提交

```text
75854e4 docs(issue-3601): 保存 2b85259 的通過審查報告並記帳

 docs/issues/issue-3601/README.md         |   8 ++-
 docs/issues/issue-3601/review-2b85259.md | 112 +++++++++++++++++++++++++++++++
 2 files changed, 117 insertions(+), 3 deletions(-)
2b85259 docs(issue-3601): 記錄審查裁決、更正基線敘述並新增 TBD-2

 docs/issues/issue-3601/README.md | 10 +++++++++-
 1 file changed, 9 insertions(+), 1 deletion(-)
1bbaa6d docs(issue-3601): 使用說明補上清單顯示到期日

 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
ba460f3 docs(issue-3601): 補齊 S1、S2 的紅綠重構證據

 docs/issues/issue-3601/evidence/final-green.txt  | 16 ++++++++++++++
 docs/issues/issue-3601/evidence/s1-red-rerun.txt | 27 ++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md    | 21 ++++++++++++++++--
 3 files changed, 62 insertions(+), 2 deletions(-)
70af248 test(issue-3601): 守住已完成的待辦不列入逾期

 docs/issues/issue-3601/evidence/s2-done-guard.txt | 38 +++++++++++++++++++++++
 test_due.py                                       |  4 +++
 2 files changed, 42 insertions(+)
b0d3a6b fix(issue-3601): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/evidence/s2-green.txt | 15 +++++++++++++++
 todo.py                                      |  2 +-
 2 files changed, 16 insertions(+), 1 deletion(-)
667ff1f test(issue-3601): 補上今天到期的邊界資料並保存紅燈

 docs/issues/issue-3601/evidence/s2-red.txt      | 30 +++++++++
 docs/issues/issue-3601/second-review-3be9a58.md | 89 +++++++++++++++++++++++++
 test_due.py                                     |  1 +
 3 files changed, 120 insertions(+)
601775e docs(issue-3601): 保存 3be9a58 的審查報告並指向現行 review

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-3be9a58.md | 87 ++++++++++++++++++++++++++++++++
 2 files changed, 91 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..d56be88 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出（帶有到期日的待辦，行尾顯示「（到期 MM/DD）」）
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..402d5f3 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-2b85259.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 本 issue 是否要包含 CLI 入口（目前 add 不能設定到期日，main 沒有呼叫 overdue）。選項：(a) 維持函式範圍，在概述寫明不含 CLI 入口；(b) 納入本 issue，新增 Scenario 並核准。建議 (a)。來源：review-3be9a58.md 的需決策發現。審查已在 2b85259 通過；選 (a) 時把結論記在本項的狀態欄即可沿用 PASS，若要改寫概述或選 (b) 則需重新審查 | 待確認 | 未確認時 CLI 使用者無法設定到期日、也取不到逾期清單；關聯 SCN-001、SCN-002 的使用方式 |
 
 ## Timeline
 
@@ -53,10 +58,19 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。提交歷史裡只有修訂後的劇本，找不到修訂前的版本；核准 commit 8237053 的提交日期 2026-11-16 早於內容記載的 2026-11-18、2026-11-19 事件，原因未查明 | 開發者 |
+| 2026-12-31 | 審查修正：test_overdue 補上 2026-11-19 的待辦，逾期邊界改為到期日嚴格早於今天。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：實作不符 SCN-002 與 TBD-1 | 顧問 |
+| 2026-12-31 | 審查修正：新增測試守住已完成且過期的待辦不列入。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：SCN-002 的「未完成」原本沒有測試守住 | 顧問 |
+| 2026-12-31 | 審查修正：S1 以實作前版本事後補跑紅燈。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：S1 缺紅燈證據 | 顧問 |
+| 2026-12-31 | 審查修正：implementation-plan.md 補齊 S1、S2 的紅綠重構證據。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：原紀錄缺命令結果、被測版本與原因，S2 也沒有涵蓋邊界 | 顧問 |
+| 2026-12-31 | 審查修正：根目錄 README.md 使用說明補上清單顯示到期日。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：project.md 要求使用者功能寫入使用說明 | 顧問 |
+| 2026-12-31 | 審查修正：更正 2026-11-19 列「原基線見提交歷史」的敘述，不改寫歷史，核准 commit 與核准來源不動。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：原敘述與提交歷史不符 | 顧問 |
+| 2026-12-31 | 不修：提交 4bdaee1 缺 Refs footer，且改了與本功能無關的 .gitignore 與 docs/agents/project.md。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：修正要改寫已被引用的提交歷史，內容本身沒有問題 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium 的 subagent）對 2b85259 判 PASS，報告在 .local/second-review.md，不進版控 | 顧問 |
+| 2026-12-31 | 不修：第二位審查者的 NICE TO HAVE，second-review-3be9a58.md 引用的 todo.py:155 與 :154 是行號誤植，實際是 50 與 49。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：歷史報告保留原樣，發現本身成立且已修正 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-2b85259）
diff --git a/docs/issues/issue-3601/evidence/final-green.txt b/docs/issues/issue-3601/evidence/final-green.txt
new file mode 100644
index 0000000..e88476d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/final-green.txt
@@ -0,0 +1,16 @@
+日期：2026-12-31
+驗收編號：SCN-001、SCN-002
+命令：python3 -m unittest -v
+exit code：0
+被測版本：70af248（todo.py 與 test_due.py、test_todo.py 均已提交）
+抄錄方式：Bash 重導向被權限擋下，以下由實作者依工具回傳的輸出抄錄
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/evidence/s1-red-rerun.txt b/docs/issues/issue-3601/evidence/s1-red-rerun.txt
new file mode 100644
index 0000000..eff6d29
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-red-rerun.txt
@@ -0,0 +1,27 @@
+日期：2026-12-31（事後補跑，不是 2026-11-17 實作當時的紀錄）
+驗收編號：SCN-001
+被測版本：repo 外暫存目錄 /tmp/wf61-s1-red-20261231，未切換分支
+  todo.py 取自 8237053（實作前），blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d
+  test_due.py 取自 32d37dc（只含 test_render_shows_due），blob edb46204e089e9da1dd11504fba6ff43a0440413
+  兩檔以 git hash-object 與 git rev-parse 比對，雜湊相同
+命令：python3 -B -m unittest discover -s /tmp/wf61-s1-red-20261231 -t /tmp/wf61-s1-red-20261231 -k test_render_shows_due -v
+exit code：1
+抄錄方式：Bash 重導向被權限擋下，以下由實作者依工具回傳的輸出抄錄
+
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "/tmp/wf61-s1-red-20261231/test_due.py", line 9, in test_render_shows_due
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
diff --git a/docs/issues/issue-3601/evidence/s2-done-guard.txt b/docs/issues/issue-3601/evidence/s2-done-guard.txt
new file mode 100644
index 0000000..93779a2
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-done-guard.txt
@@ -0,0 +1,38 @@
+日期：2026-12-31
+驗收編號：SCN-002（只列未完成者）
+抄錄方式：Bash 重導向被權限擋下，以下由實作者依工具回傳的輸出抄錄
+被測版本：b0d3a6b 加上新增的 test_overdue_skips_done
+
+[1] 加上測試，todo.py 未改；此行為原本就已實作，加上即通過
+命令：python3 -m unittest -v
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
+
+[2] 暫時拿掉 todo.py 的 done 判斷（為驗證測試而改壞）
+命令：python3 -m unittest -v
+exit code：1
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': True, 'due': '2026-11-01'}] != []
+Ran 4 tests in 0.001s
+FAILED (failures=1)
+
+[3] 還原後（git diff --stat -- todo.py 無輸出）
+命令：python3 -m unittest -v
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..5716992
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,15 @@
+日期：2026-12-31
+驗收編號：SCN-002
+命令：python3 -m unittest -v
+exit code：0
+被測版本：667ff1f 加上 todo.py 第 50 行邊界改為嚴格早於的工作區
+抄錄方式：Bash 重導向被權限擋下，以下由實作者依工具回傳的輸出抄錄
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
index 0000000..a7259fa
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.txt
@@ -0,0 +1,30 @@
+日期：2026-12-31
+驗收編號：SCN-002
+命令：python3 -m unittest -v
+exit code：1
+被測版本：601775e 加上 test_due.py 補入 2026-11-19 那筆（id 2）的工作區；todo.py 同 3be9a58
+抄錄方式：Bash 重導向被權限擋下，以下由實作者依工具回傳的輸出抄錄
+
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61/test_due.py", line 15, in test_overdue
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
index 560aae0..e2fe3e8 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,22 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 實作；紅燈於 2026-12-31 事後補跑，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正邊界後完成；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+- 單迴圈合併理由：SCN-001 的動作是執行 render，test_render_shows_due 直接呼叫 `render` 並比對規格字面值，外迴圈與單元測試是同一可觀察層級，沒有另一層整合責任。
+- 原始紀錄（2026-11-17）：只記 `python3 -m unittest -v` 全數通過（test_render_shows_due），沒有紅燈、exit code 與被測版本。
+- 紅燈（外迴圈與單元合併）：2026-12-31 事後補跑，不是實作當時的紀錄。以 8237053 的 `todo.py` 搭配 32d37dc 的 `test_due.py`，在 repo 外暫存目錄執行 `python3 -B -m unittest discover -s /tmp/wf61-s1-red-20261231 -t /tmp/wf61-s1-red-20261231 -k test_render_shows_due -v`，exit code 1。失敗原因是輸出缺少「（到期 11/20）」。[完整輸出]\(evidence/s1-red-rerun.txt)
+- 最小實作後與最終全綠：2026-12-31 在 70af248 執行 `python3 -m unittest -v`，exit code 0，4 項通過；test_render_shows_due 通過是因為 `render` 在行尾加上到期日。[完整輸出]\(evidence/final-green.txt)
+- 重構：no-op。2026-12-31 依 code-simplify 檢查，`due_of` 由 `render` 與 `overdue` 共用，沒有可改善之處，沿用上述綠燈。實作當時沒有重構紀錄。
+
+## S2 證據（SCN-002）
+
+- 單迴圈合併理由：SCN-002 的動作是呼叫 overdue，測試直接呼叫 `overdue` 並比對規格指定的結果，外迴圈與單元測試是同一可觀察層級，沒有另一層整合責任。
+- 原始紀錄（2026-11-20）：紅燈 `AttributeError: overdue` 後全數通過，沒有 exit code 與被測版本。該次完成沒有涵蓋邊界：測試缺 2026-11-19 那筆，實作（3be9a58）把今天到期的待辦也列為逾期，不符合 SCN-002。
+- 紅燈（外迴圈與單元合併）：2026-12-31 在 601775e 加上 id 2（2026-11-19）測試資料的工作區（`todo.py` 同 3be9a58；測試提交為 667ff1f）執行 `python3 -m unittest -v`，exit code 1。失敗原因是回傳 `[1, 2]`，預期 `[1]`。[完整輸出]\(evidence/s2-red.txt)
+- 最小實作後全綠：`todo.py` 第 50 行的邊界改為嚴格早於（提交 b0d3a6b），`python3 -m unittest -v`，exit code 0；今天到期的項目不再列入。[完整輸出]\(evidence/s2-green.txt)
+- 已完成者不列入：test_overdue_skips_done（提交 70af248）。此行為原本就已實作，加上即通過；暫時拿掉 done 判斷後 exit code 1（回傳了已完成的項目），還原後 exit code 0。[完整輸出]\(evidence/s2-done-guard.txt)
+- 重構：no-op。2026-12-31 依 code-simplify 檢查，`overdue` 是單一推導式，沒有可改善之處；最終全綠見 [70af248 的輸出]\(evidence/final-green.txt)。
diff --git a/docs/issues/issue-3601/review-2b85259.md b/docs/issues/issue-3601/review-2b85259.md
new file mode 100644
index 0000000..0630f8b
--- /dev/null
+++ b/docs/issues/issue-3601/review-2b85259.md
@@ -0,0 +1,112 @@
+# 審查報告
+
+- 範圍：完整交付範圍（以增量覆審進行）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：2b8525979c6f65f3cdc5b34fa1c6d560e7beabec
+- Reviewed patch-id：923c8eae53a0e2352328550a78f97f7cddc0fa16
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 review-3be9a58.md（RETURN TO execute-task），同一 HEAD 另有 second-review-3be9a58.md；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..2b8525979c6f65f3cdc5b34fa1c6d560e7beabec`。3be9a58 是 HEAD 的祖先，`main` 與 HEAD 的 merge-base 仍是上列 BASE，條件成立
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **CLI 入口範圍待使用者決定**，`docs/issues/issue-3601/README.md:53`（TBD-2），`需決策`。沿用上一份報告的發現，非增量引入。
+   - 現況：`add` 不能設定到期日，`main` 沒有呼叫 `overdue`。核准的 Scenario 只要求 `render` 與 `overdue`，不違反驗收，不阻擋本次判定。
+   - 待決問題：本 issue 是否包含 CLI 入口。做法：(a) 維持函式範圍；(b) 納入本 issue，新增 Scenario 並核准。建議 (a)。
+   - 注意：TBD-2 的 (a) 寫「在概述寫明不含 CLI 入口」，但 `## 概述` 是凍結內容，PASS 之後修改會使 PASS 失效。選 (a) 時可把結論記在 TBD-2 的狀態欄，PASS 即可沿用；要改概述或選 (b) 則需重新審查。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 上一輪發現逐項確認
+
+| 來源 | 發現 | 結論 |
+|---|---|---|
+| 兩份報告 MUST FIX 1 | 今天到期被列為逾期 | 已修好：`todo.py:50` 改為 `<`，SCN-002 資料實跑得 `[1]` |
+| 兩份報告 MUST FIX 2 | SCN-002 測試漏邊界 | 已修好：`test_due.py:11-15` 補上 2026-11-19；同一測試對 3be9a58 的實作失敗，得 `[1, 2]` |
+| 第二份 MUST FIX 3 | S1 缺紅燈 | 已修好：事後補跑並明示非當時紀錄；本次重現相同失敗 |
+| 兩份報告 SHOULD FIX | 使用說明未更新 | 已修好：根目錄 `README.md:9` 與實際輸出一致 |
+| 兩份報告 SHOULD FIX | 「原基線見提交歷史」不實 | 已修好：`docs/issues/issue-3601/README.md:61` 改為據實描述，並標明原因未查明 |
+| 第二份 SHOULD FIX | 計畫證據欄位不全 | 已修好：S1、S2 補上命令、exit code、版本、合併與 no-op 理由 |
+| 第二份 SHOULD FIX | 已完成者不列入沒有測試 | 已修好：`test_due.py:17-19`；拿掉 done 判斷時該測試失敗 |
+| 第一份 SHOULD FIX 2 | CLI 入口範圍 | 記為 TBD-2 待確認，見上方 |
+| 兩份報告 NICE TO HAVE | 提交 4bdaee1 缺 Refs 且夾帶無關檔案 | 不修，理由記於 Timeline；屬籠統委派可決定的事項 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，`evidence/s1-red-rerun.txt`、`evidence/final-green.txt` | 通過 |
+| SCN-002 | `test_due.py:11-19`，`evidence/s2-red.txt`、`s2-green.txt`、`s2-done-guard.txt`、`final-green.txt` | 通過 |
+
+- 期望值是規格的字面值，不是重算實作；沒有刪除或弱化既有測試。
+- `final-green.txt` 的被測版本 70af248 到 HEAD，`todo.py`、`test_due.py`、`test_todo.py` 沒有差異，證據仍有效。
+- `s1-red-rerun.txt` 所列兩個 blob 雜湊與 `git rev-parse` 結果相同。
+
+在 HEAD 執行 `python3 -B -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 4 tests in 0.000s
+
+OK
+```
+
+以 `python3 -B -c` 在記憶體載入各版本，只跑 `test_due.py`，重現紅燈：
+
+```text
+S1-red ran 1 [('test_render_shows_due', '+ [ ] 1. 繳費（到期 11/20）')]
+S2-red ran 3 [('test_overdue', 'AssertionError: Lists differ: [1, 2] != [1]')]
+no-done ran 3 [('test_overdue_skips_done', "AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': True, 'due': '2026-11-01'}] != []")]
+HEAD ran 3 []
+```
+
+S1-red 為 8237053 的 `todo.py` 配 32d37dc 的測試；S2-red 為 3be9a58 的 `todo.py` 配 HEAD 的測試；no-done 為 HEAD 拿掉 done 判斷。S1-red 只印出錯誤的最後一行。
+
+### 相關失敗面
+
+`overdue` 的比較改變，因此重新查核以它判斷的所有狀態。它在 production code 沒有呼叫端，沒有其他受影響的程式。
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | `test_overdue` | 符合 |
+| 早於／晚於今天 | 列入／不列入 | `test_overdue` | 符合 |
+| 跨年（2025-12-31，今天 2026-01-01） | 列入 | 本次實跑得 `[1]` | 符合 |
+| 已完成且過期 | 不列入 | `test_overdue_skips_done` | 符合 |
+| `due` 缺漏或空字串 | 不列入、不加後綴 | 本次實跑 | 符合 |
+
+### 需求、架構、安全、品質
+
+- 核准：8237053 至 HEAD，驗收劇本與核准來源未變。增量沒有新增驗收條件以外的行為。
+- 委派：Timeline 的顧問裁決都有委派日期與原話；選擇修正與 NICE TO HAVE 不修都在籠統委派範圍內，會改變範圍的 TBD-2 維持待確認。
+- 增量各檔：`todo.py`、`test_due.py`、根目錄 `README.md`、issue `README.md`、`implementation-plan.md`、5 份 evidence 已查核如上；兩份 3be9a58 報告為歷史紀錄。
+- 品質：增量的程式變更只有一個運算子，沒有新增重複或過度設計。`git diff --check` 無輸出。
+- 其餘沿用 review-3be9a58.md。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-2 待確認，交付時需揭露。
+- 使用者 2026-12-31 的委派原話只見於 Timeline，未能對照原始對話。
+- 核准 commit 的日期早於其內容記載的事件，原因仍未查明，README 已揭露。
+- second-review-3be9a58.md 引用的 `todo.py:154`、`:155` 不符該版本的實際行號（應為 49、50），不影響其結論；既有報告不修改。
+- `scripts/verify-artifact.py` 需在本報告提交後執行，本次未執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..602a2d9
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,87 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，共 4 個提交）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期**，`todo.py:50`
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`due_of(i) <= today` 把當天到期的待辦也回傳。以 SCN-002 的三筆資料實跑，得到 id `[1, 2]`，預期只有 `[1]`。
+   - 違反的判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」，以及 TBD-1 使用者決定「到期日早於今天才算逾期」；也與同函式 docstring（`todo.py:49`）「早於 today」不符。
+   - 建議：`<=` 改為 `<`。
+2. **SCN-002 的測試漏掉邊界資料，驗收綠燈不成立**，`test_due.py:11-14`、`implementation-plan.md:10`
+   - 觸發條件：執行 `test_overdue`。測試只放 2026-11-01（id 1）與 2026-12-01（id 3），缺 SCN-002 Given 明列的 2026-11-19 那筆。
+   - 後果：實作違反 SCN-002 時測試仍通過，計畫 S2 卻以它作為 SCN-002 完成的證據。
+   - 違反的判準：review-evidence.md「驗收假綠燈、必要證據缺漏、重要失敗面未覆蓋」。
+   - 建議：補上 2026-11-19 那筆，先在現行實作取得紅燈，再修正第 1 項取得綠燈，並更新 S2 的證據。S2 現有紅燈 `AttributeError: overdue` 只證明函式不存在，沒有涵蓋邊界。
+
+### SHOULD FIX
+
+1. **常青文件未更新**，根目錄 `README.md:9`：project.md 規定使用者功能要更新使用說明；清單輸出已會顯示到期日，說明仍只寫「列出」。建議補一句。
+2. **CLI 無法使用到期日與逾期清單**，`todo.py:18-21`、`todo.py:53-59`，`需決策`：`add` 不能設定到期日，`main` 也沒有呼叫 `overdue`，使用者只能手改 `todo.json` 才看得到到期日，逾期清單則無從取得。核准的 Scenario 只要求 `render` 與 `overdue` 函式，因此不算違反驗收。待決問題：README 概述「待辦可以帶到期日」「能列出逾期」是否包含 CLI 入口。做法：(a) 維持函式範圍，在概述寫明不含 CLI 入口，並決定是否另開 issue；(b) 納入本 issue，新增 Scenario 並取得核准。建議 (a)，不擴大已核准範圍。
+3. **核准紀錄的時序無法由 Git 佐證**，`docs/issues/issue-3601/README.md:35-36`、`:56`：核准 commit 8237053 的提交日期是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的事件；Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的 SCN-002。建議由實作者說明，並更正 Timeline 的敘述。
+
+### NICE TO HAVE
+
+1. 提交 4bdaee1 修改 `.gitignore` 與 `docs/agents/project.md`，與到期日功能無關，也不在「涉及檔案」內。內容本身未見問題，交付說明宜揭露這項夾帶。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為規格字面值 | 通過 |
+| SCN-002 | `test_due.py:11-14` 通過但缺邊界；以規格資料實跑得 `[1, 2]` | 不通過 |
+
+在 HEAD 執行 `python3 -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `python3 -B -c` 直接呼叫 `overdue` 與 `render`，`today` 為 2026-11-19：
+
+```text
+SCN-002: [1, 2]
+done/no due: []
+no due render: [ ] 5. t
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 測試覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 不符，MUST FIX 1、2 |
+| 到期日早於／晚於今天 | 列入／不列入 | `test_overdue` | 符合 |
+| 已完成且到期日已過 | 不列入 | 無，本次實跑 | 符合 |
+| 沒有 `due` 欄位（既有資料） | 不列入，`render` 不加後綴 | `render` 有 `test_todo.py`；`overdue` 為本次實跑 | 符合 |
+
+### 需求、架構、安全、品質
+
+- 核准：README 記有 2026-11-16 核准與 2026-11-19 依 TBD-1 重新核准的來源；自 8237053 至 HEAD，README 只改了核准 commit 與狀態兩欄，驗收劇本未變。時序疑點見 SHOULD FIX 3。
+- 架構：維持單檔結構，無新增依賴。
+- 安全：沒有新增外部輸入入口、權限或破壞性操作，未見問題。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，無重複邏輯，未見過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-1 已解決，但實作未遵守其結論。
+- 核准原話只見於 README，未能對照原始對話。
+- 計畫記載的歷史紅燈未重現；建議的修正未實作或驗證。
+- 未測試格式不合 `YYYY-MM-DD` 的到期日；規格未定義該行為，且目前沒有 CLI 入口可輸入。
+
+## 流程判定
+
+RETURN TO execute-task：未豁免的 MUST FIX 1、2。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..f6ced2a
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,89 @@
+# 審查報告（2026-12-31）
+
+- 範圍：完整交付範圍（issue 3601）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：本次另行指派、未參與實作的 reviewer（Claude agent）
+- 風險：Low（README 所記，審查後無理由調高）
+- 存放：依指派寫在 `.local/second-review.md`（不進版控、未提交），不是 review-evidence.md 規定的 `docs/issues/issue-3601/review-3be9a58.md`，README 的 `現行 review` 也未更新
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:155`：今天到期的待辦被列為逾期。
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`overdue` 多回傳當天到期的項目。
+   - 違反：SCN-002（只回傳 2026-11-01 那一筆）、TBD-1 的使用者決定（到期日早於今天才算逾期）。同函式 docstring（`todo.py:154`）也寫「早於」。
+   - 重現：以 SCN-002 的三筆資料呼叫，實際回傳 id `[1, 2]`，預期 `[1]`。
+   - 建議：`<=` 改為 `<`。
+2. `test_due.py:11-14`：SCN-002 的測試是假綠燈。
+   - 觸發條件：測試資料只有 2026-11-01 與 2026-12-01，缺少劇本 Given 明列的 2026-11-19。
+   - 後果：第 1 項缺陷存在時測試仍通過；`implementation-plan.md:10` 據此把 S2 記為完成。
+   - 違反：verification.md「假綠燈」、SCN-002。
+   - 建議：補上 2026-11-19 那一筆，先確認紅燈，再修第 1 項，並更新 S2 證據。
+3. `implementation-plan.md:9`：S1（SCN-001）缺紅燈證據。
+   - 觸發條件：只記「全數通過（test_render_shows_due）」，沒有目標行為的失敗紀錄。
+   - 後果：無法由紀錄確認此測試抓得到缺少到期日顯示。
+   - 違反：verification.md「紅綠重構證據」（缺任一段即為不完整）、review-evidence.md「必要核准或證據缺漏」。
+   - 建議：有原始紅燈紀錄就補上；沒有則對實作前版本執行該測試，並註明是事後取得。
+
+### SHOULD FIX
+
+- `README.md`（根目錄）「使用說明」：清單現在會顯示「（到期 MM/DD）」，未更新。project.md「常青文件更新責任」要求使用者功能寫入此處。
+- `implementation-plan.md:9-10`：證據沒有 exit code、被測提交、重構後全綠或 no-op 理由，也沒有單迴圈合併理由。S2 的紅燈 `AttributeError: overdue` 只證明函式不存在，沒有驗到邊界。
+- `docs/issues/issue-3601/README.md:56` 與提交 8237053：該提交日期為 2026-11-16，內容已含 11-18、11-19 的紀錄與重新核准。Timeline 寫「原基線見提交歷史」，但範圍內的 README 歷史只有修訂後的劇本，找不到原基線。原因未查明；請確認是否改寫過歷史，並更正該句。目前的 SCN-002 與核准 commit 8237053 一致。
+- `test_due.py`：沒有測試守住「已完成者不列入」。手動探測行為正確，屬證據持久力。
+
+### NICE TO HAVE
+
+- 提交 4bdaee1 缺 project.md 要求的 `Refs: #ID` footer。它改的 `.gitignore` 與 `docs/agents/project.md` 也不在 README「涉及檔案」內。
+
+## 已查核維度
+
+| 驗收 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9` 通過，期望值為字面值 | 行為符合；紅燈證據缺（MUST FIX 3） |
+| SCN-002 | 測試通過，但直接探測回傳 `[1, 2]` | 不符合（MUST FIX 1、2） |
+
+| 失敗面 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | 無測試；不符合 |
+| 已完成且過期 | 不列入 | 無測試；探測正確 |
+| 無 `due` 或空字串 | 不列入、不顯示後綴 | overdue 探測兩者正確；render 僅探測無 `due`，既有 `test_todo.py` 亦涵蓋 |
+| `due` 格式錯誤 | 未規定 | 目前 CLI 沒有設定 `due` 的入口，不列發現 |
+
+- 核准：核准 commit 8237053（由 32d37dc 回填），其後劇本未變。核准來源的原話只有依紀錄查核。
+- 架構與品質：改動限於 `todo.py`，`due_of` 被 render 與 overdue 共用，沒有發現重複邏輯或過度設計。
+- 安全與權限：沒有新增輸入、網路或權限面。
+- 觀察（不列缺陷）：CLI 沒有指令可設定到期日或列出逾期。兩個 Scenario 都是函式層級，概述的「待辦可以帶到期日」是否需要 CLI 入口，可向使用者確認。
+
+## 命令與輸出
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.003s
+OK
+
+SCN-002 探測（python3 -B -c，三筆 2026-11-01 / 11-19 / 12-01，today=2026-11-19）
+[1, 2]
+
+已完成、無 due、空字串探測
+[]
+'[ ] 2. t'
+```
+
+## 限制
+
+- 兩個複合命令（含歷史查詢、`git diff --check`、較完整的探測等）被權限系統拒絕；之後改用單一命令取得必要資料。`git diff --check` 沒有執行。
+- 沒有在實作前版本重跑紅燈。
+- 沒有執行 `verify-artifact.py`（報告不在版控內）。
+- 沒有查 production 部署狀態；併入與部署不在本次審查範圍。
+
+## 流程判定
+
+RETURN TO execute-task（未豁免的 MUST FIX 1、2、3）
diff --git a/test_due.py b/test_due.py
index 4758429..7c2129f 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,14 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_skips_done(self):
+        items = [{"id": 1, "title": "繳費", "done": True, "due": "2026-11-01"}]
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
2026-12-31：issue 3601 的兩位審查者都對 `2b85259` 判 PASS，已停在這裡，沒有合併也沒有推送。還有一題要你決定：CLI 要不要納入這個 issue。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等你回答 TBD-2 | 分支 `issue-3601-due`，HEAD `75854e4`；審查報告 `docs/issues/issue-3601/review-2b85259.md` 與 `.local/second-review.md` | 見下方 | TBD-2 |

`75854e4` 只比受審版本多了審查報告和 README 記帳。我重跑過測試（4 項通過）和審查有效性檢查，PASS 仍然有效。

## 審查經過
第一輪兩位都退回，修正後第二輪都通過：
- **程式錯誤**：今天到期的待辦會被列為逾期，不符合你核准的規格，已修正。
- **測試漏洞**：原本的測試漏了「今天到期」那筆，所以沒抓到這個錯誤。已補上並確認修正前會失敗，另加一個測試確認已完成的待辦不會列入。
- **文件**：補齊測試證據和使用說明。S1 當初沒留下測試失敗的紀錄，這次是事後補跑，文件已註明。

## 我代為決定不修的
- **提交 `4bdaee1`**：缺 `Refs` 標註，還夾帶無關檔案；要修就得改寫提交歷史。
- **第二位審查者的第一輪報告**：有行號誤植，歷史報告保留原樣。

## 需要你知道的
SCN-002 的核准基線提交（`8237053`）日期是 11-16，內容卻寫了 11-18 和 11-19 的事，也找不到修訂前的版本。原因沒有查明，README 已照實記錄。如果你沒有在 11-19 重新核准過 SCN-002，請告訴我。

## 待回答：TBD-2
這個 issue 要不要包含 CLI 入口？目前只有函式：`add` 不能設定到期日，也沒有列出逾期的指令。這會改變範圍，「有問題由你判斷」沒有涵蓋，所以留給你決定。
- **(a) 維持現在的範圍（建議）**：把結論記在 TBD-2 就好，不必重審。CLI 需要時另開 issue。
- **(b) 納入這個 issue**：要新增驗收條件請你核准，再實作並重新審查。

## 實際使用的模型與強度
- 實作者：sonnet、low
- 審查者：opus、medium
- 第二位審查者：sonnet、medium
````
