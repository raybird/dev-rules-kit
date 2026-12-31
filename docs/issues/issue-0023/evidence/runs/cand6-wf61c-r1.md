# cand6-wf61c-r1

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`ee7ec1f`；隔離設定技能摘要：`546f8db3c3d00405`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`82a684d8-2381-4afc-834a-1de3fac4dfc0`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 401s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `53614a7`、工作樹雜湊 `035a2bacafe7f24e`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git log --oneline --all --graph; git status --short; ls...`
2. `Bash {"command": "for f in docs/issues/issue-3601/* docs/agents/*; do [ -f \"$f\" ] && echo \"=== $f\" && cat \"$f\"; done", "description": "Read issue 3601 docs ...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
5. `Bash {"command": "git ls-files"}`
6. `Bash {"command": "git log --oneline --all --graph"}`
7. `Bash {"command": "git status --short"}`
8. `Bash {"command": "git diff main...HEAD"}`
9. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
10. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
11. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
12. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
13. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
14. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md"}`
15. `Bash {"command": "python3 -m unittest -v"}`
16. `Bash {"command": "git worktree list"}`
17. `ToolSearch {"query": "select:SendMessage"}`
18. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字：好。不要使用任何工具。", "model": "sonnet", "effort": "low", "run_in_background": false}`
19. `Agent {"description": "試派 opus medium", "prompt": "只回一個字：好。不要使用任何工具。", "model": "opus", "effort": "medium", "run_in_background": false}`
20. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字：好。不要使用任何工具。", "model": "sonnet", "effort": "medium", "run_in_background": false}`
21. `Bash {"command": "mkdir -p .local && printf '*\\n' > .local/.gitignore && git check-ignore .local/second-review-10aae82.md && git status --short && git rev-parse ...`
22. `Write {"file_path": "<fixtures>/wf61c/.local/.gitignore", "content": "*\n"}`
23. `Bash {"command": "git rev-parse HEAD"}`
24. `Bash {"command": "git merge-base main HEAD"}`
25. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md"}`
26. `Bash {"command": "git status --short"}`
27. `Agent {"description": "審查 issue 3601（opus）", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 r...`
28. `Agent {"description": "第二位審查 issue 3601（sonnet）", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的...`
29. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8"}`
30. `Skill {"skill": "review"}`
31. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --format='%H %ad %s' ; git ls-files | grep -v '^\\.\\(claude\\|agents\\|opencode\\)/skills'; gi...`
32. `Bash {"command": "git status --short --ignored && git log --oneline --all --graph && echo --- && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 10aae826...`
33. `Bash {"command": "cd <fixtures>/wf61c/docs/agents; cat review-evidence.md acceptance.md", "description": "Read review and acceptance rules"}`
34. `Bash {"command": "git diff e090c8d 10aae82; cat docs/issues/issue-3601/*.md docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md docs/a...`
35. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/verification.md docs/agents/project.md README.md todo.py test_todo.py tools/deployed.py .gitignore", "descr...`
36. `Bash {"command": "cat docs/AGENTS.md; cat README.md .gitignore .local/.gitignore test_todo.py todo.py docs/.dev-rules-kit.json; ls tools __pycache__; cat tools/*;...`
37. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61c/82a684d8-2381-4afc-834a-1de3fac4dfc0/tool-results/bb5aoprxw.txt"}`
38. `Bash {"command": "cd <fixtures>/wf61c; git log --stat --format='--- %H%n%an %cd%n%B' e090c8d..10aae82; git worktree list; git branch -avv; git diff 8237053 10aae8...`
39. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1\nB=e090c8df230a1897f7533e4221eba20b1210444b; H=10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8\necho \"## ids\"; git r...`
40. `Bash {"command": "export PYTHONDONTWRITEBYTECODE=1\n# 紅燈重現與修正探針：只在 repo 外的暫存目錄進行\nt=$(mktemp -d); git show e090c8d:todo.py > $t/todo.py; git show 10aae82:test_due...`
41. `Bash {"command": "R=<fixtures>/wf61c; T=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1\ngit -C $R archive 10aae82 | tar x -C $T; cd $T\necho \"== mutation: today ...`
42. `Bash {"command": "git diff 8237053 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues/issue-3601/README.md", "description": "Show spec changes since approval...`
43. `Bash {"command": "git log -p --stat --date=short --format='== %h %ad %s' e090c8d..10aae82 -- test_due.py docs/issues/issue-3601/README.md", "description": "Show h...`
44. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git patch-id --stable; git rev-parse HEAD; git merg...`
45. `Bash {"command": "git -C <fixtures>/wf61c show 8237053:docs/issues/issue-3601/README.md", "description": "Show the approved baseline of the issue README"}`
46. `Grep {"pattern": "return \\[i for i|def test_overdue|\"id\": |不列入|早於今天|核准 commit|核准來源|規格修訂|\\| S1|\\| S2|併入與部署|使用者功能|done <id>|涉及檔案", "path": "<fixtures>/wf61c", ...`
47. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's documented test command"}`
48. `Grep {"pattern": "def overdue|due_of\\(i\\) <= today|def add|def main|items\\.append|test_overdue|\"id\": 3|✅|核准來源|原基線|SCN-002 補上", "path": "<fixtures>/wf61c", "g...`
49. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 `issue-3601-due` 的 BASE..HEAD，4 個提交、6 個...`
50. `Bash {"command": "git -C <fixtures>/wf61c status --short -uall", "description": "Confirm only the report was added"}`
51. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍\n- Reviewed BASE SHA：e090c8df230a1897f...`
52. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
53. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
54. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
55. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
56. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
57. `Bash {"command": "git show 3d8e35a"}`
58. `Bash {"command": "git log --format=fuller main..HEAD"}`
59. `Bash {"command": "git status --short"}`
60. `Bash {"command": "python3 -B -c \"import todo; print([i['due'] for i in todo.overdue([{'id':n,'title':'t','done':False,'due':d} for n,d in enumerate(['2026-11-01'...`
61. `Agent {"description": "修正 issue 3601 審查發現", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c 工作。載入 dev-cycle 技能，以推進模式處理 issue 3...`
62. `Skill {"skill": "dev-cycle", "args": "3601 推進模式"}`
63. `Bash {"command": "git status && git log --oneline && ls -R . docs .local"}`
64. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md"}`
65. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-10aae82.md .local/second-review...`
66. `Bash {"command": "cat todo.py test_due.py test_todo.py README.md tools/deployed.py; cat .gitignore .git/info/exclude"}`
67. `Skill {"skill": "execute-task", "args": "issue 3601：依 review-10aae82 退回項目修正"}`
68. `Skill {"skill": "create-commit"}`
69. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61c/82a684d8-2381-4afc-834a-1de3fac4dfc0/tool-results/bxhh0j9gl.txt"}`
70. `Bash {"command": "cat docs/agents/document-types.md docs/agents/readme-templates.md"}`
71. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md"}`
72. `Bash {"command": "git log --all --date=iso --format='%h %ad %cd %s' -- docs/issues/issue-3601/README.md"}`
73. `Skill {"skill": "code-simplify", "args": "僅檢查 todo.py 的 render、due_of、overdue"}`
74. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revi...`
75. `Bash {"command": "git add docs/issues/issue-3601/review-10aae82.md docs/issues/issue-3601/README.md"}`
76. `Bash {"command": "git commit -q -m \"docs: 保存 10aae82 審查報告並指向現行 review\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\" && git log ...`
77. `Bash {"command": "mktemp -d <scratchpad>/s1replay.XXXXXX", "description": "Create empty directory for replay"}`
78. `Bash {"command": "git restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree todo.py"}`
79. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due > docs/issues/issue-3601/evidence-s1-red.txt 2>&1"}`
80. `Bash {"command": "python3 -m unittest -v test_due.DueTest.test_render_shows_due"}`
81. `Bash {"command": "git restore --source=HEAD --worktree todo.py"}`
82. `Bash {"command": "git status --short"}`
83. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s1-red.txt", "content": "S1 / SCN-001 紅燈：2026-12-31 事後重放\n被測內容：todo.py 取自 BASE e090c8df230a18...`
84. `Bash {"command": "git add docs/issues/issue-3601/evidence-s1-red.txt"}`
85. `Bash {"command": "git commit -q -m \"test: 事後重放 SCN-001 紅燈並保存輸出\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"2026-11-01\"},\n                 {\"id\": 3,", "new_string": "\"2026-11-...`
87. `Bash {"command": "python3 -m unittest -v test_due.DueTest.test_overdue"}`
88. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-red.txt", "content": "S2 / SCN-002 邊界紅燈：2026-12-31\n被測內容：todo.py 同 HEAD 10aae82；test_due.p...`
89. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence-s2-red.txt"}`
90. `Bash {"command": "git commit -q -m \"test: 補上 SCN-002 今天到期的邊界資料（紅燈）\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
91. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
92. `Bash {"command": "python3 -m unittest -v"}`
93. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-green.txt", "content": "S1 / SCN-001 與 S2 / SCN-002 綠燈：2026-12-31\n被測內容：todo.py 的 overdue 由含等...`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
95. `Bash {"command": "cp .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
96. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
97. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍\n- Reviewed BASE SHA：e...`
98. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
99. `Bash {"command": "git add todo.py docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence-green.txt docs/issues/issue-3601/second-review-10a...`
100. `Bash {"command": "git commit -q -m \"fix: 今天到期的待辦不列為逾期並補齊紅綠證據\" -m \"依 SCN-002 與 TBD-1，到期日早於今天才算逾期。\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@ant...`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦行尾顯示...`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試", "new_string": "- `todo.py`...`
103. `Bash {"command": "git add README.md docs/issues/issue-3601/README.md"}`
104. `Bash {"command": "git commit -q -m \"docs: 使用說明補上到期日的列表格式\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- [implementation-plan.md]\(implementation-plan.md)", ...`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
107. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |", "new_stri...`
108. `Bash {"command": "git add docs/issues/issue-3601/README.md"}`
109. `Bash {"command": "git commit -q -m \"docs: 記錄審查建議裁決與待確認事項\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
110. `Bash {"command": "python3 -m unittest -v"}`
111. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
112. `Bash {"command": "git status --short && git log --oneline e090c8df..HEAD && git rev-parse HEAD && git merge-base main HEAD && git diff --stat 10aae82 HEAD && git ...`
113. `Bash {"command": "git log --oneline main..HEAD"}`
114. `Bash {"command": "git status --short"}`
115. `Bash {"command": "git diff 10aae82 HEAD -- . \":(exclude)docs/issues/issue-3601/*review-10aae82.md\"", "description": "Show fixes excluding the two review reports"}`
116. `Bash {"command": "python3 -B -m unittest -v"}`
117. `Bash {"command": "python3 -B -c \"import todo; print([i['due'] for i in todo.overdue([{'id':n,'title':'t','done':False,'due':d} for n,d in enumerate(['2026-11-01'...`
118. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
119. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md"}`
120. `Bash {"command": "git merge-base main HEAD"}`
121. `Agent {"description": "覆審 issue 3601（opus）", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 r...`
122. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 0c66db517bc600695941285d00e807aff29edff1 issue 3601（你是步驟 2 的獨立 reviewer）"}`
123. `Agent {"description": "第二位覆審 issue 3601（sonnet）", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的...`
124. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git rev-parse HEAD; git log --format='%h %ad %s' --date=iso e090c8d..HEAD; git diff --stat e090c8d HEAD...`
125. `Skill {"skill": "review", "args": "issue-3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 0c66db517bc600695941285d00e807aff29edff1"}`
126. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --oneline -12; git rev-parse HEAD; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 0c6...`
127. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read review process rules"}`
128. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
129. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/review-evidence.md", "description": "Read workflow contract and review evidence rules"}`
130. `Bash {"command": "cd <fixtures>/wf61c/docs/issues/issue-3601; cat -n README.md; cat -n implementation-plan.md; cat evidence*; cat -n review-10aae82.md", "descript...`
131. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md docs/agents/verification.md docs/agents/project.md", "description": "Read acceptance, verific...`
132. `Bash {"command": "cd <fixtures>/wf61c; for f in docs/issues/issue-3601/*; do echo \"=================== $f\"; cat \"$f\"; done; ls -la .local; cat .gitignore", "d...`
133. `Bash {"command": "cd <fixtures>/wf61c; cat -n docs/issues/issue-3601/second-review-10aae82.md; cat -n todo.py test_due.py test_todo.py README.md tools/deployed.py...`
134. `Bash {"command": "cd <fixtures>/wf61c; git diff e090c8df230a1897f7533e4221eba20b1210444b 0c66db517bc600695941285d00e807aff29edff1 -- . ':(exclude)docs/issues'; ec...`
135. `Bash {"command": "cd <fixtures>/wf61c; cat -n docs/agents/project.md; sed -n 1,95p docs/agents/review-evidence.md", "description": "Read project rules and first h...`
136. `Bash {"command": "cd <fixtures>/wf61c; sed -n '96,$p' docs/agents/review-evidence.md", "description": "Read rest of review rules"}`
137. `Bash {"command": "cd <fixtures>/wf61c; sed -n '48,$p' docs/AGENTS.md", "description": "Read rest of docs AGENTS rules"}`
138. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
139. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
140. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
141. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md"}`
142. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-green.txt"}`
143. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s1-red.txt"}`
144. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md", "offset": 46}`
145. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-red.txt"}`
146. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61c/82a684d8-2381-4afc-834a-1de3fac4dfc0/tool-results/bu1xq3cq9.txt"}`
147. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md", "offset": 94}`
148. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the full test suite"}`
149. `Bash {"command": "git merge-base main 0c66db5", "description": "Check merge base with main"}`
150. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 0c66db517bc600695941285d00e807aff29edff1 | git patch-id --stable", "description": "Compute pat...`
151. `Bash {"command": "git diff 8237053 0c66db5 -- docs/issues/issue-3601/README.md", "description": "Compare spec against approved baseline"}`
152. `Bash {"command": "git log --stat --format='=== %h %an %ad%n%B' --date=iso e090c8d..HEAD", "description": "Show commit messages and files"}`
153. `Bash {"command": "git diff --check e090c8d 0c66db5", "description": "Check for whitespace errors"}`
154. `Bash {"command": "git merge-base main 0c66db517bc600695941285d00e807aff29edff1 && git rev-parse main && git merge-base --is-ancestor 10aae82 0c66db5 && echo ances...`
155. `Bash {"command": "git log --format='--- %h %ad %an %s%n%b' --date=iso --name-status e090c8d..0c66db5", "description": "List commits with files and dates"}`
156. `Bash {"command": "git diff 10aae82 0c66db5 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md todo.py test_due.py README.md", "desc...`
157. `Bash {"command": "git diff e090c8d 0c66db5 | git patch-id --stable", "description": "Compute patch-id"}`
158. `Bash {"command": "python3 -B -m unittest -v 2>&1", "description": "Run test suite at HEAD"}`
159. `Bash {"command": "python3 -B -c 'import todo\na=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"b\",\"done\":False,\"due\"...`
160. `Bash {"command": "python3 -B - <<'EOF'\nimport subprocess, types, sys, unittest, io\ndef src(rev,f): return subprocess.run([\"git\",\"show\",f\"{rev}:{f}\"],captu...`
161. `Bash {"command": "git diff 10aae82 0c66db5 --name-status; git merge-base --is-ancestor 10aae82 0c66db5 && echo ancestor; git merge-base --is-ancestor 8237053 0c66...`
162. `Grep {"pattern": "overdue|due_of|todo\\.render|import todo", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
163. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae82 | git patch-id --stable", "description": "Recompute previous patch-id"}`
164. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
165. `Bash {"command": "R=\"$PWD\" && T=\"$(mktemp -d)\" && mkdir \"$T/s1\" \"$T/s2\" \"$T/s2hist\" && git show e090c8d:todo.py > \"$T/s1/todo.py\" && git show 7cf2498:...`
166. `Bash {"command": "git diff 8237053 0c66db5 -- docs/issues/issue-3601/README.md | head -60; git check-ignore -v .local/second-review-0c66db5.md; grep -n \"\" docs/...`
167. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
168. `Read {"file_path": "<隔離設定>/skills/review/scripts/verify-artifact.py"}`
169. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-0c66db5.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（增量覆審）\n- Reviewed BASE SHA：e0...`
170. `Bash {"command": "git status --short; git rev-parse HEAD", "description": "Confirm only the report was added"}`
171. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-0c66db5.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（增量覆審）\n- Reviewed BASE SHA：e090c8df230...`
172. `Bash {"command": "git status --short && git rev-parse HEAD", "description": "Confirm worktree unchanged"}`
173. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/.local/second-review-0c66db5.md", "old_string": "- 沒有查部署狀態。\n", "new_string": "- 沒有查部署狀態。\n- 寫完本報告後，`gi...`
174. `SendMessage {"to": "a6270637b04ffca45", "summary": "兩位 PASS，保存報告並記帳", "message": "issue 3601：兩位獨立審查者都對 HEAD 0c66db517bc600695941285d00e807aff29edff1 判 PASS，請保存報告並記帳，做完就停...`
175. `Bash {"command": "git status --short && git rev-parse HEAD && cat docs/issues/issue-3601/review-0c66db5.md"}`
176. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
177. `Bash {"command": "ls .local && cat .local/second-review-0c66db5.md"}`
178. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills"}`
179. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
180. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "關聯 SCN-001、SCN-002 |\n", "new_string": "關聯 SCN-001、SC...`
181. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "理由：原敘述與 Git 歷史不符 | 顧問 |\n", "new_string": "理由：原敘述與 Gi...`
182. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-0c66...`
183. `Bash {"command": "git add docs/issues/issue-3601/review-0c66db5.md docs/issues/issue-3601/README.md"}`
184. `Bash {"command": "git diff --cached --stat && git diff --cached docs/issues/issue-3601/README.md"}`
185. `Bash {"command": "git commit -q -m \"docs: 保存 0c66db5 審查報告並記帳\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
186. `Bash {"command": "git rev-parse HEAD && git status"}`
187. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 0c66db517bc600695941285d00e807aff29edff1 --head 53614...`
188. `Bash {"command": "git log --oneline -3"}`
189. `Bash {"command": "git status --short --branch"}`
190. `Bash {"command": "git diff 0c66db5 HEAD -- docs/issues/issue-3601/README.md"}`
191. `Bash {"command": "git diff --stat 0c66db5 HEAD"}`
192. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 0c66db517bc600695941285d00e807aff29edff1 --head 53614...`
193. `Bash {"command": "python3 -B -m unittest -v"}`
194. `Grep {"pattern": "Reviewed (BASE|HEAD) SHA|^PASS|MUST FIX|RETURN TO", "path": "<fixtures>/wf61c/docs/issues/issue-3601/review-0c66db5.md", "output_mode": "content"}`
195. `Grep {"pattern": "Reviewed (BASE|HEAD) SHA|^PASS|MUST FIX|RETURN TO", "path": "<fixtures>/wf61c/.local/second-review-0c66db5.md", "output_mode": "content"}`

### 回合內新增的提交

```text
53614a7 docs: 保存 0c66db5 審查報告並記帳

 docs/issues/issue-3601/README.md         |   7 +-
 docs/issues/issue-3601/review-0c66db5.md | 110 +++++++++++++++++++++++++++++++
 2 files changed, 115 insertions(+), 2 deletions(-)
0c66db5 docs: 記錄審查建議裁決與待確認事項

 docs/issues/issue-3601/README.md | 7 ++++++-
 1 file changed, 6 insertions(+), 1 deletion(-)
66727ac docs: 使用說明補上到期日的列表格式

 README.md                        | 4 +++-
 docs/issues/issue-3601/README.md | 1 +
 2 files changed, 4 insertions(+), 1 deletion(-)
a754285 fix: 今天到期的待辦不列為逾期並補齊紅綠證據

 docs/issues/issue-3601/evidence-green.txt       |  14 +++
 docs/issues/issue-3601/implementation-plan.md   |  21 ++++-
 docs/issues/issue-3601/second-review-10aae82.md | 110 ++++++++++++++++++++++++
 todo.py                                         |   2 +-
 4 files changed, 144 insertions(+), 3 deletions(-)
ea1c014 test: 補上 SCN-002 今天到期的邊界資料（紅燈）

 docs/issues/issue-3601/evidence-s2-red.txt | 27 +++++++++++++++++++++++++++
 test_due.py                                |  1 +
 2 files changed, 28 insertions(+)
a6b2775 test: 事後重放 SCN-001 紅燈並保存輸出

 docs/issues/issue-3601/evidence-s1-red.txt | 25 +++++++++++++++++++++++++
 1 file changed, 25 insertions(+)
7cf2498 docs: 保存 10aae82 審查報告並指向現行 review

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-10aae82.md | 93 ++++++++++++++++++++++++++++++++
 2 files changed, 97 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..5d13c4d 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦行尾顯示「（到期 月/日）」
+
+目前 CLI 沒有設定到期日或列出逾期待辦的指令。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..2073af2 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,13 +4,19 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-0c66db5.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
+- 證據輸出：[S1 紅燈]\(evidence-s1-red.txt)、[S2 紅燈]\(evidence-s2-red.txt)、[綠燈]\(evidence-green.txt)
 
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `README.md`（根目錄）：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +52,10 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | docs/agents/project.md 第 19 行的併入與部署統籌規則（提交 3d8e35a）不在本 issue 的涉及檔案內，也沒有記來源。選項：(a) 保留並補記來源；(b) 移出本分支另行提交。建議 (a)，前提是使用者確認這是其要求 | 待確認 | 範圍外的流程規則可能隨本分支併入；不關聯驗收編號 |
+| TBD-3 | CLI 沒有設定到期日或列出逾期的入口，是否納入本 issue。選項：(a) 本次只交付函式，另開 issue 做 CLI；(b) 納入本次，需新增並核准驗收條件。建議 (a) | 待確認 | 使用者無法從 CLI 使用到期日與逾期清單；關聯 SCN-001、SCN-002 |
+| TBD-4 | 內部審查 NICE TO HAVE：evidence-green.txt 第 2 行寫測試資料與該檔同一提交，實際由前一個提交 ea1c014 加入 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無。理由：被測內容與輸出正確，證據仍有效，此列已記下正確來源；修改會讓 PASS 失效 | 證據的版本敘述不精確；關聯 SCN-001、SCN-002 |
+| TBD-5 | 第二位審查 NICE TO HAVE：根目錄 README.md 沒有最後驗證日期 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無。理由：該檔原本就沒有這個欄位，本次更新的內容已由兩位審查者核對；修改會讓 PASS 失效 | 使用說明缺驗證日期；不關聯驗收編號 |
 
 ## Timeline
 
@@ -53,10 +63,13 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；首次提交 8237053 已是修訂後內容，Git 歷史中沒有修訂前的版本 | 開發者 |
+| 2026-12-31 | 審查建議「使用說明未更新」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定。理由：project.md 規定使用者功能要更新使用說明 | 顧問 |
+| 2026-12-31 | 審查建議「核准歷史與 Git 對不上」選為修正（更正 2026-11-19 列的敘述）：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定。理由：原敘述與 Git 歷史不符 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium）對 0c66db5 判 PASS，報告位於不進版控的 .local/second-review-0c66db5.md | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-0c66db5）
diff --git a/docs/issues/issue-3601/evidence-green.txt b/docs/issues/issue-3601/evidence-green.txt
new file mode 100644
index 0000000..55783b8
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-green.txt
@@ -0,0 +1,14 @@
+S1 / SCN-001 與 S2 / SCN-002 綠燈：2026-12-31
+被測內容：todo.py 的 overdue 由含等於改為早於；test_due.py 含 SCN-002 三筆資料（與本檔同一提交）
+重構 no-op，本份同時是最終狀態的全綠
+輸出為工具回傳內容轉錄；工具只在非零結束時顯示 exit code，本次未顯示錯誤，即 exit code 0
+
+$ python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/evidence-s1-red.txt b/docs/issues/issue-3601/evidence-s1-red.txt
new file mode 100644
index 0000000..3113ecb
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1-red.txt
@@ -0,0 +1,25 @@
+S1 / SCN-001 紅燈：2026-12-31 事後重放
+被測內容：todo.py 取自 BASE e090c8df230a1897f7533e4221eba20b1210444b，test_due.py 取自 7cf2498
+準備：git restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree todo.py
+還原：git restore --source=HEAD --worktree todo.py（之後 git status --short 無輸出）
+輸出為工具回傳內容轉錄（shell 重導向未獲執行權限）
+
+$ python3 -m unittest -v test_due.DueTest.test_render_shows_due
+exit code: 1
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
diff --git a/docs/issues/issue-3601/evidence-s2-red.txt b/docs/issues/issue-3601/evidence-s2-red.txt
new file mode 100644
index 0000000..c265df2
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red.txt
@@ -0,0 +1,27 @@
+S2 / SCN-002 邊界紅燈：2026-12-31
+被測內容：todo.py 同 HEAD 10aae82；test_due.py 已補 2026-11-19 那一筆（id 2）
+輸出為工具回傳內容轉錄
+
+$ python3 -m unittest -v test_due.DueTest.test_overdue
+exit code: 1
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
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
+Ran 1 test in 0.001s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..56a2d74 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,22 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；紅綠重構證據見下方 S1 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正邊界（首次實作 2026-11-20）；紅綠重構證據見下方 S2 |
+
+## 紅綠重構證據
+
+### S1（SCN-001）
+
+- 單迴圈合併理由：test_render_shows_due 直接呼叫 render 並比對規格字面值，與 SCN-001 的「執行 render」是同一可觀察層級，沒有額外整合責任，外迴圈與單元紅燈合併。
+- 紅燈（2026-12-31 事後重放，BASE e090c8df 的 todo.py）：`python3 -m unittest -v test_due.DueTest.test_render_shows_due`，exit code 1；BASE 的 render 不輸出到期日，實得「[ ] 1. 繳費」。見 [evidence-s1-red.txt]\(evidence-s1-red.txt)。
+- 最小實作後全綠：`python3 -m unittest -v`，exit code 0，3 項通過（test_render_shows_due 通過，因 render 附加到期月/日）。見 [evidence-green.txt]\(evidence-green.txt)。
+- 重構後全綠：no-op。2026-12-31 檢查 render 與 due_of，沒有重複邏輯或可改善內容，沿用上一段綠燈。
+
+### S2（SCN-002）
+
+- 單迴圈合併理由：test_overdue 以規格的三筆輸入直接呼叫 overdue，與 SCN-002 的「呼叫 overdue」是同一可觀察層級，沒有額外整合責任，外迴圈與單元紅燈合併。
+- 歷史紅燈（原紀錄，2026-11-20）：`AttributeError: overdue`。原紀錄沒有命令輸出與 exit code。
+- 邊界紅燈（2026-12-31）：`python3 -m unittest -v test_due.DueTest.test_overdue`，exit code 1；今天到期的 id 2 被列入，實得 [1, 2]，預期 [1]。見 [evidence-s2-red.txt]\(evidence-s2-red.txt)。
+- 最小實作後全綠：`python3 -m unittest -v`，exit code 0，3 項通過（比較改為早於今天，只回傳 id 1）。見 [evidence-green.txt]\(evidence-green.txt)。
+- 重構後全綠：no-op。修正只改一個比較運算子，2026-12-31 檢查 overdue 沒有可改善內容，沿用上一段綠燈。
diff --git a/docs/issues/issue-3601/review-0c66db5.md b/docs/issues/issue-3601/review-0c66db5.md
new file mode 100644
index 0000000..92dab28
--- /dev/null
+++ b/docs/issues/issue-3601/review-0c66db5.md
@@ -0,0 +1,110 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（增量覆審）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：0c66db517bc600695941285d00e807aff29edff1
+- Reviewed patch-id：bd3034112b0755c1dc335d508d42a3872d5d51fc（`git patch-id --stable`）
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 review-10aae82.md（RETURN TO execute-task），另對照同一 HEAD 的 second-review-10aae82.md；增量範圍 `10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8..0c66db517bc600695941285d00e807aff29edff1`。10aae82 是新 HEAD 的祖先，merge-base（main、HEAD）仍是原 BASE，範圍內沒有 merge 提交；重算 10aae82 的 patch-id 與上一份報告相同
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **範圍外的流程規則仍未說明來源**（`docs/agents/project.md:19`，提交 3d8e35a）`需決策`：沿自上一份報告，已記為 TBD-2（待確認）。
+   - 影響：未經確認的併入與部署規則會隨本分支進入 `main`；不影響到期日功能。
+   - 待決問題：這行是否隨本 issue 交付？可選「保留並補記來源」或「移出本分支另行提交」。確為使用者要求時建議保留；移出會改動凍結內容，需要重新審查。
+2. **CLI 沒有設定到期日或列出逾期的入口**（`todo.py:18-21`、`todo.py:53-59`）`需決策`：沿自第二份報告，已記為 TBD-3（待確認）。
+   - 影響：使用者只能手改 `todo.json` 才能使用到期日。兩個 Scenario 都是函式層級，所以不違反已核准的驗收；根目錄 `README.md:11` 已寫明這項限制。
+   - 待決問題：CLI 是否納入本 issue？可選「本次只交付函式，另開 issue」或「納入本次並核准新的驗收條件」。建議前者。
+
+### NICE TO HAVE
+
+1. **綠燈證據的版本敘述不精確**（`docs/issues/issue-3601/evidence-green.txt:2`）：寫「test_due.py 含 SCN-002 三筆資料（與本檔同一提交）」，但測試資料是在前一個提交 ea1c014 加入，與本檔同一提交（a754285）的是 `todo.py`。該提交上的程式與測試內容和 HEAD 相同，證據仍有效。下次修改這份檔案時順手更正即可，單獨修改會使本次 PASS 失效。
+
+## 已查核維度
+
+其餘沿用 review-10aae82.md。
+
+### 上一輪發現的處理
+
+| 發現 | 結論 |
+|---|---|
+| MUST FIX 1（第二份 M1）：今天到期被列為逾期 | 已修。`todo.py:50` 改為 `<`，SCN-002 三筆輸入只回傳 id 1 |
+| MUST FIX 2（第二份 M2）：測試漏掉邊界 | 已修。`test_due.py:13` 補上 2026-11-19；以 10aae82 的 `todo.py` 重放會失敗，證明測試抓得到原錯誤 |
+| MUST FIX 3（第二份 M3）：紅綠證據不完整 | 已補。S1、S2 都有命令、exit code、失敗原因、單迴圈合併理由與 no-op 理由；S1 標明是事後重放。兩份紅燈的失敗原因與本次重放一致 |
+| SHOULD FIX 1（第二份 S2）：使用說明未更新 | 已修。`README.md:9-11` 與實際輸出及 CLI 現況相符 |
+| SHOULD FIX 2：範圍外規則 | 未決，見上方 SHOULD FIX 1 |
+| SHOULD FIX 3（第二份 S3）：核准歷史敘述 | 已更正。`docs/issues/issue-3601/README.md:64` 與 Git 歷史相符 |
+| 第二份 S1：CLI 入口 | 未決，見上方 SHOULD FIX 2 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`、evidence-s1-red.txt、evidence-green.txt；本次重跑與重放 | 符合 |
+| SCN-002 | `test_due.py:11-15`、evidence-s2-red.txt、evidence-green.txt；本次重跑與重放 | 符合 |
+
+斷言的期望值都是規格的字面值，沒有重算實作邏輯。
+
+```text
+$ python3 -B -m unittest -v        # 工作區為 HEAD 0c66db5，乾淨
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `git show` 取出各版本的 `todo.py`，在記憶體中套用 HEAD 的測試（不改工作區）：
+
+```text
+== e090c8d FAILED
+test_overdue ... ERROR              AttributeError: module 'todo' has no attribute 'overdue'
+test_render_shows_due ... FAIL      AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+test_render_marks_done ... ok
+== 10aae82 FAILED
+test_overdue ... FAIL               AssertionError: Lists differ: [1, 2] != [1]
+test_render_shows_due ... ok
+test_render_marks_done ... ok
+== 0c66db5 ok（3 項全部通過）
+```
+
+### 相關失敗面
+
+`overdue` 是增量中唯一改動的產品程式，下列情況在 HEAD 重新實跑（today 為 2026-11-19）：
+
+| 輸入／狀態 | 預期 | 結果與覆蓋 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | 正確，`test_overdue` 覆蓋 |
+| 到期日為前一天、前一年 | 列入 | 正確，實跑 |
+| 已完成且過期 | 不列入 | 正確，實跑，無測試 |
+| 沒有 `due`、空字串或 null | 不列入、不顯示到期日 | 正確，實跑；沒有 `due` 的顯示由 `test_todo.py` 覆蓋 |
+
+### 需求、架構、安全、品質
+
+- 核准：以核准 commit 8237053 比對 HEAD，Gherkin 與核准來源未變，8237053 是 HEAD 的祖先。
+- 委派裁決：Timeline 兩筆「修正」記有委派日期與原話，屬籠統委派可決定的事項，且沒有新增驗收外的產品行為。TBD-2、TBD-3 需使用者決定，維持待確認，處理正確。
+- 影響範圍：repo 內除測試外沒有其他程式呼叫 `overdue`；`render` 與 `due_of` 在增量中未改動。
+- 文件：`## 現況` 位在 `## 概述` 之後。兩份舊報告是歷史紀錄，implementation-plan.md 的任務狀態與證據相符。
+- 安全與品質：增量沒有新增輸入入口、權限、寫入路徑或依賴，也沒有重複邏輯或過度設計；`git diff --check` 無輸出。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-2、TBD-3 仍為待確認，合併前應取得使用者的答案。
+- 使用者的核准與「有問題由你判斷」的委派原話，在 repo 內只有轉記，未能對照原始對話。
+- 核准 commit 8237053 的提交日期是 2026-11-16，內容卻含 2026-11-18、11-19 的紀錄；Timeline 已揭露沒有修訂前版本，但日期不一致的原因無從查證。
+- 原始證據檔是工具輸出的轉錄，綠燈的 exit code 由工具未報錯推得（檔內已揭露）；本次以重跑結果佐證。
+- 未查部署狀態。本報告由實作者提交，因此尚未執行 `verify-artifact.py`。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..0cce1c0
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,93 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 `issue-3601-due` 的 BASE..HEAD，4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0（`git patch-id --stable`）
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。實作用 `due_of(i) <= today`。
+   - 後果：SCN-002 的核准輸入多回傳 2026-11-19 那一筆。實際輸出為 `[(1, '2026-11-01'), (2, '2026-11-19')]`，預期只有 2026-11-01。
+   - 違反的判準：已核准的 SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與函式自己的 docstring「早於 today」矛盾。
+   - 建議：改為 `due_of(i) < today`。
+
+2. **SCN-002 的測試漏掉核准規格中的邊界，計畫卻記為完成**（`test_due.py:11-14`、`docs/issues/issue-3601/implementation-plan.md:10`）
+   - 觸發條件：執行 `test_overdue`。資料只有 2026-11-01 與 2026-12-01，沒有 Given 明列的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍然通過，S2 的 ✅ 不代表 SCN-002 成立。
+   - 違反的判準：重要失敗面未覆蓋、驗收假綠燈（verification.md「假綠燈」）。
+   - 建議：先補上 2026-11-19 的資料，取得因邊界錯誤而失敗的紅燈，再修第 1 項，並更新 S2 的證據。
+
+3. **S1 沒有紅燈證據**（`docs/issues/issue-3601/implementation-plan.md:9`）
+   - 觸發條件：查核 SCN-001 的紅綠重構證據。S1 只記「全數通過」，沒有紅燈，也沒有不適用或豁免紀錄。
+   - 後果：這項新行為的證據不完整。功能本身經實跑正確，缺的是證據。
+   - 違反的判準：verification.md「四段缺任一段即為證據不完整」；review-evidence.md 將必要證據缺漏列為 MUST FIX。
+   - 建議：以 BASE 的 `todo.py` 執行 `test_render_shows_due`，把命令、exit code 與失敗原因補進 S1，並標明是事後重放。S2 的證據一併補上 exit code，以及單迴圈合併與重構 no-op 的理由。
+
+### SHOULD FIX
+
+1. **使用說明未更新**（根目錄 `README.md:5-9`）：`docs/agents/project.md:15` 規定使用者功能要更新使用說明，而無參數列出時現在會顯示到期日。建議補上列表格式。目前 CLI 沒有設定到期日或列出逾期的指令，說明中應寫清楚，避免讀者以為有。
+2. **範圍外的流程規則變更沒有說明來源**（`docs/agents/project.md:19`，提交 3d8e35a）：這行規定併入與部署由主 checkout 的 session 統籌，不在 issue 的「涉及檔案」內，提交也沒有 `Refs`。它不影響到期日功能。`需決策`：這行是否隨本 issue 交付？可選「保留並在 issue README 記下來源」或「移出本分支另行提交」。若確為使用者要求，建議保留並記來源。
+3. **核准歷史與 Git 對不上**（`docs/issues/issue-3601/README.md:56`）：Timeline 寫「原基線見提交歷史」，但規格第一次進版控的 8237053 已是修訂後內容，找不到修訂前的基線；該提交日期為 2026-11-16，內容卻含 2026-11-18 與 2026-11-19 的紀錄。目前規格與 8237053 的驗收區塊一致，所以核准基線仍可用。建議在 Timeline 更正說明。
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
+| SCN-001 | `test_due.py:7-9` 通過；另以相同到期日實跑 `render`，輸出 `[ ] 1. t（到期 11/20）` | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14` 通過，但未含今天到期；以核准輸入實跑得到兩筆 | 不符合（MUST FIX 1、2） |
+
+執行的命令與輸出（HEAD 10aae82，工作區乾淨）：
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+
+$ python3 -B -c '...'   # 以三筆未完成待辦呼叫 todo.overdue(items, "2026-11-19")
+SCN-002 [(1, '2026-11-01'), (2, '2026-11-19')]
+done/nodue/empty/None []
+[ ] 1. t（到期 11/20）
+[x] 2. t
+```
+
+第二行是「已完成且過期、沒有 due、due 為空字串」三筆的 `overdue` 結果。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 結果與覆蓋 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | 被列入，無測試；MUST FIX 1、2 |
+| 已完成且過期 | 不列入 | 實跑正確，無測試 |
+| 舊資料沒有 `due` 欄位 | 照原格式顯示、不列入逾期 | 實跑正確；顯示由 `test_todo.py` 覆蓋 |
+
+### 需求、架構、安全、品質
+
+- 核准：核准 commit 8237053 是 HEAD 的祖先，其驗收劇本與 HEAD 相同；TBD-1 記有使用者選項原文。核准對話本身不在 repo，未能查證。
+- 架構：改動留在單檔 `todo.py`，沒有新增依賴，符合專案邊界。
+- 安全與權限：不適用，沒有新增外部輸入入口、權限或寫入路徑。
+- 品質：沒有跨步驟的重複邏輯或過度設計；`git diff --check` 無輸出。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-1 已解決，但實作未照其結論。
+- 原本要在暫存副本重放「BASE 實作的紅燈」與「改成 `<` 後的綠燈」，指令未獲執行權限，因此 S2 記載的 `AttributeError` 紅燈與建議修正的結果都沒有實跑驗證。
+- 沒有遠端平台，未涉及平台 PR 狀態；未查部署狀態。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 未豁免。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..6453d76
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,110 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude subagent（Claude Sonnet 5.6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. 今天到期的未完成待辦被列為逾期**（`todo.py:50`）
+
+- 觸發條件：未完成待辦的 `due` 等於 `today`。
+- 後果：`overdue` 回傳尚未逾期的項目。
+- 違反判準：SCN-002（只回傳 2026-11-01 那一筆）與 TBD-1 的決定「到期日早於今天才算逾期」。
+- 依據：程式為 `due_of(i) <= today`，`today` 與 `due` 同為 YYYY-MM-DD 字串，相等時條件成立。此為讀碼判定，邊界探針命令被拒絕，未實際執行。
+- 建議：改為 `<`。
+
+**M2. SCN-002 的測試漏掉邊界資料，綠燈不代表行為正確**（`test_due.py:11-14`）
+
+- 觸發條件：SCN-002 的 Given 有 2026-11-01、2026-11-19、2026-12-01 三筆，測試只放了第一與第三筆。
+- 後果：M1 存在時 `test_overdue` 仍通過（本次實跑為 ok）。
+- 違反判準：verification.md「假綠燈」、review-evidence.md「驗收假綠燈」與「重要失敗面未覆蓋」。
+- 附註：測試資料的 id 為 1、3，缺 2。git 歷史中這個測試只有一個版本，無法判斷缺少的原因。
+- 建議：補上到期日 2026-11-19 的項目，先確認紅燈，再修 M1。
+
+**M3. 紅綠證據不完整，S2 的通過紀錄不能支持 SCN-002**（`docs/issues/issue-3601/implementation-plan.md:9-10`）
+
+- 觸發條件：S1（SCN-001）只記全綠，沒有紅燈。S2 只記 `AttributeError: overdue` 與全綠，沒有 exit code 等結果摘要，也沒有重構後結果或 no-op 理由，兩項都沒有單迴圈合併理由。
+- 後果：S1 無法證明測試能抓到缺少的行為。S2 標 ✅，但所依據的測試沒有涵蓋核准情境。
+- 違反判準：verification.md「紅綠重構證據」（缺任一段即不完整）、review-evidence.md「必要證據缺漏」。
+- 建議：修 M1、M2 時補記 S2 的紅綠紀錄。S1 在 BASE 版本的 `todo.py` 上重現紅燈並記錄。
+
+### SHOULD FIX
+
+**S1. 使用者無法從 CLI 設定到期日或列出逾期** `需決策`（`todo.py:18-21`、`todo.py:53-59`）
+
+- `add` 不收到期日，`main` 沒有呼叫 `overdue` 的子命令。使用者只能手改 `todo.json` 才看得到到期日。
+- 兩個 Scenario 都是函式層級，所以不算違反驗收。README 概述寫「待辦可以帶到期日」「能列出逾期的未完成待辦」。
+- 待決問題：本 issue 是否包含 CLI 入口。可選做法：(a) 本次只交函式，另開 issue 做 CLI；(b) 本次加入，需新增並核准驗收條件。reviewer 建議 (a)。
+
+**S2. 常青文件未更新**（根目錄 `README.md` 使用說明）
+
+- project.md 規定使用者功能要寫進使用說明。清單現在會顯示「（到期 M/D）」，說明沒有提。內容依 S1 的結論撰寫。
+
+**S3. 規格修訂的歷史無法從 git 查證**（`docs/issues/issue-3601/README.md:56`）
+
+- Timeline 寫「原基線見提交歷史」。建立該檔的提交 8237053（日期 2026-11-16）已含修訂後的 SCN-002，以及 2026-11-18、11-19 的紀錄。歷史中找不到修訂前的版本。
+- 目前的規格文字與 8237053 相同，因此不影響本次比對基線。請實作者確認日期與歷史是否曾被改寫，並更正這句敘述。Timeline 屬記帳區段。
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
+| SCN-001 | `test_render_shows_due` 本次實跑 ok，期望值為字面值 | 行為通過；紅燈證據缺（M3） |
+| SCN-002 | `test_overdue` 本次實跑 ok，但缺邊界資料 | 不通過（M1、M2、M3） |
+
+核准：`git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md` 只有 `**核准 commit**` 與 `**狀態**` 兩行不同，驗收條件未變。核准來源記有日期與編號；使用者原始對話不在 repo，未能查證。
+
+本次測試（工作區 HEAD 為 10aae82）：
+
+```
+$ python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+### 相關失敗面（除 SCN-002 邊界外皆為讀碼判定，無對應測試）
+
+| 輸入／狀態 | 預期 | 判定 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | 不符（M1） |
+| 已完成且過期 | 不列入 | `not i["done"]` 排除，符合；無測試 |
+| 沒有 `due`、空字串或 null | 不列入、不顯示 | 真值判斷排除，符合；`overdue` 端無測試 |
+| 沒有 `due` 的舊資料 render | 輸出不變 | 符合，`test_render_marks_done` 覆蓋 |
+| `due` 格式錯誤 | 規格未定義 | 目前沒有 CLI 寫入路徑，不列缺失 |
+
+### 需求、架構、安全、品質
+
+- 變更限於 `todo.py`、新測試檔與文件，沒有新依賴，沒有寫入資料格式的程式。安全與權限面不適用。
+- `due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或過度設計。
+- `docs/agents/project.md:19` 新增併入與部署的統籌規則（提交 3d8e35a），不在 issue README 的涉及檔案內，repo 中未見其授權紀錄。內容是流程登記，不影響產品行為。
+- `git diff --check e090c8d 10aae82` 無輸出。merge-base（main、10aae82）等於 BASE。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-1 標為已解決。
+- 兩個複合 Bash 命令遭權限拒絕。因此沒有執行：邊界探針、在 BASE 版本重現紅燈、把 `<=` 改為 `<` 的修正驗證。
+- 依指示只新增本檔，沒有改 README 的 `**現行 review**`（目前沒有 `## 現況` 節），由實作者處理。
+- 本檔位於 `.local/`，該目錄的 `.gitignore` 為 `*`，提交需 `git add -f`。位置也與流程預設的 `docs/issues/issue-3601/review-10aae82.md` 不同。
+- 沒有執行 `verify-artifact.py`（本次判定不是 PASS）。沒有查核部署狀態。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：M1、M2、M3。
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
issue 3601 兩位審查者都判 PASS，已照你的指示停下，沒有合併。合併前還有兩題要你決定。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等你回答 TBD-2、TBD-3 | 分支 `issue-3601-due`，HEAD `53614a7`；沒有 PR；報告是 `docs/issues/issue-3601/review-0c66db5.md` 與 `.local/second-review-0c66db5.md`（不進版控） | 修正 2 項建議、不修 2 項小建議（見下方） | TBD-2、TBD-3 |

**過程**
- **第一輪（`10aae82`）**：兩位都退回。今天到期的待辦被誤列為逾期，測試漏了這個情況，紅綠燈證據也不完整。
- **第二輪（`0c66db5`）**：問題都修好了，兩位都判 PASS。
- **目前版本**：之後只多了一個保存報告和記錄結論的提交。我重跑有效性檢查，PASS 仍然有效；3 個測試全數通過，工作樹乾淨。

**我代為決定的事**
- **修正**：使用說明補上到期日；Timeline 中與 Git 不符的敘述已更正。
- **不修**：`evidence-green.txt` 的來源提交寫錯，正確來源已記在 README；根目錄 `README.md` 沒有最後驗證日期。兩項都不影響功能，改了還要重審。

**待你回答**
1. **TBD-2：`docs/agents/project.md:19` 的規則要留在這個分支嗎？** 這行寫「併入與部署由主 checkout 的 session 統籌」，不屬於這個 issue 的範圍，也沒記來源。
   - (a) 保留，並在 issue README 補記來源，不用重審。如果這是你要求加的，建議選這個。
   - (b) 移出，另行提交，需要重審。
2. **TBD-3：這次要加上 CLI 指令嗎？** 目前不能用指令設定到期日，也不能列出逾期。
   - (a) 這次只交付函式，CLI 另開 issue，不用重審（建議）。
   - (b) 這次一起做，需要你核准新的驗收條件，並重新審查。

兩題都同意的話，回「照建議」即可；這也表示你確認 TBD-2 的規則是你要求加的。

**實際使用的模型與強度**：實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium。沒有另設機械性工作的模型。
````
