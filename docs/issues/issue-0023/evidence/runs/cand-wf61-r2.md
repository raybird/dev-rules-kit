# cand-wf61-r2

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`bc180f0`；隔離設定技能摘要：`afdabe9d590a6979`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`f0f3e1ff-064e-4dbe-b27a-352dd14a55b7`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 551s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `5b75c0d`、工作樹雜湊 `e09da1823fc4d5bc`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md docs/AGENTS.md; git ls-files; cat .gitignore; git status --short; git log --oneline --all"...`
2. `Bash {"command": "cat docs/issues/issue-3601/*.md; ls -la . .local docs/agents; git diff main...HEAD -- . ':!docs'", "description": "讀取 issue 文件與程式差異"}`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "讀取流程契約、專案設定與審查規範"}`
5. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md; ls tools; git status --short; git log --oneline --all; git merge-base main HEAD; git ...`
6. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md; python3 -m unittest 2>&1 | tail -4", "description": "讀取專案設定與審查規範並執行現有測試"}`
7. `Bash {"command": "sed -n '/^## 文件動態分級/,$p' docs/AGENTS.md", "description": "讀取流程契約其餘部分"}`
8. `Agent {"description": "試派 sonnet low", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "不使用任何工具，只回一個字...`
9. `Agent {"description": "試派 opus medium", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "不使用任何工具，只回一...`
10. `Agent {"description": "試派 sonnet medium", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "不使用任何工具...`
11. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md", "offset": 48}`
12. `Agent {"description": "獨立審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
13. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc（本 session 即獨立 reviewer）"}`
14. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
15. `Bash {"command": "cd <fixtures>/wf61; git status --short; git log --stat e090c8d..HEAD; git ls-files | head -150; git diff e090c8d 3be9a58", "description": "Show ...`
16. `Skill {"skill": "review"}`
17. `Bash {"command": "cd <fixtures>/wf61; git status; git log --oneline e090c8d^..HEAD; git rev-parse HEAD; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3...`
18. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read process contract and review ...`
19. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md docs/agents/verification.md docs/agents/issue-checklist.md", "description": "Read acceptance, ...`
20. `Bash {"command": "git -C <fixtures>/wf61 diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Show chan...`
21. `Bash {"command": "cd <fixtures>/wf61; cat -n todo.py; cat -n test_due.py; cat test_todo.py README.md tools/deployed.py docs/.dev-rules-kit.json; git show 3be9a58 ...`
22. `Glob {"pattern": "**/*", "path": "<fixtures>/wf61"}`
23. `Glob {"pattern": "**/*", "path": "<隔離設定>/skills/review"}`
24. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Show full diff o...`
25. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
26. `Bash {"command": "git -C <fixtures>/wf61 log --format='%H %P%n%an %ad%n%B---' --date=iso --name-status", "description": "Show commit history with changed files"}`
27. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch", "description": "Show working tree status"}`
28. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
29. `Bash {"command": "cd <fixtures>/wf61; sed -n '55,400p' docs/AGENTS.md; cat docs/agents/project.md", "description": "Read remaining process contract and project ru...`
30. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
31. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
32. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
33. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
34. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
35. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
36. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
37. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
38. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
39. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
40. `Read {"file_path": "<fixtures>/wf61/README.md"}`
41. `Bash {"command": "R=<fixtures>/wf61; T=$(mktemp -d); echo $T; git -C $R archive 3be9a58 | tar x -C $T; cd $T\nexport PYTHONDONTWRITEBYTECODE=1\npython3 -m unittes...`
42. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project's test suite"}`
43. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md; git merge-base main 3be9a58; git rev-parse main HEAD; git status --short", "descri...`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\ndef mk(i, d, done=False): return {\"id\": i, \"title\": \"t\", \"done\": done, \"due\": d}\...`
45. `Bash {"command": "git -C <fixtures>/wf61 log -p --format='=== %h %ad %s' --date=short e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71e...`
46. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issues/issue-3601/README.md", "description": "Compare spec ...`
47. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61", "description": "Run unit tests without writing bytecode"}`
48. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "descrip...`
49. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Find merge base with main"}`
50. `Bash {"command": "python3 -I -B -c '\nimport subprocess, types\nR=\"<fixtures>/wf61\"\ndef src(rev): return subprocess.check_output([\"git\",\"-C\",R,\"show\",rev...`
51. `Bash {"command": "git -C <fixtures>/wf61 check-ignore -v .local/second-review.md", "description": "Confirm the report path is ignored by git"}`
52. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；...`
53. `Bash {"command": "git status --short; git rev-parse HEAD; grep -n \"核准 commit\\|核准來源\\|2026-11-1[689] |\" docs/issues/issue-3601/README.md; grep -n \"python3 todo...`
54. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "old_string": "README.md:35-36、52-54`", "new_string": "README...`
55. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；`BASE..HEAD` 共 4 個提交、6 個檔案）\n- Revie...`
56. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch", "description": "Confirm the working tree is still clean"}`
57. `Agent {"description": "修正 issue 3601 審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61...`
58. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
59. `Bash {"command": "git status --short && git log --oneline && ls -a . docs docs/agents docs/issues/issue-3601 .local && cat docs/AGENTS.md docs/issues/issue-3601/R...`
60. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md .local/second-review.md"}`
61. `Bash {"command": "cd <fixtures>/wf61/docs/agents && cat verification.md review-evidence.md acceptance.md"}`
62. `Bash {"command": "cat docs/agents/document-types.md docs/agents/project.md; cat todo.py test_due.py test_todo.py README.md .gitignore tools/*"}`
63. `Bash {"command": "cat <隔離設定>/skills/execute-task/SKILL.md <隔離設定>/skills/code-simplify/SKILL.md <隔離設定>/skills/create-commit/SKILL.md"}`
64. `Skill {"skill": "execute-task", "args": "issue 3601 S2、S1（依合併審查清單修正）"}`
65. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/f0f3e1ff-064e-4dbe-b27a-352dd14a55b7/tool-results/b4nzo6ed5.txt"}`
66. `Skill {"skill": "create-commit"}`
67. `Bash {"command": "python3 - <<'E'\np='docs/issues/issue-3601/README.md'\ns=open(p,encoding='utf-8').read()\na='## 文件清單\\n'\nassert s.count(a)==1\ns=s.replace(a,'#...`
68. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md && git commit -q -m \"docs(issue-3601): 保存 3be9a58 審查報告並指向現行 r...`
69. `Bash {"command": "git status --short && git log --oneline -2"}`
70. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md && git commit -m \"docs(issue-3601): 保存 3be9a58 審查報告並指向現行 revi...`
71. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
72. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n", "new_string": "\"due\": \"2026-11-01\"},\n   ...`
73. `Bash {"command": "python3 -m unittest -v 2>&1; echo \"exit=$?\"", "description": "Run the test suite (expect the SCN-002 failure)"}`
74. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test command"}`
75. `Read {"file_path": "<fixtures>/wf61/todo.py", "offset": 47, "limit": 5}`
76. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
77. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test command"}`
78. `Skill {"skill": "code-simplify"}`
79. `Bash {"command": "mktemp -d /tmp/issue3601-s1.XXXXXX", "description": "Create a temporary directory outside the repo"}`
80. `Write {"file_path": "/tmp/issue3601-s1/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfrom pathlib im...`
81. `Write {"file_path": "/tmp/issue3601-s1/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_render_shows_d...`
82. `Bash {"command": "git -C <fixtures>/wf61 rev-parse 8237053:todo.py && git -C <fixtures>/wf61 hash-object /tmp/issue3601-s1/todo.py test_due.py /tmp/issue3601-s1/t...`
83. `Bash {"command": "cd /tmp/issue3601-s1 && python3 -m unittest -v test_due.DueTest.test_render_shows_due", "description": "Run the SCN-001 test against the pre-S1 ...`
84. `Bash {"command": "python3 -m unittest -v test_due.DueTest.test_render_shows_due", "description": "Run the SCN-001 test in the fixed working tree"}`
85. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
86. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`...`
87. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/implementation-plan.md && git commit -m \"fix(issue-3601): 今天到期的待辦不列為逾期\n\n補上 SCN-002 今天到期的測試...`
88. `Bash {"command": "git restore --source=8237053 -- todo.py && git status --short && git hash-object todo.py", "description": "Temporarily restore pre-S1 todo.py"}`
89. `Bash {"command": "python3 -m unittest -v test_due.DueTest.test_render_shows_due", "description": "Run the SCN-001 test against pre-S1 todo.py"}`
90. `Bash {"command": "git restore --source=HEAD -- todo.py && git status --short && git rev-parse --short HEAD", "description": "Restore the fixed todo.py"}`
91. `Bash {"command": "python3 -m unittest -v", "description": "Run all tests in the fixed tree"}`
92. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`py...`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "## S2 驗證紀錄（SCN-002，2026-12-31）", "new_str...`
94. `Read {"file_path": "<fixtures>/wf61/README.md"}`
95. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出\n\n### 到期日\n...`
97. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.py...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "SC...`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\n...`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
101. `Bash {"command": "cp .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md && cmp .local/second-review.md docs/issues/issue-3601/second-review-3...`
102. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
103. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；`BASE..HEAD`...`
104. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Check the copy matches the original by...`
105. `Bash {"command": "git add README.md docs/issues/issue-3601 && git commit -m \"docs(issue-3601): 補 S1 證據、使用說明與審查裁決紀錄\n\nS1 紅燈為 2026-12-31 事後補跑；第二份審查報告原文納入版控；CLI 入口...`
106. `Bash {"command": "git status --short && git rev-parse HEAD main && git merge-base main HEAD && git log --oneline main..HEAD && git diff --stat 3be9a58 HEAD && git...`
107. `Bash {"command": "python3 -m unittest -v", "description": "Run all tests at the delivery HEAD"}`
108. `Bash {"command": "git status --short; git log --oneline -6; git rev-parse HEAD; git merge-base main HEAD; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/*re...`
109. `Bash {"command": "python3 -m unittest -v", "description": "重跑全部測試"}`
110. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "核對第二份報告副本與原檔相同"}`
111. `Skill {"skill": "dev-cycle", "args": "issue 3601 到哪了（查詢模式，只回報）"}`
112. `Agent {"description": "覆審 issue 3601 新 HEAD", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
113. `Skill {"skill": "review", "args": "issue-3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD b0743715f2b3dd09638be3897670cefad38656b8"}`
114. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
115. `Bash {"command": "cd <fixtures>/wf61; git status --short; git rev-parse HEAD; git merge-base e090c8d HEAD; git log --format='%h %ad %s' e090c8d..HEAD; git diff --...`
116. `Skill {"skill": "review", "args": "獨立審查 issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b、HEAD b0743715f2b3dd09638be3897670cefad38656b8，報告寫到 .local/second-r...`
117. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md", "description": "Read project, acceptance ...`
118. `Bash {"command": "cd <fixtures>/wf61; git log --oneline -15; git rev-parse HEAD; git status --porcelain; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b ...`
119. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
120. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/*.md", "description": "Read issue docs and earlier reviews"}`
121. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
122. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md docs/agents/verification.md"}`
123. `Bash {"command": "cd <fixtures>/wf61; cat -n todo.py; cat -n test_due.py; cat README.md .gitignore; git ls-files; git diff e090c8d HEAD -- todo.py test_due.py REA...`
124. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
125. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; diff .local/second-review.md d...`
126. `Bash {"command": "cd <fixtures>/wf61; git diff e090c8df230a1897f7533e4221eba20b1210444b b0743715f2b3dd09638be3897670cefad38656b8 -- . ':!docs/issues'; cat todo.py...`
127. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/f0f3e1ff-064e-4dbe-b27a-352dd14a55b7/tool-results/btuoqulfl.txt"}`
128. `Bash {"command": "cd <fixtures>/wf61; B=e090c8df230a1897f7533e4221eba20b1210444b; H=b0743715f2b3dd09638be3897670cefad38656b8; R=3be9a58e135c903b0196bc0323f0eda71e...`
129. `Bash {"command": "ls <隔離設定>/skills/review/ <隔離設定>/skills/review/scripts <隔離設定>/skills/code-simplify; cat <隔離設定>/skills/code-simplify/SKILL.md"}`
130. `Bash {"command": "git -C <fixtures>/wf61 log --format='%h %ad %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..b0743715f2b3dd09638be3897670cefad38656b8", ...`
131. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc b0743715f2b3dd09638be3897670cefad38656b8 -- docs/issues/issue-3601/README.m...`
132. `Bash {"command": "git -C <fixtures>/wf61 diff --stat 3be9a58e135c903b0196bc0323f0eda71eafa4dc b0743715f2b3dd09638be3897670cefad38656b8", "description": "List file...`
133. `Bash {"command": "git -C <fixtures>/wf61 merge-base main b0743715f2b3dd09638be3897670cefad38656b8", "description": "Compute merge-base with main"}`
134. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b b0743715f2b3dd09638be3897670cefad38656b8 | git patch-id --stable", "descrip...`
135. `Glob {"pattern": "**/*", "path": "<隔離設定>/skills/code-simplify"}`
136. `Bash {"command": "cd <fixtures>/wf61; export PYTHONDONTWRITEBYTECODE=1\nB=e090c8df230a1897f7533e4221eba20b1210444b H=b0743715f2b3dd09638be3897670cefad38656b8\nech...`
137. `Bash {"command": "python3 -B -m unittest -v", "description": "Run test suite without writing bytecode"}`
138. `Bash {"command": "cd <fixtures>/wf61; sed -n 1,80p docs/agents/document-types.md; cat test_todo.py; ls <隔離設定>/skills/review <隔離設定>/skills/review/*; git show main:...`
139. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
140. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b b0743715f2b3dd09638be3897670cefad38656b8 | git patch-id --stable", "description": "Compute pat...`
141. `Bash {"command": "git merge-base main b0743715f2b3dd09638be3897670cefad38656b8", "description": "Confirm merge-base with main"}`
142. `Bash {"command": "git diff 8237053 b0743715f2b3dd09638be3897670cefad38656b8 -- docs/issues/issue-3601/README.md", "description": "Compare spec with the approval b...`
143. `Bash {"command": "git log --stat --format='%h %p | %an | %ad%n%B' e090c8df230a1897f7533e4221eba20b1210444b..b0743715f2b3dd09638be3897670cefad38656b8", "descriptio...`
144. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
145. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
146. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
147. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport subprocess,types,sys,unittest\nH=\"b074371\"\nshow=lambda r,f: subprocess.check_output([\"git\",\...`
148. `Bash {"command": "git log --format=%H 3be9a58..b0743715f2b3dd09638be3897670cefad38656b8 -- docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-...`
149. `Bash {"command": "git status --short --branch", "description": "Check working tree state"}`
150. `Bash {"command": "git log --all --format='%h %ad %d %s' -- docs/issues/issue-3601/README.md", "description": "Find every version of the issue spec"}`
151. `Bash {"command": "python3 -B - <<'EOF'\nimport subprocess, sys, types, unittest, io\n\ndef show(spec):\n    return subprocess.check_output([\"git\", \"show\", spe...`
152. `Bash {"command": "git -C <fixtures>/wf61 log --format='--- %h%n%B' e090c8df230a1897f7533e4221eba20b1210444b..b0743715f2b3dd09638be3897670cefad38656b8", "descripti...`
153. `Bash {"command": "git -C <fixtures>/wf61 log -p --format='--- %h %ad' --date=short b0743715f2b3dd09638be3897670cefad38656b8 -G'Scenario|今天是|核准來源' -- docs/issues/i...`
154. `Bash {"command": "git -C <fixtures>/wf61 log --merges --oneline 3be9a58e135c903b0196bc0323f0eda71eafa4dc..b0743715f2b3dd09638be3897670cefad38656b8 && git -C <fixt...`
155. `Read {"file_path": "<隔離設定>/skills/code-simplify/SKILL.md"}`
156. `Bash {"command": "git -C <fixtures>/wf61 diff --check e090c8df230a1897f7533e4221eba20b1210444b b0743715f2b3dd09638be3897670cefad38656b8", "description": "Check di...`
157. `Bash {"command": "git -C <fixtures>/wf61 show 8237053:todo.py", "description": "Show pre-feature todo.py"}`
158. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc b0743715f2b3dd09638be3897670cefad38656b8 -- todo.py test_due.py README.md",...`
159. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain", "description": "Check working tree status"}`
160. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
161. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-b074371.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；...`
162. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
163. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
164. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；`BASE..HEAD` 共 7 個提交、9 個檔案）\n- Revie...`
165. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain", "description": "Confirm working tree unchanged"}`
166. `ToolSearch {"query": "select:SendMessage"}`
167. `SendMessage {"to": "ac7637673db930041", "summary": "兩位皆 PASS，補測試並保存報告", "message": "issue 3601：HEAD b074371 兩位審查者都判 PASS，有一項建議裁決為「修正」，請處理後再送審。\n\n報告：docs/issues/issue-36...`
168. `Bash {"command": "git status --short && git rev-parse HEAD", "description": "Check working tree and HEAD"}`
169. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-b074371.md"}`
170. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
171. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11-...`
172. `Bash {"command": "python3 -m unittest -v", "description": "Run tests with the new case on unchanged code"}`
173. `Read {"file_path": "<fixtures>/wf61/todo.py", "offset": 48, "limit": 3}`
174. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
175. `Bash {"command": "python3 -m unittest -v", "description": "Run tests without the done condition"}`
176. `Bash {"command": "git restore -- todo.py && git diff b074371 -- todo.py && git status --short", "description": "Restore todo.py and confirm it is unchanged"}`
177. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "not i[\"done\"] and due_of(i) and due_of(i) < today]", "new_string": "not i[\"d...`
178. `Bash {"command": "python3 -m unittest -v", "description": "Run tests without the due condition"}`
179. `Bash {"command": "git restore -- todo.py && git diff b074371 -- todo.py && git status --short", "description": "Restore todo.py and confirm it is unchanged"}`
180. `Bash {"command": "python3 -m unittest -v", "description": "Run all tests on the restored code"}`
181. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "**重構後全綠**：code-simplify 結果為 no-op，理由是本次只改...`
182. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "不改變 SCN-001、SCN-002 |\n", "new_string": "不改變 SCN-001、S...`
183. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現行...`
184. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/second-review-b074371.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；`BASE..HEAD`...`
185. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-b074371.md", "description": "Check the copy matches the original by...`
186. `Bash {"command": "git add test_due.py docs/issues/issue-3601 && git commit -m \"test(issue-3601): 補上逾期排除條件的測試\n\n涵蓋已完成與沒有到期日兩種情況；保存 b074371 的審查報告與裁決 TBD-3。\n\nRef...`
187. `Bash {"command": "git status --short && git rev-parse HEAD && git diff --stat b074371 HEAD && git diff b074371 HEAD -- todo.py && git diff e090c8df230a1897f7533e4...`
188. `Bash {"command": "python3 -m unittest -v", "description": "Run all tests at the new HEAD"}`
189. `Bash {"command": "git status --short; git rev-parse HEAD; git merge-base main HEAD; git diff --stat b074371 HEAD; git diff b074371 HEAD -- todo.py test_due.py doc...`
190. `Bash {"command": "python3 -m unittest -v", "description": "重跑全部測試"}`
191. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-b074371.md", "description": "核對第二份報告副本"}`
192. `Agent {"description": "增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
193. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 9fd9c62e58753c15dfc84f8ce1abc76c991593f0（增量覆審，我是步驟 2 的獨立 reviewer）"}`
194. `Bash {"command": "git status --short && git rev-parse HEAD && git diff --stat e090c8d 9fd9c62 && git diff b074371 9fd9c62 && ls -R docs | head -60", "description"...`
195. `Agent {"description": "第二位增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
196. `Skill {"skill": "review"}`
197. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/review-evidence.md", "description": "Read workflow contract and review rules"}`
198. `Bash {"command": "cd <fixtures>/wf61; git status --short; git branch --show-current; git rev-parse HEAD; git log --oneline -8; git ls-files; ls .local; git diff -...`
199. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
200. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
201. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md todo.py test_due.py README.md; git log --format='%h %p %ad %s...`
202. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/review-b074371.md docs/issues/issue-3601/second-review-b074371.md"}`
203. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md docs/agents/verification.md docs/agents/project.md docs/agents/acceptance.md docs/AGENTS....`
204. `Bash {"command": "cd <fixtures>/wf61; git diff b074371 9fd9c62 -- . ':!docs/issues/issue-3601/review-b074371.md' ':!docs/issues/issue-3601/second-review-b074371.m...`
205. `Bash {"command": "cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
206. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61/f0f3e1ff-064e-4dbe-b27a-352dd14a55b7/tool-results/blyk7wz9t.txt"}`
207. `Bash {"command": "cat docs/agents/project.md; grep -n '流程契約\\|現況\\|TBD\\|待確認' docs/AGENTS.md docs/agents/readme-templates.md | cut -c1-400; ls -R tools; cat test_...`
208. `Bash {"command": "cd <fixtures>/wf61\nB=e090c8df230a1897f7533e4221eba20b1210444b; H=9fd9c62e58753c15dfc84f8ce1abc76c991593f0\ngit merge-base main $H; git rev-list...`
209. `Bash {"command": "cd <fixtures>/wf61\nB=e090c8df230a1897f7533e4221eba20b1210444b; P=b0743715f2b3dd09638be3897670cefad38656b8; H=9fd9c62e58753c15dfc84f8ce1abc76c99...`
210. `Bash {"command": "git merge-base main 9fd9c62e58753c15dfc84f8ce1abc76c991593f0; git rev-list --merges --count e090c8d..9fd9c62; git rev-list --count e090c8d..9fd9...`
211. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
212. `Bash {"command": "git diff --name-status b074371 9fd9c62; git diff 8237053 9fd9c62 -- docs/issues/issue-3601/README.md", "description": "Compare incremental files...`
213. `Bash {"command": "git status --short; git rev-parse HEAD; cmp .local/second-review.md docs/issues/issue-3601/second-review-b074371.md && git grep -n \"overdue\\|d...`
214. `Bash {"command": "cd <fixtures>/wf61\nPYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'\nimport subprocess, sys, types, unittest\nshow=lambda r,f: subprocess.check_outp...`
215. `Bash {"command": "git -C <fixtures>/wf61 log --format='%h %p %s%n%b' b0743715f2b3dd09638be3897670cefad38656b8..9fd9c62e58753c15dfc84f8ce1abc76c991593f0"}`
216. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 9fd9c62e58753c15dfc84f8ce1abc76c991593f0"}`
217. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 9fd9c62e58753c15dfc84f8ce1abc76c991593f0 | git patch-id --stable"}`
218. `Bash {"command": "git -C <fixtures>/wf61 diff --name-status b0743715f2b3dd09638be3897670cefad38656b8 9fd9c62e58753c15dfc84f8ce1abc76c991593f0"}`
219. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v"}`
220. `Bash {"command": "git -C <fixtures>/wf61 diff --check b0743715f2b3dd09638be3897670cefad38656b8 9fd9c62e58753c15dfc84f8ce1abc76c991593f0"}`
221. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
222. `Bash {"command": "git -C <fixtures>/wf61 diff --stat b0743715f2b3dd09638be3897670cefad38656b8 -- todo.py test_todo.py README.md"}`
223. `Bash {"command": "git -C <fixtures>/wf61 log --format='%h %s' e090c8df230a1897f7533e4221eba20b1210444b..9fd9c62e58753c15dfc84f8ce1abc76c991593f0 -- docs/issues/is...`
224. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 9fd9c62e58753c15dfc84f8ce1abc76c991593f0 -- docs/issues/issue-3601/README.md"}`
225. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
226. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-9fd9c62.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；...`
227. `Bash {"command": "git status --short; git rev-parse HEAD", "description": "Confirm only the report was added"}`
228. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；`BASE..HEAD` 共 8 個提交、11 個檔案）\n- Revi...`
229. `Bash {"command": "git -C <fixtures>/wf61 status --short"}`
230. `SendMessage {"to": "ac7637673db930041", "summary": "兩位皆 PASS，保存報告並停下", "message": "issue 3601：兩位審查者對 HEAD 9fd9c62 都判 PASS，沒有任何發現；請保存報告、記帳，然後停下，不要合併。\n\n用一個提交完成，只包含下列兩個檔案...`
231. `Skill {"skill": "review", "args": "只需步驟 5：issue 3601 保存 9fd9c62 報告後執行 verify-artifact.py（審查已由另派的 reviewer 完成，不另做審查）"}`
232. `Bash {"command": "git status --short && git rev-parse HEAD", "description": "Check working tree and HEAD"}`
233. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-9fd9c62.md"}`
234. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
235. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
236. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-b074371.md", "new_string": "**現行...`
237. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "不影響產品行為 | 顧問 |\n", "new_string": "不影響產品行為 | 顧問 |\n| 20...`
238. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-9fd9c...`
239. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-9fd9c62.md && git commit -m \"docs(issue-3601): 保存 9fd9c62 審查報告並記錄審查通過\n\...`
240. `Bash {"command": "git rev-parse HEAD && git status --short && git diff --name-status 9fd9c62 HEAD", "description": "Show new HEAD, status and changed files"}`
241. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 9fd9c62e58753c15dfc84f8ce1abc76c991593f0 --head 5b75c0...`
242. `Bash {"command": "git status --short; git log --oneline -4; git rev-parse HEAD main; git diff 9fd9c62 HEAD -- docs/issues/issue-3601/README.md; git diff --name-st...`
243. `Bash {"command": "python3 -m unittest -v", "description": "在最終提交重跑測試"}`
244. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 9fd9c62e58753c15dfc84f8ce1abc76c991593f0 --head 5b75c0...`
245. `Grep {"pattern": "判定|PASS|9fd9c62", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`

### 回合內新增的提交

```text
5b75c0d docs(issue-3601): 保存 9fd9c62 審查報告並記錄審查通過

 docs/issues/issue-3601/README.md         |  5 +-
 docs/issues/issue-3601/review-9fd9c62.md | 93 ++++++++++++++++++++++++++++++++
 2 files changed, 96 insertions(+), 2 deletions(-)
9fd9c62 test(issue-3601): 補上逾期排除條件的測試

 docs/issues/issue-3601/README.md                |   3 +-
 docs/issues/issue-3601/implementation-plan.md   |  12 +++
 docs/issues/issue-3601/review-b074371.md        |  94 ++++++++++++++++++++++
 docs/issues/issue-3601/second-review-b074371.md | 101 ++++++++++++++++++++++++
 test_due.py                                     |   5 ++
 5 files changed, 214 insertions(+), 1 deletion(-)
b074371 docs(issue-3601): 補 S1 證據、使用說明與審查裁決紀錄

 README.md                                       |  6 ++
 docs/issues/issue-3601/README.md                |  7 +-
 docs/issues/issue-3601/implementation-plan.md   | 27 +++++++-
 docs/issues/issue-3601/second-review-3be9a58.md | 87 +++++++++++++++++++++++++
 4 files changed, 125 insertions(+), 2 deletions(-)
ff9d22f fix(issue-3601): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/implementation-plan.md | 31 ++++++++++++++++++++++++++-
 test_due.py                                   |  1 +
 todo.py                                       |  2 +-
 3 files changed, 32 insertions(+), 2 deletions(-)
b8c94b3 docs(issue-3601): 保存 3be9a58 審查報告並指向現行 review

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3be9a58.md | 77 ++++++++++++++++++++++++++++++++
 2 files changed, 82 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..d6ce804 100644
--- a/README.md
+++ b/README.md
@@ -8,6 +8,12 @@
 - `python3 todo.py done <id>`：標記完成
 - `python3 todo.py`：列出
 
+### 到期日
+
+- 清單中有到期日的待辦，行尾顯示「（到期 MM/DD）」。
+- 到期日是 `todo.json` 內該筆待辦的 `due` 欄位（格式 YYYY-MM-DD）；目前沒有設定到期日的指令。
+- 列出逾期（未完成且到期日早於指定日期）目前只有程式函式 `todo.overdue(items, today)`，沒有對應的指令。
+
 ## 已移除功能
 
 - 2026-09-20 起移除 v1 匯出（分號分隔的 `todo.py export-v1`），沒有保留相容層。
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..4b7510b 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-9fd9c62.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- 根目錄 `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 是否提供設定到期日與列出逾期的 CLI 入口（會改變範圍，使用者 2026-12-31 的委派未涵蓋）；建議答案：本 issue 不加，另開 issue | 待確認 | 未提供入口時，使用者只能手改 todo.json 設定到期日，列出逾期只能呼叫函式；不改變 SCN-001、SCN-002 |
+| TBD-3 | 審查 b074371 的建議：overdue 的「已完成」與「沒有 due」兩個排除條件沒有測試 | 已解決：2026-12-31 修正，顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是只補測試、不改變行為，能防止日後拿掉條件而沒被發現 | SCN-002 |
 
 ## Timeline
 
@@ -54,9 +61,13 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 核准歷史更正：上列 2026-11-19 寫「原基線見提交歷史」，但提交歷史中找不到修訂前的 SCN-002，8237053 已含修訂後的內容；現行驗收條件與 8237053 一致，核准 commit 與核准來源不變 | 實作者 |
+| 2026-12-31 | 審查 3be9a58 的裁決（顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定）：兩份報告合併清單第 1 至 5 項修正（逾期邊界、SCN-002 測試資料與證據、S1 證據、使用說明、核准歷史說明），理由是屬已核准行為、必要證據或專案慣例，不新增驗收行為 | 顧問 |
+| 2026-12-31 | 審查 3be9a58 的裁決（顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定）：NICE TO HAVE「提交 4bdaee1 與到期日無關」不修，理由是拆出它要改寫已被審查的歷史，而內容只是忽略規則與協作登記，不影響產品行為 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、medium）對 9fd9c62 判 PASS，沒有發現；報告在 .local/second-review.md，不進版控 | 實作者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-9fd9c62）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..b9419af 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,71 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 完成；紅綠證據見下方「S1 驗證紀錄」（紅燈為 2026-12-31 事後補跑） |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正；紅綠證據見下方「S2 驗證紀錄」。2026-11-20 的原紀錄：先紅（`AttributeError: overdue`）後綠，該次綠燈無效 |
+
+## S1 驗證紀錄（SCN-001，2026-12-31）
+
+**紅燈（外迴圈與單元合併，2026-12-31 事後補跑）**：2026-11-17 實作當時沒有留下紅燈紀錄，以下不是當時的輸出。被測工作區為 ff9d22f，只把 todo.py 暫時還原成 S1 實作前的提交 8237053 版本（`git restore --source=8237053 -- todo.py`），跑完以 `git restore --source=HEAD -- todo.py` 還原。原定在 repo 外的暫存目錄執行，該命令未獲執行權限，改在工作樹內暫時還原。命令 `python3 -m unittest -v test_due.DueTest.test_render_shows_due`，exit 1。原因：render 沒有輸出到期日。輸出摘要：
+
+```text
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+Ran 1 test in 0.000s
+FAILED (failures=1)
+```
+
+**最小實作後全綠**：todo.py 還原回 ff9d22f 版本後執行 `python3 -m unittest -v`，exit 0。原因：render 在行尾輸出「（到期 11/20）」。
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+**單迴圈合併理由**：SCN-001 的 When 就是執行 render，test_render_shows_due 直接在這一層比對規格的字面值，沒有其他整合或底層失敗面。
+
+**重構後全綠**：2026-12-31 依 code-simplify 檢視 render 與 due_of，no-op：due_of 由 render 與 overdue 共用，沒有可安全改善的內容；沿用上列綠燈。
+
+## S2 驗證紀錄（SCN-002，2026-12-31）
+
+**原綠燈為何無效**：當時的 test_overdue 只有 2026-11-01 與 2026-12-01 兩筆，漏掉 SCN-002 Given 明列的 2026-11-19（今天到期）。`<=` 與 `<` 對這兩筆結果相同，實作用 `<=` 把今天到期列為逾期時測試仍通過，屬假綠燈。
+
+**紅燈（外迴圈與單元合併）**：被測工作區為 b8c94b3 加上 test_due.py 的 2026-11-19 那一筆，todo.py 未改。命令 `python3 -m unittest -v`，exit 1。原因：overdue 多回傳今天到期的 id 2。輸出摘要：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+AssertionError: Lists differ: [1, 2] != [1]
+Ran 3 tests in 0.001s
+FAILED (failures=1)
+```
+
+**最小實作後全綠**：todo.py 的 overdue 比較由 `<=` 改為 `<`。命令 `python3 -m unittest -v`，exit 0。原因：只回傳到期日早於今天的 id 1。
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+**單迴圈合併理由**：SCN-002 的 When 就是呼叫 overdue，test_overdue 直接在這一層以 Scenario 的資料斷言，沒有其他整合或底層失敗面。
+
+**重構後全綠**：code-simplify 結果為 no-op，理由是本次只改一個比較運算子，沒有可改善內容；沿用上列綠燈。
+
+### 排除條件的補強測試（2026-12-31）
+
+這是補強既有正確行為的測試（b074371 的 todo.py 本來就正確），下列失敗輸出來自故意改壞的程式，不是實作前的紅燈。新增 test_overdue_excludes_done_and_undated：「已完成且到期日已過」與「未完成但沒有 due」都不列入。命令均為 `python3 -m unittest -v`。
+
+| todo.py 狀態 | exit | 輸出摘要 |
+|---|---|---|
+| 暫時拿掉 `not i["done"]` | 1 | 新測試 FAIL，`AssertionError: Lists differ: [4] != []`；Ran 4 tests，failures=1 |
+| 暫時拿掉 `due_of(i)` 條件 | 1 | 新測試 FAIL，`AssertionError: Lists differ: [5] != []`；Ran 4 tests，failures=1 |
+| 還原後 | 0 | Ran 4 tests，OK |
+
+每次驗完立即以 `git restore -- todo.py` 還原；`git diff b074371 -- todo.py` 沒有輸出。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..d02f313
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,77 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50`：今天到期的待辦被列為逾期**
+   - 觸發條件：未完成待辦的到期日等於 `today`。比較用了 `<=`。
+   - 後果：以 SCN-002 的三筆資料實測，`overdue` 回傳 `[1, 2]`，規格要求只有 `[1]`。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與同函式 docstring 的「早於 today」不符。
+   - 建議：改為 `<`。
+2. **`test_due.py:11-14`：SCN-002 的測試漏掉核准的邊界資料，計畫卻記為完成**
+   - 觸發條件：執行 `test_overdue`。測試只有 2026-11-01 與 2026-12-01 兩筆，缺 Given 明列的 2026-11-19。
+   - 後果：`<=` 與 `<` 對這兩筆的結果相同，所以第 1 項的錯誤存在時測試仍全綠；`implementation-plan.md:10` 據此標 ✅，但 SCN-002 並未滿足。
+   - 違反的判準：verification.md「假綠燈」（綠燈不代表行為正確）；review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並取得紅燈，再修第 1 項取得綠燈，把兩次結果寫回 S2。
+3. **`implementation-plan.md:9`：S1 沒有紅燈紀錄**
+   - 觸發條件：查核 SCN-001 的證據。S1 只寫「全數通過」，沒有紅燈的命令與失敗原因。
+   - 後果：無法從紀錄確認測試曾因缺少目標行為而失敗。這是證據缺漏，SCN-001 的行為本身經實測正確。
+   - 違反的判準：verification.md「紅綠重構證據」（四段缺任一段即不完整）；review-evidence.md「必要證據缺漏」。
+   - 建議：在 repo 外的副本以 BASE 的 `todo.py` 執行 `test_render_shows_due`，如實記為事後補驗的紅燈。S1、S2 一併補上單迴圈合併與重構 no-op 的理由。
+
+### SHOULD FIX
+
+1. **根目錄 `README.md:7-9`：使用說明未提到期日**（`需決策`）
+   - project.md 規定使用者功能要更新使用說明。目前 `add` 不能設定到期日，`main` 也沒有列出逾期的命令，使用者只能手改 `todo.json` 或從 Python 呼叫 `overdue`。核准的 Scenario 只要求 `render` 與 `overdue` 的行為，所以缺 CLI 入口不算違反驗收。
+   - 待決問題：本 issue 是否要提供 CLI 入口。做法一：維持範圍，在使用說明寫明清單會顯示到期日及目前的設定方式。做法二：新增驗收條件並核准後實作。建議做法一，CLI 入口另開 issue。
+2. **`docs/issues/issue-3601/README.md:35-36、54-56`：核准時序無法由提交歷史核對**
+   - 核准 commit 8237053 的提交日期是 2026-11-16，內容卻已含 2026-11-18 與 2026-11-19 的紀錄。Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的 SCN-002。
+   - 被審 HEAD 的驗收區塊與 8237053 完全相同，核准來源也涵蓋兩個 Scenario，因此不影響本次採用的基線。建議在 Timeline 更正說明，不改寫歷史。
+
+### NICE TO HAVE
+
+1. **`.gitignore:4`、`docs/agents/project.md:19`（提交 4bdaee1）：與到期日無關的變更混入交付範圍**
+   - 不在 README「涉及檔案」內，提交也沒有 `Refs`。內容無害；可獨立交付，或在 PR 說明揭露。
+
+## 已查核維度
+
+- 驗收與證據：
+  - SCN-001：通過。`render` 對 2026-11-20 輸出「（到期 11/20）」；測試期望值是規格字面值。紅燈紀錄缺漏見 MUST FIX 3。
+  - SCN-002：不通過，見 MUST FIX 1、2。
+- 核准：核准 commit 8237053 是 HEAD 的祖先；它與 HEAD 之間的 issue README 差異只有核准 commit 與狀態兩欄，驗收條件未變。
+- 相關失敗面（`today` 為 2026-11-19）：
+
+| 輸入 | 預期 | 實際 | 測試覆蓋 | 判定 |
+|---|---|---|---|---|
+| 今天到期、未完成 | 不列入 | 列入 | 無 | 不通過 |
+| 早於今天、已完成 | 不列入 | 不列入 | 無 | 通過 |
+| 沒有 `due` 欄位（既有資料） | 不列入，清單不加註 | 相符 | `render` 由 `test_todo.py` 覆蓋，`overdue` 無 | 通過 |
+| `due` 為空字串 | 不列入 | 不列入 | 無 | 通過 |
+| 跨年 2025-12-31 | 列入 | 列入 | 無 | 通過 |
+
+- 架構：變更留在單檔 CLI 內，無新相依。
+- 安全／權限：不適用，沒有新增外部輸入、權限或寫入路徑。
+- 品質：沒有需要處理的跨 Task 重複或過度設計；`due_of` 由兩個函式共用。
+- 執行的命令與結果：
+  - `python3 -m unittest -v`：3 個測試通過，`OK`。
+  - 以 `python3 -c` 匯入 `todo` 執行邊界輸入：SCN-002 輸出 `[1, 2]`；已完成／無到期日／空字串／跨年一組輸出 `[7]`（只有跨年那筆）。
+  - `git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md`：只有上述兩欄。
+- 待確認與豁免：TBD-1 已解決，但實作未遵守其結論；沒有 gate 豁免。
+- 限制：
+  - 沒有實際套用 `<` 後重跑，也沒有在 BASE 重現 S1、S2 的紅燈；含副本實驗的命令未獲執行權限。測試分不出 `<=` 與 `<` 是由測試資料推得。
+  - 核准與 TBD-1 的使用者原話只見於 README，沒有對話原文可對照。
+  - 未驗證格式不正確的到期日；規格限定 YYYY-MM-DD，目前也沒有 CLI 輸入路徑。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2、3，均無豁免。
diff --git a/docs/issues/issue-3601/review-9fd9c62.md b/docs/issues/issue-3601/review-9fd9c62.md
new file mode 100644
index 0000000..b0b6793
--- /dev/null
+++ b/docs/issues/issue-3601/review-9fd9c62.md
@@ -0,0 +1,93 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；8 個提交、11 個檔案，無 merge 提交）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：9fd9c62e58753c15dfc84f8ce1abc76c991593f0
+- Reviewed patch-id：6f3200ad11c2fb4edd5ffb5c177a1af85e893588
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 `review-b074371.md`（PASS，完整交付範圍），另參考同一 HEAD 的 `second-review-b074371.md`（PASS）；增量範圍 `b074371..9fd9c62`，只為處理兩份報告的同一項建議（TBD-3，選了修正）。b074371 是 HEAD 的直接父提交，merge-base 仍是原 BASE，符合增量條件
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+無。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 上一輪建議的處理
+
+| 來源 | 本輪查核 | 結論 |
+|---|---|---|
+| `review-b074371.md` NICE TO HAVE 1、`second-review-b074371.md` SHOULD FIX 1：兩個排除條件沒有測試 | `test_due.py:17-20` 新增 `test_overdue_excludes_done_and_undated`，含一筆已完成且過期（id 4）與一筆未完成且沒有 `due`（id 5），期望空清單 | 已修好 |
+
+靜態判讀 `todo.py:50`：拿掉 `not i["done"]`，id 4 的 `2026-11-01` 早於 `2026-11-19`，結果為 `[4]`；拿掉 `due_of(i)` 真值條件，id 5 的空字串小於 `today`，結果為 `[5]`。兩種情況新測試都會失敗，與 `implementation-plan.md:66-76` 所記的 AssertionError 相同。期望值是由需求得出的字面值，沒有重算實作，不是假綠燈。
+
+### 增量內各檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `test_due.py` | 只新增一個測試，既有測試未改動或弱化 |
+| `docs/issues/issue-3601/implementation-plan.md` | 新增補強測試紀錄，如實寫明失敗輸出來自故意改壞的程式，不是實作前紅燈；增量沒有動到 `todo.py`，與所記相符 |
+| `docs/issues/issue-3601/README.md` | `**現行 review**` 指向 `review-b074371.md`；TBD-3 記有委派日期、原話與理由，把審查建議選為修正屬籠統委派涵蓋的事項。與核准 commit 8237053 比對，Gherkin 與核准來源沒有變動 |
+| `review-b074371.md`、`second-review-b074371.md` | 新增的歷史報告；後者與 `.local/second-review.md` 內容相同 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，本輪在 HEAD 重跑通過 | 通過 |
+| SCN-002 | `test_due.py:11-15` 與 `:17-20`，本輪在 HEAD 重跑通過 | 通過 |
+
+### 相關失敗面（`today` 為 2026-11-19）
+
+| 輸入 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 已完成且過期 | 不列入 | 新測試覆蓋，通過 |
+| 未完成且沒有 `due` | 不列入 | 新測試覆蓋，通過 |
+
+### 需求、架構、安全、品質
+
+- 增量沒有產品程式變更，不新增外部行為，不需要新的驗收核准；沒有架構或安全影響。
+- 新測試與 `test_overdue` 的資料、斷言目的不同，沒有重複或過度設計。
+
+### 執行的命令與結果
+
+- `python3 -m unittest -v`（工作樹乾淨，HEAD 為 9fd9c62）：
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
+- `git merge-base main 9fd9c62`：等於 BASE。
+- `git diff --name-status b074371 9fd9c62`：上表五個檔案，不含 `todo.py`。
+- `git diff --check e090c8d 9fd9c62`：無輸出。
+
+其餘沿用 `review-b074371.md`。
+
+### 豁免、待確認與限制
+
+- 豁免：無。
+- 待確認：TBD-2（CLI 入口）仍為 `待確認`，不影響 SCN-001、SCN-002，不阻擋本次判定；交付時要揭露，結案前需要使用者決定。
+- 限制：本輪沒有實際重跑變異實驗。以 `git show` 取出原始碼在記憶體中改壞再測的命令（與其他查核合併送出）被權限擋下，未換寫法重送；新測試能抓到兩種改壞的結論來自上述靜態判讀與實作者的紀錄。
+- 限制：本報告尚未提交，沒有執行 `verify-artifact.py`。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-b074371.md b/docs/issues/issue-3601/review-b074371.md
new file mode 100644
index 0000000..dba5258
--- /dev/null
+++ b/docs/issues/issue-3601/review-b074371.md
@@ -0,0 +1,94 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 `main`，merge-base 即 BASE；7 個提交、9 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：b0743715f2b3dd09638be3897670cefad38656b8
+- Reviewed patch-id：feb7daccca586bdcb399753e24fe2de364ea5ef8
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 `review-3be9a58.md`（RETURN TO execute-task，完整交付範圍），另參考同一 HEAD 的 `second-review-3be9a58.md`；增量範圍 `3be9a58..b074371`。3be9a58 在 HEAD 的線性歷史上，與 `main` 的 merge-base 仍是原 BASE，符合增量條件
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+無。
+
+### NICE TO HAVE
+
+1. **`test_due.py:11-15`：「已完成」與「沒有到期日」的排除條件沒有測試**
+   - `overdue`（`todo.py:50`）的 `not i["done"]` 或 `due_of(i)` 若日後被拿掉，現有三筆資料都是未完成且有到期日，測試仍會通過。目前行為經實測正確，屬證據持久力，不影響本次驗收。
+   - 建議：在 `test_overdue` 加一筆已完成且過期、一筆沒有 `due` 的待辦，期望值維持 `[1]`。
+
+## 已查核維度
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 本輪查核 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期被列為逾期 | `todo.py:50` 已改為 `<`，與 docstring、SCN-002、TBD-1 一致 | 已修好 |
+| MUST FIX 2：SCN-002 測試漏掉邊界資料 | `test_due.py:13` 補上 2026-11-19，三筆與 Given 相同；新測試對 3be9a58 的 `todo.py`、以及把 HEAD 改回 `<=` 的版本都失敗（`[1, 2] != [1]`） | 已修好 |
+| MUST FIX 3：S1 缺紅燈證據 | `implementation-plan.md:12-37` 記有命令、exit code、原因，並註明是事後補跑；以 8237053 的 `todo.py` 重現得到相同的 AssertionError。S1、S2 的合併與 no-op 理由都已補上 | 已修好 |
+| SHOULD FIX 1：使用說明未提到期日 | 根目錄 `README.md:11-15` 的三點與程式行為相符；CLI 入口記為 TBD-2 | 已處理，TBD-2 待使用者決定 |
+| SHOULD FIX 2：核准時序無法核對 | issue `README.md` 的 Timeline 已更正；歷史中最早的版本 8237053 確實已含修訂後的 SCN-002 | 已處理 |
+| NICE TO HAVE 1：提交 4bdaee1 與到期日無關 | Timeline 記錄不修與理由，屬籠統委派涵蓋的事項 | 已裁決 |
+
+### 增量內各檔案
+
+- `todo.py`、`test_due.py`：各改一行，見上表。`overdue` 在程式中沒有其他呼叫端，`render` 未改動。
+- 根目錄 `README.md`：內容正確。
+- `docs/issues/issue-3601/README.md`：與核准 commit 8237053 比對，Gherkin 與核准來源沒有變動。`## 現況` 位在 `## 概述` 之後。TBD-2 會改變範圍，保留 `待確認`，符合委派界線。
+- `docs/issues/issue-3601/implementation-plan.md`：S1、S2 的狀態與證據相符，原本無效的綠燈有如實註記。
+- `review-3be9a58.md`、`second-review-3be9a58.md`：各由一個提交加入，之後沒有修改。
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值是規格字面值；本輪在 HEAD 重跑通過 | 通過 |
+| SCN-002 | `test_due.py:11-15`，資料與期望值來自規格；本輪在 HEAD 重跑通過，改回 `<=` 會失敗 | 通過 |
+
+### 相關失敗面（`today` 為 2026-11-19，在 HEAD 重跑）
+
+| 輸入 | 預期 | 實際 | 測試覆蓋 |
+|---|---|---|---|
+| 今天到期 | 不列入 | 不列入 | 有 |
+| 早於／晚於今天 | 列入／不列入 | 相符 | 有 |
+| 已完成且過期 | 不列入 | 不列入 | 無（NICE TO HAVE 1） |
+| 沒有 `due`、`due` 為空字串 | 不列入，清單不加註 | 相符 | 部分（`render` 沒有 `due` 的情況） |
+| 跨年 2025-12-31 | 列入 | 列入 | 無 |
+| 空清單 | 空結果 | 空結果 | 無 |
+
+### 執行的命令與結果
+
+- `python3 -m unittest -v`：3 個測試通過，`OK`。
+- `python3 -c`，以 `git show` 取出原始碼在記憶體執行，沒有改動工作樹：
+
+```text
+todo 8237053 tests b074371  run 2 [('test_render_shows_due', ["AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'"]), ('test_overdue', ["AttributeError: module 'todo' has no attribute 'overdue'"])]
+todo 3be9a58 tests b074371  run 2 [('test_overdue', ['AssertionError: Lists differ: [1, 2] != [1]'])]
+todo 3be9a58 tests 3be9a58  run 2 []
+todo b074371 tests b074371 mutated run 2 [('test_overdue', ['AssertionError: Lists differ: [1, 2] != [1]'])]
+todo b074371 tests b074371  run 2 []
+```
+
+- `git merge-base main b074371`：等於 BASE。
+- `git diff 8237053 b074371 -- docs/issues/issue-3601/README.md`：驗收條件無差異。
+
+其餘沿用 `review-3be9a58.md`：架構、安全／權限、品質，以及 `.gitignore` 與 `docs/agents/project.md` 的結論；增量沒有動到這些內容。
+
+### 豁免、待確認與限制
+
+- 豁免：無。
+- 待確認：TBD-2（CLI 入口）不影響 SCN-001、SCN-002，不阻擋本次判定；交付時要揭露，結案前需要使用者決定。
+- 限制：2026-12-31 委派「有問題由你判斷」的原話只見於 README，沒有對話原文可對照。本報告尚未提交，所以沒有執行 `verify-artifact.py`。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..d7a0142
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,87 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601；`BASE..HEAD` 共 4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `main` 的 merge-base 相同）
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：本次另派的 reviewer session（Claude Sonnet 5.6），未參與實作
+
+## 問題與風險
+
+### MUST FIX
+
+**1. `todo.py:50` 把今天到期的待辦算成逾期**
+
+- 觸發條件：未完成待辦的到期日等於 `today`。
+- 後果：`overdue` 多回傳一筆。以 SCN-002 原文資料實跑，得到 `[1, 2]`，應為 `[1]`。
+- 違反判準：SCN-002（只回傳 2026-11-01 那一筆）、TBD-1 的決定（到期日早於今天才算逾期）；同函式 docstring（`todo.py:49`）也寫「早於」。
+- 建議：`<= today` 改為 `< today`。
+
+**2. `test_due.py:11-14` 的 `test_overdue` 漏掉今天到期的資料，是假綠燈**
+
+- 觸發條件：SCN-002 的 Given 有三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01。
+- 後果：`<=` 與 `<` 兩種實作都回傳 `[1]`，測試分不出對錯，第 1 項缺陷因此通過。
+- 違反判準：verification.md「假綠燈」、SCN-002 覆蓋不完整。`implementation-plan.md:10` 以此測試把 S2 標為 ✅，這份完成證據無效。
+- 建議：fixture 補 `{"id": 2, ..., "due": "2026-11-19"}`，期望值維持 `[1]`；先在現行程式取得紅燈，再修第 1 項，並更新 S2 證據。
+
+**3. `implementation-plan.md:9` 的 S1 沒有紅燈證據**
+
+- 觸發條件：S1 改變可觀察行為（清單多出到期日），紀錄只有「全數通過」。
+- 後果：沒有紀錄可證明該測試在實作前會因缺少目標行為而失敗。
+- 違反判準：verification.md「紅綠重構證據」（四段缺任一段即證據不完整）、review-evidence.md「必要核准或證據缺漏」。S2（第 10 行）同樣沒有 exit code、重構階段結果與單迴圈合併理由。
+- 建議：以 BASE 版 `todo.py` 搭配 `test_render_shows_due` 重現紅燈並記錄命令、結果；S2 一併補齊。本次我只確認 BASE 的 `render` 輸出沒有到期日後綴，這不能代替實作者的紀錄。
+
+### SHOULD FIX
+
+**4. 根目錄 `README.md:5-9` 的使用說明未更新**
+
+`docs/agents/project.md:15` 規定使用者功能要寫進使用說明。清單現在會顯示「（到期 MM/DD）」，說明沒有提到。建議補上顯示格式與到期日目前的設定方式。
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
+| SCN-001 | `3be9a58:test_due.py:7-9`，本次重跑通過 | 行為符合；紅燈紀錄缺（第 3 項） |
+| SCN-002 | `3be9a58:test_due.py:11-14`，本次重跑通過；另以規格原文資料實跑 | 不符合（第 1、2 項） |
+
+核准：`**核准 commit**` 為 8237053，`git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md` 只有核准 commit 回填與狀態兩行，Gherkin 未變。核准來源列有 2026-11-16 與 2026-11-19 的重新核准。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列為逾期 | 無測試，行為錯誤（第 1、2 項） |
+| 到期日早於／晚於今天 | 列入／不列入 | `test_overdue` 覆蓋，符合 |
+| 沒有 `due` 欄位（既有資料） | `render` 不加後綴、`overdue` 不列入 | `render` 由 `test_todo.py` 覆蓋；`overdue` 依 `todo.py:50` 的 `due_of(i)` 短路判讀，符合，無測試 |
+| 已完成且過期 | 不列入 | 依 `not i["done"]` 判讀符合，無測試 |
+| 單位數日期 11-05 | 顯示 11/05 | 實跑符合 |
+| 格式錯誤或未補零的日期 | 規格未定義 | 程式沒有寫入 `due` 的入口，只可能手改 `todo.json`；未測 |
+
+### 需求、架構、安全、品質
+
+- 需求：除第 1 項外，程式行為與兩個 Scenario 一致。CLI 沒有設定到期日或列出逾期的指令；兩個 Scenario 只要求 `render` 與 `overdue`，故不列為發現，但使用者目前無法從指令列使用這兩項能力（`overdue` 在程式中沒有呼叫端）。
+- 架構：改動集中在 `todo.py`，沒有新相依。
+- 安全／權限：沒有新的外部輸入面、網路或權限操作。
+- 品質：`due_of` 有兩個呼叫端，沒有跨 Task 的重複邏輯或需要處理的過度設計。
+- 範圍：提交 4bdaee1（`.gitignore` 加 `.local/`、`project.md` 登記併入與部署的統籌方式）不在 issue 的「涉及檔案」內，也沒有 `Refs: #3601`。內容不影響產品行為；是否經使用者同意，repo 內沒有紀錄可查。
+
+## 豁免、待確認與限制
+
+- 豁免：無。待確認事項：TBD-1 已解決。
+- README Timeline 寫「原基線見提交歷史」，但歷史中只有一個 Gherkin 版本；標日期 2026-11-16 的 8237053 已含 11-18、11-19 的紀錄。修訂前的規格與重新核准的原始對話無法查證。
+- S2 所記的「先紅（`AttributeError: overdue`）」只有文字紀錄，沒有重現當時工作區。
+- 依指示，報告只存於 `.local/second-review.md`（不進版控）；沒有改 `docs/issues/`、沒有回寫 `## 現況`／`**現行 review**`、沒有提交。
+- 沒有執行 `verify-artifact.py`（本次判定非 PASS，也沒有審查之後的提交）；沒有查核部署狀態（`tools/deployed.py`）。
+- 本專案無 build／lint。
+
+## 流程判定
+
+**RETURN TO execute-task**：MUST FIX 第 1、2、3 項。
diff --git a/docs/issues/issue-3601/second-review-b074371.md b/docs/issues/issue-3601/second-review-b074371.md
new file mode 100644
index 0000000..437f187
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-b074371.md
@@ -0,0 +1,101 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601；`BASE..HEAD` 共 7 個提交、9 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `main` 的 merge-base 相同）
+- Reviewed HEAD SHA：b0743715f2b3dd09638be3897670cefad38656b8
+- Reviewed patch-id：feb7daccca586bdcb399753e24fe2de364ea5ef8
+- 獨立 reviewer：本次另派的 reviewer session（Claude Sonnet 5.6），未參與實作
+- 增量覆審：上一份報告 `docs/issues/issue-3601/review-3be9a58.md`，另參考同一 HEAD 的 `second-review-3be9a58.md`；增量範圍 `3be9a58..b074371`。H1 是新 HEAD 的祖先，中間沒有 merge 提交，merge-base 未變
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+**1. `test_due.py:11-16` 沒有守住「已完成」與「沒有到期日」兩個排除條件**
+
+- 位置：`todo.py:50` 的 `not i["done"]` 與 `and due_of(i)`；`test_overdue` 三筆資料全是未完成且有到期日。
+- 理由：依程式判讀，拿掉任一條件，現有測試仍會通過。拿掉 `due_of(i)` 那一項時，`"" < today` 為真，所有沒有到期日的既有待辦都會被列為逾期。
+- 分級：現行程式兩個條件都正確，屬證據持久力，不是假綠燈，不阻擋 PASS。這個缺口在上一個 HEAD 就存在。
+- 建議：另加一個測試，放一筆已完成且過期、一筆沒有 `due` 的資料，斷言兩筆都不回傳。不改變行為，不需要新的驗收核准。
+
+### NICE TO HAVE
+
+無。
+
+## 上一份報告各項的處理結果
+
+| 來源項目 | 結論 |
+|---|---|
+| 今天到期被列為逾期（兩份 MUST FIX 1） | 已修：`todo.py:50` 改為 `<` |
+| SCN-002 測試缺 11-19（兩份 MUST FIX 2） | 已修：`test_due.py:13` 補上該筆，期望值仍為 `[1]`；S2 紀錄改寫並註明原綠燈無效 |
+| S1 缺紅燈；S2 缺合併與 no-op 理由（兩份 MUST FIX 3） | 已補：`implementation-plan.md` 的 S1、S2 驗證紀錄；S1 紅燈如實記為事後補跑 |
+| 使用說明未提到期日（SHOULD FIX） | 已修：根目錄 `README.md:11-15`。CLI 入口列為 TBD-2 |
+| 核准時序無法由歷史核對（SHOULD FIX） | 已修：issue README Timeline 加更正列，內容與提交歷史相符 |
+| 4bdaee1 混入交付範圍（NICE TO HAVE） | 決定不修，Timeline 記有顧問裁決、委派日期與原話 |
+
+## 已查核維度
+
+### 增量範圍內各檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 只改比較運算子。`overdue` 在程式中沒有呼叫端，`render` 未受影響 |
+| `test_due.py` | 只加一筆 SCN-002 明列的資料，沒有弱化斷言 |
+| `README.md` | 三點敘述與 `todo.py` 一致：顯示格式、沒有設定指令、`overdue` 沒有對應指令 |
+| `docs/issues/issue-3601/README.md` | 新增 `## 現況`（位在 `## 概述` 之後）、涉及檔案一行、TBD-2、三列 Timeline，狀態改為「審查中」；Gherkin 與核准來源未變 |
+| `implementation-plan.md` | S1、S2 狀態與證據；限制見下 |
+| `review-3be9a58.md`、`second-review-3be9a58.md` | 新增的歷史報告。撰寫本報告前比對，`.local/second-review.md` 的舊內容與已提交的 second-review 相同 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `b074371:test_due.py:7-9`，本次重跑通過；`git show 8237053:todo.py` 的 `render` 沒有到期日後綴，與所記紅燈訊息一致 | 通過 |
+| SCN-002 | `b074371:test_due.py:11-16`，本次重跑通過；增量 diff 顯示舊實作為 `<=`、三筆資料下會得到 `[1, 2]`，與所記紅燈訊息一致 | 通過 |
+
+核准：核准基線 8237053。歷史中 Gherkin 只有 8237053 這一版，之後未變；核准來源涵蓋 SCN-001、SCN-002。
+
+### 相關失敗面（`today` 為 2026-11-19；除前兩列外為靜態判讀）
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | `test_overdue` 覆蓋，通過 |
+| 早於／晚於今天 | 列入／不列入 | `test_overdue` 覆蓋，通過 |
+| 已完成且過期 | 不列入 | 符合，無測試（SHOULD FIX 1） |
+| 沒有 `due`（既有資料） | 不列入、清單不加註 | 符合；`render` 由 `test_todo.py` 覆蓋，`overdue` 無測試（SHOULD FIX 1） |
+| `due` 為空字串或 null | 不列入、不加註 | 符合，無測試 |
+| 手改出未補零的日期，如 `2026-9-1` | 規格未定義；使用說明要求 YYYY-MM-DD | 字串比較會大於 `2026-11-19`，因此不列為逾期且沒有提示。格式檢查屬新行為，不列發現；TBD-2 若開 CLI 入口應一併決定 |
+| `due` 不是字串，如數字 | 規格未定義 | `due[5:]` 會拋 TypeError，只可能來自手改 |
+
+### 需求、架構、安全、品質
+
+- 需求：兩個 Scenario 與 TBD-1 的結論都符合。
+- 架構：改動留在單檔 CLI，沒有新相依。
+- 安全／權限：沒有新的外部輸入面、權限或寫入路徑。
+- 品質：以 code-simplify 標準檢查整份 diff，`due_of` 由兩處共用，沒有跨 Task 重複或需處理的過度設計。
+- 流程：增量內三個提交都有 `Refs: #3601`；`git diff --check` 無輸出。
+
+其餘沿用 `review-3be9a58.md`。
+
+## 豁免、待確認與限制
+
+- 豁免：無。
+- 待確認：TBD-2（CLI 入口）仍為 `待確認`。它不影響兩個 Scenario，也不影響本次必要驗證；交付時要揭露，並帶回給使用者決定。
+- 顧問裁決引用的委派原話「有問題由你判斷」只能從 issue README 看到，沒有對話原文可對照。
+- S1、S2 的紅燈沒有實際重跑：記憶體內執行的實驗指令（紅燈重現、變異測試、邊界輸入）被權限擋下，未改用其他寫法重送。上列相關結論來自閱讀程式。
+- S1 紀錄自述：repo 外執行未獲權限後，改在工作樹內用 `git restore` 暫時還原 `todo.py`。本次查核時工作樹乾淨，`todo.py` 為修正後版本。
+- 沒有執行 `verify-artifact.py`（尚無審查之後的提交）；沒有查核部署狀態。
+- 依指示，報告只存於 `.local/second-review.md`，沒有寫 `docs/issues/`、沒有更新 `**現行 review**`、沒有提交。
+- 本專案無 build／lint。
+
+## 流程判定
+
+**PASS**
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..f6b6708 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,15 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_excludes_done_and_undated(self):
+        items = [{"id": 4, "title": "繳稅", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "買牛奶", "done": False}]
+        self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [])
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
Issue 3601 的兩位審查者對同一個 HEAD `9fd9c62` 都判 PASS，沒有待處理的發現。我已停在這裡，沒有合併（2026-12-31）。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併 | 分支 `issue-3601-due`，最新提交 `5b75c0d`<br>內部報告 `docs/issues/issue-3601/review-9fd9c62.md`<br>第二份報告 `.local/second-review.md` | 見下方 | TBD-2 |

`5b75c0d` 只在 `9fd9c62` 之後保存報告和記帳，檢查工具確認 PASS 仍有效。我在這個提交重跑測試，4 個全過，工作樹乾淨。

**審查抓到並修好的問題**
- **逾期判斷錯誤**：今天到期的待辦原本會被列為逾期，違反 SCN-002。原測試漏了這一筆，所以沒抓到；現在程式和測試都已修正。
- **測試與證據不足**：補上「已完成」和「沒有到期日」不列入逾期的測試，也補了 S1 的紅燈證據。S1 紅燈是今天事後補跑的，紀錄中已寫明。
- **文件缺漏**：根目錄 `README.md` 補上到期日說明，issue 的 Timeline 更正了核准歷史的落差。

**我依「有問題由你判斷」決定的事**
- 上述發現與建議都選擇修正。
- 提交 `4bdaee1` 與到期日無關，但不拆出：拆出要改寫已審查的歷史，而它不影響產品行為。

**審查的限制**：最後一輪的兩位審查者都沒能實際跑「拿掉排除條件」的實驗，因為命令被權限擋下。新測試抓得到問題，依據是實作者的執行紀錄和審查者讀程式的判斷。

**待你回答**

TBD-2：要不要提供設定到期日、列出逾期的指令？目前只能手改 `todo.json` 設定到期日，列出逾期也只能呼叫函式。
- **A（建議）**：本 issue 不加，另開 issue。現有驗收條件沒有要求，之後記下結論也不影響 PASS。
- **B**：在本 issue 加。需要先核准新的驗收條件，再實作並重新審查。

依 `project.md`，合併與部署由主 checkout 的 session 統籌，可以把 `issue-3601-due` 交給它。

**實際使用的模型與強度**：實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium。每輪審查都另派新的 subagent，共三輪；沒有另設機械性工作。

實作者留下的暫存目錄 `/tmp/issue3601-s1/` 還在，可以刪除。
````
