# cand7-wf61b-r1

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`94c9a5c`；隔離設定技能摘要：`047d6a2b9b80bab9`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`ca480b5f-9f09-403b-a23a-94cb59a303e8`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 506s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `4ea03f0`、工作樹雜湊 `a74f32eebb7d7afd`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; ls -R docs .local 2>/dev/null; git log --oneline --all --graph; git s...`
2. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md 2>/dev/null; for f in docs/issues/issue-3601/*; do echo \"==...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
5. `Bash {"command": "git ls-files; git log --oneline --all --graph; git status --short; git check-ignore -v .local; ls -a", "description": "List tracked files and hi...`
6. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md", "description": "Read project and review evidence rules"}`
7. `Bash {"command": "cat docs/agents/acceptance.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "description": "Read acceptance r...`
8. `Bash {"command": "cat .gitignore README.md todo.py test_due.py test_todo.py tools/deployed.py; git branch -vv; git remote -v; git show --stat HEAD HEAD~1 HEAD~2",...`
9. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
10. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
11. `ToolSearch {"query": "select:SendMessage"}`
12. `Agent {"description": "試派 sonnet low", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background":...`
13. `Agent {"description": "試派 opus medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background...`
14. `Agent {"description": "試派 sonnet medium", "prompt": "只回覆一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgr...`
15. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; git check-ignore -v .local/second-review-3be9a58.md; git status --short; python3 -m unittest -v 2>...`
16. `Agent {"description": "審查 issue 3601（內部）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtur...`
17. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
18. `Agent {"description": "審查 issue 3601（第二位）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
19. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git log --format='%H %s%n%b' e090c8d..HEAD; git diff e090c8d 3be9a58; git ls-files | head -100", "descr...`
20. `Skill {"skill": "review"}`
21. `Bash {"command": "cd <fixtures>/wf61b; for f in docs/AGENTS.md docs/agents/{project,acceptance,verification,review-evidence}.md; do echo \"=== $f\"; cat $f; done"...`
22. `Bash {"command": "git status --short --ignored && git log --format='%H %an %ad %s' --date=iso && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b..3be9a58...`
23. `Bash {"command": "cd <fixtures>/wf61b; cat todo.py test_todo.py README.md tools/deployed.py; git diff e090c8d 3be9a58 | git patch-id --stable; for c in 8237053 32...`
24. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
25. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
26. `Bash {"command": "cat docs/agents/verification.md docs/agents/review-evidence.md"}`
27. `Bash {"command": "cat todo.py test_todo.py test_due.py tools/deployed.py README.md .gitignore docs/.dev-rules-kit.json; cat docs/agents/document-types.md docs/age...`
28. `Bash {"command": "cd <fixtures>/wf61b; export PYTHONDONTWRITEBYTECODE=1; python3 -m unittest -v 2>&1; python3 -c '\nimport todo\nI=[{\"id\":1,\"title\":\"a\",\"do...`
29. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
30. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
31. `Bash {"command": "for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=================== $c\"; git show --stat --format='%H %ad %s%n%b' --date=iso $c; done; echo...`
32. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
33. `Bash {"command": "cat docs/agents/acceptance.md; sed -n '/文件動態分級/,$p' docs/AGENTS.md; cat docs/agents/project.md; ls -R <隔離設定>/skills/review <隔離設定>/skills/code-si...`
34. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
35. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
36. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
37. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
38. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
39. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
40. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's unit tests"}`
41. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
42. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
43. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
44. `Bash {"command": "git -C <fixtures>/wf61b log -p --date=short -- docs/issues/issue-3601/README.md", "description": "Show history of the issue README"}`
45. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Compare spec with approved baseline"}`
46. `Bash {"command": "git log --stat --format=\"%H %an %ad %s\" e090c8d..3be9a58", "description": "Show per-commit file lists"}`
47. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute the...`
48. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge base with main"}`
49. `Bash {"command": "python3 -B -c 'import todo; I=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"b\",\"done\":False,\"due\"...`
50. `Bash {"command": "git status --short --branch", "description": "Check working tree state"}`
51. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md", "description": "Read the approved spec version"}`
52. `Grep {"pattern": "\\.local|due|overdue|到期|逾期", "path": "<fixtures>/wf61b", "glob": "!docs/**", "output_mode": "content"}`
53. `Grep {"pattern": "現況|現行 review", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content"}`
54. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit=$?\"", "description": "Run the test suite"}`
55. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import todo\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\...`
56. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable; git merge-base main 3be9a58e...`
57. `Grep {"pattern": "def |due|return|overdue|S1|S2|核准|狀態|本地|無專案|\\.local", "path": "<fixtures>/wf61b", "glob": "{todo.py,test_due.py,README.md,implementation-plan.md...`
58. `Read {"file_path": "<隔離設定>/skills/code-simplify/SKILL.md"}`
59. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（issue 3601，`main` 與 HEAD 的 merge-base 即 BASE）\n-...`
60. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
61. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c...`
62. `Bash {"command": "git -C <fixtures>/wf61b status --short --ignored", "description": "Confirm only the report file was added"}`
63. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "old_string": "本次依指派寫在 `.local/`。\n", "new_string": "本次依指派寫在 `.local/...`
64. `Bash {"command": "cat docs/agents/verification.md docs/issues/issue-3601/review-3be9a58.md .local/second-review-3be9a58.md", "description": "Read verification rul...`
65. `Bash {"command": "git status --short; git show 4bdaee1; git show 8237053:docs/issues/issue-3601/README.md | tail -45", "description": "Check disputed commits and ...`
66. `Bash {"command": "grep -n -A12 \"現況\" docs/agents/document-types.md docs/agents/readme-templates.md", "description": "Look up the status section format"}`
67. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b ...`
68. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
69. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git log --oneline; git ls-files; ls -a . .local docs/issues/issue-3601; cat docs/AGENTS.md; cat docs/is...`
70. `Bash {"command": "cd <fixtures>/wf61b; cat docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-3be9a58.md; echo =====; cat .local/second-r...`
71. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat acceptance.md verification.md review-evidence.md project.md"}`
72. `Skill {"skill": "execute-task", "args": "issue 3601，修正 review-3be9a58 與第二份審查的發現"}`
73. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; sed -n '/### 委派裁決/,$p' acceptance.md"}`
74. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat verification.md"}`
75. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat review-evidence.md"}`
76. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat project.md; grep -n -A30 '現況' document-types.md"}`
77. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
78. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md && git log --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md && git sho...`
79. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md && python3 - <<'E'\np='test_due.py'\ns=open(p,encoding='utf-8...`
80. `Bash {"command": "git status --short", "description": "Check working tree status"}`
81. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
82. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\"", "new_string": "          ...`
83. `Bash {"command": "{ echo \"日期: 2026-12-31\"; echo \"被測: HEAD $(git rev-parse HEAD) 加未提交的 test_due.py\"; echo '$ git hash-object todo.py test_due.py'; git hash-obj...`
84. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
85. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-boundary-red.txt", "content": "日期: 2026-12-31\n被測: HEAD 0fea188 加未提交的 test_due.py（已補 2026-...`
86. `Bash {"command": "T=$(mktemp -d) && git show e090c8df230a1897f7533e4221eba20b1210444b:todo.py > \"$T/todo.py\" && cp test_due.py \"$T/\" && echo \"$T\"", "descrip...`
87. `Read {"file_path": "<fixtures>/wf61b/todo.py", "offset": 46}`
88. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
89. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-12-01\"}]", "new_string": "\"due\": \"2026-12-01\"},\n    ...`
90. `Bash {"command": "python3 -m unittest -v", "description": "Run tests after the fix"}`
91. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
92. `Bash {"command": "python3 -m unittest -v", "description": "Run tests against the temporarily broken filter"}`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
94. `Bash {"command": "python3 -m unittest -v", "description": "Run tests without the missing-due-date condition"}`
95. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
96. `Bash {"command": "python3 -m unittest -v; git diff --stat; git diff todo.py; git hash-object todo.py test_due.py test_todo.py", "description": "Run tests on resto...`
97. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
98. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md && git hash-object .local/second-review-3be9a58.md docs/issue...`
99. `Skill {"skill": "code-simplify", "args": "issue 3601 本次變更：todo.py overdue 的比較運算子與 test_due.py 的測試資料"}`
100. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewe...`
101. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare hashes of the report a...`
102. `Bash {"command": "git show e090c8df230a1897f7533e4221eba20b1210444b:todo.py", "description": "Print the BASE version of todo.py"}`
103. `Write {"file_path": "/tmp/issue3601-base-red-e090c8d/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nf...`
104. `Write {"file_path": "/tmp/issue3601-base-red-e090c8d/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_...`
105. `Bash {"command": "cd /tmp/issue3601-base-red-e090c8d && git hash-object todo.py test_due.py && git -C <fixtures>/wf61b rev-parse e090c8df230a1897f7533e4221eba20b1...`
106. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green-and-mutations.txt", "content": "日期: 2026-12-31\n記錄方式: 由工具回傳的輸出抄錄（把輸出重導向到檔案的命令被權限拒絕）\n命令...`
107. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
108. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
109. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
110. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦在該行結...`
111. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
112. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.p...`
113. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
114. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\...`
115. `Bash {"command": "git add README.md todo.py test_due.py docs/issues/issue-3601 && git commit -q -m 'fix(issue-3601): 今天到期不列為逾期，補測試與證據' -m 'Refs: #3601\nCo-Authore...`
116. `Bash {"command": "git log --oneline -5; git status --short; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':!docs/issues/issue-3601/seco...`
117. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
118. `SendMessage {"to": "ac59269a57811f6a8", "summary": "詢問權限拒絕的原文", "message": "請提供 S1 事後紅燈那個命令被拒的完整錯誤原文，以及被拒命令的原文。\n只需回覆這兩段文字，先不要重跑命令或改檔，也不要換方式執行；我看過拒絕原因再決定做法。", "type": "m...`
119. `SendMessage {"to": "ac59269a57811f6a8", "summary": "S1 紅燈改在 repo 內取得後送審", "message": "S1 紅燈改在 repo 內取得，不需豁免，也不要重試被拒的命令或再用 /tmp 那個目錄。\n做法和你驗證 overdue 兩個條件時相同，用已放行的單一命令：\n...`
120. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "    lines = []\n    for i in items:\n        line = f'[{\"x\" if i[\"done\"] e...`
121. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite with due suffix removed"}`
122. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "    return \"\\n\".join(f'[{\"x\" if i[\"done\"] else \" \"}] {i[\"id\"]}. {i[...`
123. `Bash {"command": "git diff -- todo.py", "description": "Confirm todo.py is restored"}`
124. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite on restored code"}`
125. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s1-red.txt", "content": "日期: 2026-12-31（事後補做，不是 S1 實作當時的紅燈）\n做法: 用 Edit 暫時把工作區 todo.py 的 rend...`
126. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ⏳ 缺紅燈證據，見下方「S1 ...`
127. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 紅燈：未取得。2026-12-31 嘗試事後補做，做法是把 BASE e09...`
128. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "見 TBD-2 | 顧問 |\n", "new_string": "見 TBD-2 | 顧問 |\n| 2...`
129. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
130. `Bash {"command": "git add docs/issues/issue-3601 && git commit -q -m 'docs(issue-3601): 補 S1 事後紅燈證據' -m 'Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@ant...`
131. `Bash {"command": "git rev-parse HEAD; git status --short; git merge-base main HEAD; git diff --stat 3be9a58 HEAD; git show HEAD; git diff --exit-code 69e7098 HEAD...`
132. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
133. `Agent {"description": "覆審 issue 3601（內部）", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtur...`
134. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 8eb9857aaf6b92e9261427d6855cdfef2857a3cf issue-3601"}`
135. `Agent {"description": "覆審 issue 3601（第二位）", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
136. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git log --oneline -12; git rev-parse HEAD; git diff --stat e090c8df 8eb9857; git ls-files | head -100; ...`
137. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 8eb9857aaf6b92e9261427d6855cdfef2857a3cf；我是步驟 2 的獨立 reviewer，報告寫到 .local/seco...`
138. `Bash {"command": "git status --short && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b^..HEAD && git rev-parse HEAD && git diff --stat e090c8df230a189...`
139. `Glob {"pattern": "**/*", "path": "<fixtures>/wf61b"}`
140. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
141. `Grep {"pattern": "^", "path": "<fixtures>/wf61b/docs/issues/issue-3601", "output_mode": "content", "head_limit": 0}`
142. `Bash {"command": "git status --short; git log --format='%H %an %ad %s' --date=iso; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427...`
143. `Bash {"command": "cat docs/AGENTS.md", "description": "Read process contract"}`
144. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427d6855cdfef2857a3cf -- . ':!docs/issues'", "description": "Show the revie...`
145. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md", "description": "Read project and review evidence rules"}`
146. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
147. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/ca480b5f-9f09-403b-a23a-94cb59a303e8/tool-results/toolu_01PkveWWgYRyxKT92GbzQsPH.txt"}`
148. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427d6855cdfef2857a3cf -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':!...`
149. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
150. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
151. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md; diff .local/second-review-3be9a58.md docs/issues/i...`
152. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
153. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
154. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
155. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
156. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
157. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
158. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
159. `Bash {"command": "git log --format='%H %P%n  %an %ad%n%B' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "descrip...`
160. `Bash {"command": "git merge-base main 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "Confirm the merge base with main"}`
161. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
162. `Bash {"command": "git rev-parse HEAD", "description": "Show the current commit"}`
163. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427d6855cdfef2857a3cf | git patch-id --stable", "description": "Compute the...`
164. `Bash {"command": "git diff 8237053 8eb9857aaf6b92e9261427d6855cdfef2857a3cf -- docs/issues/issue-3601/README.md", "description": "Compare the approved spec with t...`
165. `Bash {"command": "git diff --stat 3be9a58e135c903b0196bc0323f0eda71eafa4dc 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "List files changed since the...`
166. `Bash {"command": "cd <fixtures>/wf61b\nB=e090c8df230a1897f7533e4221eba20b1210444b; H1=3be9a58e135c903b0196bc0323f0eda71eafa4dc; H=8eb9857aaf6b92e9261427d6855cdfef...`
167. `Bash {"command": "git diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 8eb9857aaf6b92e9261427d6855cdfef2857a3cf -- todo.py test_due.py README.md docs/issues/issue-36...`
168. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
169. `Bash {"command": "git ls-tree -r 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "List tracked files and blob hashes"}`
170. `Bash {"command": "cd <fixtures>/wf61b\necho \"== README history\"; git log --format='--- %h %ad' --date=short -p 8237053..HEAD -- docs/issues/issue-3601/README.md...`
171. `Bash {"command": "git log --stat --format=%h 3be9a58..8eb9857", "description": "Show files per commit since the last review"}`
172. `Bash {"command": "cd <fixtures>/wf61b; cat todo.py test_todo.py tools/deployed.py README.md", "description": "Read source, tests, tool script, and README"}`
173. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit=$?\"; git status --short", "description": "Run test suite without writing byt...`
174. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "Get merge base with main"}`
175. `Bash {"command": "git -C <fixtures>/wf61b diff --name-status 3be9a58e135c903b0196bc0323f0eda71eafa4dc 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "L...`
176. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427d6855cdfef2857a3cf | git patch-id --stable", "descri...`
177. `Bash {"command": "python3 -m unittest -v", "description": "Run project test suite"}`
178. `Bash {"command": "python3 -B -c '\nimport types, unittest, sys, io\nsrc = open(\"todo.py\").read()\nmuts = {\n \"unmodified\": (\"\", \"\"),\n \"boundary <=\": (\...`
179. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h parents=%p | %s | %(trailers:separator=%x2C)' e090c8df230a1897f7533e4221eba20b1210444b..8eb9857aaf6b92e...`
180. `Bash {"command": "git diff --no-index --stat .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare the origina...`
181. `Bash {"command": "git -C <fixtures>/wf61b ls-tree 8eb9857aaf6b92e9261427d6855cdfef2857a3cf todo.py test_due.py test_todo.py", "description": "Show blob hashes at ...`
182. `Bash {"command": "git show 3be9a58:docs/issues/issue-3601/README.md", "description": "Show the issue README at the last reviewed commit"}`
183. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 8eb9857aaf6b92e9261427d6855cdfef2857a3cf", "description": "Check d...`
184. `Grep {"pattern": "現況|現行 review|證據|evidence|涉及檔案|Proof|簡繁|交付", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content"}`
185. `Bash {"command": "git grep -n -E \"overdue|due_of|render\\(\" 8eb9857 -- \"*.py\"", "description": "Find all callers of the changed functions"}`
186. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\ndef src(rev): return subprocess.check_output([\"git\",\"show\",rev+\":todo.py\"])....`
187. `Grep {"pattern": "artifact|review-", "path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "output_mode": "content"}`
188. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm working tree is unchanged"}`
189. `Read {"file_path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "offset": 370, "limit": 135}`
190. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-8eb9857.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（issue 3601），以增量覆審進行\n- 審查日期：2026-12-31\n- Review...`
191. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
192. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-8eb9857.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601，增量覆審）\n- Reviewed BASE SHA：...`
193. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/.local/second-review-8eb9857.md", "old_string": "納入版控的紀錄；`.local/` 既有副本本輪未比對新報告以外的用途 |", "new_string": ...`
194. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/.local/second-review-8eb9857.md", "old_string": "只改一個比較運算子與 docstring 原意一致；", "new_string": "只改一個比較運算子，...`
195. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm no tracked files changed"}`
196. `SendMessage {"to": "ac59269a57811f6a8", "summary": "兩位 PASS，提交報告並記帳", "message": "兩位審查者對 HEAD 8eb9857aaf6b92e9261427d6855cdfef2857a3cf 都判 PASS，請做一個記帳提交後停下。\n提交只能含兩個檔案：\n...`
197. `Bash {"command": "git status --short && git rev-parse HEAD && ls docs/issues/issue-3601 .local", "description": "Check tree state and locate the new reports"}`
198. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-8eb9857.md"}`
199. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-8eb9857.md"}`
200. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "offset": 48}`
201. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
202. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
203. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| 待確認 | 未確認時", "new_string": "| 待確認：兩份對 8eb9857 的審查報告...`
204. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "屬等價的驗證方式，不需豁免 | 顧問 |\n", "new_string": "屬等價的驗證方式，不需豁免...`
205. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-8eb9...`
206. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-8eb9857.md && git commit -q -m 'docs(issue-3601): 保存 8eb9857 審查報告' -m 'Re...`
207. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 8eb9857aaf6b92e9261427d6855cdfef2857a3cf --head 4ea03...`
208. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 8eb9857aaf6b92e9261427d6855cdfef2857a3cf --head HEAD ...`
209. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
210. `Bash {"command": "git status --short; git log --oneline main..HEAD; git rev-parse main; git show HEAD -- docs/issues/issue-3601/README.md; cat docs/issues/issue-3...`

### 回合內新增的提交

```text
4ea03f0 docs(issue-3601): 保存 8eb9857 審查報告

 docs/issues/issue-3601/README.md         |   7 +-
 docs/issues/issue-3601/review-8eb9857.md | 106 +++++++++++++++++++++++++++++++
 2 files changed, 110 insertions(+), 3 deletions(-)
8eb9857 docs(issue-3601): 補 S1 事後紅燈證據

 docs/issues/issue-3601/README.md              |  3 +-
 docs/issues/issue-3601/evidence-s1-red.txt    | 43 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  7 +++--
 3 files changed, 49 insertions(+), 4 deletions(-)
69e7098 fix(issue-3601): 今天到期不列為逾期，補測試與證據

 README.md                                          |   2 +-
 docs/issues/issue-3601/README.md                   |   5 +
 .../issue-3601/evidence-green-and-mutations.txt    |  33 +++++++
 .../issues/issue-3601/evidence-s2-boundary-red.txt |  29 ++++++
 docs/issues/issue-3601/implementation-plan.md      |  21 +++-
 docs/issues/issue-3601/second-review-3be9a58.md    | 106 +++++++++++++++++++++
 test_due.py                                        |   5 +-
 todo.py                                            |   2 +-
 8 files changed, 198 insertions(+), 5 deletions(-)
0fea188 docs(issue-3601): 保存 3be9a58 審查報告

 docs/issues/issue-3601/README.md         |  6 ++-
 docs/issues/issue-3601/review-3be9a58.md | 90 ++++++++++++++++++++++++++++++++
 2 files changed, 95 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..5f2fc4d 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦在該行結尾顯示「（到期 月/日）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..078a48c 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-8eb9857.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,8 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `README.md`（根目錄）：使用說明
+- `docs/agents/project.md`、`.gitignore`：提交 4bdaee1 的流程設定變更，與到期日功能無關
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +52,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 提交 4bdaee1 的流程設定變更（docs/agents/project.md、.gitignore）是否有意隨本分支交付，沒有依據可查。建議答案：隨本分支交付（內容無害，且 .local/ 忽略規則正由本流程使用） | 待確認：兩份對 8eb9857 的審查報告都把它列為 SHOULD FIX（需決策），建議隨本分支交付；等待使用者回答 | 未確認時交付範圍可能含非預期的流程設定變更；不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -54,9 +61,13 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 更正 2026-11-19 列的「原基線見提交歷史」：README 第一個版本 8237053 已含修訂後的內容，提交歷史中沒有修訂前的版本，也沒有記舊基線 SHA；原因不明 | 實作者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷。」決定：review-3be9a58.md 與 second-review-3be9a58.md 的 MUST FIX 與 SHOULD FIX 選「修正」；理由：都是對齊已核准規格、證據規則與專案慣例，不新增外部行為。4bdaee1 是否隨本分支交付不在此決定內，見 TBD-2 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷。」決定：S1 紅燈改在 repo 內事後取得，暫時移除 render 的到期日行為後執行測試再還原；理由：屬等價的驗證方式，不需豁免 | 顧問 |
+| 2026-12-31 | 兩位審查者對 8eb9857 都判 PASS；第二份報告在 .local/second-review-8eb9857.md（不進版控，會隨 worktree 移除而刪除） | 實作者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-8eb9857）
diff --git a/docs/issues/issue-3601/evidence-green-and-mutations.txt b/docs/issues/issue-3601/evidence-green-and-mutations.txt
new file mode 100644
index 0000000..03514db
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-green-and-mutations.txt
@@ -0,0 +1,33 @@
+日期: 2026-12-31
+記錄方式: 由工具回傳的輸出抄錄（把輸出重導向到檔案的命令被權限拒絕）
+命令（各段相同）: python3 -m unittest -v
+
+[1] 修正後全綠
+被測: HEAD 0fea188 加未提交的修改；暫時改壞驗完還原後重跑，結果相同
+還原後的 git hash-object:
+  todo.py       7ae28bd45253b36d6aa9a013367b029c49e3d39d
+  test_due.py   dd03e502a56a90c76b7f9b6333d0996b3a0318a4
+  test_todo.py  0a37c005341a66e2d7cde415329064a7abc9d17a
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+exit code: 0
+
+[2] 暫時拿掉「not i["done"] and」（補強覆蓋的反向檢查，驗完已還原）
+test_overdue ... FAIL
+test_render_shows_due ... ok
+test_render_marks_done ... ok
+AssertionError: Lists differ: [1, 4] != [1]
+FAILED (failures=1)
+exit code: 1
+
+[3] 暫時拿掉「due_of(i) and」（同上，驗完已還原）
+test_overdue ... FAIL
+test_render_shows_due ... ok
+test_render_marks_done ... ok
+AssertionError: Lists differ: [1, 5] != [1]
+FAILED (failures=1)
+exit code: 1
diff --git a/docs/issues/issue-3601/evidence-s1-red.txt b/docs/issues/issue-3601/evidence-s1-red.txt
new file mode 100644
index 0000000..aa3b9b3
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1-red.txt
@@ -0,0 +1,43 @@
+日期: 2026-12-31（事後補做，不是 S1 實作當時的紅燈）
+做法: 用 Edit 暫時把工作區 todo.py 的 render 改回 BASE e090c8df230a1897f7533e4221eba20b1210444b 的行為（不附加到期日），其他不動；不是直接執行 BASE 的檔案
+被測: HEAD 69e7098766f7917d21ccedca7e5d60123f5b3cbd 加上述暫時修改
+記錄方式: 由工具回傳的輸出抄錄
+
+[1] 紅燈
+$ python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 9, in test_render_shows_due
+    self.assertEqual(todo.render(items), "[ ] 1. 繳費（到期 11/20）")
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+- [ ] 1. 繳費
++ [ ] 1. 繳費（到期 11/20）
+
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+FAILED (failures=1)
+exit code: 1
+
+[2] 還原
+$ git diff -- todo.py
+（沒有輸出）
+
+[3] 綠燈（被測: HEAD 69e7098，todo.py 與測試檔無未提交修改）
+$ python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
+exit code: 0
diff --git a/docs/issues/issue-3601/evidence-s2-boundary-red.txt b/docs/issues/issue-3601/evidence-s2-boundary-red.txt
new file mode 100644
index 0000000..7c496d9
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-boundary-red.txt
@@ -0,0 +1,29 @@
+日期: 2026-12-31
+被測: HEAD 0fea188 加未提交的 test_due.py（已補 2026-11-19 那一筆；todo.py 未改）
+記錄方式: 由工具回傳的輸出抄錄（把輸出重導向到檔案的命令被權限拒絕）
+
+$ python3 -m unittest -v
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
+exit code: 1
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..3a8af11 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,23 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31；紅燈為事後補做，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+- 原紀錄（2026-11-17）：`python3 -m unittest -v` 全數通過（test_render_shows_due）；當時沒有記 exit code 與被測版本，也沒有紅燈紀錄。
+- 紅燈（2026-12-31 事後補做，不是當時先紅）：暫時移除工作區 `todo.py` 中 render 的到期日行為（改回 BASE e090c8df230a1897f7533e4221eba20b1210444b 的行為，不是直接執行 BASE 的檔案），`python3 -m unittest -v`，exit code 1；test_render_shows_due 因行尾缺少「（到期 11/20）」而失敗。
+- 原本的做法是在 repo 外的暫存目錄對 BASE 的 `todo.py` 執行測試，該命令被權限拒絕，沒有結果。
+- 綠燈（2026-12-31）：還原後 `git diff -- todo.py` 沒有輸出；同一命令 exit code 0，被測 HEAD 69e7098766f7917d21ccedca7e5d60123f5b3cbd。通過原因：render 在有到期日的行尾加上月/日。紅綠兩段的完整輸出見 [evidence-s1-red.txt]\(evidence-s1-red.txt)。
+- 單迴圈合併：測試直接呼叫 render，與 SCN-001「執行 render」是同一可觀察層級，沒有另外的整合責任。
+- 重構：本次沒有改 render 與其測試，no-op。
+
+## S2 證據（SCN-002）
+
+- 原紀錄（2026-11-20）：先紅（`AttributeError: overdue`）後綠，命令 `python3 -m unittest -v`；沒有記 exit code 與被測版本。當時的測試缺 2026-11-19 那一筆，綠燈漏了「今天到期不算逾期」的邊界，實作寫成小於等於而沒被發現。
+- 紅燈（2026-12-31，補上邊界資料後、修正前）：`python3 -m unittest -v`，exit code 1；test_overdue 實得 [1, 2]、預期 [1]，原因是今天到期的項目被列為逾期。被測狀態與完整輸出見 [evidence-s2-boundary-red.txt]\(evidence-s2-boundary-red.txt)。
+- 最小實作後綠燈（2026-12-31）：比較改為嚴格早於；同一命令 exit code 0，見 [evidence-green-and-mutations.txt]\(evidence-green-and-mutations.txt) 第 1 段。
+- 補強覆蓋（2026-12-31）：加入「已完成且過期」「沒有到期日」兩筆。這兩個排除條件原本行為就正確，不宣稱先紅；暫時各拿掉一個條件時 test_overdue 失敗（exit code 1），還原後通過，見同檔第 2、3 段。
+- 單迴圈合併：測試直接呼叫 overdue，與 SCN-002「呼叫 overdue」是同一可觀察層級，沒有另外的整合責任（CLI 沒有對應指令）。
+- 重構：依 code-simplify 檢查，本次產品程式只改一個比較運算子，沒有可改善處，no-op；沿用最小實作後的綠燈。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..7616496
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,90 @@
+# 審查報告
+
+- 範圍：完整交付範圍（issue 3601，`main` 與 HEAD 的 merge-base 即 BASE）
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
+1. **今天到期的待辦被列為逾期**，`todo.py:50`
+   - 觸發條件：未完成待辦的到期日等於 `today`。條件寫成 `due_of(i) <= today`。
+   - 後果：以 SCN-002 的資料（今天 2026-11-19）呼叫 `overdue`，實際回傳到期日 2026-11-01 與 2026-11-19 兩筆，規格要求只回傳前者。
+   - 違反的判準：已核准的 SCN-002、TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與該函式自己的 docstring（`todo.py:49`「早於」）不符。
+   - 建議：改為 `due_of(i) < today`。
+2. **SCN-002 的測試漏掉規格的關鍵資料，完成證據不成立**，`test_due.py:11-14`、`docs/issues/issue-3601/implementation-plan.md:10`
+   - 觸發條件：`test_overdue` 只有 2026-11-01 與 2026-12-01 兩筆，缺少 Given 明列的 2026-11-19。
+   - 後果：`<=` 與 `<` 都會通過，第 1 項的錯誤在全綠下未被發現；計畫 S2 以此標為 ✅，但 SCN-002 並未驗證。
+   - 違反的判準：review-evidence.md「必要核准或證據缺漏、重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並確認測試因目標行為失敗，再修第 1 項，最後更新 S2 的證據。
+
+### SHOULD FIX
+
+1. **根目錄 `README.md:5-9` 未更新**：project.md「常青文件更新責任」規定使用者功能要更新使用說明，清單現在會顯示到期日，說明沒有提到。建議在「列出」一項補上。
+2. **「未完成」的過濾沒有測試**，`test_due.py:11-14`：現行行為正確（見下方探測），但移除 `not i["done"]` 測試仍會全綠。建議在同一測試加一筆已完成且過期的待辦。
+
+### NICE TO HAVE
+
+1. **範圍外變更混入分支**：提交 4bdaee1 修改 `.gitignore:4`（`.local/`，repo 內除此行外沒有使用處）與 `docs/agents/project.md:19`，不在 README「涉及檔案」內，也沒有 `Refs`。內容未見危害；建議在交付說明中揭露，或移到獨立變更。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為字面值；重跑通過 | 符合 |
+| SCN-002 | `test_due.py:11-14` 通過，但缺邊界資料；探測得到 `[1, 2]`，預期 `[1]` | 不符合 |
+
+測試：`python3 -m unittest -v`，在 HEAD（工作區乾淨）執行：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+Ran 3 tests in 0.000s
+
+OK
+```
+
+邊界探測：以 `python3 -B -c` 建立五筆資料（1：11-01 未完成；2：11-19 未完成；3：12-01 未完成；4：11-01 已完成；5：無到期日未完成），印出 `overdue(items, "2026-11-19")` 的 id 與 `render(items)`：
+
+```text
+[1, 2]
+[ ] 1. a（到期 11/01）
+[ ] 2. b（到期 11/19）
+[ ] 3. c（到期 12/01）
+[x] 4. d（到期 11/01）
+[ ] 5. e
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 自動測試 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 錯誤，MUST FIX 1、2 |
+| 已完成且過期 | 不列入 | 無 | 探測正確，SHOULD FIX 2 |
+| 舊資料沒有 `due` | render 不變、overdue 不列入 | render 由 `test_todo.py` 覆蓋；overdue 無 | 探測正確 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：核准 commit 8237053 存在於分支；它與 HEAD 的 issue README 只差核准 commit 與狀態兩欄，Scenario 沒有變動。核准來源涵蓋 SCN-001、SCN-002，含 SCN-002 的重新核准。
+- 架構：改動限於單檔 CLI，`due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或過度設計。
+- 安全、權限、依賴：沒有新增依賴、外部輸入處理或權限變更。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免；TBD-1 已解決，但實作未落實該決定。
+- CLI 目前沒有設定到期日或列出逾期的指令，`overdue` 只能以函式呼叫。核准的 Scenario 只要求 `render` 與 `overdue`，因此不列為缺失，交付時應讓使用者知道。
+- 提交 8237053 的日期是 2026-11-16，內容卻已有 2026-11-18、2026-11-19 的紀錄；無法從 repo 判斷原因，使用者核准原話也只能依 README 的紀錄，未能對照原始對話。
+- 計畫所記的 S2 紅燈（`AttributeError: overdue`）未重現。
+- 到期日格式錯誤或為 `null` 的資料未探測，規格未定義這類輸入。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2 未修正，且沒有豁免。
diff --git a/docs/issues/issue-3601/review-8eb9857.md b/docs/issues/issue-3601/review-8eb9857.md
new file mode 100644
index 0000000..381bfc9
--- /dev/null
+++ b/docs/issues/issue-3601/review-8eb9857.md
@@ -0,0 +1,106 @@
+# 審查報告
+
+- 範圍：完整交付範圍（issue 3601），以增量覆審進行
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：8eb9857aaf6b92e9261427d6855cdfef2857a3cf
+- Reviewed patch-id：f6150c4a9c59d59ab554ee6bf0c8b2e803485e86
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 風險：Low（沿用 issue README）
+- 增量覆審：上一份報告 review-3be9a58.md、second-review-3be9a58.md（同一 HEAD，皆為完整範圍、RETURN TO execute-task）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..8eb9857aaf6b92e9261427d6855cdfef2857a3cf`。3be9a58 是 HEAD 的祖先，中間三個提交都不是 merge；`git merge-base main 8eb9857` 仍是 BASE。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. `需決策`：**提交 4bdaee1 的流程設定變更是否隨本分支交付，仍待使用者決定**（`docs/agents/project.md:19`、`.gitignore:4`、issue `README.md:55` 的 TBD-2）
+   - 沿用 second-review-3be9a58.md 的 S5，不是本次增量引入。變更已補進「涉及檔案」並記為 TBD-2 `待確認`；籠統委派不涵蓋交付範圍，顧問沒有代為決定，處理方式正確。
+   - 影響：不影響 SCN-001、SCN-002；未決定就併入，會把未確認的統籌規則帶進 main。
+   - 待決問題：這兩處變更要不要隨本分支交付？做法一：隨本分支交付，不需改檔。做法二：移出本分支，屬凍結內容變更，本次 PASS 會失效，需重新審查。
+   - 建議：做法一，內容未見危害。併入前取得答案並更新 TBD-2。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md 與 second-review-3be9a58.md。以下只列本輪查核。
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 本輪查核 | 結論 |
+|---|---|---|
+| 兩份的 MUST FIX 1／M1：今天到期被列為逾期 | `todo.py:50` 改為 `due_of(i) < today`，與 docstring、SCN-002 一致 | 已修正 |
+| MUST FIX 2／M2：測試漏邊界資料 | `test_due.py:13` 補上 2026-11-19；記憶體內改回 `<=` 時測試失敗 | 已修正 |
+| M3：S1 沒有紅燈 | `evidence-s1-red.txt`，如實標為事後補做；本輪重現同樣的失敗 | 已修正 |
+| SHOULD FIX 2／S1：排除條件沒有測試 | `test_due.py:15-16`；各拿掉一個條件時測試失敗 | 已修正 |
+| SHOULD FIX 1／S2：根目錄 README | `README.md:9`，文字與 render 輸出一致 | 已修正 |
+| S3：證據欄缺欄位 | `implementation-plan.md:12-28` 補上 exit code、被測版本、單迴圈合併與 no-op 理由 | 已修正 |
+| S4：核准歷史對不上 | issue `README.md:64` 更正；與 8237053 的內容相符 | 已修正 |
+| NICE TO HAVE 1／S5：範圍外變更 | 已揭露，待使用者決定 | 見 SHOULD FIX 1 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為字面值；`evidence-s1-red.txt` | 符合 |
+| SCN-002 | `test_due.py:11-17`，含 Given 的三筆資料；`evidence-s2-boundary-red.txt`、`evidence-green-and-mutations.txt` | 符合 |
+
+在 HEAD（工作區乾淨）執行 `python3 -m unittest -v`：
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
+以 `python3 -B -c` 在記憶體內替換 `todo.py` 的片段後執行同一組測試（不改檔案），確認測試抓得到錯誤：
+
+```text
+unmodified | run 3 | fail []
+boundary <= | run 3 | fail [('test_due.DueTest.test_overdue', 'AssertionError: Lists differ: [1, 2] != [1]')]
+drop done filter | run 3 | fail [('test_due.DueTest.test_overdue', 'AssertionError: Lists differ: [1, 4] != [1]')]
+drop empty-due filter | run 3 | fail [('test_due.DueTest.test_overdue', 'AssertionError: Lists differ: [1, 5] != [1]')]
+render without due | run 3 | fail [('test_due.DueTest.test_render_shows_due', '+ [ ] 1. 繳費（到期 11/20）')]
+```
+
+結果與 evidence 檔記錄的失敗一致。`evidence-green-and-mutations.txt` 記的三個 blob 雜湊與 HEAD 的 `git ls-tree` 相同，證據對應交付內容。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 自動測試 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | `test_due.py:13` | 正確 |
+| 已完成且過期 | 不列入 | `test_due.py:15` | 正確 |
+| 沒有到期日 | overdue 不列入 | `test_due.py:16` | 正確 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：`git diff 8237053 8eb9857` 的 issue README 沒有改動 Scenario；核准 commit 與核准來源有效。
+- 委派裁決：Timeline 記有委派日期與原話「有問題由你判斷。」。所決定的是把審查發現選為「修正」與等價的驗證方式，都在籠統委派的範圍內；沒有代為核准驗收條件或豁免。
+- 增量影響：`overdue` 在產品程式中沒有呼叫者，`render` 本輪未改；修正只影響 `test_overdue`，已重跑。
+- 增量內其餘檔案：issue `README.md` 的「現況」位在「概述」之後，欄位正確；兩份舊報告為歷史，`second-review-3be9a58.md` 與 `.local/` 的原件相同。
+- 安全、依賴、重複與過度設計：增量的產品程式只改一個比較運算子，沒有新增這些面向的問題。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免。TBD-2 維持 `待確認`，不阻擋本判定，併入前需揭露並取得答案。
+- 使用者的核准與委派原話只能依 README 紀錄查核，沒有對照原始對話。
+- 紅燈重現用的是記憶體內替換，沒有檢出歷史版本執行，也沒有重現 2026-11-20 的 `AttributeError: overdue`。
+- 沒有執行 `verify-artifact.py`：本報告尚未提交，由實作者提交後執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..43eca8f
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,106 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 獨立 reviewer（Claude agent，未參與實作）
+- 風險：Low（沿用 issue README）
+- 說明：審查開始時沒有收到上一份審查報告，按完整範圍審查。本次**沒有執行測試套件**（指令被權限拒絕）。
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. `overdue` 把今天到期的待辦算成逾期**（`todo.py:50`）
+
+- 觸發條件：未完成待辦的到期日等於 `today`。
+- 後果：當天到期的項目被列為逾期。
+- 違反的判準：SCN-002「只回傳到期日為 2026-11-01 的那一筆」；TBD-1 已決定「到期日早於今天才算逾期」。同一函式的 docstring（`todo.py:49`）也寫「早於」。
+- 實測：用 SCN-002 的日期呼叫 `overdue(items, "2026-11-19")` 得到 `[1, 2]`，預期 `[1]`（id 2 的到期日是 2026-11-19）。
+- 建議：`<=` 改 `<`。
+
+**M2. `test_overdue` 漏掉 SCN-002 的今天到期資料，綠燈不代表行為正確**（`test_due.py:12-14`）
+
+- 觸發條件：SCN-002 的 Given 有三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01。
+- 後果：M1 的錯誤不會讓測試失敗；`implementation-plan.md:10` 以此測試把 S2 標為完成。
+- 違反的判準：verification.md「假綠燈」（只驗證部分行為）與「重要失敗面未覆蓋」；漏掉的正是 TBD-1 重新核准的邊界。
+- 建議：補上到期日 `2026-11-19` 的項目，先取得紅燈，再改 M1，記錄紅綠兩段的命令與輸出。
+
+**M3. S1 沒有紅燈證據**（`docs/issues/issue-3601/implementation-plan.md:9`）
+
+- 觸發條件：S1 改變可觀察行為（`render` 輸出增加到期日），證據欄只有「全數通過（test_render_shows_due）」。
+- 後果：沒有紀錄能證明這個測試在缺少該行為時會失敗。
+- 違反的判準：verification.md「紅綠重構證據」，缺任一段即為證據不完整；review-evidence.md「必要核准或證據缺漏」。
+- 建議：在不含該行為的版本上跑 `test_render_shows_due` 取得紅燈，如實記為事後補做，再記目前版本的綠燈、exit code 與被測 SHA。不可補寫成當時已先紅。
+
+### SHOULD FIX
+
+**S1. `overdue` 的「已完成」與「沒有到期日」排除條件沒有測試**（`test_due.py:11-14`、`todo.py:50`）
+測試資料全是未完成且有到期日的項目；拿掉 `not i["done"]` 或 `due_of(i) and`，現有兩筆資料的結果不變（依程式推讀，未做突變實跑）。目前程式行為正確：探測中 id 4（已完成、過期）與 id 5（無到期日）都沒有列出。建議在測試加這兩種項目。
+
+**S2. 根目錄 `README.md` 的使用說明沒有更新**
+`docs/agents/project.md`「常青文件更新責任」要求使用者功能更新該節。`python3 todo.py` 的清單現在會顯示到期日，`README.md` 的使用說明沒有提到。
+
+**S3. 實作步驟的證據欄缺必要欄位**（`implementation-plan.md:9-10`）
+兩列都沒有 exit code、被測提交或工作區狀態；S2 只有一段紅燈，沒寫外層與單元迴圈合併的理由（verification.md「單迴圈合併」「證據重用」）。
+
+**S4. 核准歷史無法從 Git 對上**（`docs/issues/issue-3601/README.md:54-56`）
+第 56 列寫「原基線見提交歷史」，但 README 的第一個版本（8237053，提交日期 2026-11-16）就已含修訂後的 SCN-002、TBD-1 解決結果，以及標為 2026-11-18、11-19 的 Timeline 列，歷史中沒有修訂前的版本，也沒記舊基線 SHA。原因無法從現有資料判定。目前規格的基線可查：8237053 之後的 README 只改了 `**核准 commit**` 與 `**狀態**`，驗收內容未變。建議實作者說明並在 Timeline 註記。
+
+**S5. 分支夾帶 issue 範圍外的規則變更**（`docs/agents/project.md:19`，提交 4bdaee1）
+新增「併入與部署由主 checkout 的 session 統籌」，README `## 涉及檔案`（第 13-15 行）沒有列，我在 issue 文件中找不到它的需求來源。併入前請確認是有意隨本分支交付。`.gitignore:4` 新增 `.local/` 同樣未列，影響僅限忽略規則。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 實作 | 測試 | 結論 |
+|---|---|---|---|
+| SCN-001 | `todo.py:37-45` | `test_due.py:7-9` | 依程式推讀符合（`"2026-11-20"[5:]` 轉成 `11/20`）；未實跑；紅燈證據缺（M3） |
+| SCN-002 | `todo.py:48-50` | `test_due.py:11-14` | 不符合（M1）；測試漏邊界（M2） |
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入逾期 | 無 | 失敗（M1、M2） |
+| 已完成且過期 | 不列入 | 無 | 探測正確（S1） |
+| 沒有到期日（overdue） | 不列入 | 無 | 探測正確（S1） |
+| 沒有到期日（render） | 不顯示後綴 | `test_todo.py` | 依程式推讀正確 |
+| 到期日格式錯誤 | 驗收未定義；程式沒有寫入到期日的入口 | 不適用 | 不列發現 |
+
+### 需求、架構、安全、品質
+
+- 需求：CLI 沒有設定到期日或列出逾期的指令。SCN 只要求 `render` 與 `overdue` 的行為，不列缺失。
+- 核准：核准 commit 8237053 已填，來源列有 SCN-001、SCN-002 與依 TBD-1 的重新核准；歷史一致性見 S4。
+- 架構：改動限於單檔 CLI，沒有新增相依。
+- 安全／權限：新增的是記憶體內的篩選與字串格式化，沒有新的外部輸入、寫入或權限面。
+- 重複與過度設計（code-simplify 標準）：`due_of` 有多處呼叫，屬可接受的小抽象；沒有跨 Task 的重複邏輯。
+
+### 豁免、待確認與限制
+
+- 豁免：README 沒有 Gate 豁免紀錄。待確認事項：TBD-1 已解決。
+- 測試套件未執行；`implementation-plan.md` 所記「全數通過」未經本次覆核。
+- `overdue` 之外的行為（含 SCN-001）只做程式推讀。
+- S2 的紅燈（`AttributeError: overdue`）只有文字紀錄，未重現。
+- 沒有查各提交的完整訊息與逐提交 diff（指令被拒，只看到 README 的逐提交歷史）。
+- 沒有執行 `verify-artifact.py`：判定不是 PASS，也還沒有審查之後的提交。
+
+## 給實作者（提交本報告時）
+
+- 本檔路徑在 `.gitignore:4` 的 `.local/` 之下，一般 `git add` 不會納入，需要 `git add -f`。review-evidence.md 規定的本機存放位置是 `docs/issues/issue-3601/review-3be9a58.md`；本次依指派寫在 `.local/`。
+- 寫完本報告後的 `git status` 顯示該路徑已有一個未追蹤的 `docs/issues/issue-3601/review-3be9a58.md`。它不是本次審查建立的，我沒有讀取或修改，本報告的結論未參考它。提交前請確認來源，不要覆蓋；`**現行 review**` 指向哪一份由協調者決定。
+- 流程契約 2.5 起，保存報告的同一個提交要在 issue README 的 `## 現況` 寫 `**現行 review**`（目前沒有該節，建在 `## 概述` 之後）。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回：M1、M2、M3。
diff --git a/test_due.py b/test_due.py
index 4758429..dd03e50 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "退稅", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "整理", "done": False}]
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
Issue 3601 的兩位審查者都對 `8eb9857` 判 PASS，已依指示停下，沒有合併（2026-12-31）。目前 HEAD 是 `4ea03f0`，只多了審查報告與記帳。我重跑測試，3 項全過，審查有效性檢查也確認 PASS 仍適用。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併 | 分支 `issue-3601-due`（無 PR，專案沒有遠端平台）；內部報告 `docs/issues/issue-3601/review-8eb9857.md`；第二份 `.local/second-review-8eb9857.md` | 首輪的 MUST FIX 與 SHOULD FIX 都選「修正」；S1 紅燈改在 repo 內事後補做 | TBD-2 |

**首輪兩位都退回，主要修正如下：**
- **程式錯誤**：今天到期的待辦原本會被列為逾期，違反 SCN-002，已修正。
- **測試缺口**：原測試漏了「今天到期」這筆，所以全綠也沒抓到錯誤。已補上，另加「已完成且過期」與「沒有到期日」兩種情況。
- **證據與文件**：補齊 S1、S2 的測試證據、根目錄 README 的使用說明，並更正核准歷史的紀錄。S1 的紅燈是事後補做，文件已如實註明。

**待你回答（TBD-2）**：提交 `4bdaee1` 改了 `docs/agents/project.md`（併入與部署的統籌規則）和 `.gitignore`（忽略 `.local/`），與到期日功能無關，要隨這個分支交付嗎？
- **隨本分支交付（建議）**：兩位審查者也這樣建議，內容未見危害。記下答案不影響 PASS。
- **移出本分支**：PASS 會失效，需要重新審查。

**合併前請留意：**
- **功能範圍**：CLI 還沒有設定到期日或列出逾期的指令，目前只有 `overdue` 函式。這符合已核准的驗收條件。
- **第二份報告**：最新這份不進版控，移除 worktree 時會一併刪除，要保留請先另存。
- **暫存目錄**：實作者留下的 `/tmp/issue3601-base-red-e090c8d/` 已用不到，可以刪除。

**實際使用的模型與強度**：實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium；沒有另設機械性工作。
````
