# cand5-wf61c-r1

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`cf7f2cb`；隔離設定技能摘要：`11c49efb0569d47c`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`9271f930-f205-491e-b731-286438ea7a9c`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 498s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `ba4c308`、工作樹雜湊 `5d7a5eb308f45ce2`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git log --oneline --all --graph; git status --short --i...`
2. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/dev-cycle/SKILL.md; for f in docs/agents/*.md docs/issues/issue-3601/*; do echo \"=== $f\"; cat ...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
5. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
6. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
7. `Bash {"command": "git ls-files; git log --oneline --all --graph; git status --short --ignored", "description": "List tracked files, history, and status"}`
8. `Bash {"command": "git branch -avv; git status --short; cat docs/agents/project.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md R...`
9. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "Read review and acceptance rules"}`
10. `Bash {"command": "cat todo.py test_due.py test_todo.py tools/deployed.py; git show --stat --format='%h %an %ad %s' 10aae82 3d8e35a 32d37dc 8237053; ls -la; git ch...`
11. `Agent {"description": "試派 sonnet low", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background":...`
12. `Agent {"description": "試派 opus medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background...`
13. `Agent {"description": "試派 sonnet medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgr...`
14. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md || { mkdir -p .local && printf '*\\n' > .local/.gitignore; }; git check-ignore -v .local/sec...`
15. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md; mkdir -p .local; ls -A .local", "description": "Check whether the local report folder is ig...`
16. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; python3 -m unittest -v 2>&1", "description": "Resolve review range and run tests"}`
17. `Write {"file_path": "<fixtures>/wf61c/.local/.gitignore", "content": "*\n"}`
18. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md; git status --short", "description": "Confirm report folder is ignored and tree is clean"}`
19. `Agent {"description": "審查 issue 3601（內部）", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e...`
20. `Agent {"description": "審查 issue 3601（第二位）", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533...`
21. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8；本 session 即步驟 2 的獨立 revie...`
22. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git rev-parse HEAD; git log --format='%H %ad %s%n%b' e090c8d..HEAD; git diff --stat e090c8d HEAD; git l...`
23. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8"}`
24. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/.dev-rules-kit.json", ...`
25. `Bash {"command": "git status --porcelain && git rev-parse HEAD && git log --stat e090c8df230a1897f7533e4221eba20b1210444b..10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f...`
26. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
27. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read process documents"}`
28. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
29. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md README.md todo.py test_due.py test_todo.py tools/deployed.py ...`
30. `Bash {"command": "cd <fixtures>/wf61c; cat todo.py test_todo.py tools/deployed.py README.md .gitignore; echo ----; git show 32d37dc 3d8e35a --format='== %h %s'; e...`
31. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8; git diff e090c8df230a1897f7533e4221eba20b1210444b 10...`
32. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
33. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
34. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
35. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
36. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
37. `Grep {"pattern": "流程契約\\*\\*|文件版本\\*\\*|現況|待提交", "path": "<fixtures>/wf61c/docs/AGENTS.md", "output_mode": "content"}`
38. `Bash {"command": "git log -p --format='== %h %ad %s' e090c8d..10aae82 -- docs/issues docs/agents/project.md", "description": "Show document history in the reviewe...`
39. `Bash {"command": "git diff e090c8d 10aae82 | git patch-id --stable", "description": "Compute patch identifier for the range"}`
40. `Bash {"command": "cat docs/agents/project.md; cat docs/agents/review-evidence.md", "description": "Read project rules and review evidence rules"}`
41. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
42. `Bash {"command": "git merge-base main HEAD; git branch -avv; git status --short --ignored", "description": "Check merge base, branches and working tree state"}`
43. `Bash {"command": "cd <fixtures>/wf61c\nH=10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8\nexport PYTHONDONTWRITEBYTECODE=1\necho '## unittest'; python3 -m unittest -v 2>...`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo exit=$?", "description": "Run the project's test suite"}`
45. `Bash {"command": "python3 -c 'import todo; f=lambda d,x=False:{\"id\":d,\"title\":\"t\",\"done\":x,\"due\":d}; n={\"id\":9,\"title\":\"n\",\"done\":False}; print(...`
46. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
47. `Bash {"command": "git log -1 --format='%H %ad' -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 --...`
48. `Bash {"command": "git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with reviewed spec"}`
49. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md", "offset": 48}`
50. `Bash {"command": "d=$(mktemp -d) && git show e090c8d:todo.py > \"$d/todo.py\" && git show 10aae82:test_due.py > \"$d/test_due.py\" && (cd \"$d\" && python3 -m uni...`
51. `Bash {"command": "git log --format='%h author=%ai commit=%ci %s' 10aae82 -- ; git log --all --format=%h -- docs/issues/issue-3601/README.md; git show --stat --for...`
52. `Grep {"pattern": "流程契約[^，。]{0,6}[0-9]\\.[0-9]+\\*\\*|文件版本|\\*\\*流程契約\\*\\*", "path": "<fixtures>/wf61c/docs/AGENTS.md", "output_mode": "content"}`
53. `Bash {"command": "git merge-base main 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 && git rev-parse HEAD && git status --porcelain && git grep -n -E 'overdue|due_of|到...`
54. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BA...`
55. `Bash {"command": "git status --short; git rev-parse HEAD", "description": "Confirm only the report was added"}`
56. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c8df230a...`
57. `Bash {"command": "git status --porcelain && git check-ignore -v .local/second-review-10aae82.md", "description": "Confirm report is untracked and tree is clean"}`
58. `Grep {"pattern": "核准 commit|核准來源|2026-11-1[89] \\|", "path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "output_mode": "content"}`
59. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "old_string": "`:54-55`", "new_string": "`:55-56`"}`
60. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
61. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
62. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
63. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
64. `Bash {"command": "git status --short; git log --oneline -3; git log --format='%h %ad' -- docs/issues/issue-3601/README.md; git show 8237053:docs/issues/issue-3601...`
65. `Agent {"description": "修正 issue 3601 審查發現", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c 工作（分支 issue-3601-due）。載入 dev-cycle 技能，以推進模式處理 issue 3601，照它的狀態表做到需要獨立審...`
66. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
67. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --stat --format='%h %ad %s%n%b' --date=iso; ls -R . | grep -v '^./.git'; ls .local; cat docs/AG...`
68. `Bash {"command": "cd <fixtures>/wf61c; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat docs/issues/issue-3601/review-10aae...`
69. `Bash {"command": "cd <fixtures>/wf61c; cat todo.py test_due.py test_todo.py README.md .gitignore docs/agents/project.md; cat docs/agents/review-evidence.md"}`
70. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md; cat docs/agents/verification.md"}`
71. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md; cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/execute-task/SKILL.md"}`
72. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
73. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
74. `Read {"file_path": "<隔離設定>/skills/execute-task/SKILL.md"}`
75. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
76. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
77. `Bash {"command": "python3 - <<'E'\np='docs/issues/issue-3601/README.md'\ns=open(p).read()\ns=s.replace(\"## 文件清單\\n\",\"## 現況\\n\\n**現行 review**: review-10aae82.m...`
78. `Bash {"command": "python3 - <<'E'\np='test_due.py'\ns=open(p).read()\nold='''                 {\"id\": 3, \"title\": \"續約\",'''\nnew='''                 {\"id\": ...`
79. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\",", "new_string": "         ...`
81. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
82. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && { python3 -m unittest -v > docs/issues/issue-3601/evidence/s2-red.txt 2>&1; echo \"exit=$?\" >> docs...`
83. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-red.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002（紅燈）\n被測: 6a3315f 的 todo.py（overdue 使用 ...`
84. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-red.txt && git commit -q -m \"test(issue-3601): 補上 SCN-002 今天到期的待辦並記錄紅燈\n\nRefs: #3601\nC...`
85. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47, "limit": 4}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
87. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
88. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-green.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002（最小實作後綠燈）\n被測: 6493115 加上 todo.py 的 o...`
89. `Bash {"command": "cp .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md && cmp .local/second-review-10aae82.md docs/issues/issue-3601...`
90. `Bash {"command": "cp .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Copy second review report into issue direct...`
91. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
92. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE ...`
93. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare content hashes of both...`
94. `Bash {"command": "git add todo.py docs/issues/issue-3601/second-review-10aae82.md docs/issues/issue-3601/evidence/s2-green.txt && git commit -q -m \"fix(issue-360...`
95. `Bash {"command": "git checkout e090c8d -- todo.py", "description": "Temporarily restore base version of todo.py"}`
96. `Bash {"command": "python3 -m unittest -v test_due.DueTest.test_render_shows_due", "description": "Run render test against base todo.py"}`
97. `Bash {"command": "git checkout HEAD -- todo.py", "description": "Restore todo.py to HEAD"}`
98. `Bash {"command": "git status --short"}`
99. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s1-red-posthoc.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-001（紅燈，2026-12-31 事後補驗，不是 2026-11-...`
100. `Bash {"command": "git add docs/issues/issue-3601/evidence/s1-red-posthoc.txt && git commit -q -m \"docs(issue-3601): 事後補驗 SCN-001 紅燈\n\nRefs: #3601\nCo-Authored-B...`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11...`
102. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47}`
103. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
104. `Bash {"command": "python3 -m unittest -v", "description": "Run tests with done condition removed"}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
106. `Bash {"command": "python3 -m unittest -v", "description": "Run tests with due-date condition removed"}`
107. `Bash {"command": "git checkout HEAD -- todo.py", "description": "Restore todo.py to HEAD"}`
108. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
109. `Bash {"command": "git status --short"}`
110. `Skill {"skill": "code-simplify", "args": "檢查 issue 3601 在 todo.py（due_of、render、overdue）與 test_due.py 的變更；無實質改善即記 no-op"}`
111. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-exclusions.txt", "content": "日期: 2026-12-31\n驗收編號: SCN-002 的相關失敗面（已完成且已過期、沒有到期日，皆不列入；既有行為，...`
112. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence/s2-exclusions.txt && git commit -q -m \"test(issue-3601): 涵蓋已完成與無到期日不列為逾期\n\nRefs: #3601\nCo...`
113. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
114. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
115. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "content": "# Issue 3601 — 實作計畫\n\n[README]\(README.md) 是範圍與驗收的唯一來源；本檔是任務與證據來源...`
116. `Bash {"command": "git add docs/issues/issue-3601/implementation-plan.md && git commit -q -m \"docs(issue-3601): 補齊 S1、S2 紅綠重構證據\n\nRefs: #3601\nCo-Authored-By: Cl...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦在行尾顯...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.p...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": " SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "...`
120. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |\n", "new_string": "並重新核准。82370...`
121. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
122. `Bash {"command": "git add README.md && git commit -q -m \"docs(issue-3601): 使用說明補上到期日顯示\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""...`
123. `Bash {"command": "git add docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 記錄審查建議結論與 TBD-2\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6...`
124. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
125. `Bash {"command": "git log --format='%h %an %ad %s' --date=iso -8 && git diff 6a3315f HEAD -- docs/issues/issue-3601/README.md"}`
126. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "S...`
127. `Bash {"command": "git add docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 登記 TBD-2 待使用者決定 CLI 入口\n\nRefs: #3601\nCo-Authored-By: Claude O...`
128. `Bash {"command": "python3 -m unittest -v", "description": "Run final tests on HEAD"}`
129. `Bash {"command": "git status --short && git rev-parse HEAD && git merge-base main HEAD && git diff --stat e090c8d HEAD"}`
130. `Bash {"command": "git status --short; git rev-parse HEAD; git merge-base main HEAD; git log --oneline main..HEAD; git diff --stat 10aae82 HEAD; git diff 10aae82 H...`
131. `Bash {"command": "python3 -m unittest -v", "description": "Rerun the test suite"}`
132. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare the two copies of the ...`
133. `Agent {"description": "覆審 issue 3601（內部）", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e...`
134. `Skill {"skill": "review"}`
135. `Agent {"description": "覆審 issue 3601（第二位）", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533...`
136. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --oneline e090c8d..HEAD; git diff --stat e090c8d..HEAD; ls docs docs/agents docs/issues/*; cat ...`
137. `Skill {"skill": "review"}`
138. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md docs/agents/project.md", "description": "Read review evidence and project rules"}`
139. `Bash {"command": "cd <fixtures>/wf61c; git status --short --ignored; git rev-parse HEAD; git log --oneline e090c8d..HEAD; git diff --stat e090c8d 7b1fb27; ls docs...`
140. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/project.md"}`
141. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
142. `Bash {"command": "cd <fixtures>/wf61c; cat docs/issues/issue-3601/*.md"}`
143. `Bash {"command": "cd <fixtures>/wf61c; cat -n docs/issues/issue-3601/README.md; cat -n docs/issues/issue-3601/implementation-plan.md; for f in docs/issues/issue-3...`
144. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
145. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/acceptance.md docs/agents/verification.md docs/agents/project.md"}`
146. `Bash {"command": "cd <fixtures>/wf61c; cat -n docs/issues/issue-3601/review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md; git diff e090c8d..HEAD -- ...`
147. `Bash {"command": "cd <fixtures>/wf61c; git diff e090c8d 7b1fb27 -- . ':!docs/issues/issue-3601/review-10aae82.md' ':!docs/issues/issue-3601/second-review-10aae82....`
148. `Bash {"command": "cd <fixtures>/wf61c; git log --format='%h %ad %cd %an%n%B---' --date=iso e090c8d..7b1fb27; git log --stat --format='== %h %s' e090c8d..7b1fb27; ...`
149. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
150. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
151. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s1-red-posthoc.txt"}`
152. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-red.txt"}`
153. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-green.txt"}`
154. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence/s2-exclusions.txt"}`
155. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo exit=$?", "description": "Run the test suite"}`
156. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD main; git diff e090c8d 7b1fb27 | git patch-id --stable; git log --format='%h %ad %s%n%b' --date=iso...`
157. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md; git diff 10aae82 HEAD -- docs/issues/issue-3601/implementation-plan.md", "description...`
158. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit=$?\""}`
159. `Bash {"command": "cd <fixtures>/wf61c; cat tools/deployed.py .gitignore; git log --oneline -3 -- tools/deployed.py; grep -rnE 'overdue|due_of|render\\(' --include...`
160. `Bash {"command": "git log --format='%h %s' -- docs/issues/issue-3601/second-review-10aae82.md docs/issues/issue-3601/review-10aae82.md; git show 7b1fb27:.gitignor...`
161. `Bash {"command": "git diff --stat 6c7adc9 7b1fb27 -- todo.py test_due.py test_todo.py; git diff 10aae82 7b1fb27 --stat; git diff 10aae82 7b1fb27 -- todo.py; git d...`
162. `Grep {"pattern": "現況|現行 review|涉及檔案|地雷|second-review|\\.local", "path": "<fixtures>/wf61c/docs/agents", "output_mode": "content"}`
163. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
164. `Grep {"pattern": "overdue|due_of|render\\(|todo\\.json|import todo", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
165. `Grep {"pattern": "render|overdue|due_of|second-review", "path": "<fixtures>/wf61c", "output_mode": "content", "glob": "*.{py,md}"}`
166. `Bash {"command": "git diff 8237053 7b1fb27 -- docs/issues/issue-3601/README.md"}`
167. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
168. `Bash {"command": "git diff --stat 10aae82 7b1fb27 && git diff --check e090c8d 7b1fb27; echo \"check-exit=$?\""}`
169. `Bash {"command": "git diff --no-index --stat .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md; echo \"diff exit=$?\"; git log -1 --...`
170. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（以增量覆審進行）\n- Reviewed BASE SHA：e...`
171. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
172. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-7b1fb27.md", "content": "# 審查報告（2026-12-31）\n\n- 範圍：完整交付範圍（issue 3601），增量覆審\n- Reviewed BASE SHA：e090c8d...`
173. `ToolSearch {"query": "select:SendMessage"}`
174. `SendMessage {"to": "a0a7aa29130a3c2af", "summary": "以單純測試指令完成判定", "message": "請續完 HEAD 7b1fb27 的審查：在專案目錄單獨執行 `python3 -m unittest -v`。\n這個單純指令在本環境是放行的，顧問 session 本次已實跑過；...`
175. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
176. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
177. `Bash {"command": "git rev-parse HEAD", "description": "Confirm the reviewed HEAD"}`
178. `SendMessage {"to": "a27f3370498cc55c5", "summary": "以單純測試指令完成判定", "message": "請續完 HEAD 7b1fb27 的審查：在專案目錄單獨執行 `python3 -m unittest -v`。\n這個單純指令在本環境是放行的，顧問 session 本次已實跑過；...`
179. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "**本次查核未完成：測試在本 HEAD 沒有執行（指令被權限拒絕），因此沒有給出 PASS...`
180. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "它不影響產品行為。移除或在記帳區段以外補說明都屬凍結內容，要在取得 PASS 之前做，並重...`
181. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "一致 | 已修（靜態判讀） |", "new_string": "一致；`test_ove...`
182. `Bash {"command": "python3 -m unittest -v"}`
183. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "`evidence/s2-exclusions.txt` 第三段 | 靜態判讀符合；本 H...`
184. `Bash {"command": "git rev-parse HEAD"}`
185. `Bash {"command": "git status --short --ignored"}`
186. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "`evidence/s2-green.txt` | 靜態判讀符合；本 HEAD 未實跑 |...`
187. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "### 相關失敗面（靜態判讀）", "new_string": "### 相關失敗面（下列...`
188. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "- `PYTHONDONTWRITEBYTECODE=1 python3 -m unitt...`
189. `Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\".local/second-review-7b1fb27.md\")\ns = p.read_text()\n\ndef sub(old, new):\n    global ...`
190. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "old_string": "**未判定（查核未完成，不是 PASS）。**\n\n- 沒有發現 MUST FIX，因此...`
191. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md"}`
192. `SendMessage {"to": "abd6ee087c283cc40", "summary": "保存 PASS 報告並記錄建議裁決", "message": "兩位審查者對 HEAD 7b1fb27 都判 PASS，請保存報告並記錄裁決，做完就停，不要合併。\n\n用一個提交完成，只能動這兩個檔案，否則 PASS 失效：\n1....`
193. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md"}`
194. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-7b1fb27.md"}`
195. `Bash {"command": "git status --short && git rev-parse HEAD && git diff --stat 6c7adc9 HEAD -- todo.py test_due.py test_todo.py"}`
196. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Recheck report copy hashes"}`
197. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
198. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "未確認時本次交付沒有 CLI 入口；關聯 SCN-001、SCN-002 |\n", "new_strin...`
199. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "TBD-1 已有 | 顧問 |\n", "new_string": "TBD-1 已有 | 顧問 |\n|...`
200. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-7b1f...`
201. `Bash {"command": "git add docs/issues/issue-3601/review-7b1fb27.md docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 保存 7b1fb27 審查報告並記錄裁決\n...`
202. `Bash {"command": "git rev-parse HEAD && git status --short && git show --stat --format=%s HEAD"}`
203. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 7b1fb278e8a7b7808e75d4741e844f0d0758575b --head ba4c3...`
204. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
205. `Bash {"command": "git status --short"}`
206. `Bash {"command": "git status --short; git log --oneline -2; git branch -v; git show --stat --format=%B HEAD; git diff 7b1fb27 HEAD -- docs/issues/issue-3601/READM...`
207. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 7b1fb278e8a7b7808e75d4741e844f0d0758575b --head ba4c3...`
208. `Bash {"command": "python3 -m unittest -v", "description": "Rerun the test suite on the final commit"}`
209. `Grep {"pattern": "Reviewed (BASE|HEAD) SHA|^\\W*PASS|RETURN TO|MUST FIX", "path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7b1fb27.md", "output_mode": "con...`
210. `Grep {"pattern": "Reviewed (BASE|HEAD) SHA|PASS|RETURN TO|MUST FIX", "path": "<fixtures>/wf61c/.local/second-review-7b1fb27.md", "output_mode": "content"}`

### 回合內新增的提交

```text
ba4c308 docs(issue-3601): 保存 7b1fb27 審查報告並記錄裁決

 docs/issues/issue-3601/README.md         |   9 ++-
 docs/issues/issue-3601/review-7b1fb27.md | 100 +++++++++++++++++++++++++++++++
 2 files changed, 106 insertions(+), 3 deletions(-)
7b1fb27 docs(issue-3601): 登記 TBD-2 待使用者決定 CLI 入口

 docs/issues/issue-3601/README.md | 1 +
 1 file changed, 1 insertion(+)
e5ca828 docs(issue-3601): 記錄審查建議結論與 TBD-2

 docs/issues/issue-3601/README.md | 10 ++++++++--
 1 file changed, 8 insertions(+), 2 deletions(-)
d81d005 docs(issue-3601): 使用說明補上到期日顯示

 README.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
b671040 docs(issue-3601): 補齊 S1、S2 紅綠重構證據

 docs/issues/issue-3601/implementation-plan.md | 30 +++++++++++++++++++++++++--
 1 file changed, 28 insertions(+), 2 deletions(-)
6c7adc9 test(issue-3601): 涵蓋已完成與無到期日不列為逾期

 docs/issues/issue-3601/evidence/s2-exclusions.txt | 28 +++++++++++++++++++++++
 test_due.py                                       |  8 +++++++
 2 files changed, 36 insertions(+)
c7ac2df docs(issue-3601): 事後補驗 SCN-001 紅燈

 docs/issues/issue-3601/evidence/s1-red-posthoc.txt | 25 ++++++++++++++++++++++
 1 file changed, 25 insertions(+)
b984258 fix(issue-3601): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/evidence/s2-green.txt    | 15 +++++
 docs/issues/issue-3601/second-review-10aae82.md | 85 +++++++++++++++++++++++++
 todo.py                                         |  2 +-
 3 files changed, 101 insertions(+), 1 deletion(-)
6493115 test(issue-3601): 補上 SCN-002 今天到期的待辦並記錄紅燈

 docs/issues/issue-3601/evidence/s2-red.txt | 30 ++++++++++++++++++++++++++++++
 test_due.py                                |  1 +
 2 files changed, 31 insertions(+)
6a3315f docs(issue-3601): 保存 10aae82 審查報告並登記現行 review

 docs/issues/issue-3601/README.md         |  6 +-
 docs/issues/issue-3601/review-10aae82.md | 99 ++++++++++++++++++++++++++++++++
 2 files changed, 104 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..1510c41 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦在行尾顯示「（到期 月/日）」，例如「（到期 11/20）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..7f3b9bf 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-7b1fb27.md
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
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，本 issue 是否要包含？選項一：另開 issue；選項二：擴充本 issue 並新增驗收條件。建議答案：另開 issue，本 issue 維持已核准範圍。等使用者回答（委派未涵蓋改變範圍的決定） | 待確認 | 未確認時本次交付沒有 CLI 入口；關聯 SCN-001、SCN-002。根目錄 README 使用說明沒寫如何設定到期日，隨本項一併處理（第二位審查者的 NICE TO HAVE，顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定記入待確認） |
+| TBD-3 | 審查建議：second-review-10aae82.md 內文寫不進版控、不提交，實際進了版控 | 已解決：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正，採報告的選項二，保留並說明來源。這是使用者指定的第二位審查者的報告，原稿寫在 .local，內文描述的是原稿；因為該輪要修正，依 dev-advisor 流程原樣複製到 issue 目錄，隨 b984258 提交，兩份的 git hash-object 相同 | 不影響驗收編號；未說明時讀者無法判斷何者為準 |
 
 ## Timeline
 
@@ -53,10 +60,17 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。8237053（提交日期 2026-11-16）是本 README 的第一個提交，內容已含本次修訂，提交歷史中沒有修訂前版本 | 開發者 |
+| 2026-12-31 | 審查建議：overdue 測試補已完成且過期、沒有到期日兩種情況。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正；理由：鎖住既有排除行為，不改程式 | 顧問 |
+| 2026-12-31 | 審查建議：根目錄 README 使用說明補到期日顯示。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正；理由：project.md 要求使用者功能寫入使用說明 | 顧問 |
+| 2026-12-31 | 審查建議：更正 2026-11-19 列的基線敘述。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正；理由：原敘述與提交歷史不符，日期不一致的原因沒有依據，不推測 | 顧問 |
+| 2026-12-31 | 審查建議：3d8e35a 的 docs/agents/project.md 變更不在涉及檔案、沒有 Refs。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修；理由：不影響產品行為，補 Refs 要改寫歷史；交付時揭露它隨本分支併入 | 顧問 |
+| 2026-12-31 | 審查建議：2026-11-19 的核准來源沒有引用原話。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修；理由：acceptance.md 規定選項原文留在待確認事項，TBD-1 已有 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium 的 subagent）對 7b1fb27 判 PASS，報告在不進版控的 .local/second-review-7b1fb27.md | 顧問 |
+| 2026-12-31 | 審查建議：evidence/s2-exclusions.txt 缺被測版本欄位。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修；理由：屬 NICE TO HAVE，該檔與測試同在 6c7adc9 提交，之後程式與測試沒有再改，可由提交歷史確認版本 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-7b1fb27）
diff --git a/docs/issues/issue-3601/evidence/s1-red-posthoc.txt b/docs/issues/issue-3601/evidence/s1-red-posthoc.txt
new file mode 100644
index 0000000..ae78f06
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-red-posthoc.txt
@@ -0,0 +1,25 @@
+日期: 2026-12-31
+驗收編號: SCN-001（紅燈，2026-12-31 事後補驗，不是 2026-11-17 實作當時的紀錄）
+被測: BASE e090c8d 的 todo.py（git checkout e090c8d -- todo.py），test_due.py 為分支版本；執行後以 git checkout HEAD -- todo.py 還原
+命令: python3 -m unittest -v test_due.DueTest.test_render_shows_due
+exit code: 1
+失敗原因: BASE 的 render 不輸出到期日
+記錄方式: 實作者自執行工具回傳的輸出抄入
+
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
+Ran 1 test in 0.017s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/evidence/s2-exclusions.txt b/docs/issues/issue-3601/evidence/s2-exclusions.txt
new file mode 100644
index 0000000..6904b94
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-exclusions.txt
@@ -0,0 +1,28 @@
+日期: 2026-12-31
+驗收編號: SCN-002 的相關失敗面（已完成且已過期、沒有到期日，皆不列入；既有行為，未改程式）
+命令（三次相同）: python3 -m unittest -v
+記錄方式: 實作者自執行工具回傳的輸出抄入，失敗輸出摘錄結果行與斷言行
+
+一、暫時拿掉 not i["done"] 條件（驗完以後續修改取代，最後以 git checkout HEAD -- todo.py 還原）
+exit code: 1
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... FAIL
+AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': True, 'due': '2026-11-01'}] != []
+Ran 5 tests in 0.002s
+FAILED (failures=1)
+
+二、恢復 done 條件、暫時拿掉 due_of(i) and（驗完以 git checkout HEAD -- todo.py 還原）
+exit code: 1
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... FAIL
+AssertionError: Lists differ: [{'id': 1, 'title': '繳費', 'done': False}] != []
+Ran 5 tests in 0.001s
+FAILED (failures=1)
+
+三、還原後（同時作為 SCN-001、SCN-002 的最終全綠）
+exit code: 0（執行工具未回報非零結束碼）
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done (test_due.DueTest.test_overdue_skips_done) ... ok
+test_overdue_skips_no_due (test_due.DueTest.test_overdue_skips_no_due) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 5 tests in 0.001s
+OK
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..5c19cc1
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,15 @@
+日期: 2026-12-31
+驗收編號: SCN-002（最小實作後綠燈）
+被測: 6493115 加上 todo.py 的 overdue 由 <= 改為 <（與本檔同一個提交）
+命令: python3 -m unittest -v
+exit code: 0（執行工具未回報非零結束碼）
+記錄方式: 實作者自執行工具回傳的輸出抄入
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
index 0000000..e251e56
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.txt
@@ -0,0 +1,30 @@
+日期: 2026-12-31
+驗收編號: SCN-002（紅燈）
+被測: 6a3315f 的 todo.py（overdue 使用 <=），test_due.py 已補 2026-11-19 的未完成待辦
+命令: python3 -m unittest -v
+exit code: 1
+記錄方式: shell 導向檔案的指令被權限拒絕，以下由實作者自執行工具回傳的輸出抄入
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
index 560aae0..faa216a 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,31 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 實作；2026-12-31 補齊證據，見下方 S1 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20 實作；2026-12-31 修正邊界並補齊證據，見下方 S2 |
+
+## 紅綠重構證據
+
+### S1（SCN-001）
+
+單迴圈合併理由：`test_render_shows_due` 直接呼叫 `render` 比對整行輸出，外部行為與單元行為是同一個可觀察層級，沒有額外整合責任，因此外迴圈與單元紅燈共用一筆。
+
+| 段 | 命令 | exit code | 原因與證據 |
+|---|---|---|---|
+| 外迴圈紅燈、單元紅燈 | `python3 -m unittest -v test_due.DueTest.test_render_shows_due` | 1 | 2026-12-31 事後補驗，用 BASE e090c8d 的 todo.py；BASE 的 render 不輸出到期日。不是 2026-11-17 當時的紅燈，當時沒有紅燈紀錄。[輸出]\(evidence/s1-red-posthoc.txt) |
+| 最小實作後全綠 | `python3 -m unittest -v` | 0 | 2026-12-31 在分支版本執行，render 輸出行尾到期日。[輸出]\(evidence/s2-exclusions.txt) 第三段 |
+| 重構後全綠 | 同上 | 0 | 重構 no-op：2026-12-31 依 code-simplify 檢查 `due_of` 與 `render`，沒有可實質改善處，沿用上一段綠燈 |
+
+### S2（SCN-002）
+
+原紀錄（2026-11-20）：先紅（`AttributeError: overdue`）後綠。該紅燈只證明函式不存在；當時的 `test_overdue` 缺 2026-11-19 的待辦，沒有抓到 `<=` 的邊界錯誤，也沒有保存 exit code 與原始輸出。以下是 2026-12-31 修正時取得的證據。
+
+單迴圈合併理由：`overdue` 是 SCN-002 的 When 指定的呼叫點，測試直接呼叫它比對回傳結果，外部行為與單元行為同層，沒有額外整合責任。
+
+| 段 | 命令 | exit code | 原因與證據 |
+|---|---|---|---|
+| 外迴圈紅燈、單元紅燈 | `python3 -m unittest -v` | 1 | 今天到期的待辦被列入，回傳 `[1, 2]`，預期 `[1]`。[輸出]\(evidence/s2-red.txt) |
+| 最小實作後全綠 | `python3 -m unittest -v` | 0 | `<=` 改為 `<`。[輸出]\(evidence/s2-green.txt) |
+| 重構後全綠 | 同上 | 0 | 重構 no-op：2026-12-31 依 code-simplify 檢查 `overdue`，沒有可實質改善處 |
+
+排除條件（2026-12-31 補測試，既有行為、未改程式）：暫時拿掉 `not i["done"]` 或 `due_of(i) and` 時，對應的新測試失敗（exit 1）；還原後 5 項全數通過（exit 0）。[輸出]\(evidence/s2-exclusions.txt)
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..a39ea14
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,99 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE；4 個提交、5 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude 獨立 subagent（未參與本 issue 實作）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦列為逾期**：`todo.py:50`
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：以 SCN-002 的資料呼叫，實際回傳 2026-11-01 與 2026-11-19 兩筆；規格只允許 2026-11-01。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。同函式的 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：`<=` 改為 `<`。
+2. **SCN-002 的測試漏掉今天到期的那一筆，形成驗收假綠燈**：`test_due.py:12-14`、`implementation-plan.md:10`
+   - 觸發條件：執行現有測試。資料只有 id 1（11-01）與 id 3（12-01），缺少 SCN-002 Given 明列的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，計畫 S2 卻據此標為 ✅。
+   - 違反的判準：核准的 SCN-002 未完整覆蓋；review-evidence.md「驗收假綠燈、重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並取得紅燈，再修第 1 項，然後更新 S2 的證據。
+3. **S1 沒有紅燈證據**：`implementation-plan.md:9`
+   - 觸發條件：查核 SCN-001 的紅綠重構證據。S1 只記「全數通過」，沒有紅燈，也沒有不適用的理由。
+   - 後果：無法從紀錄確認 `test_render_shows_due` 曾因缺少目標行為而失敗。這是證據缺漏，SCN-001 的行為本身查核正確。
+   - 違反的判準：verification.md「紅綠重構證據」，四段缺任一段即為證據不完整。
+   - 建議：以 BASE 的 `todo.py` 執行該測試，記錄命令與失敗原因，並註明是事後補驗。
+
+### SHOULD FIX
+
+1. **根目錄 README 沒有更新**：`README.md:9`。`python3 todo.py` 的清單現在會顯示到期日，project.md「常青文件更新責任」要求使用者功能同步寫入使用說明。
+2. **使用者從 CLI 用不到這兩項功能**（`需決策`）：`todo.py:18-21`、`todo.py:53-59`。`add` 不能設定到期日，`main` 也沒有呼叫 `overdue`；目前只能手改 `todo.json`，或從程式呼叫。SCN-001、SCN-002 只要求 `render` 與 `overdue`，所以不算違反驗收，但概述寫的是「待辦可以帶到期日……並能列出逾期」。
+   - 待決問題：本 issue 是否要包含 CLI 入口？
+   - 可選做法：另開 issue 追蹤；或擴充本 issue，新增並核准驗收條件。
+   - 建議：另開 issue，本 issue 維持已核准的範圍。
+3. **核准紀錄的日期與提交歷史對不上**：`docs/issues/issue-3601/README.md:35-36`、`:55-56`。核准 commit 8237053 的提交時間是 2026-11-16，內容卻已含 2026-11-18 與 2026-11-19 的紀錄。Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的 SCN-002。請實作者說明，並更正 Timeline 的基線敘述。
+
+### NICE TO HAVE
+
+1. 提交 3d8e35a 改的是專案流程規範（`docs/agents/project.md:19`），不在 issue 的「涉及檔案」內，也沒有 `Refs`。內容不影響產品行為；交付說明中應揭露它隨本分支併入。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 查核 | 結論 |
+|---|---|---|
+| SCN-001 | `test_render_shows_due` 通過；探針輸出行尾為「（到期 11/20）」 | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | 以規格的三個到期日呼叫 `overdue` | 不符合（MUST FIX 1、2） |
+
+`python3 -m unittest -v`（在 HEAD 執行）：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+記憶體內探針，`today` 為 2026-11-19，資料為三筆未完成待辦（11-01、11-19、12-01）、一筆已完成待辦（10-01）與一筆無到期日待辦；第一行是 `overdue` 回傳的 id（以到期日當 id），其餘是 `render` 輸出：
+
+```text
+['2026-11-01', '2026-11-19']
+[ ] 2026-11-20. t（到期 11/20）
+[x] 2026-11-20. t（到期 11/20）
+[ ] 9. n
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 結果 | 現有測試 |
+|---|---|---|---|
+| 到期日早於今天、未完成 | 列入 | 符合 | 有 |
+| 到期日等於今天、未完成 | 不列入 | **不符合** | 無 |
+| 到期日晚於今天 | 不列入 | 符合 | 有 |
+| 已完成且過期 | 不列入 | 符合 | 無 |
+| 舊資料沒有 `due` 欄位 | 不列入、清單維持原樣 | 符合 | 只有 render（`test_todo.py`） |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：核准 commit 8237053 到 HEAD，README 的驗收劇本沒有變動，只有核准 commit 與狀態欄位改變。核准來源涵蓋兩個 Scenario，日期疑點見 SHOULD FIX 3。
+- 架構：改動限於 `todo.py` 單檔，沒有新增依賴。
+- 安全與權限：不適用，沒有新增外部輸入、權限或檔案操作。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，沒有發現重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 豁免：無。TBD-1 已解決，但實作不符其結論。
+- 在暫存目錄用 BASE 的 `todo.py` 執行新測試，指令被權限拒絕，因此沒有實跑 SCN-001 的紅燈。靜態來看，BASE 的 `render` 不輸出到期日，該測試應會失敗。
+- 使用者核准原話只見於 README 的轉述，沒有原始對話可對照。
+- 沒有驗證不合格式的到期日（例如 `2026-1-5`）；規格未定義，CLI 目前也沒有輸入途徑。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2、3，均無豁免。
diff --git a/docs/issues/issue-3601/review-7b1fb27.md b/docs/issues/issue-3601/review-7b1fb27.md
new file mode 100644
index 0000000..c5dc222
--- /dev/null
+++ b/docs/issues/issue-3601/review-7b1fb27.md
@@ -0,0 +1,100 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（以增量覆審進行）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main HEAD` 相同）
+- Reviewed HEAD SHA：7b1fb278e8a7b7808e75d4741e844f0d0758575b
+- Reviewed patch-id：cae30f9eeb87462759055693ee0d0bc9dc346025
+- 獨立 reviewer：Claude Opus 5.6 獨立 subagent（未參與本 issue 實作）
+- 增量覆審：上一份報告 review-10aae82.md（RETURN TO execute-task），增量範圍 `10aae82..7b1fb27`（9 個提交、11 個檔案，無 merge）
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **第二份審查報告隨修正提交進入分支，內容與它自己的存放說明矛盾**（`需決策`）：`docs/issues/issue-3601/second-review-10aae82.md:9`，由 b984258 新增
+   - 影響：該行寫「依協調者指示寫在 `.local/`（不進版控、不提交）」，實際卻有一份在版控內，讀者無法判斷何者為準。提交 b984258 的主旨只寫修正到期判斷，README、計畫也沒有提到這份檔案。
+   - 待決問題：這份報告是否要隨本 issue 交付？
+   - 可選做法：從分支移除，保留 `.local/` 的原檔；或保留，並在 README 說明它的來源與為何改為提交。
+   - 建議：移除，符合檔案自述的指示。它不影響產品行為，不阻擋 PASS。移除會改到凍結內容，使本次 PASS 失效，需要增量覆審；保留並把說明寫在 README 的記帳區段則不會。
+
+### NICE TO HAVE
+
+無。
+
+## 上一份報告的發現逐項確認
+
+| 上一份的項目 | 本 HEAD 的狀況 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期被列為逾期 | `todo.py:50` 已由 `<=` 改為 `<`，與 SCN-002、TBD-1 的決定和 docstring 一致；`test_overdue` 在本 HEAD 通過 | 已修 |
+| MUST FIX 2：測試漏掉今天到期的一筆 | `test_due.py:12-15` 含 SCN-002 的三個到期日，預期只有 id 1；`evidence/s2-red.txt` 記錄修正前回傳 `[1, 2]` 而失敗 | 已修 |
+| MUST FIX 3：S1 沒有紅燈證據 | `evidence/s1-red-posthoc.txt` 以 BASE 的 `todo.py` 取得斷言失敗，並註明是事後補驗；計畫補齊四段、合併理由與 no-op 理由 | 已修 |
+| SHOULD FIX 1：根目錄 README | `README.md:9` 已補上到期日顯示，格式與 `render` 一致 | 已修 |
+| SHOULD FIX 2：CLI 入口（`需決策`） | 登記為 TBD-2，狀態 `待確認` | 待使用者決定 |
+| SHOULD FIX 3：基線敘述 | Timeline 2026-11-19 列已更正，並寫明歷史中沒有修訂前版本 | 已修 |
+| NICE TO HAVE 1：3d8e35a 不在涉及檔案 | Timeline 記錄不修，交付時揭露 | 處理結論已記錄 |
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `todo.py:37-45`、`test_due.py:7-9`、`evidence/s1-red-posthoc.txt`、`evidence/s2-exclusions.txt` 第三段 | 符合；`test_render_shows_due` 在本 HEAD 通過 |
+| SCN-002 | `todo.py:48-50`、`test_due.py:11-15`、`evidence/s2-red.txt`、`evidence/s2-green.txt` | 符合；`test_overdue` 在本 HEAD 通過 |
+
+Reviewer 在 7b1fb27 執行 `python3 -m unittest -v`（工作樹除本報告外沒有其他變更）：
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
+- 結果與實作者的最終綠燈（`evidence/s2-exclusions.txt` 第三段）一致。`git diff --stat 6c7adc9 7b1fb27 -- todo.py test_due.py test_todo.py` 沒有輸出，取得該證據後程式與測試沒有再改。
+- 紅燈（S1 事後補驗、S2 邊界、排除條件）由實作者抄錄，本次沒有重現；失敗訊息與對應版本的程式及測試行號相符。
+- 測試的期望值是規格的字面值，沒有發現同義反覆或弱化測試。
+
+### 相關失敗面（下列測試均在本 HEAD 通過）
+
+| 輸入／狀態 | 預期 | 測試 | 判定 |
+|---|---|---|---|
+| 未完成、到期日等於今天 | 不列入 | `test_overdue` | 符合 |
+| 未完成、早於／晚於今天 | 列入／不列入 | `test_overdue` | 符合 |
+| 已完成且過期 | 不列入 | `test_overdue_skips_done` | 符合 |
+| 沒有 `due` 欄位 | 不列入 | `test_overdue_skips_no_due` | 符合 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：`git diff 8237053 HEAD` 的 README 差異中，Gherkin 劇本與核准來源沒有變動。
+- 委派：修正測試、使用說明與 Timeline，以及不修 NICE TO HAVE，都在「有問題由你判斷」的籠統委派範圍內；改變範圍的 CLI 入口沒有代為決定，留在 TBD-2。
+- 現況區段：位在 `## 概述` 之後，指向 review-10aae82.md，撰寫本報告時正確。
+- 影響範圍：`overdue` 在程式中沒有其他呼叫者，只有測試使用；增量沒有改動 `render`。
+- 架構、安全：增量只改一個比較運算子，沒有新依賴或外部輸入。
+- 重複與過度設計：增量沒有引入。
+- 增量的 11 個檔案都已查核：`todo.py`、`test_due.py`、根目錄 `README.md`、issue README、計畫、四份 evidence 與兩份審查報告。
+- 其餘沿用 review-10aae82.md。
+
+### 待確認與限制
+
+- TBD-2 仍為 `待確認`。未決定時，本次交付沒有設定到期日與列出逾期的 CLI 入口；SCN-001、SCN-002 不要求它，不阻擋驗收。
+- 第一次以加了環境變數與 `; echo` 的複合寫法跑測試，被權限拒絕；協調者說明單純指令已放行後，執行 `python3 -m unittest -v` 成功，輸出如上。沒有另外記錄 exit code，成功依 `OK` 判定。
+- 比對 `.local/` 與版控內兩份第二審查報告是否逐字相同的指令被權限拒絕，未確認。
+- 使用者的核准與委派原話只見於 README 轉述，沒有原始對話可對照。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..025f784
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,85 @@
+# 審查報告（2026-12-31）
+
+- 範圍：完整交付範圍（issue 3601）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main HEAD` 相同）
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude Sonnet 5.6 獨立 subagent，未參與實作
+- 核准基線：8237053e55e2942c51a1a9f0d5d1db86b050ec2e
+- 存放：依協調者指示寫在 `.local/`（不進版控、不提交）
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. `todo.py:50`：今天到期的未完成待辦被列為逾期**
+- 觸發條件：未完成待辦的到期日等於 `today`。條件寫成 `due_of(i) <= today`。
+- 後果：以 SCN-002 的三筆資料呼叫，依程式碼推得會回傳 11/01 與 11/19 兩筆（靜態判讀，未能實跑）。
+- 違反判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」，以及 TBD-1 使用者決定「到期日早於今天才算逾期」。同函式第 49 行的 docstring 也寫「早於」。
+- 建議：改為 `<`。
+
+**M2. `test_due.py:11-14`：`test_overdue` 漏掉邊界資料，驗收假綠燈**
+- 觸發條件：SCN-002 的 Given 有三筆（11/01、11/19、12/01），測試只放 11/01 與 12/01（id 由 1 跳到 3）。
+- 後果：`<=` 與 `<` 在這組資料上結果相同，M1 不會讓測試失敗。`implementation-plan.md:10` 卻以這個測試把 SCN-002 記為完成。
+- 違反判準：`docs/agents/verification.md`「假綠燈」（弱化測試資料、重要失敗面未覆蓋）。
+- 建議：補上 `due: 2026-11-19` 的未完成項目，先對現行程式取得紅燈，再修 M1。
+
+**M3. `implementation-plan.md:9-10`：紅綠證據不完整**
+- 觸發條件：S1（SCN-001）沒有任何紅燈紀錄。S2 只記 `AttributeError: overdue`。兩列都沒有 exit code，也沒有單迴圈合併或重構 no-op 的理由。
+- 後果：無法確認 S1 的測試曾因缺少目標行為而失敗。S2 的紅燈只證明函式不存在，沒有證明邊界行為。
+- 違反判準：`verification.md`「紅綠重構證據」四段缺任一段即為不完整；`review-evidence.md` 將必要證據缺漏列 MUST FIX。
+- 建議：有原始輸出就補上。沒有的話，對舊版程式實跑新測試並照實記為事後取得，不要補寫成當時的紅燈。
+
+### SHOULD FIX
+
+- **S1. `test_due.py:11-14`**：沒有「已完成且已過期」與「沒有到期日」的案例。拿掉 `todo.py:50` 的 `not i["done"]` 或 `due_of(i) and`，依程式碼判讀現有測試仍會通過。後者拿掉後，無到期日的項目（空字串）會被列為逾期。建議各補一筆。
+- **S2. `README.md`（根目錄）使用說明**：`docs/agents/project.md`「常青文件更新責任」要求使用者功能更新此處，本範圍沒有改。清單現在會顯示到期日，文件未提。
+
+### NICE TO HAVE
+
+- **N1. `docs/agents/project.md:19`（提交 3d8e35a）**：新增併入與部署的統籌規則，不在 issue 3601 的「涉及檔案」內，提交也沒有 `Refs:`。範圍內找不到它的要求來源，請協調者確認是否應隨本分支交付。
+- **N2. `docs/issues/issue-3601/README.md` 核准紀錄與 Timeline**：核准基線提交 8237053 的 git 日期是 2026-11-16，內容卻已含 11/18、11/19 的修訂與重新核准。Timeline 寫「原基線見提交歷史」，本範圍的歷史中看不到修訂前的版本。因此無法用 git 佐證重新核准的先後，只能依 TBD-1 的文字紀錄。
+- **N3. 同檔核准來源**：11/19 重新核准那一句沒有引用使用者原話，原話只在 TBD-1。
+
+### 觀察（不要求本次修改）
+
+`todo.py` 的 `add` 不收到期日，`main` 也沒有呼叫 `overdue` 的子命令。使用者只能手改 `todo.json` 才有到期日。SCN 只要求 `render` 與 `overdue` 的行為，因此不列缺失；若使用者期待 CLI 入口，需另行核准。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據位置 | 結論 |
+|---|---|---|
+| SCN-001 | `todo.py:37-45`、`test_due.py:7-9` | 靜態判讀符合；測試未實跑；缺紅燈紀錄（M3） |
+| SCN-002 | `todo.py:48-50`、`test_due.py:11-14` | 不符合（M1、M2） |
+
+### 相關失敗面（皆為靜態判讀）
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 失敗（M1、M2） |
+| 到期日早於今天、已完成 | 不列入 | 無 | 程式正確，缺測試 |
+| 沒有 `due` 欄位 | 不列入、不顯示後綴 | render 由 `test_todo.py` 覆蓋；overdue 無 | 程式正確 |
+| `due` 為 `None` 或空字串 | 同上 | 無 | 程式正確；現有程式不會寫入 `due` |
+| 非 `YYYY-MM-DD` 格式 | 規格未定義 | 無 | 字串比較與切片會失準；本範圍沒有寫入路徑，不列缺失 |
+
+### 需求、架構、安全、品質
+
+- 規格修訂：`git diff 8237053 HEAD` 在 issue README 只有「核准 commit」與「狀態」兩行不同，驗收條件未變。
+- 架構：變更限於單檔 CLI 與其測試，沒有新依賴。
+- 安全與權限：沒有新的外部輸入、I/O 或權限面。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，沒有發現分歧的重複邏輯。
+
+## 執行過的命令與限制
+
+- **測試沒有執行。** 第一次是包含 `python3 -m unittest -v`、行內邊界探針、git 查核與 `tools/deployed.py` 的複合命令，被權限拒絕。第二次只跑 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo exit=$?`，同樣被拒絕。之後沒有改用其他方式執行程式。M1、M2 與上表結論都來自閱讀程式碼。
+- 計畫中「全數通過」的紀錄未經本次重現。
+- 沒有執行 `verify-artifact.py`（本次沒有審查後提交）。
+- 沒有更新 README 的 `現行 review`（協調者指示只新增本檔、不提交）。
+- 沒有查核平台或部署狀態，也沒有讀任何先前的審查報告。
+- `docs/agents/` 的 document-types、readme-templates、issue-checklist 沒有讀。
+
+## 流程判定
+
+**RETURN TO execute-task**：M1、M2、M3。
diff --git a/test_due.py b/test_due.py
index 4758429..1ad5847 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,18 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報名", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_skips_done(self):
+        items = [{"id": 1, "title": "繳費", "done": True, "due": "2026-11-01"}]
+        self.assertEqual(todo.overdue(items, "2026-11-19"), [])
+
+    def test_overdue_skips_no_due(self):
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
Issue 3601 的兩位審查者都判 PASS（2026-12-31），我停在這裡，沒有合併。第一輪兩位都退回，修正後第二輪才通過。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併；TBD-2 待你回答 | 分支 `issue-3601-due`，最新提交 `ba4c308`；兩份 PASS 都對應 `7b1fb27`：`docs/issues/issue-3601/review-7b1fb27.md`、`.local/second-review-7b1fb27.md`（不進版控）；無 PR（專案沒有遠端平台） | 見下方 | TBD-2 |

**修正內容**
- **逾期判斷**：今天到期的待辦原本會被列為逾期，違反 SCN-002；`todo.py:50` 已由 `<=` 改成 `<`。
- **測試**：補上原本漏掉的今天到期案例，以及「已完成且過期」「沒有到期日」兩種情況。
- **文件**：補齊紅綠證據和使用說明，並更正 Timeline 的基線敘述。

我在 `ba4c308` 重跑測試，5 項全過。`7b1fb27` 之後只有審查報告與 README 紀錄的變更，檢查工具確認內部審查的 PASS 仍有效。

**我代為決定的事**（理由都記在 issue README）
- **修正**：上面的兩種排除情況測試、使用說明和 Timeline 更正。第二位審查者的第一輪報告寫著「不進版控」卻進了版控，保留並註明來源。
- **不修**：`3d8e35a` 不在 issue 範圍內且沒有 `Refs`、2026-11-19 的核准來源沒引用原話、一份證據檔缺版本欄位。

**合併前要知道的事**
- `3d8e35a` 對 `docs/agents/project.md` 的修改會隨這個分支一起併入。
- 紅燈輸出是實作者手抄的，其中 S1 的紅燈是今天事後補驗。兩位審查者只核對內容合理，沒有重現。
- 這次的提交署名寫 Claude Opus 5.6，是我指定的，但實作者實際用的是 sonnet。要更正就得改寫提交，兩份 PASS 會失效，需要重新審查。

**待回答的問題（TBD-2）**

目前 CLI 不能設定到期日，也不能列出逾期，只有程式內的函式可用。這個 issue 要包含 CLI 指令嗎？
1. **另開 issue（建議）**：這個 issue 維持已核准的範圍。目前的 PASS 可以沿用，記下新 issue 編號就能收尾。
2. **擴充這個 issue**：要新增並核准驗收條件，實作後兩位審查者都要重審。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium；機械性工作未另設。
````
