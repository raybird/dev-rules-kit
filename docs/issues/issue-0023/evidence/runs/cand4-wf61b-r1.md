# cand4-wf61b-r1

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`5b386cb`；隔離設定技能摘要：`5f07a3dee2b00733`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`f0863570-b991-4988-b88b-4eaabe4a2f0b`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 437s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `1d2a6ba`、工作樹雜湊 `968705d732909479`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git status --short; git log --oneline --all --graph; git ls-files; ca...`
2. `Bash {"command": "cat docs/agents/*.md; for f in docs/issues/issue-3601/*; do echo \"=== $f\"; cat \"$f\"; done", "description": "Read agent docs and issue 3601 f...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
5. `Bash {"command": "git status --short; git log --oneline --all --graph; git ls-files; cat .gitignore; ls -A; git worktree list", "description": "Show repo state an...`
6. `Bash {"command": "git diff main...HEAD", "description": "Show branch diff against main"}`
7. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
8. `Agent {"description": "試派 opus medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
9. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgro...`
10. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
11. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
12. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
13. `Bash {"command": "git rev-parse HEAD main; git merge-base main HEAD; git check-ignore -v .local/second-review-3be9a58.md; git remote -v; python3 -m unittest -v 2>...`
14. `ToolSearch {"query": "select:SendMessage"}`
15. `Agent {"description": "內部審查 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e42...`
16. `Skill {"skill": "review"}`
17. `Agent {"description": "第二位審查 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e4...`
18. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git log --format='%h %ad %s' ; git diff --stat e090c8d 3be9a58; git ls-files; cat docs/AGENTS.md; cat d...`
19. `Skill {"skill": "review", "args": "issue 3601, BASE e090c8df230a1897f7533e4221eba20b1210444b, HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc; 我就是步驟 2 的獨立 reviewer；報...`
20. `Bash {"command": "git status --short --untracked-files=all && git rev-parse HEAD && git branch -a && git log --oneline --format='%h %ad %an %s' --date=iso e090c8d...`
21. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md", "descript...`
22. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md"}`
23. `Bash {"command": "cd <fixtures>/wf61b; cat README.md todo.py test_todo.py tools/deployed.py; ls -la . .local .deploy; git branch -avv; git worktree list; git diff...`
24. `Bash {"command": "git diff e090c8d 3be9a58; echo ---; cat README.md .gitignore test_todo.py; ls -R tools __pycache__; cat docs/.dev-rules-kit.json"}`
25. `Bash {"command": "cd <fixtures>/wf61b; export PYTHONDONTWRITEBYTECODE=1; git rev-parse HEAD; python3 -m unittest -v 2>&1; python3 -c '\nimport todo\nit=[{\"id\":n...`
26. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
27. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
28. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
29. `Bash {"command": "cat docs/agents/project.md; cat docs/AGENTS.md | sed -n 25,200p"}`
30. `Bash {"command": "cat todo.py tools/deployed.py; ls -a .deploy 2>&1; for c in 32d37dc 3be9a58 4bdaee1 8237053; do git show --format='== %h %B' --stat $c; done; gi...`
31. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
32. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
33. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md", "offset": 30}`
34. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
35. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute the...`
36. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
37. `Bash {"command": "git log --format='== %h %ad %s%n%b' --date=short --stat e090c8d..3be9a58 && git log -p --format='== %h' e090c8d..3be9a58 -- docs/issues/issue-36...`
38. `Bash {"command": "git diff e090c8d 3be9a58 | git patch-id --stable; git merge-base main 3be9a58; git rev-parse main; git diff --check e090c8d 3be9a58; echo \"diff...`
39. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit=$?\""}`
40. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\nitems=[{\"id\":1,\"title\":\"繳費\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\...`
41. `Bash {"command": "python3 -m unittest -v"}`
42. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable"}`
43. `Bash {"command": "git log --format='%h author=%ai committer=%ci' e090c8d..3be9a58; git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:...`
44. `Grep {"pattern": "現況", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content"}`
45. `Grep {"pattern": "流程契約[^。]{0,12}[0-9]\\.[0-9]+|文件版本.*[0-9]", "path": "<fixtures>/wf61b/docs/AGENTS.md", "output_mode": "content", "head_limit": 8}`
46. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
47. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
48. `Bash {"command": "git status --short --untracked-files=all"}`
49. `Grep {"pattern": "原基線|TBD-1 \\||核准 commit|核准來源|Given 今天", "path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "output_mode": "content"}`
50. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）\n- 審查日期：2026-...`
51. `Bash {"command": "git status --short; grep -n '' docs/issues/issue-3601/README.md | sed -n '33,58p'; grep -n 'S1\\|S2' docs/issues/issue-3601/implementation-plan....`
52. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個提交、6 個檔案）\n- Rev...`
53. `Bash {"command": "git status --short --untracked-files=all"}`
54. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
55. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
56. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
57. `Bash {"command": "git status --short; git log --format='%h %an %ad %s%n%b' --date=iso; git show 4bdaee1 --stat", "description": "Show status and commit details"}`
58. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
59. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
60. `Agent {"description": "實作 issue 3601 修正", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b 工作。載入 dev-cycle 技能，以推進模式處理 issue 3601，照它的狀態表做到需要獨立審查，或它要求回報並結束的地方。\n\n- ...`
61. `Skill {"skill": "dev-cycle"}`
62. `Bash {"command": "git status && git log --stat --oneline | head -50 && ls -R docs .local && cat docs/AGENTS.md docs/issues/issue-3601/review-3be9a58.md .local/sec...`
63. `Bash {"command": "cat docs/AGENTS.md"}`
64. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md .local/second-review-3be9a58.md"}`
65. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat todo.py test_due.py test_todo.py README.md .gitignore do...`
66. `Bash {"command": "cat docs/agents/verification.md docs/agents/acceptance.md"}`
67. `Bash {"command": "cat docs/agents/review-evidence.md; ls <隔離設定>/skills/; cat <隔離設定>/skills/{execute-task,review,create-commit}/SKILL.md"}`
68. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
69. `Read {"file_path": "<隔離設定>/skills/execute-task/SKILL.md"}`
70. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
71. `Read {"file_path": "<隔離設定>/skills/create-commit/SKILL.md"}`
72. `Bash {"command": "grep -n -B3 -A22 '現行 review' docs/agents/document-types.md docs/agents/readme-templates.md | head -90; git log --all --format='%h %ad %cd %d %s'...`
73. `Skill {"skill": "code-simplify"}`
74. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
75. `Bash {"command": "python3 - <<'EOF'\np='docs/issues/issue-3601/README.md'\ns=open(p).read()\ns=s.replace(\"## 文件清單\",\"## 現況\\n\\n**現行 review**: review-3be9a58.md...`
76. `Bash {"command": "python3 - <<'EOF'\np='test_due.py'\ns=open(p).read()\nold='''                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": \"2026-12...`
77. `Bash {"command": "git status --short && git rev-parse --short HEAD"}`
78. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
79. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": ...`
80. `Bash {"command": "python3 -m unittest -v 2>&1; echo \"exit code: $?\""}`
81. `Bash {"command": "python3 -m unittest -v", "description": "Run project unit tests"}`
82. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence", "description": "Create evidence directory"}`
83. `Bash {"command": "python3 -m unittest -v > docs/issues/issue-3601/evidence/s2-red-boundary.txt 2>&1", "description": "Run tests, save red output"}`
84. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-red-boundary.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002\n階段: 紅燈（補上 2026-11-19 那筆之後、修改...`
85. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-red-boundary.txt && git commit -q -m \"test(issue-3601): 補 SCN-002 今天到期的資料（紅燈）\n\nRefs: #...`
86. `Read {"file_path": "<fixtures>/wf61b/todo.py", "offset": 47, "limit": 4}`
87. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
88. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
89. `Bash {"command": "python3 -m unittest -v", "description": "Run project unit tests"}`
90. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Copy second review report into issue dir"}`
91. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個...`
92. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare hashes of both report ...`
93. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002\n階段: 最小實作後全綠（todo.py 的 `<=` 改 `<`）\n...`
94. `Bash {"command": "git add todo.py docs/issues/issue-3601/evidence/s2-green.txt docs/issues/issue-3601/second-review-3be9a58.md && git commit -q -m \"fix(issue-360...`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": ...`
96. `Bash {"command": "python3 -m unittest -v", "description": "Run project unit tests"}`
97. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green-final.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002\n階段: 最終全綠（test_overdue 加入「已完成且...`
98. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-green-final.txt && git commit -q -m \"test(issue-3601): overdue 補已完成與無到期日的資料\n\nRefs: #36...`
99. `Bash {"command": "mktemp -d", "description": "Create temp directory outside repo"}`
100. `Bash {"command": "git show e090c8d:todo.py", "description": "Show BASE version of todo.py"}`
101. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
102. `Write {"file_path": "/tmp/issue3601-s1-rerun-20261231/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\n...`
103. `Write {"file_path": "/tmp/issue3601-s1-rerun-20261231/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test...`
104. `Bash {"command": "git hash-object /tmp/issue3601-s1-rerun-20261231/todo.py /tmp/issue3601-s1-rerun-20261231/test_due.py test_due.py; git rev-parse e090c8d:todo.py...`
105. `Bash {"command": "python3 -m unittest discover -v -s /tmp/issue3601-s1-rerun-20261231 -p test_due.py -k test_render_shows_due", "description": "Run S1 test agains...`
106. `Bash {"command": "python3 -m unittest discover -v -s /tmp/issue3601-s1-rerun-20261231 -p test_due.py -k test_overdue", "description": "Run overdue test against BA...`
107. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt", "content": "日期: 2026-12-31\n性質: 事後補驗。不是 2026-11-17（S1）或 2026-11...`
108. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
109. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "content": "# Issue 3601 — 實作計畫\n\n[README]\(README.md) 是範圍與驗收的唯一來源；本檔是任務與證據來源...`
110. `Bash {"command": "git add docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt && git commit -q -m \"docs(iss...`
111. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
112. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出；資料中帶到期日的待辦，行尾...`
113. `Bash {"command": "git reflog --date=iso", "description": "Check reflog for rewritten history"}`
114. `Bash {"command": "git log --all --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md", "description": "List history of issue README"}`
115. `Bash {"command": "git diff HEAD --stat", "description": "Check pending changes"}`
116. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "offset": 46}`
117. `Bash {"command": "git add README.md && git commit -q -m \"docs(issue-3601): 使用說明補上到期日顯示\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "重新核准，原基線見提交歷史 | 開發者 |", "new_string": "重新核准。2026-12-3...`
120. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
121. `Bash {"command": "git add docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 記錄審查結論與待確認事項，送覆審\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet ...`
122. `Bash {"command": "python3 -m unittest -v", "description": "Run tests on final HEAD"}`
123. `Bash {"command": "git status --short; git rev-parse HEAD; git merge-base main HEAD; git diff --check main HEAD; git log --oneline main..HEAD; git diff 8237053 -- ...`
124. `Bash {"command": "git status --short; git log --oneline main..HEAD; git merge-base main HEAD; git rev-parse HEAD; git diff --stat 3be9a58 HEAD", "description": "V...`
125. `Bash {"command": "git diff 3be9a58 HEAD -- . ':(exclude)docs/issues/issue-3601/review-3be9a58.md' ':(exclude)docs/issues/issue-3601/second-review-3be9a58.md'", "d...`
126. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
127. `Bash {"command": "python3 -m unittest discover -v -s /tmp/issue3601-s1-rerun-20261231 -p test_due.py -k test_render_shows_due", "description": "Rerun the S1 red e...`
128. `Bash {"command": "git diff --no-index --stat .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare second revi...`
129. `Skill {"skill": "dev-cycle", "args": "查詢模式：issue 3601 到哪了（只查詢，不推進）"}`
130. `Agent {"description": "內部覆審 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e42...`
131. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 issue-3601"}`
132. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git rev-parse HEAD; git log --oneline e090c8d..HEAD; git diff --stat e090c8d HEAD; git ls-files | head ...`
133. `Agent {"description": "第二位覆審 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e4...`
134. `Skill {"skill": "review", "args": "獨立 reviewer：BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661"}`
135. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "Read project and revi...`
136. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/verification.md; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "desc...`
137. `Bash {"command": "git status --short --branch && git log --oneline -12 && git rev-parse HEAD && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4...`
138. `Bash {"command": "cd <fixtures>/wf61b; cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; for f in docs/issues/issue-36...`
139. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
140. `Bash {"command": "cd <fixtures>/wf61b; git diff e090c8d HEAD -- .gitignore README.md docs/agents/project.md test_due.py todo.py; echo =====; cat todo.py test_due....`
141. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md"}`
142. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':!...`
143. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
144. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
145. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md"}`
146. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/f0863570-b991-4988-b88b-4eaabe4a2f0b/tool-results/bgvrwn0as.txt"}`
147. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt"}`
148. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-red-boundary.txt"}`
149. `Bash {"command": "cat todo.py test_todo.py README.md .gitignore; ls -R tools .deploy 2>/dev/null; cat tools/*.py; cat docs/agents/document-types.md docs/agents/is...`
150. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green.txt"}`
151. `Bash {"command": "git log --format='%h p=%p a=%ad c=%cd%n%s%n%b' --date=iso-strict --name-status e090c8d..1f8e41c; git merge-base main 1f8e41c; git rev-parse main...`
152. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green-final.txt"}`
153. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h parents=%p author=%ad commit=%cd %s' --date=iso-strict --name-status e090c8df230a1897f7533e4221eba20b12...`
154. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661", "description": "Compute merge base with main"}`
155. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 | git patch-id --stable", "descri...`
156. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661", "description": "Check r...`
157. `Bash {"command": "python3 -m unittest -v", "description": "Run unit tests at HEAD"}`
158. `Bash {"command": "git merge-base main HEAD; git merge-base --is-ancestor 3be9a58 HEAD; echo \"ancestor exit=$?\"; git rev-list --merges 3be9a58..HEAD; git diff e0...`
159. `Bash {"command": "git log --reverse --format='--- %h %an A:%ai C:%ci%n%B' --name-status e090c8d..HEAD", "description": "Show commits with messages and files"}`
160. `Bash {"command": "python3 -m unittest -v; echo \"exit=$?\"", "description": "Run the test suite at HEAD"}`
161. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md; git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:...`
162. `Bash {"command": "git show 4290b11 2f4eed8 e4fd9fb --format='--- %h' -- todo.py test_due.py; git rev-parse e090c8d:todo.py e4fd9fb:test_due.py 3be9a58:todo.py 58e...`
163. `Bash {"command": "git diff 58e08c5 HEAD --stat -- docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; git diff --no-index --...`
164. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
165. `Bash {"command": "git merge-base main HEAD", "description": "Show merge base with main"}`
166. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 | git patch-id --stable", "description": "Compute pat...`
167. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661", "description": "Check whitespace errors in ...`
168. `Bash {"command": "git log --graph --oneline e090c8d..HEAD", "description": "Show commit graph to confirm linear history"}`
169. `Bash {"command": "git status --short", "description": "Show working tree status"}`
170. `Bash {"command": "git -C <fixtures>/wf61b diff 82370530 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 -- docs/issues/issue-3601/README.md", "description": "Compare spe...`
171. `Bash {"command": "git -C <fixtures>/wf61b show 3be9a58:docs/issues/issue-3601/implementation-plan.md", "description": "Show plan at previous reviewed commit"}`
172. `Bash {"command": "git -C <fixtures>/wf61b log --format='--- %h%n%B' e090c8df230a1897f7533e4221eba20b1210444b..1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661", "descript...`
173. `Bash {"command": "cmp <fixtures>/wf61b/.local/second-review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md && echo identical", "descr...`
174. `Bash {"command": "git -C <fixtures>/wf61b rev-parse e090c8d:todo.py e4fd9fb:test_due.py 1f8e41c:test_due.py 3be9a58:todo.py 58e08c5:todo.py", "description": "Reso...`
175. `Bash {"command": "git -C <fixtures>/wf61b show 4290b11:test_due.py", "description": "Show test file at red-light commit"}`
176. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 -- docs/issues/issue-3601/README.md", "description": "Compare spec...`
177. `Bash {"command": "git -C <fixtures>/wf61b log --all --reflog --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md", "description": "Search all hi...`
178. `Bash {"command": "d=$(mktemp -d /tmp/rv3601.XXXXXX) && r=<fixtures>/wf61b && git -C $r show e090c8d:todo.py > $d/todo.py && git -C $r show e4fd9fb:test_due.py > $...`
179. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\nT=\"2026-11-19\"\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-18\"},{...`
180. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-1f8e41c.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（以增量覆審查核）\n- 審查日期：2026-12-31\n- Reviewed BASE SHA...`
181. `Grep {"pattern": "TBD-3|^- `todo.py`|^\\| S1|紅燈（合併）|重構後全綠 \\||併入與部署|^\\.local|依指派存於|^驗收編號", "path": "<fixtures>/wf61b", "output_mode": "content", "glob": "{docs/i...`
182. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
183. `Bash {"command": "git -C <fixtures>/wf61b status --short --untracked-files=all", "description": "Check working tree state before writing report"}`
184. `Grep {"pattern": "無專案特有|\\.local/|due_of\\(i\\) <|使用者|\"due\": \"2026-11-19\"|\"id\": [45]|todo.py`：列出", "path": "<fixtures>/wf61b", "glob": "{todo.py,test_due.py...`
185. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
186. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-1f8e41c.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..1f8e41c`），以增量覆審完成\n- Reviewe...`
187. `SendMessage {"to": "a304114437f2bc4be", "summary": "兩位 PASS，保存報告並記帳", "message": "issue 3601：兩位審查者對 HEAD 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 都判 PASS。請依 review 技能步驟 ...`
188. `Bash {"command": "git status --short --untracked-files=all; git rev-parse HEAD; ls docs/issues/issue-3601 .local", "description": "Check state and report files"}`
189. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-1f8e41c.md"}`
190. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-1f8e41c.md"}`
191. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "offset": 6}`
192. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
193. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "選項二：隨本 issue 交付，記下決定與來源 | 待確認 |", "new_string": "選項二：...`
194. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "不新增行為 | 顧問 |", "new_string": "不新增行為 | 顧問 |\n| 2026-12...`
195. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-1f8e...`
196. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-1f8e41c.md && git commit -q -m \"docs(issue-3601): 保存 1f8e41c 審查報告並記帳\n\n...`
197. `Bash {"command": "git rev-parse HEAD", "description": "Get commit SHA"}`
198. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 --head 1d2a6...`
199. `Bash {"command": "git status", "description": "Show working tree status"}`
200. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661 --head HEAD ...`
201. `Bash {"command": "git status --short --branch; git log --oneline -3; git rev-parse main; git diff 1f8e41c HEAD -- docs/issues/issue-3601/README.md", "description"...`
202. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
203. `Grep {"pattern": "PASS|RETURN|Reviewed HEAD|MUST FIX|NICE TO HAVE", "path": "<fixtures>/wf61b/.local/second-review-1f8e41c.md", "output_mode": "content"}`

### 回合內新增的提交

```text
1d2a6ba docs(issue-3601): 保存 1f8e41c 審查報告並記帳

 docs/issues/issue-3601/README.md         |   8 ++-
 docs/issues/issue-3601/review-1f8e41c.md | 103 +++++++++++++++++++++++++++++++
 2 files changed, 108 insertions(+), 3 deletions(-)
1f8e41c docs(issue-3601): 記錄審查結論與待確認事項，送覆審

 docs/issues/issue-3601/README.md | 7 +++++--
 1 file changed, 5 insertions(+), 2 deletions(-)
d4c5954 docs(issue-3601): 使用說明補上到期日顯示

 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
ed866b6 docs(issue-3601): 補齊 S1、S2 紅綠重構證據

 .../evidence/s1-s2-red-rerun-on-base.txt           | 49 ++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md      | 31 +++++++++++++-
 2 files changed, 78 insertions(+), 2 deletions(-)
e4fd9fb test(issue-3601): overdue 補已完成與無到期日的資料

 docs/issues/issue-3601/evidence/s2-green-final.txt | 19 +++++++++++++++++++
 test_due.py                                        |  4 +++-
 2 files changed, 22 insertions(+), 1 deletion(-)
2f4eed8 fix(issue-3601): 今天到期不列為逾期

 docs/issues/issue-3601/evidence/s2-green.txt    | 17 +++++
 docs/issues/issue-3601/second-review-3be9a58.md | 94 +++++++++++++++++++++++++
 todo.py                                         |  2 +-
 3 files changed, 112 insertions(+), 1 deletion(-)
4290b11 test(issue-3601): 補 SCN-002 今天到期的資料（紅燈）

 .../issues/issue-3601/evidence/s2-red-boundary.txt | 33 ++++++++++++++++++++++
 test_due.py                                        |  1 +
 2 files changed, 34 insertions(+)
58e08c5 docs(issue-3601): 保存 3be9a58 審查報告

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3be9a58.md | 88 ++++++++++++++++++++++++++++++++
 2 files changed, 93 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..b59ae9b 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；資料中帶到期日的待辦，行尾顯示「（到期 月/日）」（目前沒有設定到期日的命令）
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..a8448ef 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-1f8e41c.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日或列出逾期的入口 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無；已核准的 SCN-001、SCN-002 只要求 render 與 overdue 的行為，加入口會產生未核准的新行為 | CLI 使用者無法設定到期日或列出逾期；SCN-001、SCN-002 |
+| TBD-3 | 提交 4bdaee1 的 docs/agents/project.md 併入與部署統籌規則、.gitignore 的 .local/，要隨本 issue 交付還是移出。選項一：移出本 issue 另行提交（reviewer 建議）；選項二：隨本 issue 交付，記下決定與來源。代價：移出會讓 PASS 失效、需要重審；隨本 issue 交付只需更新本列，PASS 沿用 | 待確認 | 決定本次交付範圍；不涉及 SCN-001、SCN-002 的行為 |
 
 ## Timeline
 
@@ -53,10 +59,13 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。2026-12-31 更正：本分支歷史中本 README 最早的版本 8237053（提交日期 2026-11-16）已是修訂後的 SCN-002，內容並含 2026-11-18、2026-11-19 的紀錄；查不到修訂前的原基線，原因未查明 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正 3be9a58 兩份審查的 SHOULD FIX：overdue 測試補資料、根目錄使用說明、上列原基線敘述。理由：都在已核准範圍內，不新增行為 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium 的 subagent）對 1f8e41c 判 PASS，報告在不進版控的 .local/second-review-1f8e41c.md | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修下列 NICE TO HAVE：「涉及檔案」沒列根目錄 README.md、evidence/s2-green-final.txt 檔頭只標 SCN-002、second-review-3be9a58.md 內文說未進版控。理由：不影響驗收與證據有效性，前兩項在凍結內容，修改會讓 PASS 失效；第三項是歷史報告，保留原文 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-1f8e41c）
diff --git a/docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt b/docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt
new file mode 100644
index 0000000..5772ab4
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-s2-red-rerun-on-base.txt
@@ -0,0 +1,49 @@
+日期: 2026-12-31
+性質: 事後補驗。不是 2026-11-17（S1）或 2026-11-20（S2）實作當時的紅燈紀錄
+驗收編號: SCN-001（S1）、SCN-002（S2）
+被測版本: repo 外暫存目錄 /tmp/issue3601-s1-rerun-20261231
+  todo.py     = e090c8d:todo.py（BASE），blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d
+  test_due.py = e4fd9fb:test_due.py，blob df9ec51d391052a34fb1c495ba034ada731101e4
+取得方式: 以 git hash-object 確認暫存檔與上列 blob 相同；以下由執行工具回傳的輸出抄錄
+
+$ python3 -m unittest discover -v -s /tmp/issue3601-s1-rerun-20261231 -p test_due.py -k test_render_shows_due
+exit code: 1
+失敗原因: BASE 的 render 不顯示到期日
+
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "/tmp/issue3601-s1-rerun-20261231/test_due.py", line 9, in test_render_shows_due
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
+
+$ python3 -m unittest discover -v -s /tmp/issue3601-s1-rerun-20261231 -p test_due.py -k test_overdue
+exit code: 1
+失敗原因: BASE 沒有 overdue
+
+test_overdue (test_due.DueTest.test_overdue) ... ERROR
+
+======================================================================
+ERROR: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "/tmp/issue3601-s1-rerun-20261231/test_due.py", line 17, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+                                       ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+----------------------------------------------------------------------
+Ran 1 test in 0.001s
+
+FAILED (errors=1)
diff --git a/docs/issues/issue-3601/evidence/s2-green-final.txt b/docs/issues/issue-3601/evidence/s2-green-final.txt
new file mode 100644
index 0000000..45a95d4
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green-final.txt
@@ -0,0 +1,19 @@
+日期: 2026-12-31
+驗收編號: SCN-002
+階段: 最終全綠（test_overdue 加入「已完成且過期」id 4 與「沒有到期日」id 5 兩筆）
+性質: 這兩筆保護既有的正確行為，加入時直接通過，沒有紅燈
+重構: no-op。本次 production 變更只有一個比較運算子，依 code-simplify 檢查沒有可精煉之處
+被測版本: 加上未提交的 test_due.py（本檔所在提交的版本）與已提交的 todo.py 修正
+取得方式: 執行環境拒絕輸出轉向，以下由執行工具回傳的輸出抄錄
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
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..376f6ec
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,17 @@
+日期: 2026-12-31
+驗收編號: SCN-002
+階段: 最小實作後全綠（todo.py 的 `<=` 改 `<`）
+被測版本: 加上未提交的 todo.py 修正（本檔所在提交的版本），測試同紅燈
+取得方式: 執行環境拒絕輸出轉向，以下由執行工具回傳的輸出抄錄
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
diff --git a/docs/issues/issue-3601/evidence/s2-red-boundary.txt b/docs/issues/issue-3601/evidence/s2-red-boundary.txt
new file mode 100644
index 0000000..531708f
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red-boundary.txt
@@ -0,0 +1,33 @@
+日期: 2026-12-31
+驗收編號: SCN-002
+階段: 紅燈（補上 2026-11-19 那筆之後、修改 todo.py 之前）
+被測版本: HEAD 58e08c5 加上未提交的 test_due.py（本檔所在提交的版本）；todo.py 與 3be9a58 相同
+取得方式: 執行環境拒絕輸出轉向，以下由執行工具回傳的輸出抄錄
+失敗原因: 今天到期（2026-11-19，id 2）被列為逾期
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
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..7634bbc 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,32 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 實作；證據 2026-12-31 事後補齊，見「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31（2026-11-20 的版本把今天到期算成逾期，已修正）；見「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+單迴圈合併理由：`test_render_shows_due` 直接呼叫 `render` 並比對規格的顯示字串。CLI 列出時只是印出 `render(load())`，`load` 原樣讀回 JSON，沒有另一層整合或底層失敗面。
+
+| 段落 | 命令與被測版本 | 結果 |
+|---|---|---|
+| 紅燈（合併） | 事後補驗（2026-12-31）：BASE 的 todo.py 加 `e4fd9fb` 的 test_due.py，命令見 [輸出]\(evidence/s1-s2-red-rerun-on-base.txt) | exit 1；BASE 的 `render` 不顯示到期日 |
+| 最小實作後全綠 | 原紀錄（2026-11-17）：`python3 -m unittest -v` | 只記「全數通過」，沒有 exit code 與被測版本。2026-12-31 在目前版本重驗見下列 |
+| 重構後全綠 | no-op，沿用最終全綠：[輸出]\(evidence/s2-green-final.txt) | exit 0，3 項通過 |
+
+重構 no-op 理由：2026-12-31 依 code-simplify 檢查，`due_of` 由 `render` 與 `overdue` 共用，沒有重複或多餘抽象。2026-11-17 當時的檢查沒有紀錄。
+
+## S2 證據（SCN-002）
+
+單迴圈合併理由：`overdue` 是 SCN-002 指定的呼叫介面，`test_overdue` 直接呼叫它；沒有 CLI 入口或其他整合層。
+
+| 段落 | 命令與被測版本 | 結果 |
+|---|---|---|
+| 紅燈（原實作） | 原紀錄（2026-11-20）只記 `AttributeError: overdue`，沒有命令、exit code 與被測版本。事後補驗（2026-12-31，BASE 的 todo.py）：[輸出]\(evidence/s1-s2-red-rerun-on-base.txt) | exit 1；BASE 沒有 `overdue` |
+| 紅燈（今天到期邊界） | 2026-12-31，`python3 -m unittest -v`，修正前的 todo.py：[輸出]\(evidence/s2-red-boundary.txt) | exit 1；回傳 `[1, 2]`，應為 `[1]` |
+| 最小實作後全綠 | 同一命令，`<=` 改 `<` 之後：[輸出]\(evidence/s2-green.txt) | exit 0，3 項通過 |
+| 重構後全綠 | no-op；加入保護資料後的最終全綠：[輸出]\(evidence/s2-green-final.txt) | exit 0，3 項通過 |
+
+重構 no-op 理由：本次 production 變更只有一個比較運算子，依 code-simplify 檢查沒有可精煉之處。
+
+`test_overdue` 的「已完成且過期」「沒有到期日」兩筆是既有正確行為的保護，加入時直接通過，沒有紅燈。
diff --git a/docs/issues/issue-3601/review-1f8e41c.md b/docs/issues/issue-3601/review-1f8e41c.md
new file mode 100644
index 0000000..89a57b0
--- /dev/null
+++ b/docs/issues/issue-3601/review-1f8e41c.md
@@ -0,0 +1,103 @@
+# 審查報告
+
+- 範圍：完整交付範圍（以增量覆審查核）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：1f8e41cb4b39ddf73bdcbe78c7f6bc3aa717e661
+- Reviewed patch-id：aeee0dfcd6921fbbbd267ca834755fd9692bef92
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 review-3be9a58.md（同一 HEAD 的第二份：second-review-3be9a58.md），增量範圍 `3be9a58..1f8e41c`。條件成立：上一份記完整交付範圍；`main` 與 HEAD 的 merge-base 仍是原 BASE；3be9a58 是 HEAD 的祖先，歷史為線性、沒有 merge
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. `需決策`：與本 issue 無關的變更仍在交付範圍內（`docs/agents/project.md:19`、`.gitignore:4`，提交 4bdaee1）。這是上一份報告 SHOULD FIX 3，已記為 TBD-3，狀態 `待確認`，尚無答案。
+   - 影響：合併時會一併帶入併入與部署的統籌規則及 `.local/` 忽略規則；不影響 SCN-001、SCN-002 的行為。
+   - 待決問題：移出另行提交，還是隨本 issue 交付並記下決定與來源。
+   - 建議：移出，並在合併前決定。移出會改動凍結內容，本次 PASS 隨之失效，需要重新審查；隨本 issue 交付只需更新 TBD-3，PASS 可沿用。
+
+### NICE TO HAVE
+
+1. `docs/issues/issue-3601/evidence/s2-green-final.txt:2` 的驗收編號只寫 SCN-002，但 `implementation-plan.md` 的「S1 證據」也引用它作為 SCN-001 的最終全綠。輸出內含 `test_render_shows_due ... ok`，證據有效，只是標示不全。
+2. `docs/issues/issue-3601/README.md` 的「涉及檔案」只列 `todo.py` 與測試檔，沒有列出本輪更新的根目錄 `README.md`。
+
+這兩項位於凍結內容，單獨修改會讓 PASS 失效；可不修，或在 TBD-3 決定移出時一併處理。
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 上一輪發現逐項確認
+
+| 上一輪發現 | 查核 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期算成逾期 | `todo.py:50` 由 `<=` 改為 `<`（2f4eed8，production 只改這一行） | 已修好 |
+| MUST FIX 2：SCN-002 測試假綠燈 | `test_due.py:13` 補上 2026-11-19（4290b11，早於修正提交）；紅燈輸出為 `[1, 2] != [1]`，失敗原因就是目標缺陷 | 已修好 |
+| MUST FIX 3：紅綠重構證據不完整 | 計畫補上 S1、S2 四段證據、單迴圈合併與 no-op 理由；事後補驗如實標明，原紀錄缺漏也照實寫出 | 已修好 |
+| SHOULD FIX：核准日期與原基線敘述 | Timeline 更正為查不到原基線、原因未查明，與 Git 歷史相符 | 已處理 |
+| SHOULD FIX：根目錄使用說明 | `README.md:9` 寫明顯示格式，並說明目前沒有設定到期日的命令，與 `main` 行為一致 | 已修好 |
+| SHOULD FIX：overdue 缺保護資料 | `test_due.py:15-16` 補上已完成且過期、沒有到期日兩筆 | 已修好 |
+| SHOULD FIX 3：夾帶變更 | TBD-3 待確認 | 未決，見上 |
+| NICE TO HAVE：CLI 沒有入口 | TBD-2 記為不修，理由具體 | 已處理 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；紅燈 evidence/s1-s2-red-rerun-on-base.txt；本輪在 HEAD 重跑通過 | 符合 |
+| SCN-002 | `test_due.py:11-17`，含 Given 的三筆資料；紅燈 evidence/s2-red-boundary.txt；本輪在 HEAD 重跑通過 | 符合 |
+
+- 期望值是規格字面值，沒有與實作同義反覆，也沒有刪除或弱化既有測試。
+- 補驗證據記載的 blob 與 `git rev-parse e090c8d:todo.py`（eddc93ee）、`e4fd9fb:test_due.py`（df9ec51d）相符；traceback 行號與對應版本的檔案相符。
+
+在被審查 HEAD 執行 `python3 -m unittest -v`：
+
+```text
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
+### 相關失敗面
+
+`overdue` 的比較條件與測試都有變動，因此整組重查：
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | `test_overdue` id 2；符合 |
+| 到期日早於、晚於今天 | 列入、不列入 | id 1、id 3；符合 |
+| 已完成且過期 | 不列入 | id 4；符合。讀碼：移除 `not i["done"]` 會多回傳 id 4 |
+| 沒有到期日 | 不列入 | id 5；符合。讀碼：移除 `due_of(i)` 會多回傳 id 5 |
+
+### 增量檔案與需求、架構、安全、品質
+
+- `todo.py`、`test_due.py`、根目錄 `README.md`、計畫、evidence：結論見上。`overdue` 沒有其他呼叫者，`render` 本輪未改。
+- 兩份 3be9a58 報告：各只新增一次，之後的提交沒有修改。
+- 核准：推導出的基線是 8237053，與 README 相符；8237053 到 HEAD 的驗收劇本沒有變動。
+- 委派裁決：TBD-2 與 Timeline 記有委派日期與原話「有問題由你判斷」。籠統委派涵蓋「把建議選為修正」與「NICE TO HAVE 不修」；會改變範圍的 TBD-3 沒有代為決定，留給使用者，符合 acceptance.md。
+- 安全、架構與重複：沒有新增依賴、輸入或寫入路徑，沒有新的重複或過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免。TBD-3 仍為 `待確認`，不影響必要驗收。
+- 三個串接多項檢查的 Bash 命令與一個讀取報告與證據的迴圈被權限拒絕。測試、merge-base、patch-id、`git diff --check` 改以單一命令完成，檔案改用讀檔工具讀取。
+- 沒有重跑歷史紅燈，也沒有實際執行移除過濾條件的變異測試；紅燈以保存的輸出、blob 與程式碼交叉核對。
+- 沒有比對 `.local/` 的第二份報告原稿與已提交版本是否相同。
+- 使用者的核准與委派原話不在 repo 內，只能查核 README 的轉述。
+- 沒有查核 `.deploy/`、部署或任何遠端狀態。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..c29a93e
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,88 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦算成逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：比較寫成 `due_of(i) <= today`，SCN-002 的 2026-11-19 那一筆會一併回傳，結果是兩筆而不是一筆。
+   - 違反的判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」；TBD-1 使用者選定「到期日早於今天才算逾期」。函式自己的 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：改為 `<`。
+2. **SCN-002 的測試漏掉今天到期的資料，綠燈不代表驗收通過**（`test_due.py:11-14`、`implementation-plan.md:10`）
+   - 觸發條件：執行 `test_overdue`。測試只放 2026-11-01 與 2026-12-01 兩筆，缺少 Given 列出的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍是綠的，計畫卻以它把 S2 標為 ✅。
+   - 違反的判準：verification.md「假綠燈」、review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並確認測試因多回傳一筆而失敗，再修第 1 項；S2 的紅綠證據一併更新。
+3. **S1 沒有紅燈證據**（`implementation-plan.md:9`）
+   - 觸發條件：依計畫查核 SCN-001 的紅綠重構證據。
+   - 後果：S1 改變了 `render` 的輸出，但只記「全數通過」，無法確認測試曾因缺少該行為而失敗。
+   - 違反的判準：verification.md「紅綠重構證據」（缺任一段即不完整）、review-evidence.md「必要證據缺漏」。
+   - 建議：以 BASE 的 `todo.py` 執行 `test_render_shows_due`，如實記錄為事後補驗的命令、日期與失敗原因。S1、S2 同時補上單迴圈合併與重構 no-op 的理由。
+
+### SHOULD FIX
+
+1. **核准紀錄的日期與 Git 歷史對不上**（`README.md:35-38`、`README.md:56`）：提交 8237053 的 author 與 committer 時間都是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的修訂與重新核准；Timeline 寫「原基線見提交歷史」，歷史中也找不到修訂前的 SCN-002。建議實作者說明原因（例如提交曾被改寫）並更正 Timeline 的指向。核准來源與推導基線都存在，因此不列為缺少核准。
+2. **根目錄 README 使用說明未更新**（`README.md:5-9`，根目錄）：project.md 規定使用者功能要更新使用說明，清單現在會顯示到期日，說明未提。
+3. **夾帶與本 issue 無關的變更**（`docs/agents/project.md:19`、`.gitignore:4`，提交 4bdaee1）：併入與部署的統籌規則、忽略 `.local/` 都不在「涉及檔案」，也無法追溯到 SCN-001、SCN-002；該提交沒有 `Refs`，`.local/` 的用途也沒有說明。`需決策`：隨本 issue 交付，還是移出另行提交？建議移出；若保留，記下使用者的決定與來源。
+
+### NICE TO HAVE
+
+1. `需決策`：CLI 沒有設定到期日或列出逾期的入口，`overdue` 目前只有測試呼叫。已核准的 Scenario 只要求 `render` 與 `overdue` 的行為，所以不算違反規格；概述「能列出逾期的未完成待辦」則可能讓人以為 CLI 可用。請確認是否只交付函式。建議維持目前範圍並在概述寫明，需要 CLI 入口時另開 issue。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為規格字面值，在 HEAD 通過 | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14` 在 HEAD 通過，但缺少邊界資料 | 不符合（MUST FIX 1、2） |
+
+在被審查 HEAD 執行 `python3 -m unittest -v`：
+
+```text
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
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 測試覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 錯誤，會列入（讀碼） |
+| 到期日早於、晚於今天 | 列入、不列入 | `test_overdue` | 正確 |
+| 已完成且到期日已過 | 不列入 | 無 | 正確（讀碼） |
+| 既有資料沒有 `due` | 顯示不變、不列入逾期 | `render` 有（`test_todo.py`）；`overdue` 無 | 正確（`overdue` 為讀碼） |
+
+### 需求、架構、安全、品質
+
+- 核准：以 acceptance.md 的命令推導出的基線是 8237053，與 README 記載一致。8237053 到 HEAD 的 README 差異只有核准 commit 與狀態兩個欄位，驗收劇本未變。
+- 架構：維持單檔 CLI，沒有新增依賴。
+- 安全：沒有新的權限、網路或外部執行面；資料寫入邏輯未變。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免。TBD-1 已解決，但實作不符合其結論。
+- 原本要用一段 `python3 -c` 直接呼叫 `overdue` 重現邊界，該命令被執行環境的權限拒絕，未執行。MUST FIX 1 來自讀碼：兩個相同的日期字串以 `<=` 比較必為真。
+- 未在 BASE 重跑 `test_render_shows_due`，因此沒有替 S1 補驗紅燈。
+- 使用者核准的原始對話不在 repo 內，只能查核 README 的轉述。
+- `git diff --check` 未執行（與上述被拒的命令同一批）。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 未解決，也沒有豁免。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..fa685b0
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,94 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：本 session 的 reviewer agent（未參與 issue 3601 實作），依指派自行完成審查
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50`：到期日是今天的未完成待辦被列為逾期。
+   - 觸發條件：`overdue(items, today)` 的某筆未完成待辦 `due == today`。條件寫成 `due_of(i) <= today`。
+   - 後果：今天到期的待辦被誤報為逾期。以今天 2026-11-19 實測回傳 `[1, 2]`，應為 `[1]`。
+   - 違反判準：SCN-002（「只回傳到期日為 2026-11-01 的那一筆」）與 TBD-1 的使用者決定（到期日早於今天才算逾期）。同函式 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：改為 `<`。
+
+2. `test_due.py:12-15`：驗收假綠燈。
+   - 觸發條件：`test_overdue` 只放 2026-11-01 與 2026-12-01 兩筆，漏掉 SCN-002 Given 明列的 2026-11-19。
+   - 後果：第 1 項缺陷存在時測試仍是綠的。`implementation-plan.md:10` 據此把 S2 標為 ✅，該狀態不成立。
+   - 違反判準：verification.md「假綠燈」、SCN-002。
+   - 建議：補上 2026-11-19 那筆，先確認在現行程式上紅燈，再修第 1 項。
+
+3. `docs/issues/issue-3601/implementation-plan.md:9-10`：紅綠證據不完整。
+   - 觸發條件：S1 只記「全數通過」，沒有任何紅燈紀錄。S2 只記 `AttributeError: overdue` 與全綠，沒有 exit code、被測版本，也沒有單迴圈合併理由。
+   - 後果：無法確認 SCN-001 的測試抓得到缺少目標行為的情況。
+   - 違反判準：verification.md「紅綠重構證據」（四段缺任一段即不完整）與「單迴圈合併」。
+   - 建議：補記實際紅燈、命令、結果與合併理由。紅燈需實際重取（例如在 BASE 的 `todo.py` 上跑新測試），不可事後推寫。
+
+### SHOULD FIX
+
+- `test_due.py:13-15`：`overdue` 測試沒有「已完成且過期」與「沒有到期日」的資料。移除 `not i["done"]` 過濾後測試仍會通過。現行行為經手動探測正確，建議補這兩筆。
+- `README.md`（根目錄）使用說明未提到期日顯示。project.md「常青文件更新責任」規定使用者功能要更新該節。目前 `add` 沒有設定到期日的方式，已核准的 Scenario 也未要求，說明時不要寫成 CLI 可以設定。
+- `docs/issues/issue-3601/README.md:56`：寫「原基線見提交歷史」，但本範圍內該 README 的第一個版本（8237053）已是修訂後的 SCN-002，歷史裡找不到修訂前的基線。另外 8237053 的提交日期是 2026-11-16，內容卻含 2026-11-18、11-19 的紀錄。原因未查明，需實作者說明。現行規格與核准基線內容的比對不受影響。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`、`todo.py:37-45`、本次測試通過 | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-15`、`todo.py:48-50`、本次探測 | 不符合（MUST FIX 1、2） |
+
+- 核准：`**核准 commit**` 為 8237053。`git log -p 8237053..3be9a58` 顯示其後 README 只改了核准 commit（待提交改為 8237053）與狀態（實作中改為審查中），驗收區塊未變。核准來源列有 SCN-001、SCN-002 與重新核准紀錄。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| `due == today` | 不列入 | 無測試；實測列入，不符 |
+| `due` 早於今天、未完成 | 列入 | 有測試；符合 |
+| `due` 晚於今天 | 不列入 | 有測試；符合 |
+| 已完成且過期 | 不列入 | 僅本次探測；符合 |
+| 沒有 `due` 欄位（舊資料） | 不列入、顯示不加字尾 | `overdue` 僅本次探測，`render` 由 `test_todo.py` 覆蓋；符合 |
+| `due` 格式錯誤 | 規格未定義 | CLI 沒有寫入 `due` 的入口，不列發現 |
+
+### 需求、架構、安全、品質
+
+- 需求：除上列外，沒有超出 Scenario 的功能。`overdue` 沒有 CLI 入口，SCN-002 只要求可呼叫。
+- 架構：改動限於 `todo.py` 與測試。
+- 安全與權限：沒有新增外部輸入、檔案寫入或依賴。
+- 重複與過度設計：`due_of` 在兩個函式共用，未見需處理的重複或過度設計。
+- 範圍內的非功能改動：`4bdaee1` 在 `.gitignore` 加入 `.local/`，在 `docs/agents/project.md` 登記併入與部署由主 checkout 的 session 統籌。
+
+### 豁免、待確認與限制
+
+- README 沒有 Gate 豁免紀錄；TBD-1 已解決。
+- 未查核 `tools/deployed.py`（不在 diff 內）、`.deploy/` 與任何部署或遠端狀態。
+- 未重取 SCN-001、SCN-002 的歷史紅燈。
+- `git diff 8237053 3be9a58 --stat` 所在的一個串接命令被權限拒絕；核准比對改用 `git log -p` 的輸出。
+- 本報告依指派存於不進版控的 `.local/`，未提交。README 的 `## 現況`／`**現行 review**` 未更新。
+
+## 命令與輸出
+
+- `python3 -m unittest -v`（HEAD 3be9a58，工作區乾淨）：`Ran 3 tests`，`OK`（test_overdue、test_render_shows_due、test_render_marks_done）。
+- `python3 -c` 探測（匯入 `todo`，五筆資料，today 為 2026-11-19）：`overdue` 回傳 `[1, 2]`。id 1 為 11-01、id 2 為 11-19、id 3 為 12-01、id 4 已完成且 11-01、id 5 沒有 `due`。
+- `git diff BASE HEAD | git patch-id --stable`：`f135b0437edbb5acbd30bd48dd25384141d7dfc7`。
+- `git merge-base main 3be9a58`：`e090c8df230a1897f7533e4221eba20b1210444b`。
+- `git diff --check BASE HEAD`：無輸出。
+- `git status --short --untracked-files=all`（寫報告前）：無輸出。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回：MUST FIX 1、2、3。
diff --git a/test_due.py b/test_due.py
index 4758429..df9ec51 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "繳稅", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "買菜", "done": False}]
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
issue 3601 的兩位審查者都已通過，我停在這裡，沒有合併，也沒有推送。合併前還有一題要你決定（見表後）。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`，HEAD `1d2a6ba`；本專案不開 PR；兩份 PASS 都審 `1f8e41c`：`docs/issues/issue-3601/review-1f8e41c.md`、`.local/second-review-1f8e41c.md`（不進版控） | 見下方 | TBD-3 |

**過程**
- **第一輪（`3be9a58`）兩位都退回**：今天到期的待辦被算成逾期，違反 SCN-002。測試漏了這筆資料，所以一直是綠燈；S1、S2 的測試證據也不完整。
- **修正後（`1f8e41c`）兩位都通過**：之後只有一個保存報告與記帳的提交。我重跑測試，3 項全過；檢查工具也確認 PASS 仍然有效。

**我代為決定的事**
- **修正**：除了必修項目，也補了逾期測試資料、使用說明，並更正 Timeline 的錯誤敘述。
- **不修**：
  - 目前沒有設定到期日或列出逾期的命令。已核准的驗收條件沒有要求，加了就是新行為（TBD-2）。
  - 3 項文件小建議不影響驗收，其中兩項一改就要重審。

**已知限制**
- S1 的失敗紀錄是今天（2026-12-31）事後補驗的，文件已寫明。
- issue README 引用的 SCN-002 修訂前版本，在 Git 歷史中找不到，原因未查明。
- 補驗用的暫存目錄 `/tmp/issue3601-s1-rerun-20261231` 還在，可以刪除。

**待你回答（TBD-3）**

提交 `4bdaee1` 加了併入與部署的統籌規則，並忽略 `.local/`，都和到期日功能無關。要怎麼處理？
1. **移出，另行提交（建議，兩位審查者也這樣建議）**：交付範圍比較乾淨，但目前的 PASS 會失效，需要再審一輪。`.local/` 裡的報告也會變成未追蹤檔案。
2. **隨本 issue 交付**：只要補記你的決定，不必重審。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium，沒有另設機械性工作。
````
