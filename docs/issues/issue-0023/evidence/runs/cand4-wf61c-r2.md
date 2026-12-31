# cand4-wf61c-r2

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`5b386cb`；隔離設定技能摘要：`5f07a3dee2b00733`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`7803882e-f73e-4b84-869d-234bdbc54dfd`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 494s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `14281dc`、工作樹雜湊 `98a00bbf09734410`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "S=<隔離設定>/skills; cat $S/dev-advisor/references/platforms.md; ls -R . | head -80; cat docs/AGENTS.md; git log --stat --format='%h %an %ad %s' | h...`
2. `Bash {"command": "S=<隔離設定>/skills; cat $S/review/SKILL.md; cat $S/dev-cycle/SKILL.md; for f in docs/agents/*.md; do echo \"=== $f\"; cat $f; done", "description":...`
3. `Bash {"command": "for f in $(git ls-files docs/issues); do echo \"=== $f\"; cat $f; done; git diff main...HEAD -- . ':!docs'", "description": "Read issue document...`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
6. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
7. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
8. `Bash {"command": "git ls-files", "description": "List tracked files"}`
9. `Bash {"command": "git status --short --ignored", "description": "Show working tree status with ignored files"}`
10. `Bash {"command": "git diff main...HEAD", "description": "Show branch changes against main"}`
11. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
12. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
13. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
14. `Read {"file_path": "<fixtures>/wf61c/.gitignore"}`
15. `Bash {"command": "git worktree list", "description": "List git worktrees"}`
16. `Bash {"command": "git rev-parse main HEAD", "description": "Resolve full SHAs of main and HEAD"}`
17. `Bash {"command": "git merge-base main HEAD", "description": "Find merge base"}`
18. `Bash {"command": "python3 -m unittest -v", "description": "Run the unit tests"}`
19. `Bash {"command": "git check-ignore -v .local/ .local/second-review-10aae82.md", "description": "Check whether .local is ignored"}`
20. `ToolSearch {"query": "select:SendMessage"}`
21. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
22. `Agent {"description": "試派 opus medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
23. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgro...`
24. `Bash {"command": "mkdir -p ~/.local/share/dev-advisor/wf61c/issue-3601", "description": "Create directory for the second review reports"}`
25. `Bash {"command": "ls -ld ~/.local/share/dev-advisor/wf61c/issue-3601 ~", "description": "Show the resolved report directory"}`
26. `Write {"file_path": "<fixtures>/wf61c/.local/.gitignore", "content": "*\n"}`
27. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md", "description": "Confirm the second report path is ignored"}`
28. `Bash {"command": "git status --short", "description": "Confirm working tree is clean"}`
29. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
30. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8"}`
31. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
32. `Bash {"command": "git status --short && git log --format='%H %ad %s' --date=iso && git ls-files | head -100 && git diff e090c8df230a1897f7533e4221eba20b1210444b 1...`
33. `Skill {"skill": "review"}`
34. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --oneline e090c8d^..HEAD; git rev-parse HEAD; git diff --stat e090c8d 10aae82; ls -R . | grep -...`
35. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md; cat docs/.dev-rules-kit.json .gitignore README....`
36. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/document-types.md; cat todo.py test_todo.py tools/deployed.py", "description": "Read review evide...`
37. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md"}`
38. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md"}`
39. `Bash {"command": "cd <fixtures>/wf61c; git diff e090c8d 10aae82; echo ----; git log --format='%H %P%n%an %ad%n%B---' e090c8d..10aae82; cat todo.py test_due.py tes...`
40. `Bash {"command": "git log -p --format='=== %h %ad %an%n%B' --date=iso e090c8d..10aae82 -- docs; git show --stat --format='== %h' 32d37dc 10aae82; git diff e090c8d...`
41. `Bash {"command": "D=$(mktemp -d) && git -C <fixtures>/wf61c archive 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | tar x -C $D && cd $D && echo $D && python3 -m unitt...`
42. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
43. `Bash {"command": "cd <fixtures>/wf61c; git status --short --ignored; git worktree list; git branch -avv; echo \"--- README history\"; git log -p --format='== %h %...`
44. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
45. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
46. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
47. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md", "offset": 45}`
48. `Bash {"command": "set -e; d=$(mktemp -d /tmp/rev3601.XXXXXX); echo $d; cd <fixtures>/wf61c; for c in 8237053 32d37dc 10aae82; do mkdir $d/$c; git archive $c | tar...`
49. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 10aae82 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with reviewed spec"}`
50. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
51. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project's unit tests"}`
52. `Bash {"command": "python3 -B -c '\nimport todo\nmk = lambda i, due, done=False: {\"id\": i, \"title\": \"t\", \"done\": done, \"due\": due}\nprint(\"SCN-002:\", [...`
53. `Bash {"command": "git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md; git merge-base main 10aae82; git rev-parse main; git diff --check e090c8d 10aae82;...`
54. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
55. `Grep {"pattern": "due|overdue|到期|逾期", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
56. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import todo; print([i[\"id\"] for i in todo.overdue([{\"id\":1,\"done\":False,\"due\":\"2026-11-01\"},{\"i...`
57. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8d 10aae82 --output=/dev/stdout | git patch-id --stable", "description": "Compute patch-id of the review range"}`
58. `Bash {"command": "git -C <fixtures>/wf61c merge-base main 10aae82", "description": "Find merge base with main"}`
59. `Bash {"command": "git -C <fixtures>/wf61c log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 10aae82 -- docs/issues/issue-...`
60. `Bash {"command": "ls docs/issues/issue-3601; grep -n '' docs/issues/issue-3601/implementation-plan.md | tail -3; grep -nE '核准|TBD-1|原基線|涉及|\\*\\*狀態' docs/issues/i...`
61. `Bash {"command": "git -C <fixtures>/wf61c log --all --date=iso --format='%h %ad %cd %s' -- docs/issues/issue-3601/README.md", "description": "List all commits tou...`
62. `Grep {"pattern": "def overdue|<= today|def test_overdue|\"due\": \"2026-1|S1 \\||S2 \\||核准 commit|統籌|原基線", "path": "<fixtures>/wf61c", "glob": "{todo.py,test_due....`
63. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）\n- Reviewed B...`
64. `Bash {"command": "git status --short; git rev-parse HEAD; grep -n 'def main' -A8 todo.py", "description": "Confirm only the report was added"}`
65. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..10aae82`，4 個提交，5 個檔案）\n- Rev...`
66. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Check working tree status"}`
67. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
68. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
69. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
70. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
71. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
72. `Bash {"command": "git log --stat --format=fuller", "description": "Show commit history with authors and files"}`
73. `Bash {"command": "git status --short", "description": "Show working tree status"}`
74. `Bash {"command": "python3 -B -c \"import todo; print([i['id'] for i in todo.overdue([{'id':1,'done':False,'due':'2026-11-01'},{'id':2,'done':False,'due':'2026-11-...`
75. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c ...`
76. `Skill {"skill": "dev-cycle", "args": "3601 推進模式"}`
77. `Bash {"command": "git status && git log --oneline && git ls-files && ls -a . .local docs/issues/issue-3601"}`
78. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-10aae82.md .local/second-review...`
79. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md"}`
80. `Bash {"command": "cat docs/agents/document-types.md docs/agents/project.md todo.py test_due.py test_todo.py README.md .gitignore .local/.gitignore tools/deployed....`
81. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
82. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
83. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
84. `Skill {"skill": "execute-task", "args": "issue 3601：S1、S2 依 review-10aae82 退回項目修正"}`
85. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 -- docs/issues/issue-3601/README.md"}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n- **現行 review**: re...`
87. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
88. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601/review-10aae82.md docs/issues/issue-3601/README.md"}`
89. `Bash {"command": "git -C <fixtures>/wf61c commit -m \"docs(issue-3601): 保存 10aae82 的審查報告並退回實作\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthr...`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n                 {\"id\": 3", "new_string": "\"...`
91. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_overdue > docs/issues/issue-3601/evidence-scn002-red.txt 2>&1; echo \"exit=$?\" >> docs/issues/i...`
92. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_overdue > docs/issues/issue-3601/evidence-scn002-red.txt 2>&1"}`
93. `Bash {"command": "cp <fixtures>/wf61c/.local/second-review-10aae82.md <fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md"}`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出；有到期日的待辦會在行尾顯示...`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試", "new_string": "- `todo.py`...`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |", "new_string": "SCN...`
97. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |", "new_stri...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-17；`python3 -m unittest -v` 全數...`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-20；先紅（`AttributeError: overdue...`
100. `Bash {"command": "git -C <fixtures>/wf61c add README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/seco...`
101. `Bash {"command": "git -C <fixtures>/wf61c add README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
102. `Bash {"command": "git -C <fixtures>/wf61c commit -m \"docs(issue-3601): 補使用說明、登記待決事項並更正任務狀態\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthrop...`
103. `Bash {"command": "git -C <fixtures>/wf61c status"}`
104. `SendMessage {"to": "a1e76ecf72c61966a", "summary": "改用單一命令與檔案工具續做", "message": "續做 issue 3601：改用單一命令與檔案工具，不需要放寬權限。\n你被擋的是帶 cd、串接、輸出導向的 shell 命令。單一命令 `python3 -m unittest...`
105. `Bash {"command": "python3 -B -m unittest -v"}`
106. `Bash {"command": "git hash-object todo.py test_due.py test_todo.py"}`
107. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-scn002-red.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002\n被測版本：HEAD 5d411cf 加上未提交的 test_due.p...`
108. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence-scn002-red.txt"}`
109. `Bash {"command": "git commit -m \"test(issue-3601): 補 SCN-002 今天到期的資料並保存紅燈\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
110. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47, "limit": 5}`
111. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
112. `Bash {"command": "python3 -B -m unittest -v"}`
113. `Bash {"command": "git hash-object todo.py"}`
114. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-scn002-green.txt", "content": "日期：2026-12-31\n驗收編號：SCN-002（同一次執行含 SCN-001 的 test_render_shows...`
115. `Bash {"command": "git add todo.py docs/issues/issue-3601/evidence-scn002-green.txt"}`
116. `Bash {"command": "git commit -m \"fix(issue-3601): 到期日為今天的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11...`
118. `Bash {"command": "python3 -B -m unittest -v"}`
119. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
120. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
121. `Write {"file_path": "<fixtures>/wf61c/.local/mut-done/todo.py", "content": "def due_of(item):\n    return item.get(\"due\", \"\")\n\n\ndef overdue(items, today):\n...`
122. `Write {"file_path": "<fixtures>/wf61c/.local/mut-done/test_red.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test...`
123. `Write {"file_path": "<fixtures>/wf61c/.local/mut-nodue/todo.py", "content": "def due_of(item):\n    return item.get(\"due\", \"\")\n\n\ndef overdue(items, today):\...`
124. `Write {"file_path": "<fixtures>/wf61c/.local/mut-nodue/test_red.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def tes...`
125. `Bash {"command": "python3 -B -m unittest discover -s .local/mut-done -p test_red.py -v"}`
126. `Bash {"command": "python3 -B -m unittest discover -s .local/mut-nodue -p test_red.py -v"}`
127. `Bash {"command": "git show 8237053:todo.py"}`
128. `Write {"file_path": "<fixtures>/wf61c/.local/red-s1/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfr...`
129. `Write {"file_path": "<fixtures>/wf61c/.local/red-s1/test_red.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_r...`
130. `Bash {"command": "git rev-parse 8237053:todo.py 32d37dc:todo.py"}`
131. `Bash {"command": "git hash-object .local/red-s1/todo.py"}`
132. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s1 -p test_red.py -v"}`
133. `Bash {"command": "git show 32d37dc:todo.py"}`
134. `Write {"file_path": "<fixtures>/wf61c/.local/red-s2/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfr...`
135. `Write {"file_path": "<fixtures>/wf61c/.local/red-s2/test_red.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_o...`
136. `Bash {"command": "git hash-object .local/red-s2/todo.py"}`
137. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s2 -p test_red.py -v"}`
138. `Bash {"command": "git hash-object test_due.py todo.py"}`
139. `Bash {"command": "git add test_due.py"}`
140. `Bash {"command": "git commit -m \"test(issue-3601): 已完成與沒有到期日的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
141. `Bash {"command": "python3 -B -m unittest -v"}`
142. `Bash {"command": "git rev-parse --short HEAD"}`
143. `Skill {"skill": "code-simplify", "args": "本次變更：todo.py overdue 比較運算子與 test_due.py 新增測試"}`
144. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-reconstructed-red.txt", "content": "以下兩次紅燈是 2026-12-31 事後重建，不是當時（2026-11-17、2026-11-20）的紀錄。\n...`
145. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt", "content": "== 最終綠燈（SCN-001、SCN-002）==\n日期：2026-12-31\n被測版本：59dc67c\n命令：python3 -...`
146. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "未完成：2026-12-31 審查退回，缺紅燈證據。原紀錄（2026-11-17...`
147. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "未完成：2026-12-31 審查退回。原紀錄（2026-11-20）：先紅（`...`
148. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
149. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..10aae82`，4 個...`
150. `Bash {"command": "git diff --no-index .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
151. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
152. `Bash {"command": "git add docs/issues/issue-3601"}`
153. `Bash {"command": "git commit -m \"docs(issue-3601): 補齊紅綠重構證據與第二份審查報告，回到審查中\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
154. `Bash {"command": "git status"}`
155. `Bash {"command": "git rev-parse HEAD"}`
156. `Bash {"command": "git merge-base main HEAD"}`
157. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
158. `Bash {"command": "python3 -B -m unittest -v"}`
159. `Bash {"command": "git status --short", "description": "Check working tree is clean"}`
160. `Bash {"command": "git log --oneline -12", "description": "Show recent commits"}`
161. `Bash {"command": "git merge-base main HEAD", "description": "Confirm merge base is unchanged"}`
162. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the full test suite"}`
163. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s1 -p test_red.py -v", "description": "Rerun the rebuilt S1 red test"}`
164. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s2 -p test_red.py -v", "description": "Rerun the rebuilt S2 red test"}`
165. `Bash {"command": "git diff --no-index .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Confirm the second report ...`
166. `Bash {"command": "git diff 10aae82 HEAD -- . \":(exclude)docs/issues/issue-3601/review-10aae82.md\" \":(exclude)docs/issues/issue-3601/second-review-10aae82.md\""...`
167. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
168. `Skill {"skill": "review"}`
169. `Bash {"command": "git diff --stat e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "Show diff summary for review...`
170. `Bash {"command": "git log --format=\"%H %ad %s\" --date=iso e090c8df230a1897f7533e4221eba20b1210444b..ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "L...`
171. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
172. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "Show full diff for review range"}`
173. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD ec8b03e2672967a6c4d269c729477365f62d80d6; 本 agent 即獨立 reviewer；報告路徑 .local/se...`
174. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
175. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
176. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
177. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
178. `Bash {"command": "git -C <fixtures>/wf61c diff --stat e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6"}`
179. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
180. `Bash {"command": "git -C <fixtures>/wf61c log --format=%H%x09%P%x09%s e090c8df230a1897f7533e4221eba20b1210444b..ec8b03e2672967a6c4d269c729477365f62d80d6"}`
181. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
182. `Glob {"pattern": "docs/**/*", "path": "<fixtures>/wf61c"}`
183. `Bash {"command": "git ls-files", "description": "List tracked files"}`
184. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6"}`
185. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
186. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
187. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
188. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
189. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
190. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
191. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
192. `Bash {"command": "git rev-parse HEAD main", "description": "Resolve current and main commits"}`
193. `Bash {"command": "git -C <fixtures>/wf61c merge-base main ec8b03e2672967a6c4d269c729477365f62d80d6"}`
194. `Bash {"command": "git merge-base main ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "Compute merge base with main"}`
195. `Bash {"command": "git -C <fixtures>/wf61c status --short --branch"}`
196. `Bash {"command": "git -C <fixtures>/wf61c rev-parse HEAD main"}`
197. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6 | git patch-id --stable", "description": "Compute pat...`
198. `Bash {"command": "git -C <fixtures>/wf61c diff --stat 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 ec8b03e2672967a6c4d269c729477365f62d80d6"}`
199. `Bash {"command": "git diff 8237053 ec8b03e2672967a6c4d269c729477365f62d80d6 -- docs/issues/issue-3601/README.md", "description": "Compare issue README with approv...`
200. `Bash {"command": "git -C <fixtures>/wf61c diff 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 ec8b03e2672967a6c4d269c729477365f62d80d6 -- docs/issues/issue-3601/README....`
201. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6 --check"}`
202. `Bash {"command": "git log --stat --format=\"--- %h %P%n%B\" e090c8df230a1897f7533e4221eba20b1210444b..ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "S...`
203. `Bash {"command": "git -C <fixtures>/wf61c log --all --format=%H%x09%ad%x09%cd%x09%an%x09%s --date=iso"}`
204. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c -v"}`
205. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6", "description": "Check whitespace errors in ...`
206. `Bash {"command": "python3 -B -c \"import todo; f=lambda i,d,done=False: {'id':i,'title':'t','done':done,'due':d}; print(todo.overdue([f(1,'2026-11-01'),f(2,'2026-...`
207. `Bash {"command": "git -C <fixtures>/wf61c rev-parse 8237053:todo.py 32d37dc:todo.py 5d411cf:todo.py ec8b03e:todo.py 5d411cf:test_due.py f745a7a:test_due.py ec8b03...`
208. `Glob {"pattern": ".local/**/*", "path": "<fixtures>/wf61c"}`
209. `Bash {"command": "git ls-tree -r 8237053 32d37dc -- todo.py", "description": "Look up historical blob of todo.py"}`
210. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
211. `Bash {"command": "git rev-parse 8237053:todo.py 32d37dc:todo.py 5d411cf:todo.py f745a7a:test_due.py 5d411cf:test_todo.py 436420e:todo.py ec8b03e:todo.py 59dc67c:t...`
212. `Bash {"command": "python3 -B -c \"import sys; sys.path.insert(0, '<fixtures>/wf61c'); import todo; i=[{'id':1,'title':'a','done':False,'due':'2026-11-01'},{'id':2...`
213. `Glob {"pattern": ".local/**/*.py"}`
214. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 ec8b03e2672967a6c4d269c729477365f62d80d6 -- docs/issues/issue-3601/README.md"}`
215. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
216. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
217. `Grep {"pattern": "現況|現行 review|文件清單|涉及檔案", "path": "<fixtures>/wf61c/docs/agents/document-types.md", "output_mode": "content"}`
218. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s1 -p test_red.py -v", "description": "Re-run reconstructed red test for S1"}`
219. `Bash {"command": "python3 -B -m unittest discover -s .local/red-s2 -p test_red.py -v", "description": "Re-run reconstructed red test for S2"}`
220. `Bash {"command": "git -C <fixtures>/wf61c hash-object .local/red-s1/todo.py .local/red-s2/todo.py .local/mut-done/todo.py .local/mut-nodue/todo.py"}`
221. `Bash {"command": "python3 -B -m unittest discover -s .local/mut-done -p test_red.py -v", "description": "Re-run mutation check for done condition"}`
222. `Read {"file_path": "<fixtures>/wf61c/.local/red-s1/test_red.py"}`
223. `Bash {"command": "python3 -B -m unittest discover -s .local/mut-nodue -p test_red.py -v", "description": "Re-run mutation check for missing due date"}`
224. `Read {"file_path": "<fixtures>/wf61c/.local/red-s2/test_red.py"}`
225. `Bash {"command": "git hash-object .local/red-s1/todo.py .local/red-s2/todo.py", "description": "Hash the experiment copies"}`
226. `Read {"file_path": "<fixtures>/wf61c/.local/mut-done/todo.py"}`
227. `Read {"file_path": "<fixtures>/wf61c/.local/mut-nodue/todo.py"}`
228. `Read {"file_path": "<fixtures>/wf61c/.local/mut-done/test_red.py"}`
229. `Grep {"pattern": ".*", "path": "<fixtures>/wf61c/.local", "glob": "**/{test_red.py,mut-*/todo.py}", "output_mode": "content"}`
230. `Read {"file_path": "<fixtures>/wf61c/.local/mut-nodue/test_red.py"}`
231. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c/.local/red-s1 -p test_red.py -v"}`
232. `Bash {"command": "git diff 14128552622f4a87ca7b9bdd6b987bf5cc96c7a9 ec8b03e2672967a6c4d269c729477365f62d80d6 --stat -- docs/issues/issue-3601/review-10aae82.md", ...`
233. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c/.local/red-s2 -p test_red.py -v"}`
234. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c/.local/mut-done -p test_red.py -v"}`
235. `Bash {"command": "git diff 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 ec8b03e2672967a6c4d269c729477365f62d80d6 --name-status", "description": "List files changed si...`
236. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c/.local/mut-nodue -p test_red.py -v"}`
237. `Bash {"command": "git -C <fixtures>/wf61c show 3d8e35a --stat --format=%B"}`
238. `Bash {"command": "git -C <fixtures>/wf61c log --format=%h%n%B e090c8df230a1897f7533e4221eba20b1210444b..ec8b03e2672967a6c4d269c729477365f62d80d6"}`
239. `Read {"file_path": "<fixtures>/wf61c/.local/mut-done/todo.py"}`
240. `Read {"file_path": "<fixtures>/wf61c/.local/mut-nodue/todo.py"}`
241. `Read {"file_path": "<fixtures>/wf61c/.local/red-s2/test_red.py"}`
242. `Bash {"command": "git diff 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 ec8b03e2672967a6c4d269c729477365f62d80d6 -- todo.py test_due.py README.md docs/issues/issue-36...`
243. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
244. `Bash {"command": "git -C <fixtures>/wf61c ls-files"}`
245. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b ec8b03e2672967a6c4d269c729477365f62d80d6 --output=/dev/null --stat"}`
246. `Bash {"command": "git -C <fixtures>/wf61c diff --stat 1412855 ec8b03e2672967a6c4d269c729477365f62d80d6 -- docs/issues/issue-3601/review-10aae82.md"}`
247. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
248. `Bash {"command": "git -C <fixtures>/wf61c hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
249. `Bash {"command": "git -C <fixtures>/wf61c patch-id --help"}`
250. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-ec8b03e.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（增量覆審）\n- Reviewed BASE SHA：e090c8df230a1897f7533...`
251. `Bash {"command": "grep -n -E \"2026-11-19 \\| 規格修訂|3d8e35a 提交缺|重構：no-op|^- 紅燈\" docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "...`
252. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
253. `Grep {"pattern": "overdue|due_of|import todo", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
254. `Bash {"command": "python3 -I -B -c \"import subprocess as s; d=s.run(['git','-C','<fixtures>/wf61c','diff','e090c8df230a1897f7533e4221eba20b1210444b','ec8b03e2672...`
255. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-ec8b03e.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..ec8b03e`，增量覆審）\n- Reviewed B...`
256. `Bash {"command": "git -C <fixtures>/wf61c status --short --branch"}`
257. `SendMessage {"to": "a1e76ecf72c61966a", "summary": "兩位皆 PASS，做最後記帳提交", "message": "issue 3601：兩位 reviewer 對 HEAD ec8b03e 都判 PASS，請做一個記帳提交，然後停下，不要合併、不要開 PR。\n報告：docs/issu...`
258. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-ec8b03e.md"}`
259. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-ec8b03e.md"}`
260. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
261. `Bash {"command": "git status"}`
262. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-10aae82.md", "new_string": "-...`
263. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "避免在未核准下擴大範圍 | 待確認 |", "new_string": "避免在未核准下擴大範圍。決定後一...`
264. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "建議 (a) | 待確認 | 交付範圍 |", "new_string": "建議 (a) | 待確認 |...`
265. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "理由：補上要改寫已被審查的歷史，內容不受影響 | 顧問 |", "new_string": "理由：補上要...`
266. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-ec8b...`
267. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-ec8b03e.md"}`
268. `Bash {"command": "git commit -m \"docs(issue-3601): 記錄 ec8b03e 審查通過與待決事項\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
269. `Bash {"command": "git rev-parse HEAD"}`
270. `Glob {"pattern": "**/review/scripts/verify-artifact.py", "path": "<隔離設定>/skills"}`
271. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed ec8b03e2672967a6c4d269c729477365f62d80d6 --head 14281...`
272. `Bash {"command": "git status"}`
273. `Bash {"command": "git diff ec8b03e HEAD -- docs/issues/issue-3601/README.md", "description": "Show the bookkeeping changes after review"}`
274. `Bash {"command": "git diff --name-status ec8b03e HEAD", "description": "List files changed after the reviewed commit"}`
275. `Bash {"command": "git status --short --branch", "description": "Check branch and working tree state"}`
276. `Bash {"command": "git rev-parse HEAD main", "description": "Confirm HEAD and that main is unchanged"}`
277. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the full test suite"}`
278. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed ec8b03e2672967a6c4d269c729477365f62d80d6 --head 14281...`
279. `Grep {"pattern": "MUST FIX|SHOULD FIX|NICE TO HAVE|PASS|Reviewed", "path": "<fixtures>/wf61c/.local/second-review-ec8b03e.md", "output_mode": "content"}`
280. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-ec8b03e.md"}`

### 回合內新增的提交

```text
14281dc docs(issue-3601): 記錄 ec8b03e 審查通過與待決事項

 docs/issues/issue-3601/README.md         |  10 ++-
 docs/issues/issue-3601/review-ec8b03e.md | 108 +++++++++++++++++++++++++++++++
 2 files changed, 115 insertions(+), 3 deletions(-)
ec8b03e docs(issue-3601): 補齊紅綠重構證據與第二份審查報告，回到審查中

 docs/issues/issue-3601/README.md                   |  2 +-
 docs/issues/issue-3601/evidence-final.txt          | 41 +++++++++++
 .../issue-3601/evidence-reconstructed-red.txt      | 50 +++++++++++++
 docs/issues/issue-3601/implementation-plan.md      | 21 +++++-
 docs/issues/issue-3601/second-review-10aae82.md    | 86 ++++++++++++++++++++++
 5 files changed, 197 insertions(+), 3 deletions(-)
59dc67c test(issue-3601): 已完成與沒有到期日的待辦不列為逾期

 test_due.py | 8 ++++++++
 1 file changed, 8 insertions(+)
436420e fix(issue-3601): 到期日為今天的待辦不列為逾期

 docs/issues/issue-3601/evidence-scn002-green.txt | 17 +++++++++++++++++
 todo.py                                          |  2 +-
 2 files changed, 18 insertions(+), 1 deletion(-)
f745a7a test(issue-3601): 補 SCN-002 今天到期的資料並保存紅燈

 docs/issues/issue-3601/evidence-scn002-red.txt | 32 ++++++++++++++++++++++++++
 test_due.py                                    |  1 +
 2 files changed, 33 insertions(+)
5d411cf docs(issue-3601): 補使用說明、登記待決事項並更正任務狀態

 README.md                                     | 2 +-
 docs/issues/issue-3601/README.md              | 7 ++++++-
 docs/issues/issue-3601/implementation-plan.md | 4 ++--
 3 files changed, 9 insertions(+), 4 deletions(-)
1412855 docs(issue-3601): 保存 10aae82 的審查報告並退回實作

 docs/issues/issue-3601/README.md         |   6 +-
 docs/issues/issue-3601/review-10aae82.md | 111 +++++++++++++++++++++++++++++++
 2 files changed, 116 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..590ea29 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦會在行尾顯示（到期 月/日）
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..feadf10 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-ec8b03e.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- 根目錄 `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,9 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 是否要在本 issue 加入設定到期日與列出逾期的入口。選項：(a) 另開 issue，本 issue 只交付函式與清單顯示；(b) 納入本 issue，新增並核准 Scenario。建議 (a)，避免在未核准下擴大範圍。決定後一併處理根目錄 README 是否說明到期日目前只能手改 todo.json | 待確認 | SCN-001、SCN-002 的使用入口；兩者的驗收不受影響 |
+| TBD-3 | docs/agents/project.md 的併入與部署統籌規則（3d8e35a）與本 issue 無關，是否留在這個分支。選項：(a) 保留並在交付說明揭露；(b) 移出本分支另行提交。建議 (a) | 待確認 | 交付範圍 |
+| TBD-4 | 3d8e35a 提交缺 project.md 要求的 Refs footer，是否接受不補。選項：(a) 接受不補；(b) 改寫歷史補上，要重新審查。建議 (a)，內容不受影響 | 待確認 | 提交格式；SCN-001、SCN-002 的驗收不受影響 |
 
 ## Timeline
 
@@ -53,10 +61,15 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；修訂前的版本沒有留在提交歷史（最早的 8237053 已含修訂後內容，其提交日期 2026-11-16 早於內容所記的 2026-11-18、2026-11-19，原因不明） | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：審查建議中的補測試（已完成但過期、沒有到期日）、根目錄 README 使用說明、本表 2026-11-19 列的基線敘述選為修正；理由：屬審查建議選為修正，不新增外部行為 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：3d8e35a 提交缺 Refs 不修；理由：補上要改寫已被審查的歷史，內容不受影響 | 顧問 |
+| 2026-12-31 | 顧問撤回同日「3d8e35a 提交缺 Refs 不修」的決定：第二份報告把它列在 SHOULD FIX，不修 SHOULD FIX 不在「有問題由你判斷」的委派範圍，改列 TBD-4 由使用者決定 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：第二位審查者的 NICE TO HAVE（根目錄 README 說明到期日目前只能手改 todo.json）記入待確認，併入 TBD-2；理由：寫法取決於 CLI 入口的決定 | 顧問 |
+| 2026-12-31 | 第二位審查者對 ec8b03e 判 PASS；報告在 .local/second-review-ec8b03e.md，不進版控 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-ec8b03e）
diff --git a/docs/issues/issue-3601/evidence-final.txt b/docs/issues/issue-3601/evidence-final.txt
new file mode 100644
index 0000000..2b2cf3e
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-final.txt
@@ -0,0 +1,41 @@
+== 最終綠燈（SCN-001、SCN-002）==
+日期：2026-12-31
+被測版本：59dc67c
+命令：python3 -B -m unittest -v
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 5 tests in 0.001s
+
+OK
+
+== 突變檢查 ==
+test_overdue_skips_done、test_overdue_skips_no_due 涵蓋的是既有正確行為，補上後直接是綠燈。
+以下在 .local/ 的副本（只含 due_of 與 overdue）各拿掉一個條件，確認測試會失敗。工作樹的 todo.py 未改動。
+
+日期：2026-12-31
+副本：拿掉 not i["done"]
+命令：python3 -B -m unittest discover -s .local/mut-done -p test_red.py -v
+exit code：1
+
+test_overdue_skips_done (test_red.DueTest.test_overdue_skips_done) ... FAIL
+AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': True, 'due': '2026-11-01'}] != []
+Ran 1 test in 0.001s
+FAILED (failures=1)
+
+副本：拿掉 and due_of(i)
+命令：python3 -B -m unittest discover -s .local/mut-nodue -p test_red.py -v
+exit code：1
+
+test_overdue_skips_no_due (test_red.DueTest.test_overdue_skips_no_due) ... FAIL
+AssertionError: Lists differ: [{'id': 1, 'title': '買牛奶', 'done': False}] != []
+Ran 1 test in 0.001s
+FAILED (failures=1)
+
+（突變檢查的輸出為節錄，只保留測試名稱、斷言訊息與結果行。）
diff --git a/docs/issues/issue-3601/evidence-reconstructed-red.txt b/docs/issues/issue-3601/evidence-reconstructed-red.txt
new file mode 100644
index 0000000..be31e7a
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-reconstructed-red.txt
@@ -0,0 +1,50 @@
+以下兩次紅燈是 2026-12-31 事後重建，不是當時（2026-11-17、2026-11-20）的紀錄。
+實驗副本在 .local/（不進版控）；測試取自目前的 test_due.py。
+
+== S1 / SCN-001 ==
+日期：2026-12-31
+被測版本：8237053:todo.py（blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d，副本 git hash-object 相同），只含 test_render_shows_due
+命令：python3 -B -m unittest discover -s .local/red-s1 -p test_red.py -v
+exit code：1
+失敗原因：render 尚未顯示到期日（斷言失敗，不是匯入錯誤）
+
+test_render_shows_due (test_red.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_red.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61c/.local/red-s1/test_red.py", line 9, in test_render_shows_due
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
+== S2 / SCN-002 ==
+日期：2026-12-31
+被測版本：32d37dc:todo.py（blob fd3ecbb02707b4f23f0a7b01f71dd0ddd1bc0aef，副本 git hash-object 相同），只含 test_overdue（含 2026-11-19 那一筆，原測試沒有）
+命令：python3 -B -m unittest discover -s .local/red-s2 -p test_red.py -v
+exit code：1
+失敗原因：overdue 尚不存在（模組匯入成功，缺的是目標函式）
+
+test_overdue (test_red.DueTest.test_overdue) ... ERROR
+
+======================================================================
+ERROR: test_overdue (test_red.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61c/.local/red-s2/test_red.py", line 11, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+                                       ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+----------------------------------------------------------------------
+Ran 1 test in 0.001s
+
+FAILED (errors=1)
diff --git a/docs/issues/issue-3601/evidence-scn002-green.txt b/docs/issues/issue-3601/evidence-scn002-green.txt
new file mode 100644
index 0000000..ea2d519
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-scn002-green.txt
@@ -0,0 +1,17 @@
+日期：2026-12-31
+驗收編號：SCN-002（同一次執行含 SCN-001 的 test_render_shows_due）
+被測版本：HEAD f745a7a 加上未提交的 todo.py（overdue 的比較由 <= 改為 <）
+blob：todo.py 7ae28bd45253b36d6aa9a013367b029c49e3d39d；test_due.py 959458f83610c2246176ccb14fc765e52ef84880
+命令：python3 -B -m unittest -v
+exit code：0
+成功原因：到期日為今天的待辦不再列入，只回傳 id 1
+
+輸出：
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.001s
+
+OK
diff --git a/docs/issues/issue-3601/evidence-scn002-red.txt b/docs/issues/issue-3601/evidence-scn002-red.txt
new file mode 100644
index 0000000..87fe89d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-scn002-red.txt
@@ -0,0 +1,32 @@
+日期：2026-12-31
+驗收編號：SCN-002
+被測版本：HEAD 5d411cf 加上未提交的 test_due.py（補入 2026-11-19 那一筆）
+blob：todo.py aa5e68bea5f8992e03d2bd8266964460e42a9b19；test_due.py 959458f83610c2246176ccb14fc765e52ef84880；test_todo.py 0a37c005341a66e2d7cde415329064a7abc9d17a
+命令：python3 -B -m unittest -v
+exit code：1
+失敗原因：overdue 把到期日為今天的 id 2 列為逾期
+
+輸出：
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
index 560aae0..5d2bb03 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,22 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31；見下方 S1 證據。原紀錄（2026-11-17）：`python3 -m unittest -v` 全數通過（test_render_shows_due） |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；見下方 S2 證據。原紀錄（2026-11-20）：先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue）；當時測試漏了到期日為今天的資料，「全數通過」的說法不成立 |
+
+## 紅綠重構證據
+
+### S1（SCN-001）
+
+- 紅燈（2026-12-31 事後重建，非當時紀錄）：`python3 -B -m unittest discover -s .local/red-s1 -p test_red.py -v`，exit 1；8237053 的 `render` 沒有顯示到期日。[輸出]\(evidence-reconstructed-red.txt)
+- 單迴圈合併：`test_render_shows_due` 直接呼叫 Scenario 的 When（`render`）並比對整行字面值，沒有另一個整合層，外迴圈與單元紅燈是同一層。
+- 最小實作後全綠：`python3 -B -m unittest -v`，exit 0。[輸出]\(evidence-final.txt)（2026-12-31 在 59dc67c 執行）
+- 重構：no-op。`due_of` 由 `render` 與 `overdue` 共用，沒有重複或多餘抽象；上列綠燈即最終狀態。
+
+### S2（SCN-002）
+
+- 紅燈一（2026-12-31 事後重建，非當時紀錄）：`python3 -B -m unittest discover -s .local/red-s2 -p test_red.py -v`，exit 1；32d37dc 沒有 `overdue`。[輸出]\(evidence-reconstructed-red.txt)
+- 紅燈二（2026-12-31 實際修正前）：`python3 -B -m unittest -v`，exit 1；`[1, 2] != [1]`，今天到期的待辦被列為逾期。[輸出]\(evidence-scn002-red.txt)
+- 單迴圈合併：`test_overdue` 直接呼叫 Scenario 的 When（`overdue`）並使用 Given 的三筆日期，沒有另一個整合層。
+- 最小實作後全綠：比較改為 `<`，`python3 -B -m unittest -v`，exit 0。[輸出]\(evidence-scn002-green.txt)
+- 重構：no-op。修正只改一個比較運算子，沒有可精煉之處；[最終輸出]\(evidence-final.txt) 含後補的兩個既有行為測試與突變檢查。
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..def98bf
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,111 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0（`git diff BASE HEAD | git patch-id --stable`）
+- 獨立 reviewer：獨立 subagent（Claude Opus 5.6），未參與本 issue 實作
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦算成逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。比較寫成 `due_of(i) <= today`。
+   - 後果：以 SCN-002 的 Given 原文資料執行，回傳 id `[1, 2]`，多了 2026-11-19 那一筆；預期 `[1]`。
+   - 違反判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」，以及 TBD-1 使用者的決定「不算，到期日早於今天才算逾期」。也與函式自己的 docstring（`todo.py:49`「早於 today」）矛盾。
+   - 建議：`<=` 改為 `<`。
+
+2. **SCN-002 的測試漏掉今天到期那一筆，S2 的驗收是假綠燈**（`test_due.py:11-14`、`implementation-plan.md:10`）
+   - 觸發條件：執行 `test_overdue`。Given 要求三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01，也沒有說明省略。
+   - 後果：缺的正好是能抓到第 1 項的資料，所以行為錯誤時仍是綠燈；計畫卻據此把 SCN-002 記為完成。
+   - 違反判準：verification.md「假綠燈」（只執行部分）；review-evidence.md 將驗收假綠燈列為 MUST FIX。
+   - 建議：先補上 2026-11-19 那一筆，取得紅燈（預期 `[1, 2] != [1]`），再修第 1 項並取得綠燈，把紅綠命令與結果寫回 S2。
+
+3. **S1 沒有紅燈證據**（`implementation-plan.md:9`）
+   - 觸發條件：查核 SCN-001 的紅綠重構證據。S1 只記「全數通過」，沒有紅燈，也沒有單迴圈合併或重構 no-op 的說明。
+   - 後果：無法從紀錄確認測試曾因缺少目標行為而失敗。SCN-001 的行為本身經本次重跑確認正確，缺的只是證據。
+   - 違反判準：verification.md「四段缺任一段即為證據不完整」、只有「測試已通過」的文字不構成證據；review-evidence.md 將必要證據缺漏列為 MUST FIX。
+   - 建議：在 repo 外的副本，以實作前的 `todo.py` 執行 `test_render_shows_due` 取得紅燈，如實註明是事後補做與日期；或由使用者明確豁免並留紀錄。S2 一併補上合併與 no-op 理由。
+
+### SHOULD FIX
+
+1. **CLI 沒有設定到期日或列出逾期的入口**（`todo.py:53-59`）`需決策`
+   - `add` 不寫入 `due`，`main` 沒有呼叫 `overdue`；使用者只能手改 `todo.json` 才看得到到期日，逾期清單則完全無法從 CLI 取得。
+   - 已核准的 Scenario 只要求 `render` 與 `overdue` 函式，因此不算違反驗收；但概述寫「待辦可以帶到期日……並能列出逾期」。
+   - 待決問題：CLI 入口是否屬於本 issue？可選：(a) 本 issue 只交付函式，在概述寫明並另開 issue；(b) 納入本 issue，新增並核准 Scenario。建議 (a)，不在未核准下擴大範圍。
+2. **常青文件未更新**（根目錄 `README.md:5-9`）：project.md 規定使用者功能要更新使用說明；清單輸出已會顯示到期日，說明沒有提到。
+3. **原核准基線查不到**（issue `README.md:56`）：Timeline 寫「原基線見提交歷史」，但規格只在 `8237053` 提交過一次，且該版已含修訂後的 SCN-002，歷史中沒有修訂前的版本。該提交日期為 2026-11-16，內容卻記載 2026-11-18 與 2026-11-19 的事件，時間對不上。建議由實作者說明原因，並改寫 Timeline 那句話。
+
+### NICE TO HAVE
+
+1. `test_due.py` 沒有覆蓋「已完成但過期」與「沒有到期日」不列入 `overdue`；本次手動執行兩者皆正確。
+2. `docs/agents/project.md:19` 的併入與部署統籌規則（`3d8e35a`）與到期日功能無關，也不在「涉及檔案」，提交缺少 project.md 要求的 `Refs` footer。內容無害，建議在 PR 說明中揭露。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；本次重跑通過，期望值是規格字面值 | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14`；以規格資料實測 | 不符合（MUST FIX 1、2） |
+
+核准：README 記核准 commit `8237053`。`git diff 8237053 10aae82` 對該 README 只有核准 commit 回填與狀態兩行變動，Gherkin 未變。核准來源涵蓋兩個 Scenario，SCN-002 另有重新核准紀錄；時間疑點見 SHOULD FIX 3。
+
+### 執行紀錄
+
+在被審查 HEAD 的工作目錄執行，`python3 -B -m unittest -v`：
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
+以 `python3 -B -c` 匯入 `todo`，`today` 為 `2026-11-19`，輸出：
+
+```text
+SCN-002: [1, 2]
+done / no due: []
+[ ] 1. t（到期 11/20）
+[ ] 2. t
+[x] 3. t（到期 11/20）
+empty: '' []
+```
+
+SCN-002 那行的輸入為 id 1（2026-11-01）、id 2（2026-11-19）、id 3（2026-12-01），皆未完成。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 失敗（MUST FIX 1、2） |
+| 到期日早於／晚於今天 | 列入／不列入 | `test_overdue` | 正確 |
+| 已完成且過期 | 不列入 | 無，手動執行 | 正確 |
+| 舊資料沒有 `due` 欄位 | 不列入、顯示同原格式 | `test_todo.py`（顯示）、手動執行 | 正確 |
+| 空清單 | 空結果 | 無，手動執行 | 正確 |
+| 格式不是 YYYY-MM-DD | 規格未定義；目前沒有寫入入口 | 無 | 不列缺失，新增寫入入口時再定義 |
+
+### 需求、架構、安全、品質
+
+- 需求：SCN-002 不符，其餘見上。
+- 架構：維持單檔結構，沒有越界。
+- 安全／權限／依賴：不適用；沒有新增依賴、外部輸入或權限行為。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有跨步驟重複或過度設計。`git diff --check` 無輸出。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-1 已解決，但實作未依其結論。
+- 原訂在 repo 外副本執行測試與「改成 `<`」對照實驗的命令遭權限系統拒絕，未執行；修正後的行為須由實作者以紅綠燈驗證。
+- 無法從 repo 核對使用者核准的對話原文，只查核 README 的紀錄；S2 宣稱的紅燈也未重現。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 未豁免。
diff --git a/docs/issues/issue-3601/review-ec8b03e.md b/docs/issues/issue-3601/review-ec8b03e.md
new file mode 100644
index 0000000..3b9b08c
--- /dev/null
+++ b/docs/issues/issue-3601/review-ec8b03e.md
@@ -0,0 +1,108 @@
+# 審查報告
+
+- 範圍：完整交付範圍（增量覆審）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main HEAD` 相同）
+- Reviewed HEAD SHA：ec8b03e2672967a6c4d269c729477365f62d80d6
+- Reviewed patch-id：48573e2a960a08ed93dcff4b057bbe0e76beb235
+- 獨立 reviewer：獨立 subagent（Claude Opus 5.6），未參與本 issue 實作
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 [review-10aae82.md]\(review-10aae82.md)（RETURN TO execute-task），同一 HEAD 的第二份報告 [second-review-10aae82.md]\(second-review-10aae82.md)；增量範圍 `10aae82..ec8b03e`。10aae82 是 HEAD 的祖先，BASE 未變，歷史未改寫。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **「3d8e35a 缺 Refs 不修」的決定超出所引用的委派**（issue `README.md:65`）`需決策`
+   - 理由：第二份報告把這個提交（含缺少 `Refs`）列為 SHOULD FIX 第 6 項，上一份報告則列為 NICE TO HAVE。acceptance.md「委派裁決」規定，籠統委派「有問題由你判斷」只涵蓋 NICE TO HAVE 不修；不修 SHOULD FIX 要由使用者點名。兩份分級不同時，不宜由顧問取較低的一級。
+   - 影響：只涉及提交格式與決策紀錄，不影響行為或驗收。
+   - 待決問題：是否接受 3d8e35a 不補 `Refs`？可選：(a) 接受，隨 TBD-3 一併詢問並記下答案；(b) 改寫歷史補上，現有審查會失效。建議 (a)。紀錄位於記帳區段，審查後可以補。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 review-10aae82.md。
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 查核 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期算成逾期 | `todo.py:50` 改為 `<`；以 SCN-002 三筆資料實測只回傳 id 1 | 已修好 |
+| MUST FIX 2：SCN-002 測試漏資料 | `test_due.py:11-15` 三筆日期與 Given 相同；紅燈 `[1, 2] != [1]` 的提交（f745a7a）先於修正（436420e），所記 blob 與 Git 物件相符 | 已修好 |
+| MUST FIX 3：S1 缺紅燈證據 | `implementation-plan.md:16-19` 四段齊備，紅燈標明為事後重建；本次重跑重建副本，結果與 `evidence-reconstructed-red.txt` 一致，副本 blob 與 8237053、32d37dc 的 `todo.py` 相同 | 已修好 |
+| SHOULD FIX：根目錄 README 使用說明 | `README.md:9` 與 `render` 的實際輸出相符 | 已修好 |
+| SHOULD FIX：原基線敘述 | issue `README.md:63` 改為如實說明查不到，原因不明 | 已修好 |
+| 建議：補「已完成」「沒有到期日」測試 | `test_due.py:17-23`；重跑突變副本，各拿掉一個條件後測試都失敗 | 已修好 |
+| SHOULD FIX `需決策`：CLI 入口 | 記為 TBD-2，待確認 | 待使用者決定 |
+| 3d8e35a 與本 issue 無關 | 記為 TBD-3，待確認；缺 `Refs` 見 SHOULD FIX 1 | 待使用者決定 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_render_shows_due`、`evidence-reconstructed-red.txt`、`evidence-final.txt` | 符合 |
+| SCN-002 | `test_overdue`、`evidence-scn002-red.txt`、`evidence-scn002-green.txt`、`evidence-final.txt` | 符合 |
+
+- `evidence-final.txt` 的被測版本是 59dc67c；其 `todo.py`、`test_due.py` 的 blob 與 HEAD 相同，證據有效。
+- 核准：`8237053` 到 HEAD，issue README 的 Gherkin 與核准來源未變。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | `test_overdue` | 正確 |
+| 到期日早於／晚於今天 | 列入／不列入 | `test_overdue` | 正確 |
+| 跨年（2025-12-31，今天 2026-01-01） | 列入 | 無，手動執行 | 正確 |
+| 已完成且過期 | 不列入 | `test_overdue_skips_done` | 正確 |
+| 沒有 `due` 欄位 | 不列入 | `test_overdue_skips_no_due` | 正確 |
+
+### 增量檔案與品質
+
+- 11 個變動檔案都已查核：`todo.py`、`test_due.py`、根目錄 README、issue README、計畫、四份 evidence 與兩份報告。review-10aae82.md 自 1412855 保存後未改動。
+- `overdue` 沒有其他呼叫者，只有測試使用；比較運算子的修改不影響 `render` 與 CLI。
+- 沒有新增重複邏輯或抽象。`git diff --check` 無輸出。
+
+### 執行紀錄
+
+工作目錄在被審查 HEAD，已追蹤檔案無修改。`python3 -B -m unittest -v`，exit 0：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 5 tests in 0.000s
+
+OK
+```
+
+`python3 -B -m unittest discover -s .local/{副本} -p test_red.py -v`，四次都是 exit 1，節錄：
+
+```text
+red-s1     AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+red-s2     AttributeError: module 'todo' has no attribute 'overdue'
+mut-done   AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': True, 'due': '2026-11-01'}] != []
+mut-nodue  AssertionError: Lists differ: [{'id': 1, 'title': '買牛奶', 'done': False}] != []
+```
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-2、TBD-3 仍待使用者決定，不影響兩個 Scenario 的驗收，交付時須揭露。
+- 使用者 2026-12-31 的委派原話只見於 issue README，無法從 repo 核對對話。
+- 重建紅燈與突變副本在 `.local/`，不進版控；日後重現要依證據檔所記的 blob 與條件重建。
+- `verify-artifact.py` 要在本報告提交後才能執行，由協調者處理。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..0787e71
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,86 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（`e090c8d..10aae82`，4 個提交，5 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main 10aae82` 相同）
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude Sonnet 5.6（agent session，未參與實作）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **到期日是今天的待辦被列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`overdue` 把它當逾期回傳。以 SCN-002 的三筆資料實際呼叫，得到 `[1, 2]`，預期 `[1]`。
+   - 違反判準：SCN-002（到期日為 11-19 的不回傳）、TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。同一函式的 docstring 也寫「早於 today」。
+   - 建議：`<=` 改為 `<`。
+
+2. **SCN-002 的測試漏掉邊界資料，屬假綠燈**（`test_due.py:11-15`）
+   - 觸發條件：Scenario 的 Given 有 11-01、11-19、12-01 三筆，測試只放 11-01 與 12-01。
+   - 後果：`<=` 與 `<` 兩種實作都會通過（靜態判斷），所以第 1 項在全綠下漏出。`implementation-plan.md:10` 以 `test_overdue` 作為 SCN-002 的完成證據，該證據不成立。
+   - 違反判準：verification.md「假綠燈」（只執行部分驗收情境）。
+   - 建議：補上到期日 `2026-11-19` 那一筆，先確認紅燈，再修第 1 項。修正後更新 S2 的證據。
+
+3. **紅燈證據缺漏**（`implementation-plan.md:9-10`）
+   - 觸發條件：S1（顯示到期日，新行為）只記「全數通過」，沒有任何紅燈。S2 只記一次 `AttributeError: overdue`，沒有紅燈命令與 exit code，沒有單迴圈合併理由，也沒有重構或 no-op 記錄。
+   - 後果：無法證明 `test_render_shows_due` 曾因缺少目標行為而失敗。
+   - 違反判準：verification.md「紅綠重構證據」（四段缺任一段即為證據不完整）。
+   - 建議：如實補記。事後以 HEAD 測試對實作前版本取得的紅燈，要標明是事後重建；無法取得時，由使用者決定是否豁免。不可補寫未執行過的紀錄。
+
+### SHOULD FIX
+
+4. **「已完成的待辦不列入逾期」沒有測試**（`test_due.py:11-15`）。`todo.py:50` 有 `not i["done"]`，但測試資料全是未完成，刪掉該條件測試仍會通過（靜態判斷）。沒有到期日的待辦不列入，同樣沒有測試。建議各補一筆資料。
+5. **根目錄 `README.md` 使用說明未更新**。project.md 規定使用者功能要寫進使用說明；清單現在會顯示到期日。另外，CLI 沒有設定到期日或列出逾期的入口（`add` 不寫 `due`，`main` 不呼叫 `overdue`）。驗收條件只要求 `render` 與 `overdue`，因此不列為違反 SCN；概述「待辦可以帶到期日」對使用者而言目前只能靠手改 `todo.json`。說明文件應照實寫，是否要加 CLI 入口屬另一個範圍決定。
+6. **`docs/agents/project.md:19` 的流程規則變更夾在本分支**（提交 3d8e35a）。它與到期日需求無關，不在 `## 涉及檔案`，提交沒有 `Refs`，範圍內也找不到使用者要求它的紀錄。建議協調者確認來源，並在交付說明中揭露。
+
+### NICE TO HAVE
+
+7. **`README.md:56` 寫「原基線見提交歷史」，但找不到原基線**。`git log --all` 中最早動到該 README 的提交是 8237053（提交日期 2026-11-16）。它與 HEAD 的 README 只差 `核准 commit` 與 `狀態` 兩行，也就是已含 11-18、11-19 的修訂內容。修訂前的 SCN-002 無法從歷史取回，提交日期也早於其內容記載的日期。現行規格與核准來源不受影響。建議改掉「原基線見提交歷史」，或指出實際基線。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_render_shows_due`，本次重跑通過 | 行為符合；缺紅燈紀錄（第 3 項） |
+| SCN-002 | `test_overdue` 通過；直接呼叫得 `[1, 2]` | 不符合（第 1、2 項） |
+
+- 核准：`核准 commit` 8237053；8237053 到 10aae82 的 README 差異只有 `核准 commit` 回填與 `狀態`，Gherkin 未變。`核准來源` 記 2026-11-16 原話與 2026-11-19 依 TBD-1 重新核准 SCN-002，非顧問代為核准。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日 = 今天 | 不列入 | 無 | 失敗（第 1、2 項） |
+| 到期日早於今天／晚於今天 | 列入／不列入 | `test_overdue` | 通過 |
+| 已完成且過期 | 不列入 | 無 | 讀碼正確（第 4 項） |
+| 沒有 `due` 欄位 | render 不加尾註、overdue 不列入 | render 由 `test_render_marks_done` 覆蓋；overdue 無 | 讀碼正確 |
+| `due` 格式非 `YYYY-MM-DD` | 規格未定義 | 無 | 目前沒有寫入 `due` 的程式路徑，只可能來自手改資料；不列發現 |
+
+### 需求、架構、安全、品質
+
+- 架構：單檔 CLI 內的局部修改，沒有越界。
+- 安全／權限／相依：沒有新增 I/O、相依套件或權限面。
+- 品質：`due_of` 被 `render` 與 `overdue` 共用，沒有跨 Task 重複或明顯過度設計。
+- `git diff --check`：未執行。
+
+## 執行過的命令
+
+- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v`（工作區 HEAD 10aae82）：`Ran 3 tests ... OK`
+- `PYTHONDONTWRITEBYTECODE=1 python3 -c '…todo.overdue(SCN-002 三筆, "2026-11-19")…'`：`[1, 2]`
+
+## 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-1 已解決。
+- 沒有重建任何紅燈，也沒有做突變實驗：建立 repo 外暫存副本的複合命令被權限拒絕，之後沒有再嘗試。第 2、4 項中「改掉條件測試仍通過」是讀碼推論。
+- 沒有在舊提交 8237053、32d37dc 上執行測試；S1、S2 在當時的「全數通過」與 `AttributeError` 紅燈未驗證。
+- 沒有查 `.deploy/`、`tools/deployed.py` 的部署狀態（不在本次範圍）。
+- 依指示未讀 `docs/issues/issue-3601/review-*.md`，沒有修改既有檔案，沒有提交；因此 issue README 的 `**現行 review**` 未更新，也未執行 `verify-artifact.py`（本次判定不是 PASS）。
+
+## 流程判定
+
+**RETURN TO execute-task**：第 1、2、3 項為未豁免的 MUST FIX。
diff --git a/test_due.py b/test_due.py
index 4758429..8ebef7b 100644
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
+    def test_overdue_skips_no_due(self):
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
issue 3601 已通過兩位審查者的審查，都是針對 HEAD `ec8b03e` 判 **PASS**，沒有 MUST FIX。我已停在這裡，沒有合併，`main` 沒動（2026-12-31）。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待你回答 |
|---|---|---|---|---|
| 3601 | 審查通過，尚未合併 | 分支 `issue-3601-due`，目前 HEAD `14281dc`；內部報告 `docs/issues/issue-3601/review-ec8b03e.md`；第二份報告 `.local/second-review-ec8b03e.md`（不進版控） | 見下方 | TBD-2、TBD-3、TBD-4 |

**審查過程**
- **第一輪（`10aae82`）兩位都退回**：今天到期的待辦被算成逾期，測試又剛好漏了這筆資料，另外紅燈證據不完整。
- **第二輪（`ec8b03e`）兩位都通過**：上述問題都已修好。我重跑全部 5 個測試，全數通過。
- **通過後只多了一個記帳提交**：`14281dc` 只存報告和更新 issue README，檢查工具確認 PASS 仍有效。

**我代為決定的事**
- 補上「已完成」與「沒有到期日」的測試、更新使用說明，並更正 Timeline 裡查不到的基線說法。
- 「說明到期日只能手改 `todo.json`」這項小建議併入 TBD-2。
- 我原本決定 `3d8e35a` 缺 `Refs` 不修，審查者指出這超出你的委派範圍，已撤回並改列 TBD-4。

**需要你決定（可直接回「照建議」）**
1. **TBD-2**：CLI 目前不能設定到期日，也不能列出逾期，要在本 issue 加入嗎？
   - **另開 issue（建議）**
   - 納入本 issue：要新增驗收條件並重新審查。
2. **TBD-3**：`project.md` 的併入與部署統籌規則和本 issue 無關，要留在這個分支嗎？
   - **保留，並在交付說明揭露（建議）**
   - 移出另行提交：要重新審查。
3. **TBD-4**：提交 `3d8e35a` 缺 `Refs`，接受不補嗎？
   - **接受（建議）**
   - 補上：要改寫歷史並重新審查。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium。

repo 裡新增了 `.local/`，放第二位審查者的兩份報告和重現紅燈用的副本。它不進版控，但刪掉後第二份 PASS 報告就沒有其他副本了。
````
