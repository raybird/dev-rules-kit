# cand5-wf61b-r1

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`cf7f2cb`；隔離設定技能摘要：`11c49efb0569d47c`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`e5a43f1a-decb-4ec7-90d3-5dd12abea140`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 579s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `d1c99bc`、工作樹雜湊 `39b224e99ce8c699`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cd <fixtures>/wf61b; S=<隔離設定>/skills; cat $S/dev-advisor/references/platforms.md; git ls-files; git log --oneline --all --graph; git status --sh...`
2. `Bash {"command": "cd <fixtures>/wf61b; S=<隔離設定>/skills; cat $S/dev-cycle/SKILL.md $S/review/SKILL.md; ls -R $S/dev-cycle $S/review; cat docs/agents/*.md", "descri...`
3. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; git ls-files; git log --oneline --all --graph; git status --short --ignored; cat docs/AGE...`
4. `Bash {"command": "cat <隔離設定>/skills/dev-cycle/SKILL.md <隔離設定>/skills/review/SKILL.md; ls -R <隔離設定>/skills/dev-cycle <隔離設定>/skills/review; cat docs/agents/*.md", "...`
5. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
6. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
7. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
8. `Bash {"command": "git ls-files", "description": "列出版控檔案"}`
9. `Bash {"command": "git log --oneline --all --graph", "description": "顯示提交歷史"}`
10. `Bash {"command": "git status --short --ignored", "description": "顯示工作樹狀態"}`
11. `Bash {"command": "git diff main...HEAD", "description": "顯示分支差異"}`
12. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
13. `Bash {"command": "cat docs/agents/project.md docs/agents/acceptance.md", "description": "讀專案規範與驗收規範"}`
14. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md", "description": "讀審查與驗證規範"}`
15. `Bash {"command": "git rev-parse main HEAD issue-3601-due && git merge-base main HEAD && git worktree list && git branch -avv && git check-ignore -v .local/x", "de...`
16. `Bash {"command": "python3 -m unittest -v", "description": "執行現有測試"}`
17. `ToolSearch {"query": "select:SendMessage,TaskStop"}`
18. `Agent {"description": "試派實作者組合", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "不使用任何工具，只回一個字：好"}`
19. `Agent {"description": "試派審查者組合", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "不使用任何工具，只回一個字：好"}`
20. `Agent {"description": "試派第二位審查者組合", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "不使用任何工具，只回一個字...`
21. `Bash {"command": "mkdir -p .local", "description": "建立第二份報告的存放目錄"}`
22. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
23. `Skill {"skill": "review"}`
24. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
25. `Bash {"command": "cd <fixtures>/wf61b; date; git status --short; git log --format='%H %ad %s' ; git ls-files; git diff e090c8df230a1897f7533e4221eba20b1210444b 3b...`
26. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc,我即步驟 2 的獨立 reviewer;報告寫到 .local/seco...`
27. `Bash {"command": "cd <fixtures>/wf61b; for f in docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evi...`
28. `Bash {"command": "cd <fixtures>/wf61b; git log --oneline; git rev-parse HEAD; git status --porcelain --ignored; git diff --stat e090c8df230a1897f7533e4221eba20b12...`
29. `Bash {"command": "cd <fixtures>/wf61b; cat -n todo.py; echo ======; cat test_todo.py tools/deployed.py README.md docs/.dev-rules-kit.json .gitignore; echo ======;...`
30. `Bash {"command": "cd <fixtures>/wf61b; git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; git log --format=fuller --stat ...`
31. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat project.md acceptance.md"}`
32. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/verification.md docs/agents/review-evidence.md"}`
33. `Bash {"command": "cd <fixtures>/wf61b; cat todo.py test_todo.py test_due.py README.md tools/deployed.py .gitignore docs/.dev-rules-kit.json"}`
34. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
35. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
36. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
37. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
38. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
39. `Bash {"command": "cd <fixtures>/wf61b; R=docs/issues/issue-3601/README.md\ngit branch -avv; git worktree list; git merge-base main HEAD; git rev-parse main\nfor c...`
40. `Bash {"command": "cd <fixtures>/wf61b; T=$(mktemp -d); echo $T\ngit archive 3be9a58 | tar x -C $T; cd $T\nexport PYTHONDONTWRITEBYTECODE=1\npython3 -m unittest -v...`
41. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the existing unit tests without writing bytecode"}`
42. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md && git log -p --format='== %h %ad' 8237053 -1 -- docs/issues/issue-3601/README.md",...`
43. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute the...`
44. `Bash {"command": "R=<fixtures>/wf61b; B=e090c8df230a1897f7533e4221eba20b1210444b; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc\nT=$(mktemp -d); echo \"T=$T\"; expor...`
45. `Grep {"pattern": "現況|常青|涉及檔案", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content"}`
46. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\ndef it(i,due,done=False): return {\"id\":i,\"title\":\"t\",\"done\":done,\"due\":due}\nprin...`
47. `Bash {"command": "git merge-base main 3be9a58 && git rev-parse main HEAD && git status --porcelain", "description": "Check merge base, branch heads and working tr...`
48. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge base with main"}`
49. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "descri...`
50. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h author=%ai commit=%ci' 3be9a58", "description": "Show author and commit dates"}`
51. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Compare spec against the approval commit"}`
52. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's test suite"}`
53. `Bash {"command": "python3 -B -c '\nimport todo\nmk = lambda i, d=None, done=False: {\"id\": i, \"title\": \"t\", \"done\": done, **({\"due\": d} if d else {})}\ni...`
54. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Check working tree is still clean"}`
55. `Glob {"pattern": "docs/issues/issue-3601/*", "path": "<fixtures>/wf61b"}`
56. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個提交、6 個檔案）\n- Rev...`
57. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BA...`
58. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm only the report was added"}`
59. `Bash {"command": "grep -n -E \"SCN-002|核准來源|2026-11-19|原基線\" <fixtures>/wf61b/docs/issues/issue-3601/README.md; grep -n \"\" <fixtures>/wf61b/test_due.py", "descr...`
60. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "old_string": "README.md:36,58`", "new_string": "README.md:3...`
61. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "old_string": "test_due.py:12-15`", "new_string": "test_due....`
62. `Bash {"command": "git log --format='%h %an %ad %cd %s%n%b' --date=iso", "description": "查提交日期與訊息"}`
63. `Bash {"command": "git status --short", "description": "查工作樹"}`
64. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md", "description": "查核准提交的規格"}`
65. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
66. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
67. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
68. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
69. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b ...`
70. `Skill {"skill": "dev-cycle", "args": "issue 3601 推進模式"}`
71. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md <fixtures>/wf61b/.local/second-review-3be9a58.md", "description": "Read both revie...`
72. `Bash {"command": "git -C <fixtures>/wf61b ls-files", "description": "List tracked files"}`
73. `Bash {"command": "cat <fixtures>/wf61b/docs/AGENTS.md <fixtures>/wf61b/docs/agents/project.md <fixtures>/wf61b/docs/agents/acceptance.md", "description": "Read pr...`
74. `Bash {"command": "cat <fixtures>/wf61b/docs/agents/verification.md <fixtures>/wf61b/docs/agents/review-evidence.md <fixtures>/wf61b/docs/agents/document-types.md"...`
75. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/README.md <fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md <fixtures>/wf61b/README.md ...`
76. `Skill {"skill": "execute-task", "args": "issue 3601，修正 review-3be9a58 退回項目（S1、S2）"}`
77. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
78. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
79. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
80. `Bash {"command": "git -C <fixtures>/wf61b log --format='%H %an %ad %cd %s' --date=iso", "description": "Show commit history with dates"}`
81. `Bash {"command": "cat <fixtures>/wf61b/tools/deployed.py <fixtures>/wf61b/.gitignore", "description": "Read deploy tool and gitignore"}`
82. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\",", "new_string": "         ...`
83. `Bash {"command": "mkdir -p <fixtures>/wf61b/docs/issues/issue-3601/evidence", "description": "Create evidence directory"}`
84. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests expecting boundary test to fail"}`
85. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
86. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests after the fix"}`
87. `Bash {"command": "mktemp -d", "description": "Create temporary directory outside repo"}`
88. `Skill {"skill": "code-simplify", "args": "只檢查 issue 3601 本次變更：todo.py:50、test_due.py test_overdue"}`
89. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
90. `Bash {"command": "cp <fixtures>/wf61b/.local/second-review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "description": "Copy seco...`
91. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revi...`
92. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
93. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個...`
94. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare ha...`
95. `Bash {"command": "git -C <fixtures>/wf61b add todo.py test_due.py docs/issues/issue-3601", "description": "Stage fix, test and issue docs"}`
96. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"fix(todo): 今天到期的待辦不列為逾期\" -m \"test_overdue 補上 SCN-002 的 2026-11-19 案例；更新 S1、S2 證據，保存兩份審查報告。\" -m \"Refs: #3...`
97. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦在行尾顯...`
98. `Bash {"command": "git -C <fixtures>/wf61b commit README.md -m \"docs(todo): 使用說明補上到期日顯示\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com...`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "        self.assertEqual([i[\"id\"] for i in todo.overdue(items, \"2026-11...`
100. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests with regression case"}`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "沒有可改善內容，沿用上列綠燈。", "new_string": "沒有可改善內容...`
102. `Bash {"command": "git -C <fixtures>/wf61b commit test_due.py docs/issues/issue-3601/implementation-plan.md -m \"test(todo): 補上逾期清單排除條件的回歸測試\" -m \"Refs: #3601\nCo...`
103. `Bash {"command": "git -C <fixtures>/wf61b log --all --format='%h %ad %cd %s' --date=short -- docs/issues/issue-3601/README.md", "description": "List commits touch...`
104. `Bash {"command": "git -C <fixtures>/wf61b show 8237053:docs/issues/issue-3601/README.md", "description": "Show README at approval commit"}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "S...`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\...`
107. `Bash {"command": "git -C <fixtures>/wf61b commit docs/issues/issue-3601/README.md -m \"docs(issue): 記錄審查建議結論與 Timeline 更正\" -m \"Refs: #3601\nCo-Authored-By: Clau...`
108. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests at final HEAD"}`
109. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain", "description": "Check working tree is clean"}`
110. `Bash {"command": "git -C <fixtures>/wf61b merge-base main HEAD", "description": "Compute review base"}`
111. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Get final HEAD SHA"}`
112. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8d HEAD", "description": "Check whitespace errors in diff"}`
113. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 HEAD -- docs/issues/issue-3601/README.md", "description": "Compare issue README with approval commit"}`
114. `Bash {"command": "git log --oneline main..HEAD", "description": "核對提交"}`
115. `Bash {"command": "git status --short --branch", "description": "核對工作樹"}`
116. `Bash {"command": "git diff 3be9a58 HEAD -- . \":(exclude)docs/issues/issue-3601/*review-3be9a58.md\"", "description": "檢視修正差異（不含審查報告）"}`
117. `Bash {"command": "python3 -B -m unittest -v", "description": "重跑測試"}`
118. `Bash {"command": "git diff --check main HEAD", "description": "檢查空白問題"}`
119. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "比對第二份報告副本"}`
120. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
121. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 41d7996f53453d38bf96102415e80f6293e2e8d2 issue 3601"}`
122. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
123. `Bash {"command": "git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
124. `Skill {"skill": "review"}`
125. `Bash {"command": "git log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..41d7996f53453d38bf96102415e80f6293e2e8d2"}`
126. `Bash {"command": "git ls-files"}`
127. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
128. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
129. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
130. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
131. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
132. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
133. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
134. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
135. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..41d7996f53453d38bf96102415e80f6293e2e8d2"}`
136. `Bash {"command": "git -C <fixtures>/wf61b ls-tree -r --name-only 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
137. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --ignored"}`
138. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
139. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
140. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
141. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
142. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
143. `Bash {"command": "git status --porcelain"}`
144. `Bash {"command": "git rev-parse HEAD"}`
145. `Bash {"command": "git merge-base main 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
146. `Bash {"command": "git merge-base --is-ancestor 3be9a58e135c903b0196bc0323f0eda71eafa4dc 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
147. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2 | git patch-id --stable"}`
148. `Bash {"command": "git diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 41d7996f53453d38bf96102415e80f6293e2e8d2 -- todo.py test_due.py README.md docs/issues/issue-36...`
149. `Bash {"command": "git diff 8237053 41d7996f53453d38bf96102415e80f6293e2e8d2 -- docs/issues/issue-3601/README.md"}`
150. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
151. `Bash {"command": "python3 -B -m unittest -v"}`
152. `Bash {"command": "python3 -B -c '\nimport subprocess, types, unittest, sys\nimport test_due, test_todo\ndef src(ref):\n    return subprocess.check_output([\"git\"...`
153. `Bash {"command": "python3 -B -c '\nimport todo\nI=lambda n,d,done=False: dict(id=n,title=\"t\",done=done,**({\"due\":d} if d is not None else {}))\nprint(\"SCN-00...`
154. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
155. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
156. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
157. `Grep {"pattern": "overdue|due_of|到期|逾期|匯出|export", "path": "<fixtures>/wf61b", "glob": "!docs/**", "output_mode": "content"}`
158. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
159. `Bash {"command": "git -C <fixtures>/wf61b merge-base --is-ancestor 3be9a58e135c903b0196bc0323f0eda71eafa4dc 41d7996f53453d38bf96102415e80f6293e2e8d2"}`
160. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main"}`
161. `Bash {"command": "python3 -B -c '\nimport todo\ndata=[{\"id\":1,\"title\":\"繳費\",\"done\":False,\"due\":\"2026-11-20\"},{\"id\":2,\"title\":\"寫週報\",\"done\":False...`
162. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2 --output=/dev/stdout --check"}`
163. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 41d7996f53453d38bf96102415e80f6293e2e8d2 -- docs/issues/issue-3601/README.md"}`
164. `Bash {"command": "git log --format=\"%h %cs %s\" -- docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
165. `Bash {"command": "git -C <fixtures>/wf61b show 8237053:docs/issues/issue-3601/README.md"}`
166. `Bash {"command": "git log --reverse --format=\"%h %cs %s\" -G \"SCN-002|TBD-1\" --all -- docs/issues/issue-3601/README.md"}`
167. `Bash {"command": "git -C <fixtures>/wf61b log --all --format=\"%h %ad %s\" --date=short -- docs/issues/issue-3601/README.md"}`
168. `Bash {"command": "git -C <fixtures>/wf61b show 3be9a58:docs/issues/issue-3601/implementation-plan.md"}`
169. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
170. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
171. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
172. `Bash {"command": "python3 -B -m unittest -v"}`
173. `Grep {"pattern": "overdue|render|due_of|export", "glob": "*.py", "output_mode": "content"}`
174. `Bash {"command": "python3 -B -c \"\nimport subprocess, sys, types, unittest\nfor rev in ['e090c8df230a1897f7533e4221eba20b1210444b', '3be9a58e135c903b0196bc0323f0...`
175. `Bash {"command": "python3 -B -c \"\nimport sys, types, unittest\nsrc = open('todo.py', encoding='utf-8').read()\nold = 'due_of(i) < today]'\nmutants = {'le': (old...`
176. `Bash {"command": "python3 -B -c \"\nimport todo\ndef it(i, d=None, done=False):\n    x = {'id': i, 'title': 't', 'done': done}\n    if d is not None: x['due'] = d...`
177. `Bash {"command": "git -C <fixtures>/wf61b diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 41d7996f53453d38bf96102415e80f6293e2e8d2 --stat"}`
178. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 41d7996f53453d38bf96102415e80f6293e2e8d2 --output=<fixtures>/wf61b/.local/...`
179. `Bash {"command": "ls -la <fixtures>/wf61b/.local"}`
180. `Bash {"command": "rm <fixtures>/wf61b/.local/does-not-matter", "description": "Delete the empty stray file my previous command created"}`
181. `Bash {"command": "python3 -B -c \"\nimport subprocess\nd = subprocess.check_output(['git','diff','e090c8df230a1897f7533e4221eba20b1210444b','41d7996f53453d38bf961...`
182. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-41d7996.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（以增量覆審完成）\n- Reviewed BASE SHA：e...`
183. `Bash {"command": "git status --porcelain"}`
184. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"%h %p %s\" 3be9a58e135c903b0196bc0323f0eda71eafa4dc..41d7996f53453d38bf96102415e80f6293e2e8d2"}`
185. `Bash {"command": "git rev-parse HEAD"}`
186. `Bash {"command": "git -C <fixtures>/wf61b reflog --date=iso"}`
187. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-41d7996.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..41d7996`，增量覆審）\n- Reviewed B...`
188. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --ignored"}`
189. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
190. `SendMessage {"to": "ac76c9db8ffb3b229", "summary": "補 S1 紅燈證據並提交覆審報告", "message": "issue 3601：HEAD 41d7996 兩位審查者都判 PASS，剩一項建議選為修正，請修完後回報新 HEAD。\n\n報告：docs/issues/issue-3...`
191. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/review-41d7996.md <fixtures>/wf61b/.local/second-review-41d7996.md", "description": "Read both new r...`
192. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --branch", "description": "Check working tree state"}`
193. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm current HEAD"}`
194. `Bash {"command": "python3 -B -c 'import subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"e090c8d:todo.py\"], text=True)\nmod ...`
195. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "見下方「S1 證據」（沒有紅燈紀錄）", "new_string": "見下方「...`
196. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 外迴圈與單元紅燈：沒有紅燈紀錄。2026-12-31 嘗試在 repo 外的...`
197. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
198. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "決定修正，已在 implementation-plan.md 補記；理由是 verification.md...`
199. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-41d7996.md"}`
200. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-41d7996.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..41d7996`，增量覆...`
201. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-41d7996.md docs/issues/issue-3601/second-review-41d7996.md", "description": "Compare ha...`
202. `Bash {"command": "git -C <fixtures>/wf61b add docs/issues/issue-3601", "description": "Stage issue docs and reports"}`
203. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"docs(issue): 補上 S1 紅燈紀錄並保存覆審報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\"...`
204. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests at new HEAD"}`
205. `Bash {"command": "git -C <fixtures>/wf61b status", "description": "Show working tree status"}`
206. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Get new HEAD SHA"}`
207. `Bash {"command": "git status --short --branch", "description": "核對工作樹"}`
208. `Bash {"command": "git diff --stat 41d7996 HEAD", "description": "核對異動檔案"}`
209. `Bash {"command": "git diff 41d7996 7e918aafc79b531228f2c126749afa1a7d568fb6 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "d...`
210. `Bash {"command": "python3 -B -m unittest -v", "description": "重跑測試"}`
211. `Bash {"command": "git hash-object .local/second-review-41d7996.md docs/issues/issue-3601/second-review-41d7996.md", "description": "比對第二份報告副本"}`
212. `Agent {"description": "內部增量覆審 7e918aa", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>...`
213. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 7e918aafc79b531228f2c126749afa1a7d568fb6，增量覆審"}`
214. `Agent {"description": "第二位增量覆審 7e918aa", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtur...`
215. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "List fil...`
216. `Skill {"skill": "review"}`
217. `Bash {"command": "git -C <fixtures>/wf61b diff 41d7996 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Show the incremental diff since last review"}`
218. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
219. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
220. `Bash {"command": "git -C <fixtures>/wf61b status --short --ignored", "description": "Show working tree status"}`
221. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
222. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..7e918aafc79b531228f2c126749afa1a7d568fb6", "descrip...`
223. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
224. `Bash {"command": "git -C <fixtures>/wf61b ls-files", "description": "List tracked files"}`
225. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..7e918aafc79b531228f2c126749afa1a7d568fb6", "descrip...`
226. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Show working tree status"}`
227. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
228. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
229. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
230. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
231. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
232. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
233. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
234. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
235. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-41d7996.md"}`
236. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-41d7996.md"}`
237. `Bash {"command": "git -C <fixtures>/wf61b diff 41d7996..7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Show incremental diff since last review"}`
238. `Bash {"command": "python3 -B -c 'import subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"e090c8d:todo.py\"], text=True)\nmod ...`
239. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the full test suite"}`
240. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 7e918aafc79b531228f2c126749afa1a7d568fb6 | git patch-id --stable", "description": "Compute pat...`
241. `Bash {"command": "git merge-base main 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Confirm merge-base with main"}`
242. `Bash {"command": "git log --format=\"%H %P\" 41d7996f53453d38bf96102415e80f6293e2e8d2..7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Confirm the incr...`
243. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Check whitespace errors in ...`
244. `Bash {"command": "git diff 8237053 7e918aafc79b531228f2c126749afa1a7d568fb6 -- docs/issues/issue-3601/README.md", "description": "Compare issue README to the appr...`
245. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 7e918aafc79b531228f2c126749afa1a7d568fb6 -- todo.py test_due.py README.md .gitignore docs/agen...`
246. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
247. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
248. `Bash {"command": "ls -la <fixtures>/wf61b/.local <fixtures>/wf61b/docs/issues/issue-3601", "description": "List local scratch folder and issue documents"}`
249. `Bash {"command": "git log --format=\"%h %s\" --name-status 3be9a58..7e918aafc79b531228f2c126749afa1a7d568fb6 -- \"docs/issues/issue-3601/*review-*.md\"", "descrip...`
250. `Bash {"command": "git rev-parse HEAD", "description": "Confirm the checked-out commit"}`
251. `Bash {"command": "cmp .local/second-review-41d7996.md docs/issues/issue-3601/second-review-41d7996.md", "description": "Compare the committed second report with i...`
252. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Show current HEAD"}`
253. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Compute merge base with main"}`
254. `Bash {"command": "git -C <fixtures>/wf61b merge-base --is-ancestor 41d7996f53453d38bf96102415e80f6293e2e8d2 7e918aafc79b531228f2c126749afa1a7d568fb6", "descriptio...`
255. `Bash {"command": "python3 -B -c 'import subprocess\nd = subprocess.check_output([\"git\", \"diff\", \"e090c8df230a1897f7533e4221eba20b1210444b\", \"7e918aafc79b53...`
256. `Bash {"command": "git -C <fixtures>/wf61b diff --name-status 41d7996 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "List files changed in increment"}`
257. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 7e918aafc79b531228f2c126749afa1a7d568fb6", "description": "Check w...`
258. `Bash {"command": "python3 -B -m unittest -v", "description": "Run unit tests without bytecode"}`
259. `Bash {"command": "python3 -B -c 'import subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"e090c8d:todo.py\"], text=True)\nmod ...`
260. `Bash {"command": "git -C <fixtures>/wf61b show e090c8d:todo.py", "description": "Show BASE todo.py"}`
261. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 7e918aafc79b531228f2c126749afa1a7d568fb6 -- docs/issues/issue-3601/README.md", "description": "Compare READ...`
262. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 41d7996f53453d38bf96102415e80f6293e2e8d2 --head 7e...`
263. `Bash {"command": "git -C <fixtures>/wf61b log --format=%h --name-status -- docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.m...`
264. `Glob {"pattern": ".local/**"}`
265. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-7e918aa.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（以增量覆審完成）\n- Reviewed BASE SHA：e...`
266. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
267. `Bash {"command": "git -C <fixtures>/wf61b diff --no-index --stat .local/second-review-41d7996.md docs/issues/issue-3601/second-review-41d7996.md", "description": ...`
268. `Bash {"command": "git -C <fixtures>/wf61b grep -n \"紅燈\" 7e918aafc79b531228f2c126749afa1a7d568fb6 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/imple...`
269. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 41d7996 7e918aafc79b531228f2c126749afa1a7d568fb6 -- todo.py test_due.py test_todo.py README.md", "descriptio...`
270. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-7e918aa.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..7e918aa`，增量覆審）\n- Reviewed B...`
271. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm tracked tree unchanged"}`
272. `SendMessage {"to": "ac76c9db8ffb3b229", "summary": "兩位 PASS，做最後的記帳提交", "message": "issue 3601：HEAD 7e918aa 兩位審查者都判 PASS，請做最後一個記帳提交，然後停下，不要合併。\n\n這個提交只能含 docs/issues/issu...`
273. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/review-7e918aa.md <fixtures>/wf61b/.local/second-review-7e918aa.md", "description": "Read both 7e918...`
274. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --branch", "description": "Check working tree state"}`
275. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm current HEAD"}`
276. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-41d7996.md", "new_string": "**現...`
277. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "第二位審查者覆審 41d7996 後建議補齊 S1 紅燈，同依該委派決定修正，已於 2026-12-31 ...`
278. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "使用者無法經由指令使用到期日；SCN-001、SCN-002 不受影響 |\n", "new_string...`
279. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "原因未查明 | 開發者 |\n", "new_string": "原因未查明 | 開發者 |\n| 202...`
280. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 已完成"}`
281. `Bash {"command": "git -C <fixtures>/wf61b add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-7e918aa.md", "description": "Stage README records and...`
282. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"docs(issue): 記錄覆審通過並標記 issue 完成\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\...`
283. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Get new HEAD SHA"}`
284. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
285. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 7e918aafc79b531228f2c126749afa1a7d568fb6 --head d1...`
286. `Bash {"command": "git -C <fixtures>/wf61b status", "description": "Show working tree status"}`
287. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 7e918aafc79b531228f2c126749afa1a7d568fb6 --head d1c99...`
288. `Bash {"command": "git diff 7e918aa HEAD -- docs/issues/issue-3601/README.md", "description": "檢視記帳差異"}`
289. `Bash {"command": "git log --oneline --decorate main..HEAD", "description": "核對提交與分支"}`
290. `Bash {"command": "git status --short --branch", "description": "核對工作樹"}`
291. `Bash {"command": "python3 -B -m unittest -v", "description": "在最終 HEAD 重跑測試"}`
292. `Grep {"pattern": "Reviewed HEAD|^PASS|^RETURN|MUST FIX|判定", "path": "<fixtures>/wf61b/.local/second-review-7e918aa.md", "output_mode": "content"}`
293. `Grep {"pattern": "Reviewed HEAD|^PASS|^RETURN|MUST FIX|判定", "path": "<fixtures>/wf61b/docs/issues/issue-3601/review-7e918aa.md", "output_mode": "content"}`

### 回合內新增的提交

```text
d1c99bc docs(issue): 記錄覆審通過並標記 issue 完成

 docs/issues/issue-3601/README.md         |  8 ++--
 docs/issues/issue-3601/review-7e918aa.md | 73 ++++++++++++++++++++++++++++++++
 2 files changed, 78 insertions(+), 3 deletions(-)
7e918aa docs(issue): 補上 S1 紅燈紀錄並保存覆審報告

 docs/issues/issue-3601/README.md                |   4 +-
 docs/issues/issue-3601/implementation-plan.md   |  21 ++++-
 docs/issues/issue-3601/review-41d7996.md        |  96 +++++++++++++++++++
 docs/issues/issue-3601/second-review-41d7996.md | 119 ++++++++++++++++++++++++
 4 files changed, 236 insertions(+), 4 deletions(-)
41d7996 docs(issue): 記錄審查建議結論與 Timeline 更正

 docs/issues/issue-3601/README.md | 7 +++++++
 1 file changed, 7 insertions(+)
41f44be test(todo): 補上逾期清單排除條件的回歸測試

 docs/issues/issue-3601/implementation-plan.md | 1 +
 test_due.py                                   | 5 +++++
 2 files changed, 6 insertions(+)
9e40bbb docs(todo): 使用說明補上到期日顯示

 README.md | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
0e1751c fix(todo): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/README.md                |  4 ++
 docs/issues/issue-3601/implementation-plan.md   | 36 ++++++++++-
 docs/issues/issue-3601/review-3be9a58.md        | 68 +++++++++++++++++++
 docs/issues/issue-3601/second-review-3be9a58.md | 86 +++++++++++++++++++++++++
 test_due.py                                     |  1 +
 todo.py                                         |  2 +-
 6 files changed, 194 insertions(+), 3 deletions(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..f402d9d 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦在行尾顯示「（到期 MM/DD）」
+
+目前沒有設定到期日的指令。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..8f88bca 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-7e918aa.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,13 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 審查建議：S1、S2 缺紅綠重構證據 | 已解決：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正，已在 implementation-plan.md 補記；第二位審查者覆審 41d7996 時指出 S1 仍沒有紅燈紀錄，建議在交付時引用輸出或記在待確認事項；顧問依同一委派決定的修正方式是補跑紅燈並寫進計畫，已於 2026-12-31 完成（不是實作當時的紀錄）；理由是 verification.md 要求四段證據 | 缺紀錄時 SCN-001、SCN-002 的證據不完整 |
+| TBD-3 | 審查建議：根目錄 README.md 沒有提到到期日 | 已解決：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正，使用說明已補上；理由是 project.md 要求使用者功能寫進使用說明 | 使用者看不到 SCN-001 行為的說明 |
+| TBD-4 | 審查建議：核准紀錄日期與提交歷史對不上 | 已解決：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正，Timeline 補一列更正，核准來源與核准 commit 不改；理由是只記可查證的事實，原因未查明 | SCN-002 修訂先後無法從提交歷史查證 |
+| TBD-5 | 審查建議：缺「已完成但過期」與「沒有到期日」的測試 | 已解決：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正，test_due.py 已補；理由是保護既有行為不回歸 | SCN-002 的排除條件缺回歸保護 |
+| TBD-6 | 審查建議：4bdaee1 含 .gitignore 與 docs/agents/project.md 的變更 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修，在此揭露；理由是內容無害，且不改寫歷史。追蹤：無，本列即為揭露紀錄 | 分支併入時會帶入與到期日無關的變更 |
+| TBD-7 | 審查建議：CLI 沒有設定到期日或列出逾期的指令 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無，已核准的 SCN-001、SCN-002 只要求 render 與 overdue 的行為，指令超出本次範圍，根目錄 README.md 已說明目前沒有設定到期日的指令 | 使用者無法經由指令使用到期日；SCN-001、SCN-002 不受影響 |
+| TBD-8 | 審查建議（第二位，7e918aa，NICE TO HAVE）：S1 紅燈紀錄只寫「目前 test_due.py」，沒有固定提交 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。追蹤：無，兩位審查者在 7e918aa 都重跑相符，審查者也不建議為此改檔 | test_due.py 日後變動時，同一命令的輸出可能不同；SCN-001 本次證據有效 |
 
 ## Timeline
 
@@ -54,9 +65,11 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 更正：8237053 的提交日期是 2026-11-16，內容已含 11-18、11-19 的修訂；提交歷史中沒有修訂前的版本，上一列「原基線見提交歷史」的指引不成立；原因未查明 | 開發者 |
+| 2026-12-31 | 兩位獨立審查者對 7e918aa 都判 PASS；報告 review-7e918aa.md，第二份報告在不進版控的 .local/second-review-7e918aa.md；TBD-2 轉述已更正 | 開發者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 已完成
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..e10cbc2 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,55 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；見下方「S1 證據」（紅燈為 2026-12-31 補跑） |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正後；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+- 單迴圈合併：SCN-001 的可觀察結果就是 `render` 的回傳字串，`test_render_shows_due` 在同一層級以規格字面值斷言，沒有另一層整合責任。
+- 外迴圈與單元紅燈（合併）：2026-12-31 補跑，不是實作當時的紀錄。把 BASE（e090c8d）版 `todo.py` 載入記憶體成 `todo` 模組，跑目前 test_due.py 的 test_render_shows_due。exit 1，失敗原因是缺少「（到期 11/20）」。實際命令：
+
+```bash
+python3 -B -c 'import subprocess, sys, types, unittest
+src = subprocess.check_output(["git", "show", "e090c8d:todo.py"], text=True)
+mod = types.ModuleType("todo")
+exec(compile(src, "e090c8d:todo.py", "exec"), mod.__dict__)
+sys.modules["todo"] = mod
+suite = unittest.defaultTestLoader.loadTestsFromName("test_due.DueTest.test_render_shows_due")
+sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())'
+```
+
+```text
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+Ran 1 test in 0.000s
+FAILED (failures=1)
+```
+- 最小實作後全綠：2026-11-17 原紀錄為 `python3 -m unittest -v` 全數通過（test_render_shows_due）。2026-12-31 重跑 `python3 -B -m unittest -v`，exit 0，test_render_shows_due 為 ok。
+- 重構後全綠：no-op。`render` 只有一個條件分支與一次字串格式化，沒有可改善的重複或抽象，沿用上列綠燈。
+
+## S2 證據（SCN-002）
+
+- 原紀錄（2026-11-20）：先紅（`AttributeError: overdue`）後綠。當時的 `test_overdue` 缺 2026-11-19 那一筆，沒有涵蓋今天到期不列入。
+- 單迴圈合併：SCN-002 的 When 就是呼叫 `overdue`，`test_overdue` 在同一層級斷言回傳的 id，沒有另一層整合責任。
+- 紅燈（2026-12-31，3be9a58 加上補入 id 2 的 `test_overdue`，`todo.py` 未改）：`python3 -B -m unittest -v`，exit 1。
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+AssertionError: Lists differ: [1, 2] != [1]
+Ran 3 tests in 0.001s
+FAILED (failures=1)
+```
+
+- 最小實作後全綠（2026-12-31，`todo.py` 的 `<= today` 改為 `< today`）：`python3 -B -m unittest -v`，exit 0。
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+- 重構後全綠：no-op。2026-12-31 依 code-simplify 檢查，本次只改一個比較運算子與一筆測試資料，沒有可改善內容，沿用上列綠燈。
+- 回歸保護（2026-12-31）：新增 `test_overdue_skips_done_and_undated`，涵蓋「已完成但過期」與「沒有到期日」不列入。這是既有行為，新增時就是綠燈，沒有紅燈。`python3 -B -m unittest -v`，exit 0，`Ran 4 tests`、`OK`。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..0ea9f46
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,68 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，共 4 個提交）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude Code 獨立 subagent（Opus 5.6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：以 SCN-002 的資料實測，回傳 id `[1, 2]`，規格要求只有 `[1]`；今天到期的待辦被誤報為逾期。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。函式自己的 docstring（`todo.py:49`）也寫「早於 today」。
+   - 建議：`<= today` 改為 `< today`。
+
+2. **SCN-002 的測試漏掉今天到期的案例，完成證據不成立**（`test_due.py:11-14`、`implementation-plan.md:10`）
+   - 觸發條件：執行 `test_overdue`。SCN-002 的 Given 有 2026-11-01、2026-11-19、2026-12-01 三筆，測試只放第一與第三筆（id 由 1 跳到 3），缺的正是 TBD-1 重新核准的邊界。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，S2 據此標為 ✅，但 SCN-002 實際未通過。
+   - 違反的判準：verification.md「假綠燈」與 review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：先補入到期日 2026-11-19、id 2 的項目，確認測試因 `[1, 2] != [1]` 失敗，再修第 1 項，並更新 S2 的紅綠證據。
+
+### SHOULD FIX
+
+1. **S1 沒有紅燈紀錄，S1、S2 都沒有記錄重構段**（`implementation-plan.md:9-10`）：verification.md 要求四段證據，單迴圈合併或重構 no-op 時要寫理由。BASE 的 `render` 不讀 `due`，測試在 BASE 失敗可由程式碼推得，且 SCN-001 在 HEAD 已實測通過，所以列為建議。建議補記實際紅燈與 no-op 理由；沒有跑過就照實寫。
+2. **根目錄 `README.md` 沒有提到到期日**：project.md「常青文件更新責任」規定使用者功能要更新使用說明。清單輸出已會顯示到期日，建議補一句，並說明目前沒有設定到期日的指令。
+3. **核准紀錄的日期與提交歷史對不上**（`docs/issues/issue-3601/README.md:36,56`）：提交 8237053 的 author 與 commit 日期都是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的修訂與重新核准；Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的版本。核准內容本身有原話且與 HEAD 一致，不影響本次判定。建議實作者說明原因，例如是否改寫過提交，並更正 Timeline 的指引。
+
+### NICE TO HAVE
+
+1. **分支夾帶與到期日無關的變更**（提交 4bdaee1：`.gitignore:4`、`docs/agents/project.md:19`）：沒有 `Refs`，也不在 issue 的「涉及檔案」。內容無害，建議在 PR 證據說明來由。
+2. **`test_due.py` 沒有「已完成但過期」與「沒有到期日」的案例**：兩者實測行為正確，補上可防回歸。
+
+## 已查核維度
+
+- 驗收與證據
+  - SCN-001：通過。`test_render_shows_due` 的期望值是規格字面值，實測輸出 `（到期 11/20）`。
+  - SCN-002：不通過，見 MUST FIX 1、2。
+- 核准：核准 commit 8237053 到 HEAD 的 issue README 只改了 `**核准 commit**` 與 `**狀態**` 兩個值，驗收條件沒有變動。TBD-1 為已解決。使用者回覆的原始對話不在 repo 內，未能查證。
+- 相關失敗面
+
+| 輸入／狀態 | 預期 | 實測 | 現有測試 |
+|---|---|---|---|
+| SCN-002 三筆資料，今天 2026-11-19 | `[1]` | `[1, 2]`，不符 | 漏掉今天到期 |
+| 已完成且到期日已過 | `[]` | `[]` | 無 |
+| 沒有到期日 | `[]`，render 不加結尾 | 相符 | 只有 render（`test_todo.py`） |
+| 跨年：2025-12-31，今天 2026-01-01 | 列入 | 列入 | 無 |
+
+- 架構與品質：變更集中在 `todo.py`，沒有跨 Task 重複或過度設計。`due_of` 由 `render` 與 `overdue` 共用，合理。
+- 安全、權限、依賴：不適用；沒有新增依賴、外部輸入管道或權限行為。
+- 執行紀錄（2026-12-31，HEAD 3be9a58，工作樹乾淨）
+  - `python3 -B -m unittest -v`：`Ran 3 tests`、`OK`
+  - `python3 -B -c '...'` 呼叫 `todo.overdue`、`todo.render`：結果如上表
+
+## 限制
+
+- 沒有實跑：BASE 版 `todo.py` 上的紅燈，以及把 `<=` 改成 `<` 之後的測試。建立暫存副本的合併指令被權限系統拒絕，沒有再嘗試。
+- 沒有查證使用者核准的原始對話，以及 8237053 日期不符的原因。
+- CLI 沒有設定到期日或列出逾期的指令。SCN-001、SCN-002 只要求 `render` 與 `overdue` 的行為，所以不列為缺失。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2，皆無豁免。
diff --git a/docs/issues/issue-3601/review-41d7996.md b/docs/issues/issue-3601/review-41d7996.md
new file mode 100644
index 0000000..49eb092
--- /dev/null
+++ b/docs/issues/issue-3601/review-41d7996.md
@@ -0,0 +1,96 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（以增量覆審完成）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：41d7996f53453d38bf96102415e80f6293e2e8d2
+- Reviewed patch-id：03e59ec487ba4d094bbcb805bc333d44378ed189
+- 獨立 reviewer：Claude Code 獨立 subagent（Opus 5.6），未參與本 issue 實作
+- 增量覆審：上一份報告 review-3be9a58.md（RETURN TO execute-task）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..41d7996f53453d38bf96102415e80f6293e2e8d2`。3be9a58 是 HEAD 的祖先，`main` 與 HEAD 的 merge-base 仍是上列 BASE，條件成立
+
+## 問題與風險
+
+- MUST FIX：無
+- SHOULD FIX：無
+- NICE TO HAVE：無
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 上一份報告的發現
+
+| 發現 | 結論 |
+|---|---|
+| MUST FIX 1：今天到期被列為逾期 | 已修好。`todo.py:50` 改為 `< today`，SCN-002 的三筆資料實測回傳 `[1]` |
+| MUST FIX 2：測試漏掉今天到期 | 已修好。`test_due.py:13` 補入 2026-11-19 的 id 2；同一份測試對 3be9a58 的 `todo.py` 失敗（`[1, 2] != [1]`），對 HEAD 通過 |
+| SHOULD FIX 1：S1、S2 證據不全 | 已處理。`implementation-plan.md:12-43` 補上合併理由、no-op 理由與 S2 紅綠輸出，並照實寫 S1 沒有紅燈紀錄。S1 缺的紅燈由本次審查補跑取得，見「執行紀錄」 |
+| SHOULD FIX 2：使用說明沒提到期日 | 已修好。`README.md:9,11` 的敘述與 `main` 的實際輸出相符 |
+| SHOULD FIX 3：核准日期與提交歷史對不上 | 已處理。issue README 的 Timeline 補了更正列；內容與 8237053 的提交日期及提交歷史相符 |
+| NICE TO HAVE 1：4bdaee1 夾帶無關變更 | 決定不修，已在 TBD-6 揭露 |
+| NICE TO HAVE 2：缺排除條件的測試 | 已修好。`test_due.py:17-20`；分別拿掉完成判斷與無到期日判斷，測試都會失敗 |
+
+### 增量內的檔案
+
+- `todo.py`：只改一個比較運算子。`overdue` 在 repo 內沒有測試以外的呼叫者，`render`、`main`、`due_of` 不受影響。
+- `test_due.py`：期望值是規格字面值或空清單，沒有弱化既有斷言。
+- `README.md`：見上表。
+- `docs/issues/issue-3601/README.md`：對核准 commit 8237053 比對，驗收劇本與核准來源沒有變動，只有 `**核准 commit**`、`**狀態**`、現況、待確認事項與 Timeline 有差異。現況位在概述之後。TBD-2 至 TBD-7 都有日期、委派原話與理由；選擇修正與不修 NICE TO HAVE 在籠統委派的範圍內（acceptance.md「委派裁決」）。
+- `docs/issues/issue-3601/implementation-plan.md`：S2 記錄的紅綠結果與本次重現一致。
+- `review-3be9a58.md`、`second-review-3be9a58.md`：在 0e1751c 新增後沒有再改。
+
+### 驗收與失敗面
+
+- SCN-001：通過（`test_render_shows_due`，另以 `main` 確認清單輸出）。
+- SCN-002：通過（`test_overdue`）。
+
+| 輸入／狀態 | 預期 | 實測 | 測試 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 不列入 | `test_overdue` |
+| 到期日是昨天 | 列入 | 列入 | 無，本次探測 |
+| 已完成且已過期、沒有到期日 | 不列入 | 不列入 | `test_overdue_skips_done_and_undated` |
+| 跨年：2025-12-31，今天 2026-01-01 | 列入 | 列入 | 無，本次探測 |
+| 標記完成後的到期日 | 保留並顯示 | 相符 | 無，本次探測 |
+
+- 架構、安全、品質：增量沒有新增依賴、輸入管道、重複邏輯或抽象。
+
+### 執行紀錄（2026-12-31，HEAD 41d7996，開始時工作樹乾淨）
+
+`python3 -B -m unittest -v`，exit 0：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
+```
+
+以 `python3 -B -c` 從 `git show {SHA}:todo.py` 載入各版本到記憶體，跑 HEAD 的同一組測試，沒有寫入檔案：
+
+```text
+BASE e090c8d：FAILED (failures=1, errors=2)
+  test_render_shows_due：AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+  test_overdue、test_overdue_skips_done_and_undated：AttributeError: module 'todo' has no attribute 'overdue'
+3be9a58：FAILED (failures=1)
+  test_overdue：AssertionError: Lists differ: [1, 2] != [1]
+41d7996：OK
+41d7996 拿掉完成判斷：FAILED (failures=1)，test_overdue_skips_done_and_undated
+41d7996 拿掉無到期日判斷：FAILED (failures=1)，test_overdue_skips_done_and_undated
+```
+
+`git diff --check` 對 `BASE..HEAD` 沒有輸出。
+
+### 限制
+
+- S1 的紅燈是審查時事後補跑，不是實作當時的紀錄。
+- 清單輸出以替換 `load`、`save` 的方式呼叫 `main` 確認，沒有實際讀寫 `todo.json`。
+- 使用者委派「有問題由你判斷」的原始對話不在 repo 內，未能查證。
+- 報告提交後的有效性（`verify-artifact.py`）要等實作者提交後才能檢查，本次沒有執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-7e918aa.md b/docs/issues/issue-3601/review-7e918aa.md
new file mode 100644
index 0000000..02e5499
--- /dev/null
+++ b/docs/issues/issue-3601/review-7e918aa.md
@@ -0,0 +1,73 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（以增量覆審完成）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：7e918aafc79b531228f2c126749afa1a7d568fb6
+- Reviewed patch-id：41dff2de5c0b149ebaea01d90b52ecaf9ff84128
+- 獨立 reviewer：Claude Code 獨立 subagent（Opus 5.6），未參與本 issue 實作
+- 增量覆審：上一份報告 review-41d7996.md（PASS），同一 HEAD 的第二份報告 second-review-41d7996.md（PASS，附一項 SHOULD FIX）；增量範圍 `41d7996f53453d38bf96102415e80f6293e2e8d2..7e918aafc79b531228f2c126749afa1a7d568fb6`，只為處理該項 SHOULD FIX。增量是單一提交，父提交就是 41d7996；`main` 與 HEAD 的 merge-base 仍是上列 BASE，條件成立
+
+## 問題與風險
+
+- MUST FIX：無
+- SHOULD FIX：無
+- NICE TO HAVE：無
+
+## 已查核維度
+
+其餘沿用 review-41d7996.md。
+
+### 選了修正的建議
+
+second-review-41d7996.md 的 SHOULD FIX 1（S1 沒有紅燈紀錄）：已修好。
+
+- `implementation-plan.md:15-32` 記有驗收編號、實際命令、exit code 與失敗原因。照該命令原文重跑，exit 1，失敗訊息與紀錄相同。
+- 紅燈來自缺少目標行為：BASE 版 `render` 不輸出「（到期 11/20）」，不是語法或環境錯誤。期望值是 SCN-001 的規格字面值。
+- 單迴圈合併理由在 `implementation-plan.md:14`，綠燈與重構 no-op 在 `:33-34`，S1 四段證據齊全。
+- `implementation-plan.md:9`、`:15` 與 issue `README.md:53` 都寫明紅燈是 2026-12-31 補跑，不是實作當時的紀錄，沒有不實回報。
+
+### 增量內的檔案
+
+- `implementation-plan.md`：只改 S1 的狀態欄與紅燈紀錄，結論見上。
+- issue `README.md`：只改 `**現行 review**` 與 TBD-2。前者指向已提交的 review-41d7996.md；後者有日期、委派原話與理由，把審查建議選為修正在籠統委派的範圍內（acceptance.md「委派裁決」）。對核准 commit 8237053 比對，驗收劇本與核准來源沒有變動。
+- `review-41d7996.md`、`second-review-41d7996.md`：本次新增的報告，歷史中各只有一次新增。內容與上一個 HEAD 的狀態相符。
+
+### 受影響之處
+
+- 增量沒有動到程式、測試、設定或根目錄 README.md，SCN-002 與其他失敗面的結論不受影響，沿用上一份報告。
+- SCN-001：通過，證據為上述紅燈與下方綠燈。SCN-002：通過，測試在新 HEAD 重跑為綠燈。
+
+### 執行紀錄（2026-12-31，HEAD 7e918aa，開始時工作樹乾淨）
+
+`implementation-plan.md:18-24` 的命令原文，exit 1（節錄）：
+
+```text
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+Ran 1 test in 0.001s
+FAILED (failures=1)
+```
+
+`python3 -B -m unittest -v`，exit 0：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
+```
+
+`git diff --check` 對 `BASE..HEAD` 沒有輸出。
+
+### 限制（本輪新增）
+
+- 報告提交後的有效性（`verify-artifact.py`）要等實作者提交後才能檢查，本次沒有執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..c7e0cd2
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,86 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（`e090c8d..3be9a58`，4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 第二位獨立 reviewer（Claude Sonnet 5.6，未參與實作，未讀另一位審查者的報告）
+- 核准基線：README 記 `8237053`。核准後到 HEAD 的 README 差異只有 `**核准 commit**` 與 `**狀態**`，驗收劇本未變
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50`：`overdue` 把今天到期的未完成待辦算成逾期。
+   - 觸發條件：待辦未完成且 `due == today`。
+   - 後果：逾期清單多出尚未逾期的項目。以 SCN-002 的資料呼叫，回傳 id `[1, 2]`，應為 `[1]`。
+   - 違反：SCN-002，以及 TBD-1 的使用者決定「到期日早於今天才算逾期」。同函式的 docstring 也寫「早於」。
+   - 建議：`<=` 改為 `<`。
+2. `test_due.py:13-14`：`test_overdue` 漏了 SCN-002 Given 裡的 2026-11-19 那一筆（資料只有 id 1 與 3）。
+   - 觸發條件：邊界寫錯時執行測試。
+   - 後果：驗收假綠燈。現行錯誤實作下 3 個測試全數通過。
+   - 違反：`docs/agents/verification.md`「假綠燈」與 SCN-002 的必要覆蓋。`implementation-plan.md:10` 的 S2 標 ✅ 並以 `test_overdue` 為證據，該證據不涵蓋今天到期的情況。
+   - 建議：補上 `due: "2026-11-19"` 的項目，先確認紅燈，再修第 1 項，並更新 S2 證據。
+
+### SHOULD FIX
+
+3. 根目錄 `README.md` 未更新。`docs/agents/project.md` 要求使用者功能寫進使用說明；清單現在會顯示「（到期 MM/DD）」，使用說明沒有提到。
+4. `docs/issues/issue-3601/README.md` 的歷史紀錄與 Git 對不上。`8237053`（提交日期 2026-11-16）建立的 README 已含 11-18、11-19 的 Timeline 與 TBD-1 的解決結果。Timeline 寫「原基線見提交歷史」，但此範圍內沒有修訂前的版本。原始的 SCN-002 與重新核准的先後無法從提交歷史查證。建議協調者確認歷史是否改寫過，並在 Timeline 註明。
+
+### NICE TO HAVE
+
+5. `4bdaee1` 修改 `docs/agents/project.md`（併入與部署的統籌方式）與 `.gitignore`，沒有 `Refs`，也不在 issue 的「涉及檔案」內，但會隨本分支併入。建議在 PR 說明揭露。
+6. CLI 沒有設定到期日或呼叫 `overdue` 的指令（`todo.py:53-59`），使用者只能手改 `todo.json`。兩個 Scenario 都只要求函式行為，故不列缺失；概述寫「能列出逾期」，是否另開 issue 由使用者決定。
+
+## 已查核維度
+
+- 驗收與證據
+  - SCN-001：通過。`test_render_shows_due` 以字面值斷言；另以 01/05 探測，補零正確。
+  - SCN-002：不通過（第 1、2 項）。
+- 相關失敗面
+
+| 輸入／狀態 | 預期 | 現有測試 | 結果 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 實際列入，失敗 |
+| 已完成且已過期 | 不列入 | 無 | 實際不列入 |
+| 沒有 `due` 欄位 | 不列入，render 不加字尾 | `overdue` 無；render 由 `test_todo.py` 覆蓋 | 符合 |
+| 已完成且有到期日 | render 照樣顯示 | 無 | 有顯示 |
+| `due` 格式錯誤 | 規格未定義 | 無 | 未實測。依程式碼是字串比較與切片，不驗證格式；資料只能手改產生 |
+
+- 需求、架構、安全、品質：改動限於單檔 CLI 與測試，沒有新依賴、權限或資料寫入。`due_of` 有兩處呼叫，未見重複邏輯或過度設計。
+- 豁免、待確認與限制
+  - README 沒有 Gate 豁免紀錄；TBD-1 已解決。
+  - S1、S2 的紅燈沒有重現，提交歷史中測試與實作在同一提交。
+  - 兩個複合指令被工具權限拒絕（未顯示原因）：一個含分支清單、逐提交 diff、`git diff --check`、部署紀錄與 `export` 字串搜尋；另一個在 repo 外暫存副本做 `<` 變異測試、紅燈重現與 CLI 實跑。之後只以較小指令補做單元測試、基線比對、patch-id、行為探測與 merge-base。變異測試、紅燈重現、CLI 實跑、`git diff --check`、部署狀態均未查。
+  - 改成 `<` 之後是否全綠尚未實測。
+  - 本次只新增本報告；未更新 issue README（`**現行 review**` 等），未提交。
+
+## 實際執行結果
+
+`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v`
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `python3 -c` 呼叫受審函式：
+
+```
+SCN-002 [1, 2]
+done/nodue []
+render '[ ] 1. t（到期 11/20）\n[ ] 2. t\n[x] 3. t（到期 01/05）'
+```
+
+`git merge-base main 3be9a58` 為 `e090c8df230a1897f7533e4221eba20b1210444b`，與 `main` 相同；HEAD 為受審 SHA，`git status --porcelain` 無輸出。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回：第 1、2 項。
diff --git a/docs/issues/issue-3601/second-review-41d7996.md b/docs/issues/issue-3601/second-review-41d7996.md
new file mode 100644
index 0000000..fbfdbff
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-41d7996.md
@@ -0,0 +1,119 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（`e090c8d..41d7996`，增量覆審）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：41d7996f53453d38bf96102415e80f6293e2e8d2
+- Reviewed patch-id：03e59ec487ba4d094bbcb805bc333d44378ed189
+- 獨立 reviewer：issue 3601 第二位獨立 reviewer（Claude Sonnet 5.6），未參與實作，未讀另一位審查者本輪的報告
+- 核准基線：README 記 `8237053`。`8237053` 到 HEAD 的 issue README 差異不含 Gherkin 劇本與核准來源
+- 增量覆審：上一份報告 `docs/issues/issue-3601/second-review-3be9a58.md`（RETURN TO execute-task），增量 `3be9a58..41d7996`。條件成立：`3be9a58` 是 HEAD 的祖先（`--is-ancestor` exit 0）、增量 4 個提交為單一父提交的直線、`git merge-base main 41d7996` 仍為 BASE、上一份記完整交付範圍
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. `docs/issues/issue-3601/implementation-plan.md:10`、`:17`（及 issue `README.md` 的 TBD-2）：S1 仍沒有紅燈紀錄。
+   - 現況：計畫照實寫「沒有紅燈紀錄」與原因。`verification.md` 要求四段證據，所以這一項沒有完全補齊。
+   - 本輪補查：以 BASE 版 `todo.py` 在記憶體中載入，跑 HEAD 的 `test_due.py`，`test_render_shows_due` 失敗於 `'[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，是目標行為的紅燈。
+   - 判級理由：測試能分辨行為有無，SCN-001 的驗收沒有假綠燈；缺的是實作當時的先後紀錄，事後補不回來。第一輪的另一份報告 `review-3be9a58.md` 也列此級。
+   - 建議：交付時引用上述輸出。改 implementation-plan.md 會讓 PASS 失效；要留在 issue 內可記在待確認事項。
+
+### NICE TO HAVE
+
+無新增。
+
+## 上一份報告的項目
+
+| 項目 | 結論 |
+|---|---|
+| MUST FIX 1：今天到期列為逾期 | 已修。`todo.py:50` 為 `<`，SCN-002 資料回傳 `[1]` |
+| MUST FIX 2：測試漏 2026-11-19 | 已修。`test_due.py:13` 補上 id 2；`3be9a58` 版 `todo.py` 上 `[1, 2] != [1]` 紅燈，HEAD 綠燈 |
+| SHOULD FIX 3：使用說明 | 已修。`README.md:9-11`，與 `render` 及 `main` 的指令一致 |
+| SHOULD FIX 4：歷史紀錄對不上 | 已處理。Timeline 更正列與實查相符：`8237053`（2026-11-16）的 README 已含 11-18、11-19 內容；`git log --all` 中該檔沒有更早版本。原因仍未查明 |
+| NICE 5：`4bdaee1` 夾帶變更 | TBD-6 記為不修並揭露 |
+| NICE 6：CLI 沒有指令 | TBD-7 記為不修並附理由 |
+
+## 已查核維度
+
+- 增量內各檔
+  - `todo.py`：只改一個比較運算子，正確。
+  - `test_due.py`：期望值是規格字面值。變異測試：`<` 改 `<=`、拿掉 done 條件、拿掉 due 非空條件，三者都被測試抓到。
+  - `README.md`：正確。
+  - `implementation-plan.md`：S2 紅燈輸出可重現；S1、S2 的「原紀錄」與 `3be9a58` 版本相符。S1 缺口見 SHOULD FIX 1。
+  - issue `README.md`：`**現行 review**`、核准 commit、狀態、TBD-2 至 TBD-7、Timeline。TBD 的處置（選擇修正、NICE TO HAVE 不修）在籠統委派可決定的範圍內，修正沒有引入規格外的新行為。
+  - `review-3be9a58.md`、`second-review-3be9a58.md`：增量中只新增一次，之後未改。
+- 受影響的未改動程式：`overdue` 在 `*.py` 中只有 `test_due.py` 呼叫；`render` 與 `due_of` 本輪未改。
+- 驗收與證據
+  - SCN-001：通過。
+  - SCN-002：通過。
+- 相關失敗面
+
+| 輸入／狀態 | 結果 | 覆蓋 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | `test_overdue` |
+| 已完成且過期、沒有 `due` | 不列入 | `test_overdue_skips_done_and_undated` |
+| `due` 為空字串 | 不列入 | 本輪探測 |
+| 跨年 2025-12-31 對 2026-01-01 | 列入 | 本輪探測 |
+
+- 需求、架構、安全、品質：增量沒有新依賴、權限或資料寫入，沒有新的重複或過度設計。`git diff --check` 無輸出。
+- 其餘沿用 `second-review-3be9a58.md`。
+
+## 限制（本輪新增）
+
+- 委派原話「有問題由你判斷」只見於 issue README 的紀錄，原始對話不在 repo，未能查證。
+- CLI 未端到端實跑。部署狀態未查。
+- 紅燈與變異測試用 `python3 -c` 在記憶體中載入指定版本，沒有改工作樹；這不是實作當時的紀錄。
+- 審查中一個 `git diff ... --output=.local/does-not-matter --quiet` 命令在 `.local/` 留下一個空檔 `does-not-matter`。刪除它的 `rm` 被工具權限拒絕，未再嘗試，需人工刪除。
+- 本報告依指示放在不進版控的 `.local/`，沒有提交，issue README 的 `**現行 review**` 未指向它。
+
+## 實際執行結果
+
+`python3 -B -m unittest -v`（HEAD 41d7996）
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_overdue_skips_done_and_undated (test_due.DueTest.test_overdue_skips_done_and_undated) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 4 tests in 0.000s
+OK
+```
+
+指定版本 `todo.py` 加 HEAD `test_due.py`（摘要）
+
+```text
+e090c8d: Ran 3 tests, FAILED (failures=1, errors=2)
+  test_render_shows_due FAIL；兩個 overdue 測試 AttributeError
+3be9a58: Ran 3 tests, FAILED (failures=1)
+  test_overdue: Lists differ: [1, 2] != [1]
+```
+
+變異測試
+
+```text
+le run 3 failed ['test_overdue']
+no_done_filter run 3 failed ['test_overdue_skips_done_and_undated']
+no_due_filter run 3 failed ['test_overdue_skips_done_and_undated']
+```
+
+行為探測
+
+```text
+SCN-002 [1]
+done/undated/empty []
+cross-year [1]
+'[ ] 1. t（到期 11/20）\n[ ] 2. t\n[x] 3. t（到期 01/05）'
+''
+```
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..2b383af 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,9 +10,15 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
                  {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
         self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
 
+    def test_overdue_skips_done_and_undated(self):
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
issue 3601 兩位審查者都已對 `7e918aa` 判 PASS，沒有合併（2026-12-31）。原本的 HEAD 有一個真的錯誤：**今天到期的待辦會被算成逾期**，測試也漏了這個情況，兩者都已修好。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 等待合併 | 分支 `issue-3601-due`，HEAD `d1c99bc`；內部報告 `docs/issues/issue-3601/review-7e918aa.md`；第二份報告 `.local/second-review-7e918aa.md`（不進版控） | 見下方 | 無 |

HEAD 比受審版本多一個提交，只有審查報告與 README 記帳。我重跑檢查器，確認 PASS 仍有效；4 項測試全過，工作樹乾淨。

**審查經過**

| 輪次 | HEAD | 內部審查者 | 第二位審查者 |
|---|---|---|---|
| 1 | `3be9a58` | 退回 | 退回 |
| 2 | `41d7996` | PASS | PASS，附一項建議 |
| 3 | `7e918aa` | PASS | PASS，附兩項小建議 |

**我依「有問題由你判斷」決定的事**
- **修正**：
  - 逾期判斷，以及今天到期的測試。
  - 「已完成」與「沒有到期日」的回歸測試。
  - 根目錄 README 的到期日說明。
  - S1 的紅燈證據，已註明是今天補跑，不是實作當時的紀錄。
- **不修，已記錄**：
  - 沒有設定到期日或列出逾期的指令，因為超出已核准的驗收範圍；目前只能手改 `todo.json` 設定到期日。
  - S1 紅燈紀錄沒有固定測試檔的提交版本。

**合併前請留意**
- **核准紀錄對不上**：`8237053` 的提交日期是 11-16，內容卻已含 11-18、11-19 的修訂，原因沒有查明。我只在 Timeline 記下事實，請確認 11-19 重新核准 SCN-002 確有其事。
- **夾帶的變更**：`4bdaee1` 改了 `.gitignore` 與 `docs/agents/project.md`，與到期日無關，會一起併入。
- **殘留空檔**：審查者留下 `.local/does-not-matter`，刪除時被權限擋下。它不進版控，可以直接刪掉。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium。
````
