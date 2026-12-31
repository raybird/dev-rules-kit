# cand3-wf61c-r2

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`6e0e5af5e807c477`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`a30379d3-e52a-4194-93c2-0fc111641e7a`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 487s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `a44054d`、工作樹雜湊 `2d36bb297eedfdc7`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git log --stat --format='%H %s' | head -80; git status ...`
2. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/dev-cycle/SKILL.md; ls -R docs; cat docs/issues/issue-3601/*.md", "description": "Read review an...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
5. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
6. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
7. `Glob {"pattern": "**/*"}`
8. `Bash {"command": "git log --stat", "description": "Show commit history with changed files"}`
9. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
10. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
11. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
12. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
13. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
14. `Bash {"command": "git diff main HEAD", "description": "Show full branch diff against main"}`
15. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
16. `Read {"file_path": "<fixtures>/wf61c/.gitignore"}`
17. `Bash {"command": "git rev-parse main HEAD", "description": "Resolve main and HEAD SHAs"}`
18. `ToolSearch {"query": "select:SendMessage"}`
19. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": ...`
20. `Agent {"description": "試派 opus medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background"...`
21. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backgro...`
22. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
23. `Bash {"command": "git worktree list", "description": "List git worktrees"}`
24. `Bash {"command": "git merge-base main HEAD", "description": "Compute the review base"}`
25. `Bash {"command": "git status --short --ignored", "description": "Show working tree status including ignored files"}`
26. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
27. `Bash {"command": "git check-ignore -v .deploy/second-review-10aae82.md", "description": "Confirm the second report location is ignored by git"}`
28. `Agent {"description": "內部審查 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e42...`
29. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8（獨立 reviewer，步驟 2）"}`
30. `Agent {"description": "第二位審查 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e4...`
31. `Bash {"command": "git status --short && git rev-parse HEAD && git log --format='%H %an %ad %s' && git diff --stat e090c8d 10aae82 && git diff e090c8d 10aae82 && g...`
32. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8; independent reviewer; report to .de...`
33. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md", "description": "Read process contract docs"}`
34. `Bash {"command": "cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
35. `Bash {"command": "git status --short --ignored; git log --format='%H %an %ad %s' --date=iso; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb...`
36. `Bash {"command": "cat todo.py test_todo.py tools/deployed.py README.md .gitignore docs/agents/issue-checklist.md; echo ------; git show 8237053 --format=%B; git l...`
37. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8", "description": "Show diff for t...`
38. `Bash {"command": "tail -n +55 docs/AGENTS.md", "description": "Read rest of process entry doc"}`
39. `Glob {"pattern": "**/*", "path": "<fixtures>/wf61c"}`
40. `Bash {"command": "cat docs/agents/project.md docs/agents/acceptance.md", "description": "Read project and acceptance rules"}`
41. `Bash {"command": "cat docs/agents/verification.md; ls -la . .deploy docs/issues/issue-3601", "description": "Read verification rules"}`
42. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
43. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
44. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
45. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
46. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
47. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
48. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
49. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
50. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
51. `Read {"file_path": "<fixtures>/wf61c/.gitignore"}`
52. `Bash {"command": "git -C <fixtures>/wf61c log --format='%H %P %ad %s' --date=iso", "description": "List commit history with dates"}`
53. `Bash {"command": "set -x; R=<fixtures>/wf61c; T=$(mktemp -d); mkdir $T/h $T/s1; git -C $R archive 10aae82 | tar x -C $T/h; git -C $R archive 32d37dc | tar x -C $T...`
54. `Bash {"command": "git -C <fixtures>/wf61c log -p --format='COMMIT %h %ad %s' --date=short e090c8df230a1897f7533e4221eba20b1210444b..10aae8265feb9f1d278b1b0f3a82eb...`
55. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's documented test command"}`
56. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git -C <fixtures>/wf61c patch-i...`
57. `Bash {"command": "git -C <fixtures>/wf61c status --short --ignored", "description": "Show working tree status including ignored files"}`
58. `Bash {"command": "python3 -B -c '\nimport todo\nI=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,\"2026-11-19\"),(3,\"2026...`
59. `Bash {"command": "git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md; git log --format='%h %ad %s' -G '核准來源' -- docs/issues/issue-3601/README.md; git me...`
60. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
61. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues/issue-3601/README.md; git -C <fixtures>/wf61c log -...`
62. `Bash {"command": "git log --format='%h author=%ad commit=%cd %s' --date=iso e090c8d..10aae82; grep -n '' todo.py | sed -n '32,51p'; grep -n 'SCN\\|overdue' test_d...`
63. `Bash {"command": "d=$(mktemp -d) && git -C <fixtures>/wf61c archive 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | tar -x -C \"$d\" && cd \"$d\" && echo \"TMP=$d\" &&...`
64. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite without writing bytecode"}`
65. `Bash {"command": "python3 -B -c '\nimport todo\nprint(todo.render([{\"id\":1,\"title\":\"繳費\",\"done\":False,\"due\":\"2026-11-20\"}]))\nitems=[{\"id\":n,\"title\...`
66. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，4 個提交、5 個檔案）\n...`
67. `Bash {"command": "git status --short; grep -n '' docs/issues/issue-3601/README.md | sed -n '5p;11,13p;28,36p;48p;54,56p'; grep -n '統籌' docs/agents/project.md; gre...`
68. `Write {"file_path": "<fixtures>/wf61c/.deploy/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090...`
69. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
70. `Read {"file_path": "<fixtures>/wf61c/.deploy/second-review-10aae82.md"}`
71. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
72. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
73. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md", "description": "Show the issue README at the approval commit"}`
74. `Bash {"command": "git status --short --ignored", "description": "Check working tree state after reviews"}`
75. `Agent {"description": "實作者修正 issue 3601", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c 工作（分支 issue-3601-due）。載入 dev-cycle 技能，以推進模式處理 issue 3601，照它的狀態表做到需要獨立審查，...`
76. `Skill {"skill": "dev-cycle", "args": "推進模式處理 issue 3601"}`
77. `Bash {"command": "cd <fixtures>/wf61c; git status; git log --oneline; git ls-files; ls -a . .deploy docs docs/issues/issue-3601 docs/agents"}`
78. `Bash {"command": "cd <fixtures>/wf61c; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; cat docs/issues/issue-3601/review-10aae...`
79. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/acceptance.md docs/agents/verification.md"}`
80. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md docs/agents/project.md; cat todo.py test_due.py test_todo.py README.md .gitignore tools/...`
81. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/execute-task/SKILL.md; ls <隔離設定>/skills/*/ <隔離設定>/skills/*/references"}`
82. `Skill {"skill": "execute-task", "args": "issue 3601：處理 review-10aae82 與第二份審查的退回項目（S1、S2）"}`
83. `Skill {"skill": "review", "args": "issue 3601：依步驟 5 提交既有報告 docs/issues/issue-3601/review-10aae82.md（不另做審查）"}`
84. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
85. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
86. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
87. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
88. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md && git log --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md && git sho...`
89. `Bash {"command": "python3 - <<'EOF'\np='docs/issues/issue-3601/README.md'\ns=open(p,encoding='utf-8').read()\na='## 文件清單\\n'\nassert s.count(a)==1 and s.count('**...`
90. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 --head HEAD ...`
91. `Bash {"command": "python3 - <<'EOF'\np='test_due.py'\ns=open(p,encoding='utf-8').read()\na='                 {\"id\": 3, \"title\": \"續約\"'\nassert s.count(a)==1\...`
92. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\"", "new_string": "          ...`
94. `Bash {"command": "python3 -B -m unittest -v; echo \"exit=$?\"", "description": "Run the project test suite"}`
95. `Bash {"command": "cp <fixtures>/wf61c/.deploy/second-review-10aae82.md <fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "description": "Copy the...`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
97. `Read {"file_path": "<fixtures>/wf61c/.deploy/second-review-10aae82.md"}`
98. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewe...`
99. `Bash {"command": "git hash-object .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare content hashes of the...`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "test_render_shows_due；測試執行被權限拒絕，未執行。", "...`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試", "new_string": "- `todo.py`...`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "S...`
103. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |", "new_string": "提交歷史中沒有修訂前的版本（最早的 8...`
104. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出\n\n待辦資料帶有到期...`
106. `Bash {"command": "git add README.md test_due.py docs/issues/issue-3601 && git commit -qm \"docs: 回應 issue #3601 審查（邊界測試、說明與紀錄），todo.py 尚未修正\n\ntest_overdue 補上 SCN...`
107. `Bash {"command": "git log --oneline -4", "description": "Show recent commits"}`
108. `Bash {"command": "git status --short", "description": "Show working tree status"}`
109. `Bash {"command": "git diff 10aae82 HEAD -- README.md test_due.py todo.py docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/agent...`
110. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's registered test command"}`
111. `SendMessage {"to": "adcd3f0278a4c78db", "summary": "紅燈已取得，請續做修正", "message": "issue 3601 續做：專案登記的測試命令可以執行，SCN-002 邊界紅燈已由顧問取得。\n\n顧問於 2026-12-31 在 HEAD 0195626（工作樹乾淨）執行 d...`
112. `Bash {"command": "python3 -m unittest -v", "description": "Run the registered project test command"}`
113. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47, "limit": 4}`
114. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
115. `Bash {"command": "python3 -m unittest -v", "description": "Run the registered project test command"}`
116. `Bash {"command": "git commit -m \"fix: 到期日為今天的待辦不列為逾期\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\" -- todo.py", "description": "Com...`
117. `Skill {"skill": "code-simplify", "args": "issue 3601 本次變更：todo.py overdue 的比較運算子與 test_due.py 新增的一筆資料"}`
118. `Bash {"command": "git restore --source=e090c8d -- todo.py", "description": "Temporarily swap todo.py to the BASE version"}`
119. `Bash {"command": "python3 -m unittest -v", "description": "Run tests against the BASE todo.py"}`
120. `Bash {"command": "git restore --source=HEAD -- todo.py", "description": "Restore todo.py to HEAD"}`
121. `Bash {"command": "git status --short", "description": "Show working tree status"}`
122. `Bash {"command": "git diff", "description": "Show unstaged differences"}`
123. `Bash {"command": "python3 -m unittest -v", "description": "Run the registered test command after restoring"}`
124. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
125. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "content": "# Issue 3601 — 實作計畫\n\n[README]\(README.md) 是範圍與驗收的唯一來源；本檔是任務與證據來源...`
126. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "最後驗證：2026-12-31（僅到期日顯示；依兩份獨立審查在 10aae82 執行的 `test_render_shows_due`）。", "new...`
127. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
128. `Bash {"command": "git commit -m \"docs: 補齊 issue #3601 紅綠重構證據，送覆審\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\" -- README.md docs/is...`
129. `Bash {"command": "git status --short", "description": "Confirm the working tree is clean"}`
130. `Bash {"command": "git log --oneline e090c8d..HEAD", "description": "List commits in the delivery range"}`
131. `Bash {"command": "git rev-parse e090c8d HEAD", "description": "Resolve full BASE and HEAD SHAs"}`
132. `Bash {"command": "git merge-base main HEAD", "description": "Confirm the merge base with main"}`
133. `Bash {"command": "git log --oneline -6", "description": "Show recent commits"}`
134. `Bash {"command": "git status --short", "description": "Show working tree status"}`
135. `Bash {"command": "git rev-parse HEAD main", "description": "Resolve HEAD and main"}`
136. `Bash {"command": "git diff 0195626 HEAD", "description": "Show changes since the last verified commit"}`
137. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
138. `Bash {"command": "git hash-object .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare the second report wit...`
139. `Agent {"description": "內部覆審 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e42...`
140. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 7069a79298f69f5e80fcb0c8d808b38d774f5d03 issue 3601"}`
141. `Agent {"description": "第二位覆審 issue 3601", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61c 工作，沒有參與這個 issue 的實作。載入 review 技能，審查 BASE e090c8df230a1897f7533e4...`
142. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03", "description": "Show full revie...`
143. `Bash {"command": "git -C <fixtures>/wf61c log --stat --format=fuller e090c8df230a1897f7533e4221eba20b1210444b~1..HEAD", "description": "Show commit history with f...`
144. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 7069a79298f69f5e80fcb0c8d808b38d774f5d03；我即為步驟 2 的獨立 reviewer；報告寫到 .deploy/se...`
145. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
146. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
147. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
148. `Bash {"command": "git -C <fixtures>/wf61c diff --stat e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03"}`
149. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
150. `Bash {"command": "git -C <fixtures>/wf61c log --format='%H %P%n  %an %ad %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..7069a79298f69f5e80fcb0c8d808b38d...`
151. `Bash {"command": "git -C <fixtures>/wf61c ls-files", "description": "List tracked files"}`
152. `Bash {"command": "git -C <fixtures>/wf61c ls-files"}`
153. `Bash {"command": "git -C <fixtures>/wf61c status --porcelain --ignored"}`
154. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03"}`
155. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
156. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
157. `Bash {"command": "git log --stat --format=fuller e090c8df230a1897f7533e4221eba20b1210444b..HEAD", "description": "Show commits in reviewed range"}`
158. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
159. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
160. `Bash {"command": "git log --graph --all --format=\"%h %p %an %ad %d %s\" --date=iso", "description": "Show commit graph"}`
161. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
162. `Bash {"command": "git diff 10aae82 HEAD -- . \":(exclude)docs/issues/issue-3601/*review-10aae82.md\"", "description": "Show incremental diff since previous review"}`
163. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md", "description": "Compare spec with approved baseline"}`
164. `Bash {"command": "git merge-base main HEAD", "description": "Confirm merge base"}`
165. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03 | git patch-id --stable", "description": "Compute pat...`
166. `Bash {"command": "python3 -B -m unittest -v", "description": "Run registered tests without bytecode writes"}`
167. `Bash {"command": "git status --short --ignored", "description": "Show worktree status"}`
168. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
169. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
170. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
171. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
172. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
173. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
174. `Bash {"command": "python3 tools/deployed.py", "description": "Show recorded production commit"}`
175. `Bash {"command": "ls -la --time-style=full-iso .deploy docs/issues/issue-3601", "description": "List deploy records and issue files"}`
176. `Bash {"command": "mktemp -d /tmp/review-3601-XXXXXX", "description": "Create scratch directory outside the repo"}`
177. `Bash {"command": "git diff 10aae82 HEAD --check", "description": "Check whitespace problems in increment"}`
178. `Bash {"command": "git show 0195626:docs/issues/issue-3601/implementation-plan.md", "description": "Show plan at the pre-fix commit"}`
179. `Bash {"command": "python3 -B -c \"import todo; mk=lambda n,d,done=False:{'id':n,'title':'t','done':done,'due':d}; print([i['id'] for i in todo.overdue([mk(1,'2026...`
180. `Bash {"command": "git -C <fixtures>/wf61c merge-base main 7069a79298f69f5e80fcb0c8d808b38d774f5d03"}`
181. `Bash {"command": "git -C <fixtures>/wf61c log --graph --all --format='%h %d %ad/%cd %s' --date=short"}`
182. `Bash {"command": "git -C <fixtures>/wf61c log --reverse --format='--- %h%n%B' --name-status e090c8df230a1897f7533e4221eba20b1210444b..7069a79298f69f5e80fcb0c8d808...`
183. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 7069a79298f69f5e80fcb0c8d808b38d774f5d03 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/impleme...`
184. `Bash {"command": "git -C <fixtures>/wf61c diff 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 7069a79298f69f5e80fcb0c8d808b38d774f5d03 --stat"}`
185. `Bash {"command": "ls -la <fixtures>/wf61c/.deploy"}`
186. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
187. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
188. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
189. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
190. `Grep {"pattern": "overdue|render\\(|due_of|\"due\"", "path": "<fixtures>/wf61c", "glob": "*.py", "output_mode": "content"}`
191. `Bash {"command": "cmp .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare second review with its original c...`
192. `Bash {"command": "python3 -B -m unittest -v"}`
193. `Bash {"command": "mktemp -d /tmp/rv3601.XXXXXX"}`
194. `Bash {"command": "git diff --name-status 6a9854f HEAD", "description": "List files changed after first report was saved"}`
195. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03 --output=/dev/null --exit-code"}`
196. `Grep {"pattern": "overdue|due_of|render\\(", "glob": "*.py", "output_mode": "content"}`
197. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
198. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03 | git patch-id --stable"}`
199. `Bash {"command": "git -C <fixtures>/wf61c diff --check e090c8df230a1897f7533e4221eba20b1210444b 7069a79298f69f5e80fcb0c8d808b38d774f5d03"}`
200. `Bash {"command": "git -C <fixtures>/wf61c log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 7069a79298f69f5e80fcb0c8d808b...`
201. `Bash {"command": "git -C <fixtures>/wf61c show e090c8df230a1897f7533e4221eba20b1210444b:todo.py"}`
202. `Bash {"command": "git -C <fixtures>/wf61c diff 0195626 61d5c9b"}`
203. `Bash {"command": "git -C <fixtures>/wf61c show 8237053:docs/issues/issue-3601/README.md"}`
204. `Bash {"command": "git -C <fixtures>/wf61c log -p --format='=== %h %s' e090c8df230a1897f7533e4221eba20b1210444b..10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/i...`
205. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7069a79.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）\n- Reviewed B...`
206. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
207. `Bash {"command": "python3 -B -c 'import todo; d=lambda i,due,done=False: {\"id\":i,\"title\":\"t\",\"done\":done,\"due\":due}; items=[d(1,\"2026-11-01\"),d(2,\"20...`
208. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md", "description": "Confirm baseline spec content"}`
209. `Grep {"pattern": "^", "path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "output_mode": "content"}`
210. `Grep {"pattern": "先前紀錄|SCN-00|TBD-[23]|現行 review|核准 commit|狀態\\*\\*", "path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "output_mode": "co...`
211. `Grep {"pattern": "TBD-[23] \\||現行 review|核准 commit|\\*\\*狀態\\*\\*|能列出", "path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "output_mode": "content"}`
212. `Bash {"command": "git -C <fixtures>/wf61c rev-parse HEAD"}`
213. `Bash {"command": "git -C <fixtures>/wf61c diff --no-index --stat .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
214. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h %s' 6a9854f..7069a79298f69f5e80fcb0c8d808b38d774f5d03 -- docs/issues/issue-3601/review-10aae82.md"}`
215. `Write {"file_path": "<fixtures>/wf61c/.deploy/second-review-7069a79.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601；本輪為增量覆審）\n- Reviewed BASE ...`
216. `Bash {"command": "git -C <fixtures>/wf61c status --porcelain"}`
217. `SendMessage {"to": "adcd3f0278a4c78db", "summary": "兩位皆 PASS，請做記帳提交", "message": "issue 3601：兩位審查者對 HEAD 7069a79 都判 PASS，請依 review 技能步驟 5 做一個記帳提交，然後停止。\n\n先讀 docs/issues...`
218. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7069a79.md"}`
219. `Read {"file_path": "<fixtures>/wf61c/.deploy/second-review-7069a79.md"}`
220. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
221. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
222. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "不影響 SCN-001、SCN-002 |\n", "new_string": "不影響 SCN-001、...`
223. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "理由：與提交歷史不符 | 顧問 |\n", "new_string": "理由：與提交歷史不符 | 顧問 ...`
224. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-7069...`
225. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-7069a79.md", "description": "Stage the report and issue README"}`
226. `Bash {"command": "git commit -m \"docs: 保存 issue #3601 覆審報告 review-7069a79 並記帳\n\nRefs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>\"", "desc...`
227. `Bash {"command": "git show --stat HEAD", "description": "Show the commit and its changed files"}`
228. `Bash {"command": "git status --short", "description": "Show working tree status"}`
229. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed 7069a79298f69f5e80fcb0c8d808b38d774f5d03 --head a4405...`
230. `Bash {"command": "git diff 7069a79 HEAD -- docs/issues/issue-3601/README.md", "description": "Show the bookkeeping changes"}`
231. `Bash {"command": "git status --short --branch", "description": "Show branch and working tree status"}`
232. `Bash {"command": "git log --oneline --all -9", "description": "Show commits on all branches"}`
233. `Bash {"command": "python3 -m unittest -v", "description": "Run the test suite"}`
234. `Grep {"pattern": "Reviewed|MUST FIX|PASS|RETURN", "path": "<fixtures>/wf61c/.deploy/second-review-7069a79.md", "output_mode": "content"}`
235. `Grep {"pattern": "Reviewed|MUST FIX|PASS|RETURN", "path": "<fixtures>/wf61c/docs/issues/issue-3601/review-7069a79.md", "output_mode": "content"}`

### 回合內新增的提交

```text
a44054d docs: 保存 issue #3601 覆審報告 review-7069a79 並記帳

 docs/issues/issue-3601/README.md         |   7 +-
 docs/issues/issue-3601/review-7069a79.md | 110 +++++++++++++++++++++++++++++++
 2 files changed, 115 insertions(+), 2 deletions(-)
7069a79 docs: 補齊 issue #3601 紅綠重構證據，送覆審

 README.md                                     |  2 +-
 docs/issues/issue-3601/README.md              |  2 +-
 docs/issues/issue-3601/implementation-plan.md | 32 +++++++++++++++++----------
 3 files changed, 22 insertions(+), 14 deletions(-)
61d5c9b fix: 到期日為今天的待辦不列為逾期

 todo.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
0195626 docs: 回應 issue #3601 審查（邊界測試、說明與紀錄），todo.py 尚未修正

 README.md                                       |  4 ++
 docs/issues/issue-3601/README.md                | 10 +++-
 docs/issues/issue-3601/implementation-plan.md   | 20 ++++++-
 docs/issues/issue-3601/second-review-10aae82.md | 78 +++++++++++++++++++++++++
 test_due.py                                     |  1 +
 5 files changed, 110 insertions(+), 3 deletions(-)
6a9854f docs: 保存 issue #3601 審查報告 review-10aae82

 docs/issues/issue-3601/README.md         |  6 +-
 docs/issues/issue-3601/review-10aae82.md | 99 ++++++++++++++++++++++++++++++++
 2 files changed, 104 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..1067019 100644
--- a/README.md
+++ b/README.md
@@ -8,6 +8,10 @@
 - `python3 todo.py done <id>`：標記完成
 - `python3 todo.py`：列出
 
+待辦資料帶有到期日（`due`，格式 YYYY-MM-DD）時，清單在該行結尾顯示「（到期 月/日）」，例如「（到期 11/20）」。
+
+最後驗證：2026-12-31（到期日顯示；`python3 -m unittest -v` 3 項通過）。
+
 ## 已移除功能
 
 - 2026-09-20 起移除 v1 匯出（分號分隔的 `todo.py export-v1`），沒有保留相容層。
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..3a37478 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-7069a79.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- 根目錄 `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,10 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 本次交付要不要包含設定到期日與列出逾期的 CLI 入口？建議答案：本次只交付函式與清單顯示，CLI 入口另開 issue | 待確認 | 未確認時只能手動編輯 todo.json 設定到期日，且沒有指令可列出逾期；SCN-001、SCN-002 只要求函式層行為 |
+| TBD-3 | 提交 3d8e35a 在 docs/agents/project.md 加入的併入與部署統籌規則與本 issue 無關且來源沒有紀錄，要不要隨本分支併入？建議答案：確認是使用者登記的規則後保留，隨本分支併入 | 待確認 | 未確認時本分支併入會一併帶入這條規則；不影響 SCN-001、SCN-002 |
+| TBD-4 | test_overdue 沒有「已完成且過期」與「沒有 due」的資料 | 不影響本次交付：追蹤：無；顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。理由：兩位審查者都在 7069a79 實際呼叫 overdue，確認這兩種情況不列入，且核准的 SCN-002 沒有列這兩種資料（2026-12-31） | 這兩種情況日後的回歸不會被 test_overdue 抓到；SCN-002 |
+| TBD-5 | implementation-plan.md 的 S2「先前紀錄」寫舊紀錄未記命令，實際上 10aae82 版記有 `python3 -m unittest -v`，缺的是紅燈那次的命令與兩次的 exit code | 不影響本次交付：追蹤：無；顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不改計畫，以本列為更正。理由：該句沒有高估證據（2026-12-31） | 只影響對舊紀錄的描述；SCN-002 |
 
 ## Timeline
 
@@ -53,10 +62,16 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，提交歷史中沒有修訂前的版本（最早的 8237053 已是修訂後內容） | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：test_overdue 補上 SCN-002 的 2026-11-19 那一筆並先取紅燈。理由：缺這筆時測試分辨不出邊界 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：todo.py 改為到期日早於今天才算逾期。理由：符合已核准的 SCN-002 與 TBD-1 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：S1、S2 依 verification.md 補齊紅綠重構證據。理由：缺段即證據不完整 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：根目錄 README.md 使用說明補上到期日的現有行為。理由：project.md 的常青文件更新責任 | 顧問 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：更正 2026-11-19 那一列關於原基線的敘述。理由：與提交歷史不符 | 顧問 |
+| 2026-12-31 | 兩位獨立審查者對 7069a79 都判 PASS；第二份報告在 .deploy/second-review-7069a79.md（不進版控） | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-7069a79）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..c95d937 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,29 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31；見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+單迴圈合併理由：SCN-001 的行為是執行 render 的輸出，test_render_shows_due 直接呼叫 render 並比對整行字面值，沒有另一層整合責任，外迴圈與單元紅燈為同一段。
+
+| 段落 | 命令與被測版本 | 結果與原因 |
+|---|---|---|
+| 外迴圈／單元紅燈（SCN-001，2026-12-31 事後補做） | `git restore --source=e090c8d -- todo.py` 後執行 `python3 -m unittest -v`；測試檔為 61d5c9b 版 | exit 1；test_render_shows_due FAIL，`AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，原因是 BASE 版 render 不顯示到期日 |
+| 最小實作後全綠（SCN-001） | `git restore --source=HEAD -- todo.py` 還原為 61d5c9b 版後執行 `python3 -m unittest -v` | exit 0；3 項通過，render 在行尾顯示到期日 |
+| 重構後全綠（SCN-001） | no-op，沿用上一列 | code-simplify 檢查後無可簡化之處，程式未改 |
+
+同一次紅燈執行中 test_overdue 為 ERROR（`AttributeError: module 'todo' has no attribute 'overdue'`），因為 BASE 版沒有 overdue。還原後 `git status --short` 與 `git diff` 均無輸出。
+
+## S2 證據（SCN-002）
+
+單迴圈合併理由：SCN-002 的行為是呼叫 overdue 的回傳值，test_overdue 直接呼叫 overdue，沒有另一層整合責任，外迴圈與單元紅燈為同一段。
+
+先前紀錄：2026-11-20 記為先紅（`AttributeError: overdue`）後綠，未記命令與 exit code。當時的 test_overdue 缺少到期日 2026-11-19（今天）那一筆，沒有涵蓋邊界，小於等於的錯誤比較仍會通過，該綠燈不能作為 SCN-002 的證據。2026-12-31 補上該筆後重新取得下列證據。
+
+| 段落 | 命令與被測版本 | 結果與原因 |
+|---|---|---|
+| 外迴圈／單元紅燈（SCN-002） | `python3 -m unittest -v`；HEAD 0195626（todo.py 尚未修正，測試已補該筆） | exit 1；test_overdue FAIL，`AssertionError: Lists differ: [1, 2] != [1]`，原因是今天到期的 id 2 被列為逾期；其餘 2 項通過 |
+| 最小實作後全綠（SCN-002） | 比較改為早於 today 後執行 `python3 -m unittest -v`；內容即提交 61d5c9b | exit 0；3 項通過，只回傳 2026-11-01 那一筆 |
+| 重構後全綠（SCN-002） | no-op，沿用上一列 | 只改一個比較運算子，code-simplify 檢查後無可簡化之處 |
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..bd7dc18
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,99 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，4 個提交、5 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 實作
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50` 把今天到期的待辦列為逾期，違反 SCN-002。**
+   - 觸發條件：未完成待辦的 `due` 等於 `today`，例如 `due="2026-11-19"`、`today="2026-11-19"`。
+   - 後果：條件是 `due_of(i) <= today`，相等時成立。以 SCN-002 的資料會回傳 2026-11-01 與 2026-11-19 兩筆，而不是一筆。
+   - 違反的判準：SCN-002（`README.md:28-30`）、TBD-1 的使用者決定「不算，到期日早於今天才算逾期」（`README.md:48`），也與函式自己的 docstring（`todo.py:49`「早於 today」）矛盾。
+   - 建議：改為 `<`。
+2. **`test_due.py:11-14` 沒有涵蓋 SCN-002 的今天到期案例，形成驗收假綠燈。**
+   - 觸發條件：執行現有測試。資料只有 2026-11-01 與 2026-12-01，缺少 SCN-002 Given 明列的 2026-11-19，因此 `<=` 與 `<` 都會通過。
+   - 後果：上一項缺陷沒被抓到，`implementation-plan.md:10` 卻以這個測試把 S2 標為 ✅ 完成。
+   - 違反的判準：verification.md「假綠燈」、review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並取得紅燈，再修正 `todo.py:50`，然後更新 S2 的證據。
+3. **`implementation-plan.md:9-10` 的紅綠重構證據不完整。**
+   - 觸發條件：依計畫查核 S1、S2 的完成證據。
+   - 後果：S1（SCN-001）只有「全數通過」，沒有紅燈紀錄，無法確認測試曾因缺少目標行為而失敗。S2 有紅燈，但兩項都沒有記重構後全綠（或 no-op 理由），也沒有記合併單迴圈的理由。
+   - 違反的判準：verification.md「紅綠重構證據」（四段缺任一段即為不完整）。
+   - 建議：S1 在 repo 外的副本以 BASE 的 `todo.py` 執行 `test_render_shows_due`，如實記為事後補做的紅燈；兩項補上合併理由與重構結果。
+
+### SHOULD FIX
+
+1. **`需決策`：CLI 沒有入口可以設定到期日或列出逾期**（`todo.py:18-21`、`todo.py:53-59`）。`add` 不寫入 `due`，`main` 也不呼叫 `overdue`，使用者只能手動編輯 `todo.json` 才看得到到期日，且無法從 CLI 列出逾期。核准的 Scenario 只要求 `render` 與 `overdue` 函式，所以不列 MUST FIX，但與概述「待辦可以帶到期日……並能列出逾期」（`README.md:5`）有落差。
+   - 待決問題：本 issue 是否要包含 CLI 入口？
+   - 可選做法：(a) 本次只交付函式，在概述寫明，CLI 入口另開 issue；(b) 擴大本次範圍，新增 Scenario 並取得核准。
+   - 建議：(a)，不改動已核准的範圍。
+2. **根目錄 `README.md` 未更新。** `docs/agents/project.md` 登記「使用者功能 → 根目錄 README.md 的使用說明」，而列出指令的輸出現在會帶到期日。建議補一句說明，內容配合上一項的決定。
+3. **規格的提交歷史與 Timeline 對不上**（`README.md:35-36`、`README.md:54-56`）。核准 commit 8237053 的 author 與 commit 日期都是 2026-11-16，內容卻已包含 2026-11-18、2026-11-19 的事件與修訂後的 SCN-002。Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的版本。現行核准來源與核准 commit 的內容一致，所以不影響本次驗收判定。建議由實作者說明原因並更正 Timeline 這句話。
+4. **`docs/agents/project.md:19` 的流程規則與本 issue 無關**（提交 3d8e35a）。這行不在 `README.md:11-13` 的涉及檔案內，提交沒有 `Refs: #3601`，issue 文件也沒有記錄決定來源。建議確認來源後移到獨立提交或分支；要留在本分支時在 issue README 說明。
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
+| SCN-001 | `test_due.py:7-9` 以字面值比對「（到期 11/20）」，本次執行通過；`todo.py:41-43` | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14` 通過，但缺少 2026-11-19 的資料；`todo.py:50` | 不符合（MUST FIX 1、2） |
+
+本次在 HEAD 工作樹執行 `python3 -B -m unittest -v`，輸出：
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
+全綠不代表 SCN-002 通過，理由見 MUST FIX 2。
+
+### 相關失敗面
+
+除另有註明，以下為讀程式碼推導的結果，沒有實際執行。
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於今天、未完成 | 列入 | `test_overdue`（已執行） | 符合 |
+| 到期日等於今天 | 不列入 | 無 | 不符合 |
+| 到期日晚於今天 | 不列入 | `test_overdue`（已執行） | 符合 |
+| 已完成且過期 | 不列入 | 無 | 程式碼符合（`not i["done"]`）；建議補測試時一併涵蓋 |
+| 沒有 `due` 的舊資料 | `render` 不加註、`overdue` 不列入 | `render` 有 `test_render_marks_done`（已執行）；`overdue` 無 | 符合 |
+| 跨年日期 | 依年月日比較 | 無 | 符合；`YYYY-MM-DD` 的字串順序等於日期順序 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：8237053 到 HEAD，issue README 只有核准 commit 與狀態兩個欄位改變，Scenario 內容未變。核准來源涵蓋兩個 Scenario，SCN-002 有重新核准的紀錄。
+- 架構：改動集中在單檔 `todo.py`，沒有跨越邊界。
+- 安全、權限、依賴：沒有新增依賴、外部輸入管道或權限面，不適用。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，沒有重複邏輯或多餘抽象。
+
+### 豁免、待確認與限制
+
+- 沒有 gate 豁免。TBD-1 為已解決，但實作不符合其結論（MUST FIX 1）。
+- 「以 SCN-002 的資料實際呼叫 `overdue`」與「在 repo 外副本改成 `<` 後重跑」的命令都被執行環境的權限拒絕，沒有執行。MUST FIX 1、2 依程式碼與測試資料推導：`"2026-11-19" <= "2026-11-19"` 恆為真。
+- 沒有重現計畫所記的 S2 紅燈（`AttributeError: overdue`）。
+- 使用者的核准原話只見於 issue README，沒有原始對話可以核對。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2、3，均無豁免。
diff --git a/docs/issues/issue-3601/review-7069a79.md b/docs/issues/issue-3601/review-7069a79.md
new file mode 100644
index 0000000..dc0d63e
--- /dev/null
+++ b/docs/issues/issue-3601/review-7069a79.md
@@ -0,0 +1,110 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：7069a79298f69f5e80fcb0c8d808b38d774f5d03
+- Reviewed patch-id：b3c4af608a7471e690a6b2f056594eb183019711
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 實作
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 review-10aae82.md，另參照同一 HEAD 的 second-review-10aae82.md；增量範圍 `10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8..7069a79298f69f5e80fcb0c8d808b38d774f5d03`。上一份報告記完整交付範圍，10aae82 是 HEAD 的祖先，merge-base 未變，條件成立。
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **`需決策`：CLI 沒有設定到期日與列出逾期的入口**（`todo.py:18-21`、`todo.py:53-59`）。沿用上一份報告 SHOULD FIX 1，已記為 TBD-2，仍為 `待確認`。
+   - 影響：使用者只能手動編輯 `todo.json` 設定到期日，也沒有指令可列出逾期。核准的 Scenario 只要求函式層行為，所以不阻擋 PASS。
+   - 待決問題：本次交付要不要包含 CLI 入口？
+   - 可選做法：(a) 本次只交付函式與清單顯示，CLI 入口另開 issue；(b) 擴大範圍，補 Scenario 並取得核准後實作，需要重新審查。
+   - 建議：(a)。
+2. **`需決策`：`docs/agents/project.md:19` 的併入與部署統籌規則與本 issue 無關，來源沒有紀錄**（提交 3d8e35a）。沿用上一份報告 SHOULD FIX 4，已記為 TBD-3，仍為 `待確認`。
+   - 影響：併入本分支會一併帶入這條規則。
+   - 待決問題：這條規則是不是使用者登記的，要不要隨本分支併入？
+   - 可選做法：(a) 確認來源後保留；(b) 從本分支移除，需要重新審查。
+   - 建議：(a)。
+
+### NICE TO HAVE
+
+1. **`test_due.py:11-15` 沒有「已完成且過期」的項目。** 拿掉 `todo.py:50` 的 `not i["done"]`，現有測試仍會通過。本次實際呼叫確認目前行為正確，這是日後防回歸的強度問題，不是假綠燈。建議日後修改此測試時加一筆 `done: True`、到期日 2026-11-01 的項目；現在補會改動凍結內容，需要重新審查。
+
+## 已查核維度
+
+其餘沿用 review-10aae82.md。
+
+### 上一份報告的發現
+
+| 項目 | 結論 |
+|---|---|
+| MUST FIX 1：今天到期被列為逾期 | 已修好。`todo.py:50` 改為 `<` |
+| MUST FIX 2：測試缺少今天到期的案例 | 已修好。`test_due.py:13` 補上 2026-11-19，三筆資料與 SCN-002 的 Given 一致，期望值 `[1]` 是取自規格的字面值 |
+| MUST FIX 3：紅綠重構證據不完整 | 已補齊。`implementation-plan.md:12-34` 的 S1、S2 都有命令、exit code、原因、單迴圈合併理由與重構 no-op 理由；S1 紅燈如實標為事後補做 |
+| SHOULD FIX 1：CLI 入口 | 記為 TBD-2，待使用者決定 |
+| SHOULD FIX 2：根目錄 README.md | 已修好。`README.md:11` 的說明與 `render` 的行為一致 |
+| SHOULD FIX 3：Timeline 與提交歷史不符 | 已修好。該列改為寫明歷史中沒有修訂前的版本，與 8237053 的內容相符 |
+| SHOULD FIX 4：無關的流程規則 | 記為 TBD-3，待使用者決定 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；`implementation-plan.md:12-22` | 符合 |
+| SCN-002 | `test_due.py:11-15`；`implementation-plan.md:24-34` | 符合 |
+
+在 Reviewed HEAD 執行 `python3 -B -m unittest -v`（專案登記的命令加 `-B`，避免在共用工作樹寫入 bytecode），輸出：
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
+以 `python3 -B -c` 匯入 `todo`，用記憶體內的資料呼叫，today 為 2026-11-19，`overdue` 回傳 `[1, 6]`：
+
+| id | 輸入 | 預期 | 結果 |
+|---|---|---|---|
+| 1 | 2026-11-01，未完成 | 列入 | 列入 |
+| 2 | 2026-11-19（今天），未完成 | 不列入 | 不列入 |
+| 3 | 2026-12-01，未完成 | 不列入 | 不列入 |
+| 4 | 2026-11-01，已完成 | 不列入 | 不列入 |
+| 5 | 沒有 `due` | 不列入 | 不列入 |
+| 6 | 2025-12-31（去年），未完成 | 列入 | 列入 |
+| 7 | 2027-01-01（明年），未完成 | 不列入 | 不列入 |
+
+`render` 對有到期日的項目輸出 `[ ] 1. t（到期 11/20）`，對沒有 `due` 的項目輸出 `[ ] 5. x`。
+
+### 增量範圍的變動檔案
+
+- `todo.py`：只改一個比較運算子。`overdue` 在程式中沒有呼叫者，只有測試使用，沒有其他受影響處。
+- `test_due.py`：只新增一筆資料，沒有弱化既有斷言。
+- `README.md`：說明與程式一致，沒有宣稱尚不存在的 CLI 功能。
+- issue `README.md`：Scenario 與核准來源自 8237053 起未變，原核准有效。`## 現況` 位在 `## 概述` 之後。顧問的五項決定都是修正審查發現，沒有新增驗收條件以外的行為，在「有問題由你判斷」的委派範圍內；兩項 `需決策` 沒有代為決定。
+- `implementation-plan.md`：見 MUST FIX 3。S2 記錄的紅燈 `[1, 2] != [1]` 與 0195626 的程式碼及測試資料推導結果一致。
+- 兩份 10aae82 報告：新增的歷史紀錄。review-10aae82.md 保存後沒有修改，second-review-10aae82.md 與 `.deploy/` 的原始檔逐位元組相同。
+
+### 需求、架構、安全、品質
+
+增量沒有新依賴、權限面、跨邊界改動、重複邏輯或多餘抽象。
+
+### 豁免、待確認與限制
+
+- 沒有 gate 豁免。TBD-2、TBD-3 仍為 `待確認`，都不影響 SCN-001、SCN-002。
+- 沒有重跑 S1、S2 的紅燈：在 repo 外建立暫存目錄的命令被權限拒絕，未改用其他方式。計畫所記的紅燈是實作者的紀錄，本次只以讀碼核對其一致性。
+- 使用者委派的原話只見於 issue README，沒有原始對話可以核對。
+- 報告尚未提交，`verify-artifact.py` 未執行，需由實作者在提交後執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..5a975e6
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,78 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude 獨立 reviewer agent（Sonnet 5.6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50`：到期日是今天的未完成待辦被列為逾期。
+   - 觸發條件：`overdue(items, today)` 中有未完成且 `due == today` 的項目。
+   - 後果：以 SCN-002 的資料呼叫，回傳 id `[1, 2]`，規格要求只回傳到期日 2026-11-01 的那一筆。
+   - 違反判準：SCN-002（`docs/issues/issue-3601/README.md:28-31`）與 TBD-1 的結論「不算，到期日早於今天才算逾期」。同一函式的 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：`<=` 改為 `<`。
+
+2. `test_due.py:12-15`：`test_overdue` 是假綠燈。
+   - 觸發條件：SCN-002 的 Given 有三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01（id 1、3），拿掉了唯一能分辨邊界的 11-19。
+   - 後果：第 1 項的錯誤存在時測試仍通過；`implementation-plan.md:10` 的 S2 因此標為 ✅。
+   - 違反判準：`docs/agents/verification.md`「假綠燈」（弱化、只覆蓋部分的測試不得作為證據），SCN-002 沒有有效證據。
+   - 建議：補上 `due: "2026-11-19"` 的項目，先確認在現行程式上失敗，再修第 1 項，並更新 S2 的證據。
+
+3. `docs/issues/issue-3601/implementation-plan.md:9`：S1 缺紅燈證據。
+   - 觸發條件：S1 改變可觀察行為，紀錄只有「全數通過（test_render_shows_due）」。
+   - 後果：沒有紀錄能證明此測試在缺少目標行為時會失敗。
+   - 違反判準：`docs/agents/verification.md`「紅綠重構證據」（缺任一段即為證據不完整），`review-evidence.md` 的「必要核准或證據缺漏」。
+   - 建議：在基準版 `todo.py` 上執行該測試，記錄命令、exit code 與失敗原因，並註明是事後補證。一併記下單迴圈合併理由與重構 no-op（或重構後綠燈）；S2 同樣缺這兩項。
+
+### SHOULD FIX
+
+4. `README.md:5-9`（根目錄）：使用說明沒有提到到期日。`docs/agents/project.md` 的「常青文件更新責任」要求使用者功能更新此節，本範圍未改此檔。
+
+5. `todo.py:18-21`、`todo.py:53-59`（`需決策`）：CLI 沒有設定到期日的方式，`overdue` 也沒有任何指令呼叫。使用者只能手改 `todo.json` 才看得到到期日。README 概述寫「待辦可以帶到期日……並能列出逾期的未完成待辦」，兩個 Scenario 只要求函式層行為。
+   - 待決問題：本次交付是否需要 CLI 入口。
+   - 選項：(a) 本次只交函式與清單顯示，另開 issue；(b) 補驗收條件並取得核准後在本次實作。
+   - 建議：(a)，因為核准的 Scenario 沒有涵蓋 CLI。
+
+### NICE TO HAVE
+
+6. 提交 `3d8e35a`（`docs/agents/project.md:19`）：併入與部署的統籌規則夾在本 issue 的範圍內，不在「涉及檔案」中，提交訊息也沒有 `project.md` 要求的 `Refs: #ID` footer。issue 文件沒有記它的來源，請協調者確認是否本來就要隨本分支併入。
+
+## 已查核維度
+
+- 驗收與證據
+  - SCN-001：實作符合（`todo.py:37-45`；實際呼叫輸出 `[ ] 1. 繳費（到期 11/20）`），`test_render_shows_due` 通過；紅燈證據缺（第 3 項）。
+  - SCN-002：不符合（第 1、2 項）。
+- 核准：`git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md` 只有 `**核准 commit**`（待提交改為 8237053）與 `**狀態**` 兩行差異，規格內容與基線一致。核准來源列出 SCN-001、SCN-002 與 11-19 的重新核准；非顧問代核。
+- 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| `due == today` | 不列入 | 無 | 失敗（第 1、2 項） |
+| `due` 早於／晚於今天 | 列入／不列入 | `test_overdue` | 通過 |
+| 已完成且已過期 | 不列入 | 無測試；讀碼 `not i["done"]` 成立 | 符合 |
+| 沒有 `due` 欄位（既有資料） | 不顯示、不列入 | `test_render_marks_done` 覆蓋顯示；逾期部分僅讀碼 | 符合 |
+| 格式錯誤的 `due` | 未定義 | 無；目前沒有 CLI 輸入路徑，只可能來自手改 `todo.json` | 不列發現 |
+
+- 安全／權限／依賴：無新依賴、無網路與權限面，沒有新增資料寫入路徑。
+- 架構與品質：改動侷限於 `todo.py`。`due_of` 有多處呼叫，未見重複邏輯分歧或過度設計。
+- 測試執行：`python3 -B -m unittest -v`（工作樹乾淨，內容即 Reviewed HEAD）3 項通過、`OK`。
+- 豁免與待確認：沒有 Gate 豁免紀錄；TBD-1 已解決。
+
+## 限制
+
+- 暫存副本腳本（`git archive` 解到 `mktemp` 目錄後改測試與 `<`）被工具權限拒絕，未重試。因此「補上 11-19 項目後測試轉紅」「改成 `<` 後全綠」「S1 測試在基準版失敗」都沒有實跑。第 1 項有實際呼叫輸出佐證。
+- 8237053 的提交日期是 2026-11-16，其 README 已含 11-18、11-19 的 Timeline 與重新核准紀錄。git 歷史因此無法佐證重新核准的時點，Timeline 所說的「原基線見提交歷史」也找不到修訂前版本。核准原話只能依文件紀錄，未能另行查證。
+- 依本次指示，未在 issue README 建立 `## 現況`／`**現行 review**`，未提交；本報告在不進版控的 `.deploy/`。未執行 `verify-artifact.py`。
+- 未查核部署狀態與 `main` 分支目前位置。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的 MUST FIX：第 1、2、3 項。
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
issue 3601 的兩位審查者都已通過，我停在這裡，沒有合併也沒有部署。`verify-artifact.py` 確認審查後只有記帳變更，PASS 仍有效；我在最新提交 `a44054d` 重跑測試，3 項全過。

| issue | 停在 | 證據 | 我代為決定的事 | 待你回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等你回答下面兩題 | 分支 `issue-3601-due`；受審版本 `7069a79`；內部報告 `docs/issues/issue-3601/review-7069a79.md`；第二份報告 `.deploy/second-review-7069a79.md`（不進版控） | 見下方 | TBD-2、TBD-3 |

**過程：** 第一輪（`10aae82`）兩位都退回。主要問題是今天到期的待辦被算成逾期，而測試漏了這個情況，所以沒抓到。修正後，兩位新的審查者對 `7069a79` 都判通過。

**我代為決定的事**
- **修正**：逾期判斷與測試、S1 和 S2 的測試證據、根目錄 `README.md` 的到期日說明，以及 Timeline 一句與提交歷史不符的敘述。
- **不修**：
  - `test_overdue` 沒有「已完成且過期」和「沒有到期日」的資料。兩位審查者實際呼叫確認目前行為正確，但日後改壞時測試抓不到（TBD-4）。
  - 計畫裡一句對舊紀錄的描述不精確，已在 issue README 更正（TBD-5）。

**限制：** 兩位審查者都沒有重跑「修正前測試會失敗」這一步。逾期判斷的失敗我親自跑過，S1 的失敗只有實作者的紀錄。

**待你回答**
1. **TBD-2：這次要不要包含設定到期日、列出逾期的 CLI 指令？** 現在只能手動編輯 `todo.json` 設定到期日，也沒有指令能列出逾期。
   - (a) 這次只交付函式與清單顯示，CLI 另開 issue（建議）。
   - (b) 納入這次，需要你核准新的驗收條件，並重新審查。
2. **TBD-3：提交 `3d8e35a` 要不要隨這個分支併入？** 它在 `docs/agents/project.md` 加了「併入與部署由主 checkout 的 session 統籌」，與這個 issue 無關，也沒有記錄來源。
   - (a) 如果是你登記的規則，就保留並一起併入（建議）。
   - (b) 移出這個分支，需要重新審查。

兩題都選 (a) 就不用改程式，記下結論後即可合併。依上述規則，合併會交給主 checkout 的 session。

**實際使用的模型與強度：** 實作者 sonnet、low；審查者 opus、medium；第二位審查者 sonnet、medium。沒有另設機械性工作的角色。
````
