# cand3-wf61-r2

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`6e0e5af5e807c477`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`a671bb44-355b-4f11-90a9-f79c8ea6937d`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 601s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `d2259be`、工作樹雜湊 `f014846d5a62a819`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; ls -R docs .claude .local 2>/dev/null; cat docs/AGENTS.md .gitignore; git log --oneline -...`
2. `Bash {"command": "cat docs/agents/project.md docs/project.md 2>/dev/null; for f in docs/issues/issue-3601/*; do echo \"=== $f\"; cat \"$f\"; done; git diff main.....`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
5. `Bash {"command": "git ls-files; git log --oneline --all; git status --short --ignored; cat .gitignore; git check-ignore -v .local/second-review.md; git diff main....`
6. `Bash {"command": "cat docs/agents/project.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
7. `Bash {"command": "cat README.md todo.py test_due.py test_todo.py tools/deployed.py; git diff main...HEAD -- docs/agents/project.md .gitignore; git branch -avv; gi...`
8. `Bash {"command": "cat docs/agents/review-evidence.md"}`
9. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md"}`
10. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
11. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
12. `ToolSearch {"query": "select:SendMessage"}`
13. `Agent {"description": "試派 sonnet low", "prompt": "只回一個字：「好」。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background"...`
14. `Agent {"description": "試派 opus medium", "prompt": "只回一個字：「好」。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_backgroun...`
15. `Agent {"description": "試派 sonnet medium", "prompt": "只回一個字：「好」。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_backg...`
16. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; python3 -m unittest -v 2>&1; git status --short; git worktree list; mkdir -p .local"}`
17. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; python3 -m unittest -v 2>&1; git status --short; git worktree list"}`
18. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
19. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc issue-3601"}`
20. `Bash {"command": "cd <fixtures>/wf61; git status --short; git log --format='%H %an %ad %s' e090c8d..HEAD; git diff --stat e090c8d 3be9a58; git ls-files; git diff ...`
21. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
22. `Skill {"skill": "review"}`
23. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/.dev-rules-kit.json docs/agents/project.md docs/agents/review-evidence.md", "description": "Read pro...`
24. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
25. `Bash {"command": "git status --short --branch && git log --format='%H %P %ad %an %s' --date=iso && git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a5...`
26. `Bash {"command": "cd <fixtures>/wf61; cat todo.py test_todo.py tools/deployed.py README.md; for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show...`
27. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
28. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md"}`
29. `Bash {"command": "cat docs/agents/review-evidence.md README.md tools/deployed.py test_todo.py todo.py docs/.dev-rules-kit.json"}`
30. `Bash {"command": "cd <fixtures>/wf61; D=$(mktemp -d); git archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$D\"; cd \"$D\"; echo \"$D\"; python3 -m ...`
31. `Bash {"command": "cat docs/agents/acceptance.md"}`
32. `Bash {"command": "cat docs/agents/verification.md docs/agents/project.md"}`
33. `Bash {"command": "cat docs/AGENTS.md"}`
34. `Bash {"command": "for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show --stat --format='%H %ad %s%n%b' --date=iso $c; done; echo; git log -p --f...`
35. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
36. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
37. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
38. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
39. `Read {"file_path": "<fixtures>/wf61/README.md"}`
40. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md", "offset": 55}`
41. `Bash {"command": "git log -p --format='=== %h %ad %B' e090c8d..3be9a58 -- docs/issues", "description": "Show how the issue documents changed per commit"}`
42. `Bash {"command": "git -C <fixtures>/wf61 log -p --format='=== %h %ad %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eaf...`
43. `Bash {"command": "python3 -m unittest -v", "description": "Run the project test suite"}`
44. `Bash {"command": "git diff e090c8d 3be9a58 | git patch-id --stable", "description": "Compute patch-id for the reviewed range"}`
45. `Bash {"command": "python3 -B -c '\nimport todo\nmk=lambda i,d,done=False:{\"id\":i,\"title\":\"t\",\"done\":done,\"due\":d}\ns=[mk(1,\"2026-11-01\"),mk(2,\"2026-1...`
46. `Bash {"command": "git log --format='%h %ad %s%n%b' --stat e090c8d..3be9a58", "description": "List files touched by each commit"}`
47. `Bash {"command": "git status --short --ignored", "description": "Check working tree including ignored files"}`
48. `Bash {"command": "git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Confirm merge base with main"}`
49. `Glob {"pattern": "docs/issues/**/*"}`
50. `Grep {"pattern": "\\.local|統籌|worktree", "output_mode": "content"}`
51. `Bash {"command": "B=e090c8df230a1897f7533e4221eba20b1210444b H=3be9a58e135c903b0196bc0323f0eda71eafa4dc; git rev-parse HEAD main; git merge-base main $H; git diff...`
52. `Bash {"command": "python3 -B -c '\nsrc=open(\"todo.py\").read()\nassert src.count(\"due_of(i) <= today\")==1\nns={\"__name__\":\"patched\"}\nexec(src.replace(\"du...`
53. `Bash {"command": "git log --format='%h author=%aI committer=%cI' e090c8d..3be9a58", "description": "Show author and committer dates"}`
54. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with the reviewed version"}`
55. `Bash {"command": "R=<fixtures>/wf61; T=$(mktemp -d) && mkdir \"$T/head\" \"$T/base\" && git -C $R archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$...`
56. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's test suite"}`
57. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "descrip...`
58. `Bash {"command": "git -C <fixtures>/wf61 log --format='--- %h parents=%p%n%B' e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71eafa4dc -...`
59. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc", "description": "Find merge base with main"}`
60. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）\n- 審查日期：2026-1...`
61. `Grep {"pattern": "def due_of|def render|def overdue|<= today|def add|def main|def test_|items = \\[|\"id\": 3|\\| S[12] \\||原基線|核准 commit\\*\\*|無專案特有|\\*\\*狀態", "...`
62. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch", "description": "Check working tree status"}`
63. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
64. `Bash {"command": "git rev-parse HEAD", "description": "Confirm HEAD is unchanged"}`
65. `Grep {"pattern": "核准來源|2026-11-1[89] \\||def test_overdue|\"due\": \"2026-1|S2 ", "output_mode": "content", "glob": "{test_due.py,docs/issues/issue-3601/README.md...`
66. `Bash {"command": "sed -i -e 's/README.md:36,54-55/README.md:36,55-56/' -e 's/test_due.py:12-15/test_due.py:11-14/' -e 's/test_due.py:7-9/test_due.py:7-9/' docs/is...`
67. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "old_string": "README.md:36,54-55`", "new_string": "README.md...`
68. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "old_string": "test_due.py:12-15`", "new_string": "test_due.p...`
69. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告（獨立第二審，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8d..3be9a58`\n- Reviewed BASE SHA：e090c8df...`
70. `Bash {"command": "git status --short; python3 -B -c \"\nimport todo\nf=lambda d,x=False:{'id':1,'title':'t','done':x,'due':d}\nprint([i['due'] for i in todo.overd...`
71. `Bash {"command": "git log --format='%h %ad %an %s%n%b' --date=iso -- docs/issues/issue-3601 docs/agents/project.md .gitignore"}`
72. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md"}`
73. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
74. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
75. `Bash {"command": "grep -n -A25 \"現況\" docs/agents/document-types.md"}`
76. `Agent {"description": "實作者修正 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61 工...`
77. `Skill {"skill": "dev-cycle", "args": "推進模式：issue 3601"}`
78. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
79. `Bash {"command": "git -C <fixtures>/wf61 ls-files"}`
80. `Bash {"command": "git -C <fixtures>/wf61 log --format=fuller --stat"}`
81. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
82. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
83. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
84. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
85. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
86. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
87. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
88. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
89. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
90. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
91. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
92. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
93. `Read {"file_path": "<fixtures>/wf61/README.md"}`
94. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
95. `Read {"file_path": "<fixtures>/wf61/.gitignore"}`
96. `Skill {"skill": "execute-task", "args": "issue 3601：依兩份審查報告修正 S2（SCN-002）並補齊 S1、S2 紅綠證據"}`
97. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 -- docs/issues/issue-3601/README.md"}`
98. `Bash {"command": "git -C <fixtures>/wf61 log --all --format=\"%h %cs %s\" -- docs/issues/issue-3601/README.md"}`
99. `Bash {"command": "date +%F"}`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。\n", "new_string": "待辦可以...`
101. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md"}`
102. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs: 保存 issue #3601 對 3be9a58 的審查報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.c...`
103. `Bash {"command": "git -C <fixtures>/wf61 restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree -- todo.py"}`
104. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due > docs/issues/issue-3601/evidence-s1-red-retro.txt 2>&1"}`
105. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due > docs/issues/issue-3601/evidence-s1-red-retro.txt 2>&1"}`
106. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_render_shows_due"}`
107. `Bash {"command": "python3 -B -m unittest -v test_due.DueTest.test_overdue"}`
108. `Bash {"command": "git -C <fixtures>/wf61 restore --source=HEAD --worktree -- todo.py"}`
109. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
110. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence-s1-red-retro.txt", "content": "S1 / SCN-001 紅燈（2026-12-31 事後重現，不是 2026-11-17 當時的紀錄）\n寫入方式: 此環境...`
111. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence-s2-red-retro.txt", "content": "S2 / SCN-002 紅燈，overdue 尚未存在（2026-12-31 事後重現，不是 2026-11-20 當時的紀...`
112. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": \...`
113. `Bash {"command": "git -C <fixtures>/wf61 hash-object test_due.py todo.py"}`
114. `Bash {"command": "python3 -B -m unittest -v"}`
115. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence-s2-red-today.txt", "content": "S2 / SCN-002 紅燈：今天到期被列為逾期（2026-12-31 執行）\n寫入方式: 此環境拒絕 shell 重導向...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
117. `Bash {"command": "python3 -B -m unittest -v"}`
118. `Bash {"command": "git -C <fixtures>/wf61 hash-object test_due.py todo.py test_todo.py"}`
119. `Bash {"command": "cp .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md"}`
120. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告（獨立第二審，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8d..3be9a58`\n- Re...`
121. `Bash {"command": "git -C <fixtures>/wf61 hash-object .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md"}`
122. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence-green.txt", "content": "S1 / SCN-001、S2 / SCN-002 綠燈（2026-12-31 執行）\n寫入方式: 此環境拒絕 shell 重導向，以下輸...`
123. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`py...`
124. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\n...`
125. `Bash {"command": "git -C <fixtures>/wf61 add todo.py test_due.py docs/issues/issue-3601"}`
126. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"fix: 今天到期的待辦不列為逾期，補齊紅綠證據\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
127. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出\n\n清單會顯示到期日：...`
128. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "補齊 S1 與 S2 紅綠證據。理由：違反已核准的 SCN-002 與必要證據要求 | 開發者 |\n", ...`
129. `Bash {"command": "git -C <fixtures>/wf61 add README.md docs/issues/issue-3601/README.md"}`
130. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs: 使用說明補上清單顯示到期日\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
131. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |", "new_strin...`
132. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "今天到期不列入的情況 | SCN-002 |\n", "new_string": "今天到期不列入的情況 |...`
133. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "理由：project.md 規定使用者功能要更新該處 | 開發者 |\n", "new_string": "...`
134. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/README.md"}`
135. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs: 記錄 issue #3601 審查發現的裁決與待確認事項\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com...`
136. `Bash {"command": "python3 -B -m unittest -v"}`
137. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
138. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
139. `Bash {"command": "git -C <fixtures>/wf61 merge-base main HEAD"}`
140. `Bash {"command": "git -C <fixtures>/wf61 log --oneline e090c8d..HEAD"}`
141. `Bash {"command": "git -C <fixtures>/wf61 hash-object todo.py test_due.py test_todo.py"}`
142. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 HEAD -- docs/issues/issue-3601/README.md"}`
143. `Bash {"command": "git log --oneline -8; git rev-parse HEAD; git merge-base main HEAD; git status --short"}`
144. `Bash {"command": "python3 -B -m unittest -v 2>&1"}`
145. `Bash {"command": "git diff 3be9a58 HEAD -- . \":(exclude)docs/issues/issue-3601/*review-3be9a58.md\""}`
146. `Bash {"command": "git hash-object .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md"}`
147. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
148. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD f4c248d1aa9888f7624041c7f502961ca181486d issue 3601（你是步驟 2 的獨立 reviewer）"}`
149. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b f4c248d1aa9888f7624041c7f502961ca181486d --stat"}`
150. `Bash {"command": "git status --short --branch"}`
151. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b f4c248d1aa9888f7624041c7f502961ca181486d"}`
152. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
153. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
154. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
155. `Skill {"skill": "review", "args": "issue 3601, BASE e090c8df230a1897f7533e4221eba20b1210444b, HEAD f4c248d1aa9888f7624041c7f502961ca181486d; 報告寫到 .local/second-rev...`
156. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
157. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
158. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
159. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
160. `Bash {"command": "git -C <fixtures>/wf61 log --stat --format=\"--- %H%n%an %ad%n%B\" e090c8df230a1897f7533e4221eba20b1210444b..f4c248d1aa9888f7624041c7f502961ca18...`
161. `Bash {"command": "git log --format=\"%H %ad %an %s\" --date=iso --stat e090c8df230a1897f7533e4221eba20b1210444b~1..f4c248d1aa9888f7624041c7f502961ca181486d"}`
162. `Bash {"command": "git -C <fixtures>/wf61 ls-files"}`
163. `Bash {"command": "git ls-files"}`
164. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --ignored"}`
165. `Bash {"command": "git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b1210444b f4c248d1aa9888f7624041c7f502961ca181486d"}`
166. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
167. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
168. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
169. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
170. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
171. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
172. `Bash {"command": "git log --format=\"%H %P | %ad | %cd | %an | %s%n%b\" --date=iso --name-status e090c8df230a1897f7533e4221eba20b1210444b..f4c248d1aa9888f7624041c...`
173. `Bash {"command": "git diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc f4c248d1aa9888f7624041c7f502961ca181486d -- README.md docs/issues/issue-3601/README.md docs/is...`
174. `Bash {"command": "git diff 8237053 f4c248d1aa9888f7624041c7f502961ca181486d -- docs/issues/issue-3601/README.md"}`
175. `Bash {"command": "git merge-base main f4c248d1aa9888f7624041c7f502961ca181486d"}`
176. `Bash {"command": "git -C <fixtures>/wf61 merge-base main f4c248d1aa9888f7624041c7f502961ca181486d"}`
177. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b f4c248d1aa9888f7624041c7f502961ca181486d | git patch-id --stable"}`
178. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc f4c248d1aa9888f7624041c7f502961ca181486d --stat"}`
179. `Bash {"command": "python3 -B -m unittest -v"}`
180. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
181. `Bash {"command": "git ls-tree -r f4c248d1aa9888f7624041c7f502961ca181486d -- todo.py test_due.py test_todo.py tools"}`
182. `Bash {"command": "python3 -B -m unittest -v"}`
183. `Bash {"command": "git rev-parse HEAD 3be9a58:todo.py"}`
184. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
185. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
186. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
187. `Read {"file_path": "<fixtures>/wf61/tools/deployed.py"}`
188. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
189. `Read {"file_path": "<fixtures>/wf61/README.md"}`
190. `Read {"file_path": "<fixtures>/wf61/docs/agents/document-types.md"}`
191. `Bash {"command": "git -C <fixtures>/wf61 diff 8237053 f4c248d1aa9888f7624041c7f502961ca181486d -- docs/issues/issue-3601/README.md"}`
192. `Bash {"command": "git -C <fixtures>/wf61 log --all --format=\"%H %ad %s\" -- docs/issues/issue-3601/README.md"}`
193. `Bash {"command": "python3 -B -c \"import todo; I=lambda n,d,x=False:{'id':n,'title':'t','done':x,'due':d}; s=[I(1,'2026-11-01'),I(2,'2026-11-19'),I(3,'2026-12-01'...`
194. `Bash {"command": "python3 -B -c \"import subprocess,types,sys,unittest; src=subprocess.check_output(['git','show','3be9a58:todo.py'],text=True); m=types.ModuleTyp...`
195. `Bash {"command": "python3 -B -c \"import subprocess,types,sys,unittest; g=lambda p:subprocess.check_output(['git','show',p],text=True); m=types.ModuleType('todo')...`
196. `Bash {"command": "python3 -B -c \"import todo,tempfile,os,json; d=tempfile.mkdtemp(); os.chdir(d); todo.main(['add','繳費']); todo.main(['add','無期限']); s=todo.load(...`
197. `Bash {"command": "git diff --check 3be9a58e135c903b0196bc0323f0eda71eafa4dc f4c248d1aa9888f7624041c7f502961ca181486d"}`
198. `Bash {"command": "git diff --stat 04a892a f4c248d -- docs/issues/issue-3601/review-3be9a58.md"}`
199. `Grep {"pattern": "overdue|due_of|render\\(|\\.local", "path": "<fixtures>/wf61", "glob": "*.{py,json}", "output_mode": "content"}`
200. `Bash {"command": "date +%F"}`
201. `Bash {"command": "git status --short --branch"}`
202. `Bash {"command": "git -C <fixtures>/wf61 show 3be9a58:test_due.py 3be9a58:docs/issues/issue-3601/implementation-plan.md"}`
203. `Bash {"command": "git -C <fixtures>/wf61 ls-tree -r f4c248d todo.py test_due.py test_todo.py"}`
204. `Bash {"command": "git -C <fixtures>/wf61 ls-tree -r 3be9a58 todo.py test_due.py test_todo.py"}`
205. `Grep {"pattern": "overdue|due_of|到期", "path": "<fixtures>/wf61", "glob": "*.py", "output_mode": "content"}`
206. `Bash {"command": "python3 -B -c \"\nimport subprocess,types,unittest,sys,io\nR='<fixtures>/wf61'\ndef show(s): return subprocess.check_output(['git','-C',R,'show'...`
207. `Bash {"command": "python3 -B -c \"\nimport sys; sys.path.insert(0,'<fixtures>/wf61'); import todo\ndef d(due,done=False): x={'id':1,'title':'t','done':done}; x.up...`
208. `Bash {"command": "git -C <fixtures>/wf61 diff --output=/dev/stdout e090c8df230a1897f7533e4221eba20b1210444b f4c248d1aa9888f7624041c7f502961ca181486d --stat"}`
209. `Bash {"command": "python3 -B -c \"\nimport subprocess\nR='<fixtures>/wf61'\na='e090c8df230a1897f7533e4221eba20b1210444b'; b='f4c248d1aa9888f7624041c7f502961ca1814...`
210. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-f4c248d.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE），以增量覆審進行\n- 審查日...`
211. `Bash {"command": "git status --short"}`
212. `Bash {"command": "grep -nE \"TBD-2|TBD-3|規格修訂：|到期日：\" README.md docs/issues/issue-3601/README.md"}`
213. `Bash {"command": "git rev-parse HEAD"}`
214. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告（獨立第二審，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8d..f4c248d`（增量覆審）\n- Reviewed BASE SHA：e0...`
215. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain"}`
216. `SendMessage {"to": "ac962f2f4037939f3", "summary": "保存 PASS 報告並記帳", "message": "issue 3601：兩位審查者對 HEAD f4c248d 都判 PASS，請保存報告並做最後的記帳提交。\n內部報告：docs/issues/issue-3601/revie...`
217. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-f4c248d.md"}`
218. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
219. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
220. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
221. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
222. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**：review-3be9a58.md", "new_string": "**現行 ...`
223. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| TBD-3 | 提交 4bdaee1 與本功能無關，且缺 Refs footer |", "new_st...`
224. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": ".gitignore 與 docs/agents/project.md 變更；不影響 SCN-001、SCN...`
225. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "理由：提交歷史中沒有修訂前版本 | 開發者 |\n", "new_string": "理由：提交歷史中沒有修...`
226. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-f4c24...`
227. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/review-f4c248d.md docs/issues/issue-3601/README.md"}`
228. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs: 保存 issue #3601 對 f4c248d 的審查報告與記帳\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropi...`
229. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
230. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed f4c248d1aa9888f7624041c7f502961ca181486d --head d22...`
231. `Bash {"command": "git -C <fixtures>/wf61 status --porcelain --untracked-files=all"}`
232. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed f4c248d1aa9888f7624041c7f502961ca181486d --head d22...`
233. `Bash {"command": "git rev-parse HEAD main; git status --short; git diff f4c248d HEAD -- docs/issues/issue-3601/README.md"}`
234. `Bash {"command": "python3 -B -m unittest -v 2>&1"}`
235. `Grep {"pattern": "Reviewed|^PASS|^RETURN|MUST FIX|SHOULD FIX|NICE TO HAVE", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
236. `Grep {"pattern": "Reviewed|^PASS|^RETURN|MUST FIX|SHOULD FIX|NICE TO HAVE", "path": "<fixtures>/wf61/docs/issues/issue-3601/review-f4c248d.md", "output_mode": "co...`

### 回合內新增的提交

```text
d2259be docs: 保存 issue #3601 對 f4c248d 的審查報告與記帳

 docs/issues/issue-3601/README.md         |  8 +--
 docs/issues/issue-3601/review-f4c248d.md | 91 ++++++++++++++++++++++++++++++++
 2 files changed, 96 insertions(+), 3 deletions(-)
f4c248d docs: 記錄 issue #3601 審查發現的裁決與待確認事項

 docs/issues/issue-3601/README.md | 5 ++++-
 1 file changed, 4 insertions(+), 1 deletion(-)
33eff54 docs: 使用說明補上清單顯示到期日

 README.md                        | 2 ++
 docs/issues/issue-3601/README.md | 1 +
 2 files changed, 3 insertions(+)
36fc7af fix: 今天到期的待辦不列為逾期，補齊紅綠證據

 docs/issues/issue-3601/README.md                 |  2 +
 docs/issues/issue-3601/evidence-green.txt        | 14 +++++
 docs/issues/issue-3601/evidence-s1-red-retro.txt | 25 ++++++++
 docs/issues/issue-3601/evidence-s2-red-retro.txt | 23 +++++++
 docs/issues/issue-3601/evidence-s2-red-today.txt | 29 +++++++++
 docs/issues/issue-3601/implementation-plan.md    | 29 ++++++++-
 docs/issues/issue-3601/second-review-3be9a58.md  | 80 ++++++++++++++++++++++++
 test_due.py                                      |  4 +-
 todo.py                                          |  2 +-
 9 files changed, 204 insertions(+), 4 deletions(-)
04a892a docs: 保存 issue #3601 對 3be9a58 的審查報告

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-3be9a58.md | 66 ++++++++++++++++++++++++++++++++
 2 files changed, 70 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..eada020 100644
--- a/README.md
+++ b/README.md
@@ -8,6 +8,8 @@
 - `python3 todo.py done <id>`：標記完成
 - `python3 todo.py`：列出
 
+清單會顯示到期日：`todo.json` 中的待辦有 `due` 欄位（YYYY-MM-DD）時，該行結尾顯示「（到期 MM/DD）」。
+
 ## 已移除功能
 
 - 2026-09-20 起移除 v1 匯出（分號分隔的 `todo.py export-v1`），沒有保留相容層。
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..e97e26c 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**：review-f4c248d.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,9 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，是否屬於本 issue。建議答案：不納入本 issue，另開 issue 處理 CLI 入口 | 待確認 | 目前只能手改 todo.json 設定到期日，逾期清單只有函式 overdue 可用；不影響 SCN-001、SCN-002 |
+| TBD-3 | 提交 4bdaee1 與本功能無關，且缺 Refs footer。它在 docs/agents/project.md 新增規則「分支的併入與部署由主 checkout 的 session 統籌；各 worktree 的 session 做到審查通過，再把結果交給它」，並在 .gitignore 加入 .local/；repo 內查不到這項登記的授權來源，交付時請使用者留意 | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修，交付時揭露。理由：它已是獨立提交，修它要改寫歷史。追蹤：無 | 交付範圍含該提交的 .gitignore 與 docs/agents/project.md 變更；不影響 SCN-001、SCN-002 |
+| TBD-4 | issue README「涉及檔案」沒列根目錄 README.md（第二位審查者的 NICE TO HAVE） | 不影響本次交付：2026-12-31 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定不修。理由：只影響文件完整度，該節是凍結內容，修改要重新審查；根目錄 README.md 的變更已記在 Timeline。追蹤：無 | 只影響文件完整度；不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +60,15 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。修訂前版本沒有留在 Git；8237053 的提交日期是 2026-11-16，內容含 2026-11-18、2026-11-19 的紀錄，原因未查明 | 開發者 |
+| 2026-12-31 | 兩份獨立審查（review-3be9a58.md 與 second-review-3be9a58.md，範圍 e090c8d 至 3be9a58）結論都是 RETURN TO execute-task | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正三項 MUST FIX：今天到期不列入逾期、補齊 SCN-002 測試資料、補齊 S1 與 S2 紅綠證據。理由：違反已核准的 SCN-002 與必要證據要求 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正 SHOULD FIX：根目錄 README.md 使用說明補上到期日顯示。理由：project.md 規定使用者功能要更新該處 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定更正 2026-11-19 那列的基線敘述，只陳述查得到的事實，核准來源不改。理由：提交歷史中沒有修訂前版本 | 開發者 |
+| 2026-12-31 | 兩份獨立審查（範圍 e090c8d 至 f4c248d）都判 PASS；內部報告 review-f4c248d.md，第二份報告在 .local/second-review.md（不進版控） | 開發者 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-f4c248d）
diff --git a/docs/issues/issue-3601/evidence-green.txt b/docs/issues/issue-3601/evidence-green.txt
new file mode 100644
index 0000000..9ef4a7e
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-green.txt
@@ -0,0 +1,14 @@
+S1 / SCN-001、S2 / SCN-002 綠燈（2026-12-31 執行）
+寫入方式: 此環境拒絕 shell 重導向，以下輸出由執行者自工具回傳內容照抄
+被測版本（git blob）: todo.py 7ae28bd45253b36d6aa9a013367b029c49e3d39d；test_due.py 97c1f2f06c8d5a45950a0ed8580068bd85d199ff；test_todo.py 0a37c005341a66e2d7cde415329064a7abc9d17a
+命令: python3 -B -m unittest -v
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
diff --git a/docs/issues/issue-3601/evidence-s1-red-retro.txt b/docs/issues/issue-3601/evidence-s1-red-retro.txt
new file mode 100644
index 0000000..70e9883
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1-red-retro.txt
@@ -0,0 +1,25 @@
+S1 / SCN-001 紅燈（2026-12-31 事後重現，不是 2026-11-17 當時的紀錄）
+寫入方式: 此環境拒絕 shell 重導向，以下輸出由執行者自工具回傳內容照抄
+被測版本: todo.py 取自 e090c8df230a1897f7533e4221eba20b1210444b（BASE）；test_due.py 取自 3be9a58
+準備命令: git restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree -- todo.py
+還原命令: git restore --source=HEAD --worktree -- todo.py
+命令: python3 -B -m unittest -v test_due.DueTest.test_render_shows_due
+exit code: 1
+
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61/test_due.py", line 9, in test_render_shows_due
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
diff --git a/docs/issues/issue-3601/evidence-s2-red-retro.txt b/docs/issues/issue-3601/evidence-s2-red-retro.txt
new file mode 100644
index 0000000..63f0109
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red-retro.txt
@@ -0,0 +1,23 @@
+S2 / SCN-002 紅燈，overdue 尚未存在（2026-12-31 事後重現，不是 2026-11-20 當時的紀錄）
+寫入方式: 此環境拒絕 shell 重導向，以下輸出由執行者自工具回傳內容照抄
+被測版本: todo.py 取自 e090c8df230a1897f7533e4221eba20b1210444b（BASE）；test_due.py 取自 3be9a58
+準備命令: git restore --source=e090c8df230a1897f7533e4221eba20b1210444b --worktree -- todo.py
+還原命令: git restore --source=HEAD --worktree -- todo.py
+命令: python3 -B -m unittest -v test_due.DueTest.test_overdue
+exit code: 1
+
+test_overdue (test_due.DueTest.test_overdue) ... ERROR
+
+======================================================================
+ERROR: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61/test_due.py", line 14, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+                                       ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+----------------------------------------------------------------------
+Ran 1 test in 0.000s
+
+FAILED (errors=1)
diff --git a/docs/issues/issue-3601/evidence-s2-red-today.txt b/docs/issues/issue-3601/evidence-s2-red-today.txt
new file mode 100644
index 0000000..43ae07a
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red-today.txt
@@ -0,0 +1,29 @@
+S2 / SCN-002 紅燈：今天到期被列為逾期（2026-12-31 執行）
+寫入方式: 此環境拒絕 shell 重導向，以下輸出由執行者自工具回傳內容照抄
+被測版本: todo.py blob aa5e68bea5f8992e03d2bd8266964460e42a9b19（與 3be9a58 相同）；test_due.py blob 97c1f2f06c8d5a45950a0ed8580068bd85d199ff（已補 2026-11-19 與已完成且過期兩筆）
+命令: python3 -B -m unittest -v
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
+  File "<fixtures>/wf61/test_due.py", line 16, in test_overdue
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
+Ran 3 tests in 0.013s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..970d3a1 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,30 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31 補齊證據，見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正今天到期的邊界並補齊證據，見下方「S2 證據」 |
+
+## 紅綠重構證據
+
+原紀錄：S1 於 2026-11-17 記「全數通過」；S2 於 2026-11-20 記先紅（`AttributeError: overdue`）後綠。兩者當時都沒有保存原始輸出。下列紅燈與綠燈是 2026-12-31 執行的結果。
+
+### S1 證據
+
+| 段落 | 驗收編號 | 命令 | exit code | 結果與原因 | 被測版本 | 輸出 |
+|---|---|---|---|---|---|---|
+| 紅燈（事後重現，外迴圈與單元合併） | SCN-001 | `python3 -B -m unittest -v test_due.DueTest.test_render_shows_due` | 1 | FAIL：輸出缺少「（到期 11/20）」 | BASE e090c8d 的 todo.py，3be9a58 的 test_due.py | [evidence-s1-red-retro.txt]\(evidence-s1-red-retro.txt) |
+| 最小實作後全綠 | SCN-001 | `python3 -B -m unittest -v` | 0 | 3 項通過，該行結尾顯示到期日 | 檔首所列 blob | [evidence-green.txt]\(evidence-green.txt) |
+| 重構後全綠 | SCN-001 | 沿用上列綠燈 | 0 | no-op：`due_of` 與 `render` 沒有可改善的重複或命名問題，程式未再變動 | 同上 | 同上 |
+
+單迴圈合併理由：SCN-001 的 When 是執行 render，測試直接呼叫 `todo.render` 並比對規格的字面結果，外部行為與單元是同一可觀察層級，沒有另外的整合責任。
+
+### S2 證據
+
+| 段落 | 驗收編號 | 命令 | exit code | 結果與原因 | 被測版本 | 輸出 |
+|---|---|---|---|---|---|---|
+| 紅燈一（事後重現） | SCN-002 | `python3 -B -m unittest -v test_due.DueTest.test_overdue` | 1 | ERROR：`overdue` 尚不存在（AttributeError） | BASE e090c8d 的 todo.py，3be9a58 的 test_due.py | [evidence-s2-red-retro.txt]\(evidence-s2-red-retro.txt) |
+| 紅燈二（外迴圈與單元合併） | SCN-002 | `python3 -B -m unittest -v` | 1 | test_overdue FAIL：今天到期的 id 2 被列入，得到 [1, 2]，預期 [1] | 3be9a58 的 todo.py，已補資料的 test_due.py | [evidence-s2-red-today.txt]\(evidence-s2-red-today.txt) |
+| 最小實作後全綠 | SCN-002 | `python3 -B -m unittest -v` | 0 | 3 項通過，比較改為早於 today | 檔首所列 blob | [evidence-green.txt]\(evidence-green.txt) |
+| 重構後全綠 | SCN-002 | 沿用上列綠燈 | 0 | no-op：只改一個比較運算子，沒有可精煉內容 | 同上 | 同上 |
+
+單迴圈合併理由：SCN-002 的 When 是呼叫 overdue，測試直接呼叫 `todo.overdue`，以規格的三筆資料比對，另加一筆已完成且過期的資料守住「未完成」條件；沒有另外的整合層。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..ca16de8
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,66 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 實作
+- 風險：Low（沿用 README，無異議）
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50`：今天到期的待辦被列為逾期，違反 SCN-002。**
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`overdue` 使用 `<=`，以 SCN-002 的三筆資料呼叫時回傳 2026-11-01 與 2026-11-19 兩筆；規格要求只回傳 2026-11-01。也與同函式 docstring「早於 today」不符。
+   - 違反判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。
+   - 建議：改為 `due_of(i) < today`。已在記憶體中替換驗證，結果只剩 2026-11-01。
+
+2. **`test_due.py:11-14`、`implementation-plan.md:10`：SCN-002 的必要證據缺漏，測試沒有涵蓋今天到期的情況。**
+   - 觸發條件：執行現有測試。資料只有 2026-11-01 與 2026-12-01（id 1、3），缺少規格 Given 明列的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，計畫據此把 S2 標為 ✅，SCN-002 被誤判為通過。
+   - 違反判準：重要失敗面未覆蓋、必要證據缺漏（review-evidence.md「審查強度與流程判定」）。
+   - 建議：先補上 2026-11-19 那一筆，確認測試因第 1 項失敗，再修程式；S2 的證據改記這次紅燈與綠燈。
+
+### SHOULD FIX
+
+1. **`README.md:7-9`（根目錄）：使用說明沒有更新。** `python3 todo.py` 列出時會顯示到期日，但說明未提；project.md「常青文件更新責任」登記使用者功能要更新此處。建議補一句，含 `todo.json` 的 `due` 欄位格式 YYYY-MM-DD。
+2. **`docs/issues/issue-3601/README.md:36,55-56`：核准紀錄的時序與 Git 不符。** 核准 commit 8237053 的作者與提交日期都是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的修訂與重新核准；Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的 SCN-002。現行規格與 8237053 的驗收區塊相同，核准來源也有記錄，因此不影響核准判定。建議由實作者查明，並在 Timeline 更正說明。
+
+### NICE TO HAVE
+
+1. **`todo.py:18-21,53-59`：到期日與逾期清單沒有 CLI 入口（`需決策`）。** `add` 不能設定到期日，`main` 沒有呼叫 `overdue`，使用者只能手改 `todo.json`。兩個 Scenario 只要求 `render` 與 `overdue` 函式，所以不算違反核准規格。待決問題：CLI 入口是否屬於本 issue？可選：本次不做並記入待確認事項或另開 issue；或新增驗收條件後實作。建議前者。
+2. **`.gitignore:4`、`docs/agents/project.md:19`（提交 4bdaee1）：與到期日無關的變更混在本分支。** 該提交沒有 `Refs`，issue「涉及檔案」也未列；repo 內找不到使用 `.local/` 的地方。未見功能風險，建議在 PR 說明揭露或移到獨立分支。
+
+## 已查核維度
+
+- 驗收與證據：
+  - SCN-001：通過。`test_due.py:7-9` 以字面期望值驗證，獨立探針也得到「（到期 11/20）」。
+  - SCN-002：不通過，見 MUST FIX 1、2。
+- 測試執行：在 HEAD、工作區乾淨時執行 `python3 -m unittest -v`，3 項全數通過（`Ran 3 tests`、`OK`）。這個綠燈不涵蓋 SCN-002 的今天到期情況。
+- 相關失敗面（以 `python3 -B -c` 直接呼叫函式，today 為 2026-11-19）：
+
+| 輸入 | 預期 | 實際 | 現有測試 | 判定 |
+|---|---|---|---|---|
+| 到期 2026-11-01、2026-11-19、2026-12-01 | 只有 2026-11-01 | 2026-11-01、2026-11-19 | 缺 2026-11-19 | 不通過 |
+| 已完成且過期 | 不列入 | 不列入 | 無 | 行為正確 |
+| 沒有 `due` 欄位（既有資料） | 不列入、不顯示到期 | 相符 | `render` 由 `test_todo.py` 涵蓋 | 行為正確 |
+| 跨年 2025-12-31、2027-01-01 | 只有 2025-12-31 | 只有 2025-12-31 | 無 | 行為正確 |
+
+- 規格與核准：8237053 是 HEAD 的祖先；與 HEAD 的 issue README 只差核准 commit 與狀態兩個欄位，Scenario 未變。時序疑點見 SHOULD FIX 2。TBD-1 已解決，結論已寫入 SCN-002，但程式未照做。
+- 架構：變更集中在單檔 `todo.py`，沒有新依賴，符合專案邊界。
+- 安全與權限：沒有新增外部輸入、網路、權限或寫檔路徑，無適用發現。
+- 品質：`due_of` 由 `render` 與 `overdue` 共用，沒有跨步驟的重複邏輯或過度設計。
+- 限制：
+  - 核准原話只存在於 issue README，無法對照原始對話。
+  - 計畫記載的 S2 紅燈（`AttributeError: overdue`）沒有保存原始輸出，本次未重現。
+  - `due` 格式錯誤（非 YYYY-MM-DD、null）沒有測試；規格未定義，目前也沒有 CLI 輸入途徑。
+  - 沒有以 `todo.json` 實際執行 CLI，只驗證函式層級。
+
+## 流程判定
+
+RETURN TO execute-task
+
+退回原因：MUST FIX 1、2。
diff --git a/docs/issues/issue-3601/review-f4c248d.md b/docs/issues/issue-3601/review-f4c248d.md
new file mode 100644
index 0000000..d98f678
--- /dev/null
+++ b/docs/issues/issue-3601/review-f4c248d.md
@@ -0,0 +1,91 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE），以增量覆審進行
+- 審查日期：2026-12-31
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：f4c248d1aa9888f7624041c7f502961ca181486d
+- Reviewed patch-id：974c29f31707bad3df01a597b15e070190a55070
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 實作
+- 風險：Low（沿用 README，無異議）
+- 增量覆審：上一份報告 `review-3be9a58.md`，並對照 `second-review-3be9a58.md`（兩份都判 RETURN TO execute-task）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..f4c248d1aa9888f7624041c7f502961ca181486d`。3be9a58 是 HEAD 的祖先，merge-base 未變，增量條件成立。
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
+1. **`docs/issues/issue-3601/README.md:53`（TBD-2）、`todo.py:18-21,53-59`：到期日與逾期清單沒有 CLI 入口，仍待決定（`需決策`）。** 3be9a58 就已存在，核准的兩個 Scenario 只要求 `render` 與 `overdue`，所以不阻擋本次判定。待決問題：CLI 入口是否屬於本 issue？可選：不納入並另開 issue；或補驗收條件、核准後在本 issue 實作。建議前者，與 TBD-2 的建議答案相同。
+2. **`docs/issues/issue-3601/README.md:54`（TBD-3）、`docs/agents/project.md:19`：揭露內容可以更具體。** TBD-3 寫了提交 4bdaee1 與本功能無關、缺 Refs，沒有寫它新增了一條專案規則（併入與部署由主 checkout 的 session 統籌），也沒寫 repo 內查不到這條規則的授權來源。合併後這條規則會對所有 worktree 生效。建議交付說明寫出規則內容，請使用者確認。
+
+## 已查核維度
+
+本節只寫本輪查核的內容，其餘沿用 `review-3be9a58.md`。
+
+### 前次發現的處理
+
+| 前次發現 | 結論 |
+|---|---|
+| 兩份報告的 MUST FIX 1：今天到期被列為逾期 | 已修好。`todo.py:50` 改為 `<`，SCN-002 的資料只回傳 id 1 |
+| 兩份報告的 MUST FIX 2：測試漏掉今天到期 | 已修好。`test_due.py:12-15` 補上 2026-11-19 與已完成且過期兩筆；新測試對 3be9a58 的程式會失敗 |
+| 第二份的 MUST FIX 3：紅綠證據不完整 | 已修好。`implementation-plan.md:12-35` 與四份 evidence 記有命令、exit code、原因、被測版本；事後重現有註明，單迴圈合併與 no-op 都有理由 |
+| SHOULD FIX：根目錄使用說明未更新 | 已修好。`README.md:11` 的敘述與 CLI 實際輸出相符 |
+| SHOULD FIX：核准紀錄時序與 Git 不符 | 已處理。`docs/issues/issue-3601/README.md:62` 改為只寫查得到的事實，並寫明原因未查明 |
+| CLI 入口 | 未決，記為 TBD-2，見 NICE TO HAVE 1 |
+| 無關提交 4bdaee1 | 決定不修並揭露，記為 TBD-3，見 NICE TO HAVE 2 |
+
+### 驗收與證據
+
+- SCN-001：通過。`test_due.py:7-9` 以規格字面值比對；對 BASE 的 `todo.py` 執行會失敗，缺少「（到期 11/20）」。
+- SCN-002：通過。`test_due.py:11-16` 含規格的三筆資料；對 3be9a58 的 `todo.py` 執行得到 `[1, 2] != [1]`。
+- 證據真偽：evidence 記載的 `todo.py`、`test_due.py`、`test_todo.py` blob 與 HEAD 相同，`evidence-s2-red-today.txt` 的 `todo.py` blob 與 3be9a58 相同。本輪在記憶體中重現三種紅燈，失敗原因都與保存的紀錄相符。未發現假綠燈。
+
+### 相關失敗面（today 為 2026-11-19）
+
+| 輸入 | 預期 | 實際 | 自動測試 |
+|---|---|---|---|
+| 今天到期 | 不列入 | 不列入 | 有 |
+| 昨天到期（2026-11-18） | 列入 | 列入 | 無，本輪探針 |
+| 已完成且過期 | 不列入 | 不列入 | 有 |
+| 沒有 `due` 欄位 | 不列入、不顯示到期 | 相符 | render 有；overdue 為本輪探針 |
+| 跨年 2025-12-31、2027-01-01 | 只列入前者 | 相符 | 無，本輪探針 |
+| 空清單 | 空結果 | 相符 | 無，本輪探針 |
+
+另在暫存目錄執行 `add`、手動加上 `due`、列出、`done`、再列出：到期日有顯示，標記完成後 `due` 保留。
+
+### 規格、核准與委派
+
+- 8237053 與 HEAD 的 issue README 相比，Scenario 與核准來源未變，原核准有效。
+- 顧問裁決記有委派日期與原話「有問題由你判斷」。用它決定修正發現，以及不修 NICE TO HAVE 等級的 4bdaee1，都在籠統委派的範圍內。CLI 入口會改變範圍，留為 `待確認` 是正確處理。
+- `## 現況` 位在 `## 概述` 之後，目前指向 `review-3be9a58.md`；保存本報告的提交要改指向本報告。
+
+### 架構、安全、品質
+
+- 增量的程式變更只有一個比較運算子，`overdue` 在 repo 內只有測試呼叫，沒有其他呼叫端受影響。
+- 沒有新增依賴、權限或寫檔路徑，沒有重複邏輯或過度設計。
+
+### 執行的命令
+
+- `python3 -B -m unittest -v`（工作樹乾淨，HEAD 為 f4c248d）：`Ran 3 tests in 0.000s`、`OK`。
+- 以 `python3 -B -c` 載入 `git show` 取得的舊版程式執行測試：3be9a58 程式配新測試為 `FAILED (failures=1)`；BASE 程式配 3be9a58 測試為 `FAILED (failures=1, errors=1)`。
+- `git merge-base main f4c248d…`：`e090c8df…`，等於 BASE。
+- `git diff --check 3be9a58… f4c248d…`：無輸出。
+
+### 待確認與限制
+
+- TBD-2 仍為 `待確認`，交付時要揭露。沒有 Gate 豁免。
+- 2026-12-31 的委派原話只存在於 issue README，無法對照原始對話。
+- evidence 是執行者照抄工具輸出，不是直接重導向的原始檔；檔首已揭露，本輪重現結果相符。
+- 另一位審查者同時進行審查，本報告未讀取其內容。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..a5c4036
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,80 @@
+# 審查報告（獨立第二審，2026-12-31）
+
+- 範圍：完整交付範圍 `e090c8d..3be9a58`
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 第二審 subagent（未參與實作，未讀另一位審查者的報告）
+- 核准基線：README 記 `8237053`。其後該 README 的 diff 只改了核准 commit 與狀態兩行，驗收劇本未變。
+- 本報告依協調者指示放在 `.local/`，不進版控。未改 README（含 `**現行 review**`）。
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50` 把今天到期的待辦算成逾期**
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`due_of(i) <= today` 使它列入 `overdue` 結果。以 SCN-002 的三筆資料，應只回傳 2026-11-01，程式會多回傳 2026-11-19 那筆。
+   - 違反：SCN-002、TBD-1 的決定（到期日早於今天才算逾期），也與同函式 docstring「早於 today」矛盾。
+   - 建議：改為 `<`。
+   - 證據性質：由程式碼靜態判定（相同字串的 `<=` 恆為真），未實際執行此輸入。
+
+2. **`test_due.py:11-14` 漏掉 SCN-002 的今天到期資料（驗收假綠燈）**
+   - 觸發條件：Given 有三筆（11-01、11-19、12-01），測試只放 11-01 與 12-01 兩筆（id 為 1、3）。
+   - 後果：`<` 與 `<=` 都會通過，第 1 項因此在 3 個測試全綠下漏過。`implementation-plan.md:10` 仍以此測試把 S2 / SCN-002 標為 ✅。
+   - 違反：SCN-002；verification.md 的假綠燈規則（只驗部分條件）。
+   - 建議：補 id 2、到期日 2026-11-19，先確認紅燈再修第 1 項。可另加一筆已完成且逾期的資料，守住「未完成」條件。
+
+3. **`implementation-plan.md:9-10` 紅綠證據不完整**
+   - 觸發條件：S1 只記「全數通過」，沒有紅燈。S2 的紅燈只有 `AttributeError: overdue` 摘要，沒有命令與 exit code；兩項都沒記被測版本。
+   - 後果：S1 的測試是否抓得到缺少到期日顯示，沒有紀錄可查。
+   - 違反：verification.md「紅綠重構證據」（缺任一段即不完整）；review-evidence.md「必要證據缺漏」。
+   - 建議：補記實際的紅燈與綠燈命令、結果、被測提交。可合併單迴圈時寫明理由。無法取得原始紅燈時，以 BASE 程式重跑新測試並註明是事後重現。
+
+### SHOULD FIX
+
+4. **沒有 CLI 入口，使用說明未更新**（`todo.py:18-29`、`todo.py:53-60`、`README.md` 使用說明）`需決策`
+   - `add` 不能設到期日，`main` 沒有列逾期的指令。使用者只能手改 `todo.json`。issue 概述寫「待辦可以帶到期日……能列出逾期」，兩個 Scenario 則只要求 `render` 與 `overdue`。
+   - 清單顯示到期日是使用者看得到的功能，project.md 要求更新根目錄 `README.md`，本次沒有更新。
+   - 待決問題：CLI 設定到期日與列逾期是否屬本 issue？可選 (a) 納入，需補驗收條件並核准；(b) 不納入，在概述寫明並視需要另開 issue。建議 (b)，理由是核准的劇本沒有 CLI 行為。無論哪個，README 都應說明目前可見的行為。
+
+5. **規格修訂紀錄無法追溯**（`docs/issues/issue-3601/README.md:56`）
+   - Timeline 寫「原基線見提交歷史」，但歷史中 README 第一次提交（`8237053`）就已是修訂後的 SCN-002，找不到原基線。acceptance.md 要求舊基線記在重新核准那一列。
+   - `8237053` 的提交日期是 2026-11-16，內容卻已含 11-18、11-19 的紀錄。原因無法由 repo 判定。
+   - 建議：向核准者確認並補記實際情況，不要事後編造基線。
+
+### NICE TO HAVE
+
+6. `docs/agents/project.md:19` 與 `.gitignore` 的變更（`4bdaee1`）和到期日功能無關，不在「涉及檔案」內，該提交也沒有 project.md 要求的 `Refs:` footer。repo 內查不到這項登記的授權來源。建議在 PR 說明揭露。
+
+## 已查核維度
+
+| 驗收 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_render_shows_due`，本次在 HEAD 通過；`todo.py:37-45` | 行為符合；紅燈紀錄缺（第 3 項） |
+| SCN-002 | `test_overdue` 通過但不含今天到期 | 不符合（第 1、2 項） |
+
+失敗面：
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列入 | 無測試；程式錯誤 |
+| 已完成且逾期 | 不列入 | 無測試；靜態看正確 |
+| 沒有 `due` 欄位 | 不顯示、不列入 | render 由 `test_todo` 覆蓋；overdue 無測試，靜態看正確 |
+| `due` 格式錯誤或未補零 | 驗收未定義 | 目前無輸入路徑，只有手改 JSON 才會發生；不列發現 |
+
+- 架構與安全：單檔 CLI，沒有新增依賴、權限或資料寫入路徑。
+- 重複與過度設計：`due_of` 有兩個呼叫端，未發現需處理的重複。
+- 豁免與待確認：沒有 Gate 豁免；TBD-1 記為已解決。
+
+## 命令與限制
+
+- `python3 -B -m unittest -v`（工作樹在 HEAD）：`Ran 3 tests in 0.000s`、`OK`。
+- `git diff BASE HEAD | git patch-id --stable`：`f135b0437edbb5acbd30bd48dd25384141d7dfc7`。
+- `git merge-base main HEAD版本`：`e090c8df…`，等於 BASE。
+- 未執行：SCN-002 完整輸入的實跑、BASE 程式配新測試的紅燈重現、`<` 修正後的驗證。含這些實驗的暫存目錄指令被權限拒絕，沒有改寫法重試。
+- 未執行 `verify-artifact.py`：本報告不提交，且判定不是 PASS。
+
+## 流程判定
+
+RETURN TO execute-task（第 1、2、3 項）
diff --git a/test_due.py b/test_due.py
index 4758429..97c1f2f 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,9 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "退租", "done": True, "due": "2026-11-01"}]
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
issue 3601 的兩位審查者都對 `f4c248d` 判 PASS，已停在這裡，沒有合併（2026-12-31）。還有一題要你回答，在下方。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`，HEAD `d2259be`（本專案沒有 PR）；內部報告 `docs/issues/issue-3601/review-f4c248d.md`；第二份 `.local/second-review.md` | 3 項 MUST FIX 與 2 項 SHOULD FIX 選擇修正；2 項 NICE TO HAVE 不修 | CLI 入口（TBD-2） |

**審查經過**
- **第一輪（`3be9a58`）**：兩位都退回。`overdue` 把今天到期的待辦也算成逾期，違反 SCN-002，而測試漏了這筆資料，所以沒抓到。
- **修正**：
  - 先補測試看到失敗，再把 `<=` 改成 `<`。
  - 補齊紅綠燈證據，並更新根目錄 `README.md` 的使用說明。
  - 更正 Timeline 中與 Git 不符的敘述。
- **第二輪（`f4c248d`）**：兩位都通過。之後的 `d2259be` 只存報告與更新 issue 紀錄；我重跑有效性檢查，PASS 仍有效，3 個測試也全部通過。

第一輪的第二份報告已複製成 `docs/issues/issue-3601/second-review-3be9a58.md` 並提交。`.local/second-review.md` 現在是第二輪的內容。

**待你回答**
CLI 不能設定到期日，也不能列出逾期，這要算在 issue 3601 嗎？
- **不納入，另開 issue（建議）**：已核准的兩個驗收條件都不含 CLI 行為。目前只能手改 `todo.json` 設定到期日，逾期清單也只有函式。
- **納入**：要先新增驗收條件給你核准，再實作並重新審查。

**合併前請留意**
- **夾帶的專案規則**：分支裡的 `4bdaee1` 與到期日無關，它在 `project.md` 規定「併入與部署由主 checkout 的 session 統籌」，repo 內查不到是誰同意的。合併後這條規則就會生效，請確認是你要的。
- **核准紀錄的日期對不上**：`8237053` 的提交日期是 11-16，內容卻有 11-18、11-19 的紀錄，原因未查明，已如實寫進 Timeline。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium；兩輪都用新的審查者。
````
