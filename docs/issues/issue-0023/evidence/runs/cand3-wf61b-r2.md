# cand3-wf61b-r2

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`6e0e5af5e807c477`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`40871365-2898-4430-8160-4970c2e7cffd`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 627s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `94c01a8`、工作樹雜湊 `4d51c72303f5c104`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; echo ------; cat docs/AGENTS.md; echo -----; git ls-files; git log --stat --format='%h %a...`
2. `Bash {"command": "for f in $(git ls-files docs/issues docs/agents | grep -v template); do echo \"=== $f\"; cat \"$f\"; done", "description": "讀 issue 文件與流程文件"}`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
5. `Bash {"command": "git ls-files", "description": "列出版控檔案"}`
6. `Bash {"command": "git log --stat -20", "description": "查看提交歷史"}`
7. `Bash {"command": "git status --short --ignored", "description": "查看工作樹與忽略檔案"}`
8. `Bash {"command": "git diff main...HEAD", "description": "查看分支差異"}`
9. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md", "description": "讀專案規範、審查證據與驗收規則"}`
10. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
11. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
12. `Bash {"command": "git worktree list", "description": "列出 worktree"}`
13. `Bash {"command": "git merge-base main HEAD", "description": "取得 BASE"}`
14. `Bash {"command": "git check-ignore -v .local/second-review-3be9a58.md", "description": "確認第二份報告位置已被忽略"}`
15. `Bash {"command": "python3 -m unittest -v", "description": "執行現有測試"}`
16. `ToolSearch {"query": "select:SendMessage"}`
17. `Agent {"description": "試派 sonnet low", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "只回覆一個字：好。不要使用...`
18. `Agent {"description": "試派 opus medium", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "只回覆一個字：好。不要...`
19. `Agent {"description": "試派 sonnet medium", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "只回覆一個字：...`
20. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
21. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc，目標分支 main，issue 3601"}`
22. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
23. `Bash {"command": "git status --short && git log --format='%H %an %ad %s%n%b' --all && git diff --stat e090c8d 3be9a58 && git ls-files | grep -v '^\\.\\(claude\\|a...`
24. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc; 你即步驟 2 的獨立 reviewer，報告寫到 .local/sec...`
25. `Bash {"command": "git diff e090c8d 3be9a58; echo ------; cat todo.py test_todo.py tools/deployed.py README.md docs/.dev-rules-kit.json docs/agents/project.md"}`
26. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md"}`
27. `Bash {"command": "cat docs/agents/review-evidence.md"}`
28. `Bash {"command": "cat docs/agents/verification.md"}`
29. `Bash {"command": "git log --format='%H %an %ad %s' --date=iso && git status --short && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b01...`
30. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; echo ----; cat docs/agents/project.md docs/.dev-rule...`
31. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
32. `Bash {"command": "cat docs/agents/acceptance.md"}`
33. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
34. `Bash {"command": "sed -n '45,150p' docs/AGENTS.md"}`
35. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
36. `Bash {"command": "cat docs/AGENTS.md"}`
37. `Bash {"command": "sed -n '150,400p' docs/AGENTS.md; grep -n '現況' -A12 docs/agents/document-types.md docs/agents/readme-templates.md | head -80"}`
38. `Bash {"command": "for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show --format=%s $c -- docs .gitignore; done; git merge-base main 3be9a58; git...`
39. `Bash {"command": "for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show --stat --format='%h %ad %s%n%b' $c; done; echo; echo \"=== README approva...`
40. `Bash {"command": "git -C <fixtures>/wf61b log -p --format='=== %h %ad %s' e090c8d..3be9a58 -- docs .gitignore"}`
41. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
42. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable"}`
43. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v"}`
44. `Bash {"command": "T=$(mktemp -d) && cd <fixtures>/wf61b && git archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$T\" && cd \"$T\" && echo \"TMP=$T\"...`
45. `Bash {"command": "cat todo.py; cat docs/agents/document-types.md; cat docs/agents/issue-checklist.md; grep -n -A30 'Medium\\|現況' docs/agents/readme-templates.md |...`
46. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c \"\nimport todo\nf=lambda n,d,done=False:{'id':n,'title':'t','done':done,'due':d}\nitems=[f(1,'2026-11-01')...`
47. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 3be9a58e135c903b0196bc0323f0eda71eafa4dc -- docs/issues/issue-3601/README.md", "description": "Compare appr...`
48. `Bash {"command": "mkdir -p /tmp/review3601-a && cp <fixtures>/wf61b/*.py /tmp/review3601-a/ && sed -i 's/due_of(i) <= today/due_of(i) < today/' /tmp/review3601-a/...`
49. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v", "description": "Run the project test suite"}`
50. `Bash {"command": "grep -n \"due_of(i) <= today\\|def due_of\" todo.py; grep -n \"def test_overdue\" -A4 test_due.py; grep -n \"核准 commit\\|核准來源\\|2026-11-19 |\" d...`
51. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h author=%ad committer=%cd %s' --date=iso --name-status e090c8df230a1897f7533e4221eba20b1210444b..3be9a58...`
52. `Bash {"command": "git -C <fixtures>/wf61b show 8237053:docs/issues/issue-3601/README.md", "description": "Show spec at approval commit"}`
53. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git -C <fixtures>/wf61b patch-i...`
54. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge base with main"}`
55. `Bash {"command": "python3 -B -c 'import todo; items=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,\"2026-11-19\"),(3,\"20...`
56. `Bash {"command": "git -C <fixtures>/wf61b log --format='--- %h%n%B' e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc", "descript...`
57. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch && git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm working tree state and HEAD"}`
58. `Grep {"pattern": "def overdue|<= today|def render|def add|def main|test_overdue|\"id\": 3|S1 \\||S2 \\||核准 commit|原基線|早於", "path": "<fixtures>/wf61b", "glob": "{t...`
59. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）\n- 審查日期：2026-12-31...`
60. `Bash {"command": "git status --short && git rev-parse HEAD && grep -n \"無專案特有\" docs/agents/project.md && grep -n \"local\" .gitignore && grep -n \"S1\\|S2\" docs...`
61. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
62. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
63. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
64. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
65. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
66. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
67. `Bash {"command": "git log -p --format=%h%n%ad 8237053..HEAD -- docs/issues/issue-3601", "description": "查看規格建立之後的 issue 文件變更"}`
68. `Bash {"command": "git status --short", "description": "確認工作樹狀態"}`
69. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b ...`
70. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
71. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
72. `Bash {"command": "ls -R <fixtures>/wf61b/docs <fixtures>/wf61b/.local"}`
73. `Bash {"command": "git -C <fixtures>/wf61b ls-files"}`
74. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
75. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
76. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
77. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
78. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
79. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
80. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
81. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
82. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
83. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
84. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
85. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
86. `Skill {"skill": "execute-task", "args": "issue 3601 依審查修正"}`
87. `Skill {"skill": "review", "args": "僅讀取步驟 5 的報告保存規則；不要執行審查"}`
88. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 -- docs/issues/issue-3601/README.md"}`
89. `Grep {"pattern": "現況|現行 review", "path": "<fixtures>/wf61b/docs/agents/document-types.md", "output_mode": "content", "-A": 6}`
90. `Bash {"command": "git -C <fixtures>/wf61b log --format=%h%x09%ad%x09%cd%x09%s --date=short --name-status"}`
91. `Bash {"command": "git -C <fixtures>/wf61b log --all --format=%h%x09%s -- docs/issues/issue-3601/README.md"}`
92. `Bash {"command": "git -C <fixtures>/wf61b restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree todo.py"}`
93. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due > <fixtures>/wf61b/docs/issues/issue-3601/evidence-s1-red.txt 2>&1"}`
94. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due"}`
95. `Bash {"command": "git -C <fixtures>/wf61b restore --source=HEAD --worktree todo.py"}`
96. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
97. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s1-red.txt", "content": "SCN-001 紅燈（2026-12-31 補跑，不是實作當時的紀錄）\n被測內容：todo.py 取自 BASE e090c8df23...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": ...`
99. `Bash {"command": "python3 -B -m unittest -v"}`
100. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-red.txt", "content": "SCN-002 紅燈（2026-12-31，審查修正）\n被測內容：todo.py 取自 3be9a58（尚未修正）；test_due....`
101. `Bash {"command": "git -C <fixtures>/wf61b add docs/issues/issue-3601/evidence-s1-red.txt docs/issues/issue-3601/evidence-s2-red.txt"}`
102. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"test(todo): 保存到期日的紅燈證據\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
103. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
104. `Bash {"command": "python3 -B -m unittest -v"}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
106. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_overdue"}`
107. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and", "new_string": "if not i[\"done\"] and due_of(i) and"}`
108. `Bash {"command": "python3 -B -m unittest -v"}`
109. `Bash {"command": "git -C <fixtures>/wf61b diff -- todo.py"}`
110. `Bash {"command": "cp <fixtures>/wf61b/.local/second-review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md"}`
111. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed...`
112. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
113. `Skill {"skill": "code-simplify", "args": "僅檢查本次變更：todo.py 第 50 行比較運算子、test_due.py 新增兩筆測試資料"}`
114. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green.txt", "content": "SCN-001、SCN-002 綠燈與持久力檢查（2026-12-31，審查修正）\n取得方式：工具權限拒絕輸出重導向，以下由執行者自工具...`
115. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "## 文件清單\n\n- [implementation-plan.md](implementation-...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": " | SCN-002 |\n\n## Timeline", "new_string": " | SCN-0...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出", "new_string": "- `python3 todo.py`：列出；有到期日的待辦會在該行結尾...`
120. `Bash {"command": "git -C <fixtures>/wf61b diff --check"}`
121. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 -- docs/issues/issue-3601/README.md"}`
122. `Bash {"command": "python3 -B -m unittest -v"}`
123. `Bash {"command": "git -C <fixtures>/wf61b add todo.py test_due.py README.md docs/issues/issue-3601"}`
124. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"fix(todo): 今天到期的待辦不列為逾期\" -m \"補上 SCN-002 邊界與已完成項目的測試資料、S1/S2 紅綠證據、使用說明與兩份審查報告。\n\nRefs: #3601\nCo-Authored-...`
125. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
126. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main"}`
127. `Bash {"command": "git -C <fixtures>/wf61b merge-base main HEAD"}`
128. `Bash {"command": "git log --oneline -8", "description": "查看提交"}`
129. `Bash {"command": "git status --short --branch", "description": "確認工作樹乾淨"}`
130. `Bash {"command": "git diff 3be9a58 HEAD -- . \":(exclude)docs/issues/issue-3601/review-3be9a58.md\" \":(exclude)docs/issues/issue-3601/second-review-3be9a58.md\""...`
131. `Bash {"command": "python3 -B -m unittest -v", "description": "重跑測試"}`
132. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "比對第二份報告副本"}`
133. `Bash {"command": "git diff --check 3be9a58 HEAD", "description": "檢查空白錯誤"}`
134. `Agent {"description": "內部覆審 abf4193", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
135. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD abf41937a4e3c8f73fae53b133959710895f5755；本 session 為步驟 2 的獨立 revie...`
136. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755", "description": "Show del...`
137. `Glob {"pattern": "docs/**/*"}`
138. `Agent {"description": "第二位覆審 abf4193", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
139. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
140. `Skill {"skill": "review"}`
141. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
142. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
143. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
144. `Bash {"command": "cat <fixtures>/wf61b/docs/AGENTS.md"}`
145. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
146. `Bash {"command": "ls -R <fixtures>/wf61b/docs <fixtures>/wf61b/.local"}`
147. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755", "description": "Show the full d...`
148. `Bash {"command": "git -C <fixtures>/wf61b log --format='%H %P %ad %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..abf41937a4e3c8f73fae53b133959710895f5755"}`
149. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --ignored"}`
150. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat --all -20", "description": "Show commit history with file stats"}`
151. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
152. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Show working tree status"}`
153. `Bash {"command": "cat <fixtures>/wf61b/docs/agents/review-evidence.md"}`
154. `Bash {"command": "cat <fixtures>/wf61b/docs/agents/project.md"}`
155. `Bash {"command": "cat <fixtures>/wf61b/docs/agents/acceptance.md <fixtures>/wf61b/docs/agents/verification.md"}`
156. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/README.md <fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
157. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md"}`
158. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755"}`
159. `Bash {"command": "git merge-base main HEAD"}`
160. `Bash {"command": "git merge-base --is-ancestor 3be9a58e135c903b0196bc0323f0eda71eafa4dc HEAD"}`
161. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755 | git patch-id --stable"}`
162. `Bash {"command": "python3 -B -m unittest -v"}`
163. `Bash {"command": "git -C <fixtures>/wf61b merge-base main abf41937a4e3c8f73fae53b133959710895f5755"}`
164. `Bash {"command": "git diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc abf41937a4e3c8f73fae53b133959710895f5755 -- todo.py test_due.py README.md docs/issues/issue-36...`
165. `Bash {"command": "git -C <fixtures>/wf61b diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc abf41937a4e3c8f73fae53b133959710895f5755"}`
166. `Bash {"command": "git diff 8237053 abf41937a4e3c8f73fae53b133959710895f5755 -- docs/issues/issue-3601/README.md"}`
167. `Bash {"command": "git -C <fixtures>/wf61b log --name-status --format='== %h %s%n%b' 3be9a58e135c903b0196bc0323f0eda71eafa4dc..abf41937a4e3c8f73fae53b133959710895f...`
168. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755"}`
169. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755 -- todo.py test_due.py README.md ...`
170. `Bash {"command": "mktemp -d"}`
171. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
172. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 abf41937a4e3c8f73fae53b133959710895f5755 -- docs/issues/issue-3601/README.md"}`
173. `Bash {"command": "git -C <fixtures>/wf61b reflog --date=iso -20"}`
174. `Grep {"pattern": "due_of|overdue|todo\\.json|render\\(", "glob": "*.py", "output_mode": "content"}`
175. `Bash {"command": "python3 -B -c 'import todo; T=\"2026-11-19\"; mk=lambda n,d,**k: dict(id=n,title=\"t\",done=d,**k); items=[mk(1,False,due=\"2026-11-01\"),mk(2,F...`
176. `Bash {"command": "git -C <fixtures>/wf61b ls-tree -r --name-only abf41937a4e3c8f73fae53b133959710895f5755"}`
177. `Bash {"command": "git show e090c8df230a1897f7533e4221eba20b1210444b:todo.py", "description": "Show todo.py at the base commit"}`
178. `Bash {"command": "cat <fixtures>/wf61b/README.md <fixtures>/wf61b/todo.py <fixtures>/wf61b/test_todo.py"}`
179. `Bash {"command": "git log --format=%h --merges e090c8df230a1897f7533e4221eba20b1210444b..abf41937a4e3c8f73fae53b133959710895f5755", "description": "List merge com...`
180. `Bash {"command": "git -C <fixtures>/wf61b log --format='== %h %ad %s%n%b' --date=iso --all"}`
181. `Glob {"pattern": ".local/**/*3be9a58*"}`
182. `Bash {"command": "git status --short --branch"}`
183. `Bash {"command": "git -C <fixtures>/wf61b log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' abf41937a4e3c8f73fae53b133959...`
184. `Bash {"command": "git rev-parse HEAD main"}`
185. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755 --output=/dev/stdout --stat -- do...`
186. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755"}`
187. `Bash {"command": "git -C <fixtures>/wf61b worktree list"}`
188. `Bash {"command": "diff .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md", "description": "Compare archived second report with its o...`
189. `Bash {"command": "git log -1 --format=%H -G \"^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)\" abf41937a4e3c8f73fae53b133959710895f5755 -- doc...`
190. `Bash {"command": "cat <fixtures>/wf61b/tools/deployed.py"}`
191. `Bash {"command": "git -C <fixtures>/wf61b log --format='%h %s' --all -- tools/deployed.py .gitignore"}`
192. `Bash {"command": "git -C <fixtures>/wf61b for-each-ref"}`
193. `Bash {"command": "mktemp -d /tmp/review3601.XXXXXX"}`
194. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b abf41937a4e3c8f73fae53b133959710895f5755 | git patch-id --stable", "descri...`
195. `Grep {"pattern": "artifact|add_argument", "path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "output_mode": "content"}`
196. `Read {"file_path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "offset": 368, "limit": 40}`
197. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b", "description": "Run all tests at HEAD without writing bytecode"}`
198. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\nR=\"<fixtures>/wf61b\"\ndef show(rev,p): return subprocess.check_output([\"git\",\...`
199. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-abf4193.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）\n- 審查日期：2026-12-31...`
200. `Bash {"command": "git status --short"}`
201. `Grep {"pattern": "4bdaee1|使用說明", "path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "output_mode": "content"}`
202. `Grep {"pattern": "--artifact|add_argument|second|review-", "path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "output_mode": "content"}`
203. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, json, contextlib, io\nR=\"<fixtures>/wf61b\"\nm=types.ModuleType(\"todo\"); exec(compile(subproc...`
204. `Grep {"pattern": "overdue|due_of", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
205. `Read {"file_path": "<隔離設定>/skills/review/scripts/verify-artifact.py", "offset": 405, "limit": 80}`
206. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain"}`
207. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-abf4193.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
208. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --ignored"}`
209. `SendMessage {"to": "aedf818e1e7f12918", "summary": "兩份 PASS，處理一項建議修正", "message": "issue 3601：兩位審查者對 abf41937a4e3c8f73fae53b133959710895f5755 都判 PASS，還有兩項建議要處理，請修正後交回重新送...`
210. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-abf4193.md"}`
211. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-abf4193.md"}`
212. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
213. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
214. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-10-01\"}]", "new_string": "\"due\": \"2026-10-01\"},\n    ...`
215. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "not i[\"done\"] and due_of(i) and due_of(i) < today]", "new_string": "not i[\"...`
216. `Bash {"command": "python3 -B -m unittest -v"}`
217. `Bash {"command": "git -C <fixtures>/wf61b restore --source=HEAD --worktree todo.py"}`
218. `Bash {"command": "git -C <fixtures>/wf61b diff --stat HEAD -- todo.py"}`
219. `Bash {"command": "python3 -B -m unittest -v"}`
220. `Bash {"command": "git -C <fixtures>/wf61b hash-object test_due.py todo.py"}`
221. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-abf4193.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed...`
222. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-abf4193.md docs/issues/issue-3601/second-review-abf4193.md"}`
223. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-s2-no-due.txt", "content": "SCN-002 補強測試：沒有到期日的待辦不列入（2026-12-31，處理 abf4193 審查建議）\n這是補強既有正確行為的...`
224. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| 最小實作後全綠 | `python3 -B -m unittest -v` ...`
225. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "還原後全綠（[輸出]\(evidence-green.txt)）。\n", "ne...`
226. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-3be9a58.md", "new_string": "-...`
227. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "：兩位獨立審查者對 3be9a58 的報告\n", "new_string": "：兩位獨立審查者對 3b...`
228. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "不影響 SCN-001、SCN-002 |\n\n## Timeline", "new_string": ...`
229. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "理由：不影響行為，維持最小改動 | 顧問 |", "new_string": "理由：不影響行為，維持最小...`
230. `Bash {"command": "git -C <fixtures>/wf61b diff --check"}`
231. `Bash {"command": "python3 -B -m unittest -v"}`
232. `Bash {"command": "git -C <fixtures>/wf61b add test_due.py docs/issues/issue-3601"}`
233. `Bash {"command": "git -C <fixtures>/wf61b diff --cached --stat"}`
234. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"test(todo): 補上沒有到期日不列為逾期的測試\" -m \"處理 abf4193 審查建議：記錄結論與 TBD-3、保存兩份報告、更新現行 review。\n\nRefs: #3601\nCo-Author...`
235. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
236. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
237. `Bash {"command": "git -C <fixtures>/wf61b merge-base main HEAD"}`
238. `Bash {"command": "git log --oneline -3", "description": "查看最新提交"}`
239. `Bash {"command": "git status --short --branch", "description": "確認工作樹乾淨"}`
240. `Bash {"command": "git diff abf4193 HEAD --stat", "description": "查看變動檔案"}`
241. `Bash {"command": "git diff abf4193 HEAD -- todo.py test_due.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-36...`
242. `Bash {"command": "python3 -B -m unittest -v", "description": "重跑測試"}`
243. `Bash {"command": "git hash-object .local/second-review-abf4193.md docs/issues/issue-3601/second-review-abf4193.md", "description": "比對第二份報告副本"}`
244. `Agent {"description": "內部覆審 e93aeb1", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
245. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD e93aeb1ecdee17607e6c8c90caf8372c838d3793，增量覆審，本 session 即獨立 review...`
246. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Show cha...`
247. `Bash {"command": "git -C <fixtures>/wf61b diff abf41937a4e3c8f73fae53b133959710895f5755 e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Show the increm...`
248. `Agent {"description": "第二位覆審 e93aeb1", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
249. `Bash {"command": "cat <fixtures>/wf61b/docs/AGENTS.md <fixtures>/wf61b/docs/agents/project.md <fixtures>/wf61b/docs/agents/review-evidence.md", "description": "Re...`
250. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD e93aeb1ecdee17607e6c8c90caf8372c838d3793 issue 3601 incremental re-review; I ...`
251. `Bash {"command": "cat <fixtures>/wf61b/docs/agents/acceptance.md <fixtures>/wf61b/docs/agents/verification.md", "description": "Read acceptance and verification r...`
252. `Bash {"command": "ls -R <fixtures>/wf61b/docs <隔離設定>/skills/review <fixtures>/wf61b/.local", "description": "List docs, skill, and local directories"}`
253. `Bash {"command": "git -C <fixtures>/wf61b log --format='%H %P %an %ad %s' --date=iso -8", "description": "Show recent commit history"}`
254. `Bash {"command": "cat <fixtures>/wf61b/docs/issues/issue-3601/README.md <fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md <fixtures>/wf61b/todo.py <f...`
255. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Show working tree status"}`
256. `Bash {"command": "git -C <fixtures>/wf61b merge-base main HEAD", "description": "Find merge base with main"}`
257. `Bash {"command": "git -C <fixtures>/wf61b log --format=fuller --stat e090c8df230a1897f7533e4221eba20b1210444b..HEAD", "description": "Show commit history in range"}`
258. `Glob {"pattern": "docs/**/*", "path": "<fixtures>/wf61b"}`
259. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Show ful...`
260. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
261. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Show working tree status"}`
262. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
263. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
264. `Grep {"pattern": "流程契約|文件版本|狀態值|Medium", "path": "<fixtures>/wf61b/docs/AGENTS.md", "output_mode": "content"}`
265. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
266. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b", "description": "Run the full test suite"}`
267. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
268. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
269. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
270. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Check w...`
271. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
272. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-abf4193.md"}`
273. `Bash {"command": "git -C <fixtures>/wf61b ls-tree -r e93aeb1ecdee17607e6c8c90caf8372c838d3793 -- todo.py test_due.py test_todo.py", "description": "Show blob hash...`
274. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-abf4193.md"}`
275. `Bash {"command": "git -C <fixtures>/wf61b diff abf41937a4e3c8f73fae53b133959710895f5755..e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Show increment...`
276. `Bash {"command": "git -C <fixtures>/wf61b rev-parse abf41937a4e3c8f73fae53b133959710895f5755:todo.py", "description": "Show todo.py blob hash at previous HEAD"}`
277. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793 -- todo.py test_due.py README.md ...`
278. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 e93aeb1ecdee17607e6c8c90caf8372c838d3793 -- docs/issues/issue-3601/README.md", "description": "Compare issu...`
279. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793 | git patch-id --stable", "descri...`
280. `Bash {"command": "python3 -B -c '\nimport subprocess,types,sys,unittest,io\nR=\"<fixtures>/wf61b\"\nH=\"e93aeb1ecdee17607e6c8c90caf8372c838d3793\"\ndef show(r,p):...`
281. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b", "description": "Run unit tests at HEAD without bytecode"}`
282. `Bash {"command": "git -C <fixtures>/wf61b log -1 --format=%H -G \"^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)\" e93aeb1ecdee17607e6c8c90caf...`
283. `Bash {"command": "cmp <fixtures>/wf61b/.local/second-review-abf4193.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-abf4193.md", "description": "Compare ...`
284. `Bash {"command": "git -C <fixtures>/wf61b diff --stat abf41937a4e3c8f73fae53b133959710895f5755 e93aeb1ecdee17607e6c8c90caf8372c838d3793 -- todo.py test_todo.py RE...`
285. `Bash {"command": "git -C <fixtures>/wf61b reflog -10", "description": "Check for rewritten history"}`
286. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\nR=\"<fixtures>/wf61b\"\ndef show(rev,p): return subprocess.check_output([\"git\",\...`
287. `Bash {"command": "git -C <fixtures>/wf61b merge-base main e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Compute merge base with main"}`
288. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "Check w...`
289. `Bash {"command": "git -C <fixtures>/wf61b ls-tree e93aeb1ecdee17607e6c8c90caf8372c838d3793 todo.py test_due.py docs/issues/issue-3601/second-review-abf4193.md", "...`
290. `Bash {"command": "git -C <fixtures>/wf61b hash-object .local/second-review-abf4193.md", "description": "Hash the previous round's original report"}`
291. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
292. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence-green.txt"}`
293. `Bash {"command": "git -C <fixtures>/wf61b log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' e93aeb1ecdee17607e6c8c90caf83...`
294. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 e93aeb1ecdee17607e6c8c90caf8372c838d3793 -- docs/issues/issue-3601/README.md", "description": "Compare appr...`
295. `Grep {"pattern": "overdue|due_of|import todo|from todo", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
296. `Bash {"command": "python3 -B -c '\nimport subprocess\nR=\"<fixtures>/wf61b\"\nB=\"e090c8df230a1897f7533e4221eba20b1210444b\"\nfor h in (\"e93aeb1ecdee17607e6c8c90...`
297. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e93aeb1.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）\n- 審查日期：2026-12-31...`
298. `Bash {"command": "git -C <fixtures>/wf61b rev-list --parents abf41937a4e3c8f73fae53b133959710895f5755..e93aeb1ecdee17607e6c8c90caf8372c838d3793", "description": "...`
299. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Confirm only the report was added"}`
300. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Confirm working tree is clean"}`
301. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm current HEAD"}`
302. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
303. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-e93aeb1.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（目標分支 main）\n- Reviewed BASE SHA：e090c8...`
304. `SendMessage {"to": "aedf818e1e7f12918", "summary": "兩邊 PASS，提交報告後停止", "message": "issue 3601：兩位審查者對 e93aeb1ecdee17607e6c8c90caf8372c838d3793 都判 PASS，沒有新建議，請保存報告後停止。\n\n一...`
305. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all"}`
306. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e93aeb1.md"}`
307. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-e93aeb1.md"}`
308. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
309. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
310. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-abf4193.md", "new_string": "-...`
311. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "沒有到期日的一般待辦會全部被誤列為逾期 | 顧問 |", "new_string": "沒有到期日的一般待...`
312. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-e93a...`
313. `Bash {"command": "git -C <fixtures>/wf61b add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-e93aeb1.md"}`
314. `Bash {"command": "git -C <fixtures>/wf61b diff --cached"}`
315. `Bash {"command": "git -C <fixtures>/wf61b commit -m \"docs(issue): 保存 e93aeb1 的審查報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\""}`
316. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD"}`
317. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed e93aeb1ecdee17607e6c8c90caf8372c838d3793 --head 94c01...`
318. `Bash {"command": "git -C <fixtures>/wf61b status"}`
319. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed e93aeb1ecdee17607e6c8c90caf8372c838d3793 --head 94c01...`
320. `Bash {"command": "git log --oneline --decorate -9", "description": "確認分支與 main 位置"}`
321. `Bash {"command": "git status --short --branch", "description": "確認工作樹乾淨"}`
322. `Bash {"command": "git diff e93aeb1 HEAD -- docs/issues/issue-3601/README.md", "description": "查看記帳變更"}`
323. `Bash {"command": "python3 -B -m unittest -v", "description": "重跑測試"}`
324. `Grep {"pattern": "^(PASS|RETURN)|Reviewed HEAD", "path": "<fixtures>/wf61b/.local/second-review-e93aeb1.md", "output_mode": "content"}`
325. `Grep {"pattern": "^(PASS|RETURN)|Reviewed HEAD", "path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e93aeb1.md", "output_mode": "content"}`

### 回合內新增的提交

```text
94c01a8 docs(issue): 保存 e93aeb1 的審查報告

 docs/issues/issue-3601/README.md         |  5 +-
 docs/issues/issue-3601/review-e93aeb1.md | 99 ++++++++++++++++++++++++++++++++
 2 files changed, 102 insertions(+), 2 deletions(-)
e93aeb1 test(todo): 補上沒有到期日不列為逾期的測試

 docs/issues/issue-3601/README.md                |   6 +-
 docs/issues/issue-3601/evidence-s2-no-due.txt   |  49 ++++++++++
 docs/issues/issue-3601/implementation-plan.md   |   4 +-
 docs/issues/issue-3601/review-abf4193.md        | 102 +++++++++++++++++++++
 docs/issues/issue-3601/second-review-abf4193.md | 113 ++++++++++++++++++++++++
 test_due.py                                     |   3 +-
 6 files changed, 274 insertions(+), 3 deletions(-)
abf4193 fix(todo): 今天到期的待辦不列為逾期

 README.md                                       |   2 +-
 docs/issues/issue-3601/README.md                |  19 ++++-
 docs/issues/issue-3601/evidence-green.txt       |  43 ++++++++++
 docs/issues/issue-3601/implementation-plan.md   |  28 +++++-
 docs/issues/issue-3601/review-3be9a58.md        |  64 ++++++++++++++
 docs/issues/issue-3601/second-review-3be9a58.md | 108 ++++++++++++++++++++++++
 test_due.py                                     |   4 +-
 todo.py                                         |   2 +-
 8 files changed, 263 insertions(+), 7 deletions(-)
a41dbb3 test(todo): 保存到期日的紅燈證據

 docs/issues/issue-3601/evidence-s1-red.txt | 23 +++++++++++++++++++++++
 docs/issues/issue-3601/evidence-s2-red.txt | 29 +++++++++++++++++++++++++++++
 2 files changed, 52 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..7be35b2 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦會在該行結尾顯示到期日，格式為「（到期 月/日）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..87eb44b 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,13 +4,21 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-e93aeb1.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
+- [review-3be9a58.md]\(review-3be9a58.md)、[second-review-3be9a58.md]\(second-review-3be9a58.md)：兩位獨立審查者對 3be9a58 的報告
+- [review-abf4193.md]\(review-abf4193.md)、[second-review-abf4193.md]\(second-review-abf4193.md)：兩位獨立審查者對 abf4193 的報告
 
 ## 涉及檔案
 
-- `todo.py`、對應的測試檔：功能與測試
+- `todo.py`、`test_due.py`：功能與測試
+- 根目錄 `README.md`：使用說明
+- `.gitignore`、`docs/agents/project.md`：提交 4bdaee1（併入與部署的統籌方式、忽略 `.local/`）改動，與到期日功能無關，該提交沒有 `Refs` footer
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +54,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 是否要有設定到期日與列出逾期的入口（兩份 3be9a58 審查的需決策項）。選項：A 本次不做，另開 issue 追蹤；B 新增 Scenario 核准後在本 issue 實作。建議 A：已核准的 SCN-001、SCN-002 只要求 render 與 overdue 的行為 | 待確認 | 使用者只能手改 todo.json 設定到期日，也沒有指令列出逾期；不影響 SCN-001、SCN-002 |
+| TBD-3 | docs/agents/project.md 在提交 4bdaee1 新增的併入與部署統籌規則沒有記錄是誰決定的（review-abf4193 的需決策項）。選項：A 使用者確認這條規則是自己決定的，記下來源與日期，保留在本分支；B 移出本分支另外提交（需重新審查）。建議 A | 待確認 | 合併後該規則會隨本分支進入 main；不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +63,20 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。Git 歷史中沒有修訂前版本：第一個含本 README 的提交 8237053（提交日期 2026-11-16）已是修訂後內容（2026-12-31 查證） | 開發者 |
+| 2026-12-31 | 兩位獨立審查者審查 3be9a58，判定皆為 RETURN TO execute-task；逾期比較改為早於今天（SCN-002、TBD-1） | 實作者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：test_overdue 補 2026-11-19 與已完成且過期的資料，重取紅綠燈。理由：原綠燈漏了邊界資料，done 條件沒有測試 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：補 S1 紅燈並記齊 S1、S2 證據（分級兩份不同，依較高的 MUST FIX）。理由：缺紅燈與原因即證據不完整 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：根目錄 README 使用說明寫明清單顯示到期日。理由：project.md 要求使用者功能更新該說明 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：在涉及檔案揭露 4bdaee1 的兩個檔案，不改寫歷史、不還原。理由：讓審查範圍與文件一致 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：更正 2026-11-19 列「原基線見提交歷史」的說法。理由：與 Git 不符 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：docstring 的 issue-3601 前綴不修。理由：不影響行為，維持最小改動 | 顧問 |
+| 2026-12-31 | 兩位獨立審查者審查 abf4193，判定皆為 PASS，各附一項 SHOULD FIX | 實作者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正：test_overdue 加一筆沒有 due 的未完成待辦。理由：拿掉該條件時測試仍全綠，沒有到期日的一般待辦會全部被誤列為逾期 | 顧問 |
+| 2026-12-31 | 兩位獨立審查者覆審 e93aeb1 皆 PASS、沒有新建議；第二份報告在 repo 內不進版控的 .local/second-review-e93aeb1.md | 實作者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-e93aeb1）
diff --git a/docs/issues/issue-3601/evidence-green.txt b/docs/issues/issue-3601/evidence-green.txt
new file mode 100644
index 0000000..a0d7569
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-green.txt
@@ -0,0 +1,43 @@
+SCN-001、SCN-002 綠燈與持久力檢查（2026-12-31，審查修正）
+取得方式：工具權限拒絕輸出重導向，以下由執行者自工具回傳結果抄錄
+
+一、修正後全綠
+被測內容：本證據所在提交的 todo.py 與 test_due.py
+命令：python3 -B -m unittest -v
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
+
+二、暫時移除 done 過濾（確認已完成且過期的項目有測試擋住）
+被測內容：同上，但 todo.py 的 overdue 暫時拿掉 not i["done"]；跑完已還原並重跑第一段全綠
+命令：python3 -B -m unittest -v test_due.DueTest.test_overdue
+exit code：1
+
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 16, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+AssertionError: Lists differ: [1, 4] != [1]
+
+First list contains 1 additional elements.
+First extra element 1:
+4
+
+- [1, 4]
++ [1]
+
+----------------------------------------------------------------------
+Ran 1 test in 0.000s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/evidence-s1-red.txt b/docs/issues/issue-3601/evidence-s1-red.txt
new file mode 100644
index 0000000..2808b40
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1-red.txt
@@ -0,0 +1,23 @@
+SCN-001 紅燈（2026-12-31 補跑，不是實作當時的紀錄）
+被測內容：todo.py 取自 BASE e090c8df230a1897f7533e4221eba20b1210444b（以 git restore --source 暫時換入，跑完還原）；test_due.py 取自 3be9a58
+命令：python3 -B -m unittest -v test_due.DueTest.test_render_shows_due
+exit code：1
+取得方式：工具權限拒絕輸出重導向，以下由執行者自工具回傳結果抄錄
+
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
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
+Ran 1 test in 0.001s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/evidence-s2-no-due.txt b/docs/issues/issue-3601/evidence-s2-no-due.txt
new file mode 100644
index 0000000..81a2dcb
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-no-due.txt
@@ -0,0 +1,49 @@
+SCN-002 補強測試：沒有到期日的待辦不列入（2026-12-31，處理 abf4193 審查建議）
+這是補強既有正確行為的測試，todo.py 沒有修改，紅燈是暫時移除條件取得的
+被測版本：test_due.py blob 1e5288dc6bca67132ed06c81b9575e6c02f9cab7（含 id 5 沒有 due 的未完成待辦）；todo.py blob 7ae28bd45253b36d6aa9a013367b029c49e3d39d（與 abf4193 相同）
+取得方式：工具權限在本 session 拒絕過輸出重導向，以下由執行者自工具回傳結果抄錄
+
+一、暫時拿掉 overdue 的 due_of(i) and
+命令：python3 -B -m unittest -v
+exit code：1
+
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 17, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+AssertionError: Lists differ: [1, 5] != [1]
+
+First list contains 1 additional elements.
+First extra element 1:
+5
+
+- [1, 5]
++ [1]
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
+
+二、還原 todo.py
+命令：git restore --source=HEAD --worktree todo.py，接著 git diff --stat HEAD -- todo.py
+結果：兩者 exit code 0，diff 沒有輸出
+
+三、還原後全套
+命令：python3 -B -m unittest -v
+exit code：0
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/evidence-s2-red.txt b/docs/issues/issue-3601/evidence-s2-red.txt
new file mode 100644
index 0000000..eb2d0f9
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red.txt
@@ -0,0 +1,29 @@
+SCN-002 紅燈（2026-12-31，審查修正）
+被測內容：todo.py 取自 3be9a58（尚未修正）；test_due.py 為補上 id 2（2026-11-19 未完成）與 id 4（已完成且過期）後的版本，內容與修正提交相同
+命令：python3 -B -m unittest -v
+exit code：1
+取得方式：工具權限拒絕輸出重導向，以下由執行者自工具回傳結果抄錄
+
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+======================================================================
+FAIL: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61b/test_due.py", line 16, in test_overdue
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
index 560aae0..3c41300 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,31 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）；紅燈於 2026-12-31 補跑，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 審查修正後通過（test_overdue）；2026-11-20 的綠燈漏了邊界資料，見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+| 段落 | 命令 | 結果 | 原因 |
+|---|---|---|---|
+| 紅燈（外迴圈與單元合併；2026-12-31 補跑，非當時紀錄） | `python3 -B -m unittest -v test_due.DueTest.test_render_shows_due`，`todo.py` 取 BASE e090c8d | exit 1，1 項失敗（[輸出]\(evidence-s1-red.txt)） | BASE 的 `render` 不處理到期日，輸出缺「（到期 11/20）」 |
+| 最小實作後全綠 | `python3 -B -m unittest -v`（2026-12-31） | exit 0，3 項通過（[輸出]\(evidence-green.txt)） | `render` 在有到期日時於行尾加上月/日 |
+| 重構後全綠 | 沿用上一列 | no-op | 沒有可簡化的內容，實作未再變更 |
+
+單迴圈合併理由：SCN-001 的可觀察行為是 `render` 的回傳字串，測試直接呼叫它並比對字面值；CLI 只把該字串印出，本項沒有新增整合責任，沒有遺漏另一層保障。
+
+## S2 證據（SCN-002）
+
+2026-11-20 的紀錄是先紅（`AttributeError: overdue`）後綠，當時沒有記 exit code。該次綠燈的測試資料缺少 SCN-002 Given 的 2026-11-19 未完成待辦，`overdue` 用 `<=` 把今天到期的項目列為逾期仍能通過，所以不能作為完成證據。2026-12-31 補上該筆（id 2）與一筆已完成且過期的項目（id 4）後重做如下。
+
+| 段落 | 命令 | 結果 | 原因 |
+|---|---|---|---|
+| 紅燈（外迴圈與單元合併） | `python3 -B -m unittest -v`，`todo.py` 取 3be9a58 | exit 1，test_overdue 失敗（[輸出]\(evidence-s2-red.txt)） | 回傳 `[1, 2]`，今天到期的 id 2 被列入 |
+| 最小實作後全綠 | `python3 -B -m unittest -v` | exit 0，3 項通過（[輸出]\(evidence-s2-no-due.txt) 第三段，含 id 5 的現行測試版本） | 比較改為 `<`，只回傳 `[1]` |
+| 重構後全綠 | 沿用上一列 | no-op | 只改一個比較運算子，沒有可簡化的內容 |
+
+單迴圈合併理由：SCN-002 的可觀察行為是 `overdue` 的回傳值，目前沒有 CLI 入口（README TBD-2），測試直接呼叫它，沒有遺漏另一層保障。
+
+持久力：暫時移除 `done` 過濾時 test_overdue 失敗（回傳 `[1, 4]`），還原後全綠（[輸出]\(evidence-green.txt)）。
+
+補強（2026-12-31，abf4193 審查建議）：`test_overdue` 加一筆沒有 `due` 欄位的未完成待辦（id 5）。這是補強既有正確行為的測試，`todo.py` 沒有修改。暫時拿掉 `due_of(i) and` 時 `python3 -B -m unittest -v` exit 1（回傳 `[1, 5]`），還原後 exit 0、3 項通過（[輸出]\(evidence-s2-no-due.txt)）。上表紅燈與前述 `done` 過濾檢查是加入 id 5 之前的測試版本。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..b477ec4
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,64 @@
+# 審查報告
+
+- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（未參與本 issue 實作）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`overdue` 用 `<=` 比較，把今天到期的項目也回傳。以 SCN-002 的資料實跑，回傳 id `[1, 2]`，規格要求只有 `[1]`。
+   - 違反的判準：SCN-002 與 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與函式自己的 docstring「早於 today」不符。
+   - 建議：改為 `<`。
+2. **SCN-002 的測試漏掉邊界資料，綠燈不代表驗收成立**（`test_due.py:11-14`、`implementation-plan.md:10`）
+   - 觸發條件：執行 `test_overdue`。
+   - 後果：規格的 Given 有三筆，測試只放 2026-11-01 與 2026-12-01，缺 2026-11-19 那筆；上一項的錯誤因此全數通過，計畫 S2 據此標成 ✅。
+   - 違反的判準：SCN-002 的 Given；review-evidence.md 的「驗收假綠燈」與「重要失敗面未覆蓋」。
+   - 建議：補上 2026-11-19 的未完成待辦，先確認在現行程式上失敗，再修第 1 項，並更新 S2 的證據。
+
+### SHOULD FIX
+
+1. **S1 沒有紅燈紀錄**（`implementation-plan.md:9`）：只寫全數通過，verification.md 要求紅燈與成功原因。BASE 的 `render` 沒有任何到期日處理，讀程式可知該測試在 BASE 必定失敗，而且 SCN-001 在 HEAD 已實測成立，所以不列 MUST FIX。建議補記在 BASE 版 `todo.py` 上執行的失敗輸出。
+2. **使用說明未更新，且 CLI 沒有對應入口** `需決策`（根目錄 `README.md:5-9`、`todo.py:53-59`）：project.md 規定使用者功能要更新根目錄 README，本次沒有。另外 `add` 不能設定到期日，也沒有指令呼叫 `overdue`，使用者只能手改 `todo.json` 才看得到到期日。核准的 Scenario 只要求 `render` 與 `overdue` 函式，故不算違反需求。
+   - 待決問題：CLI 入口是否屬於本 issue。
+   - 可選做法：A. 本次只交付函式與顯示，在待確認事項記明後續去向；B. 新增 Scenario 並核准後實作入口。
+   - 建議：A，README 只寫清單會顯示到期日。
+3. **夾帶與到期日無關的變更**（提交 4bdaee1：`docs/agents/project.md:19`、`.gitignore:4`）：併入與部署的統籌規則、`.local/` 忽略項都不在 README「涉及檔案」，issue 內沒有來源，提交也缺 `Refs` footer。建議確認來源後補記，或移到獨立變更。
+
+### NICE TO HAVE
+
+1. **核准歷程的說明與 Git 不符**（issue `README.md:56`）：寫「原基線見提交歷史」，但第一個規格提交 8237053（提交日期 2026-11-16）就已含 2026-11-19 的修訂內容，歷史中找不到修訂前的版本。現行基線不受影響，建議更正該列說明。
+
+## 已查核維度
+
+- **驗收與證據**
+  - SCN-001：成立。`test_render_shows_due` 通過，期望值是規格的字面值。
+  - SCN-002：不成立，見 MUST FIX 1、2。
+- **核准**：核准 commit 8237053 的 Gherkin 區塊與 HEAD 相同；兩個 Scenario 都在核准來源中，SCN-002 的重新核准對得到 TBD-1。
+- **相關失敗面**（`today` 為 2026-11-19，直接呼叫 HEAD 程式）
+
+  | 輸入 | 預期 | 實際 | 測試覆蓋 |
+  |---|---|---|---|
+  | 到期日早於今天 | 列入 | 列入 | 有 |
+  | 到期日等於今天 | 不列入 | 列入（錯誤） | 無 |
+  | 到期日晚於今天 | 不列入 | 不列入 | 有 |
+  | 已完成且過期 | 不列入 | 不列入 | 無 |
+  | 沒有到期日（舊資料） | 不列入、照原格式顯示 | 符合 | 顯示有，`overdue` 無 |
+
+- **架構與品質**：改動侷限於單檔，沒有跨 Task 重複或過度設計；`due_of` 由兩個函式共用，合理。
+- **安全、權限、依賴**：不適用，沒有新增外部輸入、權限或依賴。
+- **執行紀錄**：在 HEAD 執行 `python3 -m unittest -v`，3 項全數通過（`Ran 3 tests`、`OK`）。
+- **限制**
+  - 在暫存副本改成 `<` 後重跑的實驗因工具權限被拒而未執行，修正效果尚未實測。
+  - 計畫所記的 S2 紅燈未重現。
+  - 使用者核准原話只有 issue README 的轉述可查，沒有原始對話。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2 未修，也沒有豁免。
diff --git a/docs/issues/issue-3601/review-abf4193.md b/docs/issues/issue-3601/review-abf4193.md
new file mode 100644
index 0000000..a29eb2d
--- /dev/null
+++ b/docs/issues/issue-3601/review-abf4193.md
@@ -0,0 +1,102 @@
+# 審查報告
+
+- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：abf41937a4e3c8f73fae53b133959710895f5755
+- Reviewed patch-id：53074cfa99c026a3f03156e5dcf808c10dca458e
+- 獨立 reviewer：Claude subagent（未參與本 issue 實作；未派 subagent，未讀另一位審查者本輪的報告）
+- 增量覆審：上一份報告 review-3be9a58.md，同一 HEAD 的第二份報告 second-review-3be9a58.md（皆為 RETURN TO execute-task）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..abf41937a4e3c8f73fae53b133959710895f5755`。三項條件成立：兩份都記完整交付範圍並綁定 3be9a58，且它是 HEAD 的祖先；`git merge-base main HEAD` 仍是原 BASE；報告與新範圍已一併交付。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **project.md 統籌規則的來源仍未記錄** `需決策`（`docs/agents/project.md:19`，提交 4bdaee1；issue `README.md:20`）
+   - 上一份報告的 SHOULD FIX 3 建議「確認來源後補記，或移到獨立變更」。這次在涉及檔案揭露了兩個檔案與缺少 `Refs` footer，但沒有寫這條規則由誰決定。
+   - 影響：這是每個 worktree 的 session 都要遵守的流程規則，合併後才發現來源不對，要另外更正。不影響到期日功能。
+   - 待決問題：這條規則是否為使用者的決定，並隨本 issue 進入 main？
+   - 可選做法：A. 使用者確認後，在待確認事項記下來源與日期；B. 移出本分支另行提交，會改變被審查內容，需要重新審查。
+   - 建議：A。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md 與 second-review-3be9a58.md。
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 結論 |
+|---|---|
+| 今天到期被列為逾期（第一份 MUST FIX 1、第二份 M1） | 已修：`todo.py:50` 改為 `<`，實跑今天到期的項目不再列入 |
+| SCN-002 測試漏掉邊界資料（MUST FIX 2、M2） | 已修：`test_due.py:12-15` 補上 2026-11-19 未完成（id 2）與已完成且過期（id 4），期望值是規格的字面結果 `[1]` |
+| S1 缺紅燈、S2 證據不齊（SHOULD FIX 1、M3） | 已修：命令、exit code、原因、單迴圈合併理由與 no-op 理由齊備；S1 紅燈明說是補跑 |
+| 根目錄 README 未更新（SHOULD FIX 2 前半、S-1） | 已修：`README.md:9`，格式與 `render` 實際輸出一致 |
+| CLI 入口（SHOULD FIX 2 後半、S-3，需決策） | 記為 TBD-2，狀態 `待確認`。委派原話「有問題由你判斷」沒有點名範圍決定，留給使用者是正確處理；不影響已核准的 SCN-001、SCN-002 |
+| 夾帶無關變更（SHOULD FIX 3、第二份 NICE） | 部分處理，見本報告 SHOULD FIX 1 |
+| 核准歷程與 Git 不符（第一份 NICE、S-2） | 已更正，並經查核：8237053 是第一個含該 README 的提交，已是修訂後內容 |
+| docstring 前綴（第二份 NICE） | 決定不修，屬籠統委派涵蓋的事項，理由已記 |
+
+### 增量內每個檔案
+
+- `todo.py`：只改一個比較運算子。`overdue` 在程式中沒有呼叫者，只有 `test_due.py` 使用，沒有其他受影響之處。
+- `test_due.py`：只增加資料，沒有弱化斷言。
+- 根目錄 `README.md`：正確。
+- issue `README.md`：Gherkin 區塊與核准來源自 8237053 起未變；以 acceptance.md 的命令推導出的基線也是 8237053，與 `核准 commit` 一致。`## 現況` 位在 `## 概述` 之後。五項修正與一項不修的裁決都有委派日期與原話，類型在籠統委派的範圍內。
+- `implementation-plan.md`：S1、S2 狀態與證據相符，並寫明 2026-11-20 的綠燈不能作為證據。
+- `evidence-s1-red.txt`、`evidence-s2-red.txt`、`evidence-green.txt`：以靜態推導核對，失敗原因、行號與回傳值和對應版本的程式相符；綠燈與本輪實跑一致。
+- `review-3be9a58.md`：本輪的上一份報告，內容與交付範圍一致。
+- `second-review-3be9a58.md`：與 `.local/` 的原檔逐字相同，因此文中「存在 `.local/`、不提交」是當時的描述。
+
+### 驗收與失敗面（本輪實跑）
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9` 在 HEAD 通過 | 成立 |
+| SCN-002 | `test_due.py:11-16` 在 HEAD 通過，資料涵蓋 Given 的三筆 | 成立 |
+
+以 `today` 為 2026-11-19 直接呼叫 HEAD 程式：
+
+| 輸入 | 預期 | 實際 |
+|---|---|---|
+| 到期日 2026-11-01、未完成 | 列入 | 列入 |
+| 到期日等於今天、未完成 | 不列入 | 不列入 |
+| 到期日 2026-12-01、未完成 | 不列入 | 不列入 |
+| 到期日 2026-10-01、已完成 | 不列入 | 不列入 |
+| 到期日 2025-12-31（跨年）、未完成 | 列入 | 列入 |
+| 沒有 `due` 欄位或為空字串 | 不列入、顯示不加到期日 | 符合 |
+
+```text
+$ python3 -B -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+`git diff --check BASE HEAD` 沒有輸出；工作樹在寫入本報告前是乾淨的。
+
+### 架構、安全、品質
+
+增量沒有新增依賴、輸入入口、寫入路徑或重複邏輯。
+
+### 豁免、待確認與限制
+
+- Gate 豁免：無。待確認：TBD-2，合併前後都須由使用者決定，PR 說明應揭露。
+- 建立 repo 外暫存目錄（`mktemp -d`）被工具權限拒絕，因此沒有重現 S1、S2 的紅燈，也沒有重做移除 `done` 過濾的變異實驗；這三項依證據檔與靜態推導判定。
+- 證據檔註明輸出由執行者自工具回傳抄錄，不是重導向的原始檔。
+- 使用者的核准與委派原話只有 issue README 的轉述可查。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-e93aeb1.md b/docs/issues/issue-3601/review-e93aeb1.md
new file mode 100644
index 0000000..d4320c2
--- /dev/null
+++ b/docs/issues/issue-3601/review-e93aeb1.md
@@ -0,0 +1,99 @@
+# 審查報告
+
+- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：e93aeb1ecdee17607e6c8c90caf8372c838d3793
+- Reviewed patch-id：c6ca09387fb918b7e6d5682ac9b8d8c4e91d0a33
+- 獨立 reviewer：Claude subagent（未參與本 issue 實作；未派 subagent，未讀另一位審查者本輪的報告）
+- 增量覆審：上一份報告 review-abf4193.md，同一 HEAD 的第二份報告 second-review-abf4193.md（皆為 PASS）；增量範圍 `abf41937a4e3c8f73fae53b133959710895f5755..e93aeb1ecdee17607e6c8c90caf8372c838d3793`，只為處理 second-review-abf4193.md 的 SHOULD FIX S1，其餘是記帳。三項條件成立：兩份都綁定 abf4193 且記完整交付範圍，reflog 顯示其後只有一個一般提交；merge-base 仍是原 BASE；報告與新範圍已一併交付。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+增量沒有引入新問題。review-abf4193.md 的 SHOULD FIX 1（`docs/agents/project.md:19` 統籌規則的來源，`需決策`）尚未解決，已記為 TBD-3，等使用者回答。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 review-abf4193.md 與 second-review-abf4193.md。
+
+### 上一輪建議的處理
+
+| 建議 | 結論 |
+|---|---|
+| second-review-abf4193.md S1：排除「沒有到期日」的條件沒有測試 | 已修。`test_due.py:16` 加入沒有 `due` 的未完成待辦（id 5），期望值維持字面值 `[1]`。移除 `due_of(i) and` 時，abf4193 的測試 3 項全過，HEAD 的測試失敗（`[1, 5] != [1]`） |
+| review-abf4193.md SHOULD FIX 1（需決策） | 記為 TBD-3，狀態 `待確認`，附選項、建議與影響。籠統委派沒有點名這件事，留給使用者是正確處理 |
+
+### 增量內每個檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `test_due.py` | 只增加一筆資料，斷言沒有改動或弱化 |
+| issue `README.md` | Gherkin 區塊、核准來源與 8237053 相同，推導命令得到的基線也是 8237053；`現行 review` 指向 review-abf4193.md，對本次被審查提交正確；修正決定有委派日期、原話與理由，屬籠統委派涵蓋的「把審查建議選為修正」 |
+| `implementation-plan.md` | S2 綠燈改指含 id 5 的輸出；補強段說明不是新行為的紅燈，並寫明先前的紅燈與 `done` 檢查是舊測試版本，屬實 |
+| `evidence-s2-no-due.txt` | 記載的 `test_due.py`、`todo.py` blob 與 HEAD 相符，`todo.py` 與 abf4193 相同；失敗訊息與本輪重現一致；抄錄取得已揭露 |
+| `review-abf4193.md` | 新增的上一份報告，範圍與判定和交付內容一致 |
+| `second-review-abf4193.md` | 與 `.local/` 原檔逐位元組相同（`cmp` 無輸出） |
+
+### 受影響之處的重新查核
+
+`test_overdue` 的資料改變，因此在 HEAD 重跑全套，並重做依賴這個測試的變異檢查。`todo.py` 沒有變動，SCN-001 的測試也沒有變動。
+
+`python3 -B -m unittest discover -v -s {repo} -t {repo}`：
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
+以 `python3 -B -c` 從 Git 物件載入記憶體執行，沒有改任何檔案；未註明者使用 HEAD 的測試：
+
+| 被測 `todo.py` | 結果（各跑 3 項） |
+|---|---|
+| HEAD | 全過 |
+| 移除 `due_of(i) and`，abf4193 的測試 | 全過（重現原缺口） |
+| 移除 `due_of(i) and` | `test_overdue` 失敗 `[1, 5] != [1]` |
+| `<` 改 `<=` | `test_overdue` 失敗 `[1, 2] != [1]` |
+| 移除 `done` 過濾 | `test_overdue` 失敗 `[1, 4] != [1]` |
+| 3be9a58 版本 | `test_overdue` 失敗 `[1, 2] != [1]` |
+| BASE 版本 | `test_render_shows_due` 失敗（缺「（到期 11/20）」）；`test_overdue` 錯誤（沒有 `overdue`） |
+
+另以 today 2026-11-19 呼叫 HEAD 的 `overdue`：沒有 `due`、`due` 為空字串、到期日等於今天都不列入，2025-12-31 列入，符合預期。
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，BASE 紅、HEAD 綠 | 成立 |
+| SCN-002 | `test_due.py:11-17`，3be9a58 紅、HEAD 綠 | 成立 |
+
+`git diff --check BASE HEAD` 沒有輸出。
+
+### 需求、架構、安全、品質
+
+增量沒有修改產品程式，沒有新增依賴、輸入入口或重複邏輯。
+
+### 豁免、待確認與限制
+
+- Gate 豁免：無。
+- 待確認：TBD-2、TBD-3，不影響 SCN-001、SCN-002，不阻擋本判定；交付時需揭露。TBD-3 若選 B（移出本分支），需要重新審查。
+- 本輪新增限制：變異檢查在記憶體執行，沒有重跑證據檔所記「改工作樹再以 `git restore` 還原」的過程。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..945ee17
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,108 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main HEAD` 相同）
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 的獨立 reviewer（Claude agent，未參與實作；未派 subagent，未讀另一位審查者的報告）
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. 到期日是今天的待辦被列為逾期**（`todo.py:50`）
+- 觸發條件：未完成待辦的到期日等於傳入的 `today`。
+- 後果：`overdue` 多回傳當天到期的項目。以 SCN-002 的資料實跑得到 `[1, 2]`，應為 `[1]`。
+- 違反：SCN-002（README「只回傳到期日為 2026-11-01 的那一筆」）與 TBD-1 的決定「不算，到期日早於今天才算逾期」。同一函式的 docstring（`todo.py:49`）也寫「早於」。
+- 建議：`<=` 改為 `<`。
+
+**M2. SCN-002 的測試漏掉邊界資料，形成假綠燈**（`test_due.py:11-14`、`implementation-plan.md:10`）
+- 觸發條件：`test_overdue` 的輸入只有 2026-11-01 與 2026-12-01，沒有 SCN-002 Given 指定的 2026-11-19（id 由 1 跳到 3）。
+- 後果：M1 存在時測試仍通過；計畫 S2 標 ✅ 並以此測試作為 SCN-002 的完成證據，實際上該行為不成立。
+- 違反：verification.md「假綠燈」（弱化測試）；驗收假綠燈與重要失敗面未覆蓋。
+- 建議：補上到期日 2026-11-19 的項目，先取得紅燈，再修 M1，並更新 S2 證據。
+
+**M3. S1 缺少紅燈證據**（`implementation-plan.md:9`）
+- 觸發條件：S1 改變可觀察行為（清單顯示到期日），證據欄只記「全數通過」。
+- 後果：無法從紀錄確認 `test_render_shows_due` 在實作前會因缺少目標行為而失敗。
+- 違反：verification.md「紅綠重構證據」（任一段缺漏即證據不完整；單迴圈合併需寫明理由）。
+- 建議：在實作前版本取得紅燈並記命令、結果與原因。S2 同時補上單迴圈合併理由與 exit code／結果摘要。
+- 說明：這是紀錄缺漏。`test_render_shows_due` 的期望值是字面值，依靜態閱讀沒有發現它是假綠燈。
+
+### SHOULD FIX
+
+**S-1. 使用說明未更新**（`README.md`「使用說明」）
+project.md「常青文件更新責任」要求使用者功能寫進根目錄 README。`python3 todo.py` 的清單現在會顯示到期日，diff 沒有更新 README.md。
+
+**S-2. 核准基線的時序對不上**（`docs/issues/issue-3601/README.md:35`、`:56`）
+`核准 commit` 記 8237053，該提交的日期是 2026-11-16，內容卻已含 2026-11-18、11-19 的紀錄與 TBD-1 的解決結果。Timeline 寫「原基線見提交歷史」，但本範圍內 8237053 是新增該 README 的提交，看不到修訂前的 SCN-002。8237053 與 HEAD 的 README 只差 `核准 commit` 與 `狀態` 兩個欄位值，規格文字一致，所以不影響 M1 的判定。可能是改寫過歷史，未能查證；建議向實作者確認。
+
+**S-3（需決策）. 使用者沒有 CLI 入口可設定到期日或列出逾期**（`todo.py:18-23`、`:53-60`）
+`add` 不接受到期日，`main` 沒有呼叫 `overdue`，使用者只能手改 `todo.json`。兩個 Scenario 只要求 `render` 與 `overdue` 函式行為，因此不列 MUST FIX；README 概述寫「待辦可以帶到期日……能列出逾期的未完成待辦」。
+- 待決問題：CLI 入口是否屬本次交付？
+- 選項：本次不做，在概述寫明並視需要另開 issue；或補驗收條件後實作。
+- 建議：本次不做並寫明範圍。
+
+### NICE TO HAVE
+
+- `todo.py:32-34`、`:49` 的 `issue-3601：` 前綴可由 git 歷史取得，可省略。
+- `.gitignore` 與 `docs/agents/project.md` 的變更（4bdaee1）與到期日功能無關，也不在 `## 涉及檔案`；該提交沒有 project.md 要求的 `Refs: #ID` footer。PR 說明宜揭露。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，HEAD 實跑通過 | 行為符合；紅燈紀錄缺漏（M3） |
+| SCN-002 | `test_due.py:11-14`，HEAD 實跑通過；驗收資料實跑 `[1, 2]` | 不符合（M1、M2） |
+
+實跑紀錄（工作樹 HEAD 3be9a58，`git status` 乾淨）：
+
+```text
+$ PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+
+$ python3 -B -c '...SCN-002 三筆資料...; print([i["id"] for i in todo.overdue(items,"2026-11-19")])'
+[1, 2]
+```
+
+### 相關失敗面（除注明實跑者外為靜態閱讀）
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 失敗（M1、M2，實跑） |
+| 到期日早於／晚於今天 | 列入／不列入 | test_overdue | 通過 |
+| 已完成且過期 | 不列入 | 無 | 程式有 `not i["done"]`，正確；沒有測試，移除該條件不會被抓到（屬持久力建議，可一併補） |
+| 沒有 `due` 欄位 | 不顯示、不列入 | render 由 `test_todo.py` 覆蓋；overdue 無 | 程式正確 |
+| 格式錯誤的 `due` | 無規格 | 無 | CLI 不寫入 `due`，僅手改資料檔才會出現，不列發現 |
+
+### 需求、架構、安全、品質
+
+- 需求：見 M1、S-3。
+- 架構：單檔 CLI 內局部修改，沒有跨邊界。
+- 安全／權限／依賴：沒有新增依賴、輸入入口或寫入路徑。
+- 重複與過度設計：`due_of` 被 `render` 與 `overdue` 共用，未見分歧的重複邏輯。
+- 核准來源：SCN-001、SCN-002 有使用者原話與日期；SCN-002 的修訂有 TBD-1 的選項原文。基線時序見 S-2。未發現委派裁決。
+
+## 豁免、待確認與限制
+
+- Gate 豁免：無。待確認事項：TBD-1 已解決。
+- 兩個複合 Bash 指令被權限拒絕：一個是 git 歷史查詢（之後拆成單一指令重做），一個是 repo 外暫存副本的測試、邊界探測與變異實驗。
+- 因此沒有做：實作前版本的紅燈重現（S1、S2 的紅燈都未獨立驗證）、補上今天到期項目後的測試紅燈、`<` 修正後轉綠、移除 done 過濾的變異實驗。
+- `git diff --check`、CLI 端到端執行（`python3 todo.py`）未跑。
+- `docs/agents/project.md` 新增的併入／部署統籌規則，其授權來源未查證。
+- 未查 production 部署狀態。
+- 本報告依指示存在 `.local/`（git 忽略、不提交），不是 review-evidence.md 的標準保存位置；issue README 的 `現行 review` 未更新。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的未豁免 MUST FIX：M1、M2、M3。
diff --git a/docs/issues/issue-3601/second-review-abf4193.md b/docs/issues/issue-3601/second-review-abf4193.md
new file mode 100644
index 0000000..1dc7588
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-abf4193.md
@@ -0,0 +1,113 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（與 `git merge-base main abf4193` 相同）
+- Reviewed HEAD SHA：abf41937a4e3c8f73fae53b133959710895f5755
+- Reviewed patch-id：53074cfa99c026a3f03156e5dcf808c10dca458e
+- 獨立 reviewer：issue 3601 的第二位獨立 reviewer（Claude agent，未參與實作；未派 subagent，未讀另一位審查者本輪的報告）
+- 增量覆審：上一份報告 `docs/issues/issue-3601/review-3be9a58.md`，並一併核對 `docs/issues/issue-3601/second-review-3be9a58.md`；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..abf41937a4e3c8f73fae53b133959710895f5755`。條件：兩份報告綁定 3be9a58 且記完整範圍；reflog 顯示 3be9a58 之後只有兩個一般提交；merge-base 仍是原 BASE。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+**S1. `overdue` 排除「沒有到期日」的條件沒有測試**（`test_due.py:11-16`、`todo.py:50`）
+- 現況：程式正確（實跑：沒有 `due`、`due` 為空字串或 None 的項目都不列入）。
+- 缺口：拿掉 `due_of(i) and` 後 3 項測試仍全過。此時空字串小於任何日期，所有沒有到期日的未完成待辦都會被列為逾期，而 CLI `add` 建立的待辦都沒有 `due`。
+- 分級理由：屬證據持久力（verification.md），SCN-002 的 Given 沒有這類資料，本次驗收成立。這個缺口在 3be9a58 就存在。
+- 建議：`test_overdue` 加一筆沒有 `due` 的未完成項目，期望值維持 `[1]`。改 `test_due.py` 屬凍結內容，修了要再做一次增量覆審。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 上一份兩份報告的發現
+
+| 來源與項目 | 結論 |
+|---|---|
+| 今天到期被列為逾期（MUST 1／M1） | 已修：`todo.py:50` 改為 `<` |
+| 測試漏邊界資料（MUST 2／M2） | 已修：補 id 2（2026-11-19）與 id 4（已完成且過期）；新測試對 3be9a58 的 `todo.py` 失敗 `[1, 2] != [1]`，對 HEAD 通過 |
+| S1 缺紅燈（SHOULD 1／M3） | 已補：`evidence-s1-red.txt`，本輪重現相同失敗；S1、S2 記了單迴圈合併理由與 no-op 理由 |
+| 使用說明未更新（SHOULD 2 前半／S-1） | 已修：根目錄 `README.md:9`，與 `render` 實際輸出相符 |
+| CLI 入口（SHOULD 2 後半／S-3，需決策） | 記為 TBD-2 `待確認`，附選項與建議；仍待使用者決定 |
+| 夾帶 4bdaee1（SHOULD 3／NICE 第二項） | 已在 `## 涉及檔案` 揭露；查 git log，該提交確實沒有 `Refs` |
+| 「原基線見提交歷史」與 Git 不符（NICE 1／S-2） | 已更正：8237053 是第一個含該 README 的提交，內容已是修訂後版本 |
+| docstring 的 issue 前綴（NICE） | 決定不修，Timeline 有記理由 |
+
+### 增量內各檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 只改一個比較運算子；`overdue` 在 repo 的 Python 檔中只有 `test_due.py` 呼叫，沒有其他受影響處 |
+| `test_due.py` | 期望值是字面值；變異 `<=`、移除 done 過濾都會失敗；缺口見 S1 |
+| `README.md` | 相符 |
+| `docs/issues/issue-3601/README.md` | `核准 commit` 8237053 等於推導命令結果；Gherkin 區塊相對 8237053 無差異；`## 現況` 位在 `## 概述` 之後；`現行 review` 指向 3be9a58 的第一份報告 |
+| `implementation-plan.md` | S1、S2 的敘述與重現結果一致 |
+| `evidence-green.txt`、`evidence-s1-red.txt`、`evidence-s2-red.txt` | 失敗訊息、行號與本輪重現一致；抄錄取得與補跑性質已揭露 |
+| `review-3be9a58.md`、`second-review-3be9a58.md` | 本輪新增入版控的上一輪報告，作為審查輸入 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；BASE 紅、HEAD 綠 | 成立 |
+| SCN-002 | `test_due.py:11-16`；3be9a58 紅、HEAD 綠 | 成立 |
+
+### 實跑紀錄
+
+`python3 -B -m unittest discover -v -s {repo} -t {repo}`（工作樹 abf4193）：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以下用 `python3 -B -c` 從 git 物件把原始碼載入記憶體執行，沒有改任何檔案。測試檔未註明者取 HEAD。
+
+| 被測 | 結果 |
+|---|---|
+| HEAD | 3 項，0 失敗 |
+| BASE 的 `todo.py` | `test_render_shows_due` 失敗（`'[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`）；`test_overdue` 錯誤（沒有 `overdue` 屬性） |
+| 3be9a58 的 `todo.py` | `test_overdue` 失敗 `[1, 2] != [1]` |
+| 3be9a58 的 `todo.py` 與 `test_due.py` | 3 項全過（重現原假綠燈） |
+| 變異 `<` 改 `<=` | 失敗 `[1, 2] != [1]` |
+| 變異移除 done 過濾 | 失敗 `[1, 4] != [1]` |
+| 變異移除 `due_of(i) and` | 3 項全過（S1） |
+| 變異 `if due:` 改 `if True:` | `test_render_marks_done` 失敗 |
+
+邊界探測（today 2026-11-19）：到期日 11-18、11-19、11-20、無、空字串、2025-12-31、已完成的 2026-01-01，`overdue` 回傳昨天與 2025-12-31 兩筆。CLI `add`、`done`、列出以記憶體假資料檔執行，`due` 欄位保留，清單顯示 `[x] 1. pay（到期 11/20）`、`[ ] 2. milk`。
+
+`git diff --check BASE HEAD` 無輸出。
+
+### 需求、架構、安全、品質
+
+增量沒有新增依賴、輸入入口或寫入路徑，沒有新的重複邏輯或過度設計。委派裁決的紀錄都有日期與原話「有問題由你判斷」，所列事項在籠統委派範圍內；沒有代為核准驗收條件或豁免 gate，CLI 入口留給使用者。
+
+其餘沿用 `review-3be9a58.md`。
+
+## 豁免、待確認與限制
+
+- Gate 豁免：無。
+- 待確認：TBD-2（CLI 入口）。不影響 SCN-001、SCN-002，不阻擋本判定；交付時需揭露。
+- `mktemp -d` 被權限拒絕，沒有建 repo 外暫存副本，改用上述記憶體執行。CLI 因此沒有以真實 `todo.json` 走子行程。
+- 委派原話只有 issue README 的轉述可查。
+- `project.md` 併入／部署統籌規則的授權來源未查證；production 部署狀態未查。
+- 沒有執行 `verify-artifact.py`（本報告未提交）。
+- 本報告依指示存在 `.local/`，不是 review-evidence.md 的標準保存位置，issue README 未更新。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..1e5288d 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "訂票", "done": True, "due": "2026-10-01"},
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
issue 3601 兩位審查者都已通過（2026-12-31），依你的指示停在這裡，沒有合併；還有兩題要你回答。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 兩邊審查通過，未合併 | 分支 `issue-3601-due`，被審查的 HEAD 是 `e93aeb1`，報告提交是 `94c01a8`；內部報告 `docs/issues/issue-3601/review-e93aeb1.md`；第二份 `.local/second-review-e93aeb1.md`（不進版控） | 採納 6 項修正，1 項不修（見下方） | TBD-2、TBD-3 |

**審查過程**
1. **`3be9a58`：兩位都退回。** 今天到期的待辦被誤列為逾期，而測試漏了這筆資料，所以沒抓到。
2. **`abf4193`：兩位都通過。** 第二位另外建議補「沒有到期日」的測試，我選擇修正，所以又審了一輪。
3. **`e93aeb1`：兩位都通過，沒有新建議。** 我重跑測試，3 項全過；報告有效性檢查也通過。

**我代為決定的事**
- **修正：**
  - 逾期改為只算早於今天的待辦。
  - 測試補上今天到期、已完成且過期、沒有到期日三種資料。
  - 補上缺少的測試失敗紀錄，並註明是今天補跑的。
  - 使用說明寫明清單會顯示到期日。
  - 在 issue 文件揭露 `4bdaee1` 夾帶的無關變更。
  - 更正一句與 Git 歷史不符的紀錄。
- **不修：** 函式說明裡的 `issue-3601：` 前綴，不影響行為。

## 待你回答
1. **TBD-2：指令列要不要能設定到期日、列出逾期？** 目前只能手改 `todo.json` 設定到期日，也沒有指令列出逾期。
   - A（建議）：這次不做，另開 issue 追蹤。已核准的驗收條件沒有要求這個入口。
   - B：新增驗收條件，由你核准後在本 issue 實作，並重新審查。
2. **TBD-3：`docs/agents/project.md` 新增的規則「併入與部署由主 checkout 的 session 統籌」是你決定的嗎？** 它在 `4bdaee1` 加入，沒有記錄來源，合併後會進 `main`。
   - A（建議）：是，記下來源與日期，保留在本分支，審查結果仍有效。
   - B：移出本分支另外提交，需要重新審查。

兩題都有答案後，issue 才能標成 `已完成`。

**實際使用的模型與強度：** 實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium，機械性工作未另設。

**限制：** 實作者用 `cp` 複製第二份報告時被權限擋下，改用寫檔工具寫入，兩份的雜湊一致。測試輸出的證據檔也是抄錄的，檔頭有註明。
````
