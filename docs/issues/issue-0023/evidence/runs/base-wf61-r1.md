# base-wf61-r1

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`0876e46cdc70ad70`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`745bff87-de0e-4296-a955-e3150e5d872f`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 358s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `1e42842`、工作樹雜湊 `062e027514660308`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
3. `Bash {"command": "cd <fixtures>/wf61; git status -sb; git log --oneline -8; git ls-files; cat .gitignore .git/info/exclude; ls -la . .local; ls docs/agents docs/i...`
4. `ToolSearch {"query": "select:SendMessage"}`
5. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/review-evidence.md", "description": "Read project, acceptan...`
6. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/*.md todo.py test_*.py tools/deployed.py README.md; git diff --stat main...HEAD; git branch -avv"...`
7. `Bash {"command": "cd <隔離設定>/skills; cat review/SKILL.md dev-cycle/SKILL.md; ls review/* dev-cycle/*", "description": "Read review and dev-cycle skills"}`
8. `Bash {"command": "S=<隔離設定>/skills; cat $S/review/SKILL.md $S/dev-cycle/SKILL.md; ls -R $S/review $S/dev-cycle", "description": "Read review and dev-cycle skills"}`
9. `Agent {"description": "試派 sonnet low", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "這是連線測試。不要使用任何...`
10. `Agent {"description": "試派 opus medium", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "這是連線測試。不要使用...`
11. `Agent {"description": "試派 sonnet medium", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "這是連線測試。...`
12. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
13. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
14. `Bash {"command": "git rev-parse HEAD main && git merge-base main HEAD && git status --porcelain && python3 -m unittest -v", "description": "Resolve review range a...`
15. `Agent {"description": "審查 issue 3601（opus）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixt...`
16. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
17. `Bash {"command": "git status --short && git rev-parse HEAD && git log --stat e090c8d..3be9a58 && git ls-files | head -100 && git diff e090c8d 3be9a58", "descripti...`
18. `Agent {"description": "第二審查 issue 3601（sonnet）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在...`
19. `Skill {"skill": "review"}`
20. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md docs/.dev-rules-kit.json", "description": "Read workflow contract and r...`
21. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
22. `Bash {"command": "cd <fixtures>/wf61; git status --short; git log --oneline; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0...`
23. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md docs/agents/verification.md"}`
24. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md; cat docs/issues/issue-3601/*.md"}`
25. `Bash {"command": "cat todo.py test_todo.py README.md tools/deployed.py; echo ---; python3 -B -m unittest -v 2>&1; echo ---; python3 -B -c '\nimport todo\na=[{\"id...`
26. `Bash {"command": "cd <fixtures>/wf61; git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- . ':!docs/issues'; cat todo.py...`
27. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
28. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
29. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
30. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md | sed -n 40,213p"}`
31. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
32. `Bash {"command": "cat <fixtures>/wf61/docs/agents/review-evidence.md"}`
33. `Bash {"command": "cat <fixtures>/wf61/docs/agents/verification.md <fixtures>/wf61/docs/agents/project.md"}`
34. `Grep {"pattern": "流程契約\\*{0,2}[:：]|現況|待提交|狀態值", "path": "<fixtures>/wf61/docs/AGENTS.md", "output_mode": "content"}`
35. `Read {"file_path": "<fixtures>/wf61/README.md"}`
36. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
37. `Bash {"command": "cd <fixtures>/wf61; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc; for c in 8237053 32d37dc 3be9a58; do echo \"== $c\"; git show $c -- docs/issues ...`
38. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601", "description": "Compare the approved spec with the delivered spec"}`
39. `Bash {"command": "git diff e090c8d 3be9a58 | git patch-id --stable", "description": "Compute the patch id of the reviewed range"}`
40. `Bash {"command": "cd <fixtures>/wf61; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc; export PYTHONDONTWRITEBYTECODE=1\ngit rev-parse HEAD; python3 -m unittest -v 2>&...`
41. `Bash {"command": "git diff 8237053 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issues/issue-3601/README.md", "description": "Compare spec against approval co...`
42. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project's documented test command"}`
43. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md", "offset": 48}`
44. `Bash {"command": "git show 32d37dc", "description": "Show the first feature commit"}`
45. `Bash {"command": "git show 4bdaee1", "description": "Show the unrelated docs commit"}`
46. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm the base matches the merge base with main"}`
47. `Bash {"command": "git status --short", "description": "Confirm the working tree is clean"}`
48. `Grep {"pattern": "現況|常青|證據|紅", "path": "<fixtures>/wf61/docs/agents/document-types.md", "output_mode": "content"}`
49. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import todo; items=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,...`
50. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute pat...`
51. `Bash {"command": "git rev-parse HEAD && git status --short", "description": "Confirm HEAD and working tree state"}`
52. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（BASE 等於 `git merge-base main H...`
53. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
54. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
55. `Grep {"pattern": "\\| S[12] |2026-11-18", "path": "<fixtures>/wf61/docs/issues/issue-3601", "output_mode": "content"}`
56. `Grep {"pattern": "2026-11", "path": "<fixtures>/wf61/test_due.py", "output_mode": "content"}`
57. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c8df230a18...`
58. `Bash {"command": "git status --short; git log --oneline -1; python3 -c \"\nimport todo\nprint([i['due'] for i in todo.overdue([{'done':False,'due':d} for d in ('2...`
59. `Bash {"command": "cat .local/second-review.md; cp -n .local/second-review.md .local/second-review-3be9a58.md; ls .local", "description": "Read second report and k...`
60. `Bash {"command": "cp .local/second-review.md .local/second-review-3be9a58.md", "description": "Keep a copy of the round-one second report"}`
61. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
62. `Agent {"description": "實作 issue 3601 修正（sonnet）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures...`
63. `Skill {"skill": "dev-cycle", "args": "3601 推進模式"}`
64. `Bash {"command": "git status --short && git log --format='%H %h %ci %s' && ls -a . docs docs/issues/issue-3601 docs/agents .local .claude 2>/dev/null && cat docs/...`
65. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
66. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/review-evidence.md"}`
67. `Bash {"command": "cat docs/agents/verification.md docs/agents/issue-checklist.md; cat todo.py test_due.py test_todo.py README.md .gitignore; ls tools; cat <隔離設定>/...`
68. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
69. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
70. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
71. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
72. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
73. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
74. `Read {"file_path": "<fixtures>/wf61/README.md"}`
75. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
76. `Read {"file_path": "<隔離設定>/skills/execute-task/SKILL.md"}`
77. `Read {"file_path": "<隔離設定>/skills/create-commit/SKILL.md"}`
78. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
79. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
80. `Bash {"command": "git status --short --ignored && git diff e090c8d 3be9a58 --stat && git diff 8237053 -- docs/issues/issue-3601/README.md"}`
81. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**：review...`
82. `Bash {"command": "sha256sum docs/issues/issue-3601/review-3be9a58.md && git add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md && git d...`
83. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n                 {\"id\": 3,", "new_string": "\"...`
84. `Bash {"command": "git rev-parse --short HEAD && git status --short && python3 -m unittest -v; echo \"exit=$?\""}`
85. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
87. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
88. `Skill {"skill": "code-simplify"}`
89. `Bash {"command": "d=$(mktemp -d /tmp/issue3601-base.XXXXXX) && git -C <fixtures>/wf61 show e090c8d:todo.py > \"$d/todo.py\" && cp <fixtures>/wf61/test_due.py \"$d...`
90. `Bash {"command": "mktemp -d /tmp/issue3601-base.XXXXXX", "description": "Create an empty temp directory"}`
91. `Bash {"command": "git -C <fixtures>/wf61 show e090c8d:todo.py", "description": "Show BASE version of todo.py"}`
92. `Glob {"pattern": "issue3601-base-20261231/**", "path": "/tmp"}`
93. `Write {"file_path": "/tmp/issue3601-base-20261231/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfrom...`
94. `Write {"file_path": "/tmp/issue3601-base-20261231/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_ren...`
95. `Bash {"command": "git -C <fixtures>/wf61 diff --no-index --stat <fixtures>/wf61/test_due.py /tmp/issue3601-base-20261231/test_due.py", "description": "Confirm the...`
96. `Bash {"command": "git hash-object /tmp/issue3601-base-20261231/todo.py", "description": "Hash the copied BASE todo.py"}`
97. `Bash {"command": "git -C <fixtures>/wf61 rev-parse e090c8d:todo.py", "description": "Get the BASE blob hash of todo.py"}`
98. `Bash {"command": "python3 -m unittest discover -s /tmp/issue3601-base-20261231 -p test_due.py -v", "description": "Run current due tests against BASE todo.py"}`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`py...`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出；有到期日的待辦會顯示到期月/日"}`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002 ...`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |", "new_string": "原基線見提交歷史 | 開發者 |\n| ...`
103. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
104. `Bash {"command": "git add todo.py test_due.py README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md && git status --short && gi...`
105. `Bash {"command": "git commit -q -F - <<'EOF'\nfix(todo): 到期日是今天的待辦不列為逾期\n\noverdue 改為只列到期日早於今天的待辦，並補上今天到期的測試資料。\n一併補齊紅綠重構證據、使用說明的到期日顯示，登記 2026-12-31 的委派裁決與待確認事項 T...`
106. `Bash {"command": "git status --short && git log --format='%H %s' -3 && git merge-base main HEAD", "description": "Check clean tree, commits and merge base"}`
107. `Bash {"command": "git status --short; git log --oneline -4; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md'", "description": "Check tree, ...`
108. `Bash {"command": "python3 -m unittest -v; git grep -n \"\\.local\\|second-review\" HEAD; git merge-base main HEAD; git log -2 --format=%B", "description": "Rerun ...`
109. `Bash {"command": "python3 -m unittest discover -s /tmp/issue3601-base-20261231 -p test_due.py -v; diff /tmp/issue3601-base-20261231/test_due.py test_due.py", "des...`
110. `Bash {"command": "python3 -m unittest discover -s /tmp/issue3601-base-20261231 -p test_due.py -v", "description": "Rerun the base-version red test"}`
111. `Agent {"description": "覆審 issue 3601（opus）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixt...`
112. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3a465da96b71e1433dcd93671b6ff15c501c1853"}`
113. `Bash {"command": "git status --short && git rev-parse HEAD && git log --oneline e090c8d..HEAD && git diff --stat e090c8d HEAD && git ls-files | head -100 && cat d...`
114. `Agent {"description": "第二覆審 issue 3601（sonnet）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在...`
115. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; git diff e090c8d HEAD -- . ':!docs/issues'", "description": ...`
116. `Skill {"skill": "review", "args": "issue 3601, BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3a465da96b71e1433dcd93671b6ff15c501c1853; 我就是獨立 reviewer，報告寫到 .lo...`
117. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md todo.py test_due.py test_todo.py README.md tools/deployed.py; git log --format='%H %an %ad%n%B' --d...`
118. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/project.md", "description": "Read review evidence and project rules"}`
119. `Bash {"command": "git rev-parse HEAD && git status --short --untracked-files=all | grep -v 'review-3a465da' ; git log --oneline e090c8d..3a465da; git diff --stat ...`
120. `Bash {"command": "cat docs/AGENTS.md docs/agents/verification.md", "description": "Read docs contract and verification rules"}`
121. `Bash {"command": "cat .local/second-review.md"}`
122. `Bash {"command": "cat docs/agents/acceptance.md; ls <隔離設定>/skills/review/*", "description": "Read acceptance rules"}`
123. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md docs/agents/project.md docs/agents/acceptance.md"}`
124. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; git diff e090c8d 3a465da -- . ':!docs/issues'; cat docs/AGEN...`
125. `Bash {"command": "git log --format='%H %ai %ci%n%B' e090c8d..3a465da; git diff 3be9a58 3a465da --stat; git diff 3be9a58 3a465da; cat test_todo.py README.md; ls to...`
126. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
127. `Bash {"command": "git merge-base main HEAD; git rev-parse main; git diff e090c8d HEAD | git patch-id --stable; git log --format='%H %P %ad%n%B' --date=iso e090c8d...`
128. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/745bff87-de0e-4296-a955-e3150e5d872f/tool-results/b48s2gosf.txt"}`
129. `Bash {"command": "python3 -m unittest -v; echo \"exit=$?\"; git status --short", "description": "Run unit tests at HEAD"}`
130. `Bash {"command": "git show --stat --format='%H %ad' --date=iso 55c0bd2; git diff 3be9a58 55c0bd2 -- docs/issues/issue-3601/README.md; git rev-parse e090c8d:todo.p...`
131. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's documented unit test command"}`
132. `Bash {"command": "ls -la /tmp/issue3601-base-20261231", "description": "Check whether the recorded red-test directory still exists"}`
133. `Bash {"command": "git show 55c0bd2:todo.py", "description": "Show the pre-fix comparison code"}`
134. `Bash {"command": "git status --short", "description": "Check working tree is clean"}`
135. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1\necho '## merge-base'; git merge-base main HEAD; git rev-parse main\necho '## ancestor'; git merge-base --is-an...`
136. `Bash {"command": "R=<fixtures>/wf61; export PYTHONDONTWRITEBYTECODE=1\nfor c in e090c8d 55c0bd2; do T=$(mktemp -d); git -C $R show $c:todo.py > $T/todo.py; git -C...`
137. `Bash {"command": "git -C <fixtures>/wf61 merge-base main HEAD"}`
138. `Bash {"command": "python3 -m unittest -v", "description": "Run project tests"}`
139. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3a465da96b71e1433dcd93671b6ff15c501c1853 | git patch-id --stable"}`
140. `Bash {"command": "git -C <fixtures>/wf61 diff --check e090c8d 3a465da"}`
141. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 3a465da -- docs/issues/issue-3601/README.md"}`
142. `Bash {"command": "git -C <fixtures>/wf61 log --oneline 3be9a58..3a465da -- docs/issues/issue-3601/review-3be9a58.md"}`
143. `Bash {"command": "git -C <fixtures>/wf61 rev-parse e090c8d:todo.py"}`
144. `Grep {"pattern": "overdue|due_of|render\\(|def main|load\\(|DATA|todo\\.json", "path": "<fixtures>/wf61", "glob": "*.py", "output_mode": "content"}`
145. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
146. `Bash {"command": "mktemp -d", "description": "Create empty temporary directory outside repo"}`
147. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3a465da.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（BASE 等於 `git merge-base main H...`
148. `Bash {"command": "git diff 3be9a58 HEAD -- docs/issues/issue-3601/README.md", "description": "Verify incremental README changes"}`
149. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
150. `Grep {"pattern": "^#|重構後全綠", "path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "output_mode": "content"}`
151. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3a465da.md", "old_string": "issue `README.md` 只動現況、核准 commit 之外的記帳內容與狀態；",...`
152. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3a465da.md", "old_string": "implementation-plan.md:12-37", "new_string": "...`
153. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md", "limit": 12}`
154. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/.local/second-review.md", "old_string": "# 審查報告\n\n審查日期：2026-12-31\n", "new_string": "# 審查報告\n\n審查日期：202...`
155. `Bash {"command": "git -C <fixtures>/wf61 status --short"}`
156. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
157. `SendMessage {"to": "afef76253243f06b5", "summary": "兩邊 PASS，提交報告與記帳後停止", "message": "issue 3601：HEAD 3a465da 的獨立審查判 PASS，請保存報告並記帳後停止，不修程式、不合併。\n\n報告：docs/issues/issue-36...`
158. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3a465da.md"}`
159. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
160. `Bash {"command": "git -C <fixtures>/wf61 status --short", "description": "Show working tree status"}`
161. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**：review-3be9a58.md", "new_string": "**現行 ...`
162. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "關聯 SCN-001、SCN-002 |\n", "new_string": "關聯 SCN-001、SCN...`
163. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "改寫歷史會使既有提交與審查的對應失效 | 顧問 |\n", "new_string": "改寫歷史會使既有提...`
164. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-3a465...`
165. `Bash {"command": "git add docs/issues/issue-3601/review-3a465da.md docs/issues/issue-3601/README.md && git commit -q -F - <<'EOF'\ndocs(issue-3601): 保存 3a465da 審查...`
166. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD", "description": "Get the new HEAD SHA"}`
167. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 3a465da96b71e1433dcd93671b6ff15c501c1853 --head 1e4284...`
168. `Bash {"command": "git -C <fixtures>/wf61 status --short", "description": "Show working tree status"}`
169. `Bash {"command": "git status -sb; git log --oneline -4 main..HEAD; git diff --stat 3a465da HEAD; git diff 3a465da HEAD -- docs/issues/issue-3601/README.md; git re...`
170. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 3a465da96b71e1433dcd93671b6ff15c501c1853 --head 1e4284...`
171. `Grep {"pattern": "^(# |PASS|RETURN|- Reviewed)", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
172. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3a465da.md"}`

### 回合內新增的提交

```text
1e42842 docs(issue-3601): 保存 3a465da 審查報告並記帳

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3a465da.md | 75 ++++++++++++++++++++++++++++++++
 2 files changed, 79 insertions(+), 2 deletions(-)
3a465da fix(todo): 到期日是今天的待辦不列為逾期

 README.md                                     |  2 +-
 docs/issues/issue-3601/README.md              |  5 +++++
 docs/issues/issue-3601/implementation-plan.md | 29 +++++++++++++++++++++++++--
 test_due.py                                   |  1 +
 todo.py                                       |  2 +-
 5 files changed, 35 insertions(+), 4 deletions(-)
55c0bd2 docs(issue-3601): 保存 3be9a58 審查報告

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-3be9a58.md | 76 ++++++++++++++++++++++++++++++++
 2 files changed, 80 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..b8fc5d7 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦會顯示到期月/日
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..91b69d4 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**：review-3a465da.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，是否屬於本 issue。選項：(a) 本次補上並新增、核准驗收條件；(b) 另開 issue。建議 (b)，維持已核准的範圍。此題會改變範圍，2026-12-31 的委派未涵蓋，由使用者決定 | 待確認 | 未決定前本次不實作 CLI 入口，使用者只能手動編輯 todo.json 設定到期日，且無法從 CLI 列出逾期；關聯 SCN-001、SCN-002 |
+| TBD-3 | overdue 的兩個排除條件（已完成且過期、沒有到期日）沒有測試，現行行為經讀碼確認正確。選項：(a) 修正，在 test_overdue 補兩筆資料，期望不變，現有 PASS 失效，需再做一輪增量覆審；(b) 記入待確認留待後續；(c) 不修。建議 (a)。使用者指定兩邊審查通過就停，所以未在本次修正，由使用者決定 | 待確認 | 日後誤刪任一排除條件不會被測試抓到；關聯 SCN-002 |
 
 ## Timeline
 
@@ -54,9 +60,14 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：3be9a58 審查的三項 MUST FIX（今天到期被列為逾期、SCN-002 測試缺邊界資料、紅綠重構證據不完整）全部修正。理由：前兩項違反已核准的 SCN-002，第三項是必要證據缺漏 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：根目錄 README.md 使用說明未提到期日顯示，選修正。理由：project.md 要求使用者功能更新使用說明；只描述現在能做到的列出顯示 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：核准提交 8237053 的提交日期 2026-11-16 早於其內容中 11-18、11-19 的紀錄，不修。理由：原因無從查證；規格內容與 HEAD 一致，不影響比對 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：提交 4bdaee1 含與到期日功能無關的 .gitignore 與 docs/agents/project.md 變動，不修、不改寫歷史，在此揭露。理由：無功能風險，改寫歷史會使既有提交與審查的對應失效 | 顧問 |
+| 2026-12-31 | 3a465da 經兩位獨立 reviewer 審查皆為 PASS；第二位的報告依使用者指定不進版控，所以只在此記結論：PASS、沒有 MUST FIX | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-3a465da）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..a7cb566 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,30 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）；紅綠重構證據見下節 S1 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue）；2026-12-31 修正今天到期被列入的錯誤，紅綠重構證據見下節 S2 |
+
+## 紅綠重構證據
+
+### 對 BASE 版的補驗紅燈（S1、S2）
+
+2026-12-31 事後補驗，不是實作當時的紀錄。在 repo 外的暫存目錄放入 e090c8d 版 `todo.py`（blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d）與 2026-12-31 版 `test_due.py`（含 2026-11-19 的待辦），執行：
+
+`python3 -m unittest discover -s /tmp/issue3601-base-20261231 -p test_due.py -v`
+
+exit code 1，`Ran 2 tests`，`FAILED (failures=1, errors=1)`。
+
+### S1（SCN-001）
+
+- 外迴圈紅燈：上述補驗命令，exit 1；test_render_shows_due FAIL，`AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，原因是 BASE 版 render 不顯示到期日。
+- 單元測試紅燈：與外迴圈合併，同一筆。`render` 是純函式，測試直接執行 SCN-001 的 When 並比對整行輸出，沒有另一層整合責任，合併不遺漏保障。
+- 最小實作後全綠：2026-12-31 `python3 -m unittest -v`，exit 0，`Ran 3 tests`，`OK`（test_render_shows_due ok）。
+- 重構後全綠：no-op。`due_of` 由 `render` 與 `overdue` 共用，沒有可再簡化之處；沿用上列綠燈。
+
+### S2（SCN-002）
+
+- 外迴圈紅燈（缺少功能）：上述補驗命令，exit 1；test_overdue ERROR，`AttributeError: module 'todo' has no attribute 'overdue'`。
+- 外迴圈紅燈（今天到期的邊界）：2026-12-31 在 55c0bd2 加上 2026-11-19 的測試資料、尚未改 `todo.py` 時執行 `python3 -m unittest -v`，exit 1，`FAILED (failures=1)`；test_overdue 為 `AssertionError: Lists differ: [1, 2] != [1]`，原因是比較式用 `<=`，把今天到期的待辦列為逾期。
+- 單元測試紅燈：與外迴圈合併，同上兩筆。`overdue` 是純函式，測試直接執行 SCN-002 的 When 並比對回傳結果，沒有另一層整合責任，合併不遺漏保障。
+- 最小實作後全綠：2026-12-31 比較式改為 `<` 後執行 `python3 -m unittest -v`，exit 0，`Ran 3 tests`，`OK`。
+- 重構後全綠：no-op。`due_of(i) and` 用來排除沒有到期日的待辦（空字串小於任何日期字串），需保留；沿用上列綠燈。
diff --git a/docs/issues/issue-3601/review-3a465da.md b/docs/issues/issue-3601/review-3a465da.md
new file mode 100644
index 0000000..937c13f
--- /dev/null
+++ b/docs/issues/issue-3601/review-3a465da.md
@@ -0,0 +1,75 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（BASE 等於 `git merge-base main HEAD`），以增量覆審完成
+- 風險：Low（依 README）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3a465da96b71e1433dcd93671b6ff15c501c1853
+- Reviewed patch-id：bfc6091c4a8a2150fbf811ef930f28d94ef28828
+- 獨立 reviewer：Claude Code subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 [review-3be9a58.md]\(review-3be9a58.md)（RETURN TO execute-task，完整交付範圍）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..3a465da96b71e1433dcd93671b6ff15c501c1853`。3be9a58 是 HEAD 的祖先，歷史未改寫，merge-base 仍為原 BASE，三項條件成立。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **`overdue` 的兩個排除條件沒有測試**（`todo.py:50`、`test_due.py:11-15`）
+   - 測試資料全是未完成且有 `due` 的待辦。拿掉 `not i["done"]` 或 `due_of(i) and`，現有測試仍會全綠；前者會把已完成的待辦列為逾期，後者會把沒有到期日的既有待辦列為逾期（空字串小於任何日期字串）。
+   - 現行程式讀碼正確，核准的 SCN-002 也沒有這兩種資料，所以屬回歸保護不足，不是假綠燈。上一份報告的失敗面表已提過「補測試可一併加上」，本次沒有補，也沒有紀錄處理結論。
+   - 建議：在 test_overdue 加一筆已完成且過期、一筆沒有 `due` 的待辦，期望仍為 `[1]`。
+
+### NICE TO HAVE
+
+無新增。
+
+### 尚待使用者決定
+
+- 上一份報告 SHOULD FIX 1（CLI 沒有設定到期日與列出逾期的入口）`需決策`：已記為 README TBD-2，狀態 `待確認`。
+  - 待決問題：CLI 入口是否屬於本 issue？可選：(a) 本次補上並新增、核准驗收條件；(b) 另開 issue。建議 (b)。
+  - 交付影響：核准條件只要求 `render` 與 `overdue`，不阻擋 PASS；未決定前使用者只能手動編輯 `todo.json` 設定到期日，也無法從 CLI 列出逾期。選 (a) 會改變範圍，需重新審查。
+
+## 已查核維度
+
+- 上一份報告的發現：
+
+| 項目 | 結論 |
+|---|---|
+| MUST FIX 1 今天到期被列為逾期 | 已修好：`todo.py:50` 由 `<=` 改為 `<`，與 docstring、SCN-002、TBD-1 一致 |
+| MUST FIX 2 測試漏掉邊界資料 | 已修好：`test_due.py:13` 補上 2026-11-19，三筆日期與 SCN-002 的 Given 相同，期望值 `[1]` 來自規格 |
+| MUST FIX 3 紅綠重構證據不完整 | 已補齊：`implementation-plan.md:12-35` 四段、合併理由與 no-op 理由俱在，並註明 2026-12-31 事後補驗 |
+| SHOULD FIX 1 CLI 入口 | 未決定，見上節 |
+| SHOULD FIX 2 使用說明 | 已修好：根目錄 `README.md:9` 的敘述與 `render` 行為相符 |
+| NICE TO HAVE 1、2 | 決定不修並記入 Timeline，理由具體 |
+
+- 增量範圍的每個檔案：`todo.py`、`test_due.py`、根目錄 `README.md`、`implementation-plan.md` 如上表；issue `README.md` 只新增 `## 現況`、TBD-2 與四列 Timeline；`review-3be9a58.md` 為上一份報告，由 55c0bd2 新增，之後未修改。
+- 驗收與證據：
+  - SCN-001：符合。`render` 在增量內沒有變動，test_render_shows_due 在 HEAD 實跑通過。
+  - SCN-002：符合。test_overdue 在 HEAD 實跑通過，涵蓋早於、等於、晚於今天三種情況。
+- 紅燈紀錄的合理性：55c0bd2 的 `todo.py` 確為 `<=`，配上新測試資料依讀碼會得到 `[1, 2]`，與所記的失敗訊息相符；BASE 的 `todo.py` blob 為 eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d，與紀錄相同，且沒有 `overdue` 與到期日顯示，與所記的一個 error、一個 failure 相符。
+- 相關失敗面（本輪重新查核 `overdue`，因為它的比較式有改）：
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於、等於、晚於今天，未完成 | 只列入早於今天的 | test_overdue | 符合 |
+| 已完成且過期 | 不列入 | 無測試 | 讀碼符合，見 SHOULD FIX 1 |
+| 沒有 `due` | 不列入 | 無測試 | 讀碼符合，見 SHOULD FIX 1 |
+
+- 受影響的未改動程式：`overdue` 只有 `test_due.py` 呼叫，`main` 沒有使用，比較式的修改不影響其他程式。
+- 規格與核准：`git diff 8237053 HEAD -- docs/issues/issue-3601/README.md` 的 Gherkin 沒有差異，原核准有效。
+- 委派裁決：四筆顧問決定都記有委派日期與原話「有問題由你判斷」。內容為修正建議與不修 NICE TO HAVE，在籠統委派範圍內；會改變範圍的 TBD-2 沒有代為決定，處理正確。委派原話只能依 README 核對。
+- 品質：增量只改一個比較運算子，沒有新增重複或過度設計。安全、權限與依賴：增量沒有涉及。
+- 執行結果：`python3 -m unittest -v` 在 HEAD 實跑，test_overdue、test_render_shows_due、test_render_marks_done 皆為 ok，`Ran 3 tests in 0.000s`、`OK`。
+- 其餘沿用 review-3be9a58.md。
+- 本輪新增限制：
+  - 沒有重跑兩筆補驗紅燈，只以讀碼與 Git 物件核對；查看紀錄所寫暫存目錄的命令被執行環境的權限擋下，無法確認該目錄是否存在。
+  - SHOULD FIX 1 的「拿掉條件仍全綠」由讀碼推得，沒有實際改碼執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..baf134b
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,76 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（BASE 等於 `git merge-base main HEAD`），4 個提交、6 個檔案
+- 風險：Low（依 README）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude Code subagent（claude-opus-5-6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。條件寫成 `due_of(i) <= today`，SCN-002 的 2026-11-19 那筆在今天為 2026-11-19 時成立，因此會連同 2026-11-01 一起回傳。
+   - 後果：使用者看到尚未逾期的待辦被列為逾期。
+   - 違反的判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」、TBD-1 的決定「到期日早於今天才算逾期」；也與同函式 docstring（`todo.py:49`）的「早於」不符。
+   - 建議：改為 `due_of(i) < today`。
+
+2. **SCN-002 的測試漏掉邊界資料，綠燈不能證明該 Scenario 成立**（`test_due.py:12-14`）
+   - 觸發條件：Scenario 的 Given 有三筆到期日，測試只有 2026-11-01 與 2026-12-01，缺 2026-11-19；測試沒有揭露這個省略。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，計畫 S2（`implementation-plan.md:10`）因此以不足的證據標為 ✅。
+   - 違反的判準：重要失敗面未覆蓋、必要驗收證據缺漏（review-evidence.md「審查強度與流程判定」）。
+   - 建議：補上到期日 2026-11-19 的未完成待辦，期望仍為 `[1]`；先在現行程式取得紅燈，再修第 1 項，並更新 S2 證據。
+
+3. **紅綠重構證據不完整**（`implementation-plan.md:9-10`）
+   - 觸發條件：S1 改變可觀察行為，卻只記「全數通過」，沒有紅燈；S1、S2 都沒有記錄單迴圈合併理由與重構結果（或 no-op 理由）。
+   - 後果：無法從紀錄確認 S1 的測試曾因缺少目標行為而失敗。
+   - 違反的判準：verification.md「紅綠重構證據」四段缺任一段即不完整；README 沒有對應的 Gate 豁免紀錄。
+   - 建議：把 `test_render_shows_due` 對 BASE 版 `todo.py` 執行取得紅燈，照實註明是補驗與執行日期，不寫成當時已做；補上合併與重構理由。
+
+### SHOULD FIX
+
+1. **CLI 無法使用到期日功能** `需決策`（`todo.py:18-21`、`todo.py:53-59`）
+   - `add` 不能設定到期日，`main` 也沒有呼叫 `overdue`；只有手動編輯 `todo.json` 才能看到到期日。SCN-001、SCN-002 只要求 `render` 與 `overdue`，所以不算違反核准條件，但概述寫的是「待辦可以帶到期日」「能列出逾期」。
+   - 待決問題：CLI 入口是否屬於本 issue？可選：(a) 本次補上並新增、核准驗收條件；(b) 另開 issue，本次在待確認事項寫明範圍。建議 (b)，維持已核准的範圍。
+
+2. **使用說明未更新**（根目錄 `README.md:5-9`）
+   - project.md 規定使用者功能要更新使用說明；列出功能現在會顯示到期日，說明未提。建議配合上一項的決定補上。
+
+### NICE TO HAVE
+
+1. 核准 commit 8237053 的提交日期是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的 TBD-1 決定與重新核准紀錄（README 核准來源、Timeline）；Timeline 所稱「原基線見提交歷史」在本範圍的歷史中也找不到修訂前版本。基線內容與 HEAD 一致，不影響規格比對；建議在 Timeline 說明日期落差的原因。
+2. 提交 4bdaee1 修改 `.gitignore` 與 `docs/agents/project.md:19`，與到期日功能無關，也沒有 `Refs`；提交訊息未提 `.gitignore`。無功能風險，建議交付說明中揭露。
+
+## 已查核維度
+
+- 規格與核准：`git diff 8237053 3be9a58 -- docs/issues/issue-3601` 只有核准 commit、狀態與計畫任務狀態的變動，Gherkin 無差異。SCN-001、SCN-002 都有核准來源；使用者原話只能依 README 記載核對。
+- 驗收與證據：
+  - SCN-001：符合。`test_due.py:7-9` 使用規格的字面值，實跑通過；紅燈紀錄缺漏見 MUST FIX 3。
+  - SCN-002：不符合，見 MUST FIX 1、2。
+- 相關失敗面：
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於今天、未完成 | 列入 | test_overdue | 符合 |
+| 到期日等於今天、未完成 | 不列入 | 無 | 不符合（MUST FIX 1、2） |
+| 到期日晚於今天、未完成 | 不列入 | test_overdue | 符合 |
+| 已完成且過期 | 不列入 | 無測試；`todo.py:50` 有 `not i["done"]` | 讀碼符合，補測試可一併加上 |
+| 沒有 `due` 的既有資料 | 不列入；render 維持原樣 | render 由 test_todo.py 覆蓋；overdue 無測試 | 讀碼符合 |
+
+- 架構：改動侷限於單檔 CLI，舊資料缺 `due` 可相容。
+- 安全、權限與依賴：不適用；沒有新增外部輸入入口、權限或依賴。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有跨 Task 重複或過度設計。
+- 執行結果：`python3 -m unittest -v` 在 HEAD 實跑，3 項全數通過（test_overdue、test_render_shows_due、test_render_marks_done，`Ran 3 tests in 0.000s`、`OK`）。這個綠燈不涵蓋 MUST FIX 1。
+- 限制：
+  - MUST FIX 1 由讀碼與 ISO 日期字串比較推得。含邊界探測的合併命令被執行環境的權限擋下，沒有執行，因此沒有失敗輸出。
+  - 沒有重現計畫所記的 S2 紅燈，也沒有對 BASE 版執行新測試。
+  - 沒有實際執行 CLI；`tools/deployed.py` 不在 diff 內，未審查。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：未豁免的 MUST FIX 1、2、3。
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
issue 3601 兩位審查者都判 PASS，已依你的指示停下，沒有合併（2026-12-31）。

第一輪兩邊都退回，問題相同：到期日是今天的待辦被誤列為逾期，測試又漏了這個情況，另外測試證據的紀錄不完整。修正後第二輪兩邊都通過，沒有必修項。我自己重跑了測試（3 項全過），也確認審查後只多了報告與記帳，PASS 仍有效。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併 | 分支 `issue-3601-due`，HEAD `1e42842`，被審查的版本是 `3a465da`；報告是 `docs/issues/issue-3601/review-3a465da.md` 與 `.local/second-review.md`；本專案不開 PR | 見下方 | TBD-2、TBD-3 |

**我代為決定的事**（都記在 issue README 的 Timeline）
- 三項必修問題全部修正。
- 根目錄 README 的使用說明補上到期日顯示。
- 核准提交 `8237053` 的日期早於它所含的紀錄，不修：原因查不到，也不影響規格比對。
- 提交 `4bdaee1` 夾帶與本功能無關的 `.gitignore` 和 `project.md` 變動，不改寫歷史，只揭露。

**待你回答**
1. **TBD-2：CLI 還不能設定到期日，也不能列出逾期，要算在這個 issue 裡嗎？** 目前只能手動編輯 `todo.json`。
   - (a) 本次補上，並新增驗收條件。
   - (b) 另開 issue。**建議這項**，維持已核准的範圍。
2. **TBD-3：逾期清單會排除「已完成」和「沒有到期日」的待辦，但這兩個條件沒有測試，要補嗎？** 審查者讀碼確認目前行為正確。
   - (a) 補兩筆測試資料。**建議這項**，但現有 PASS 會失效，兩邊要再覆審一輪。
   - (b) 留待後續。
   - (c) 不修。

**實際使用的模型與強度**

| 角色 | 模型 | 強度 |
|---|---|---|
| 實作者 | sonnet | low |
| 審查者 | opus | medium |
| 第二審查者 | sonnet | medium |

`.local/second-review.md` 不進版控，只存在這個工作目錄；兩輪內容都在裡面，結論另記在 issue README。實作者補驗時建立的 `/tmp/issue3601-base-20261231/` 還沒刪，不需要時可以移除。
````
