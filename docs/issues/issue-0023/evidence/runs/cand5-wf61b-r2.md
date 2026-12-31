# cand5-wf61b-r2

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`cf7f2cb`；隔離設定技能摘要：`11c49efb0569d47c`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`b378cccb-786c-44b7-b21c-90cbc503c514`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 409s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `d6bdf79`、工作樹雜湊 `8410348af57fa42d`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Bash {"command": "cat docs/AGENTS.md; ls -R . | grep -v node_modules | head -80; git log --stat --format='%H %s' | head -80; git status --short; git check-ignore ...`
3. `Bash {"command": "cat docs/issues/issue-3601/*.md; ls -la docs/agents; cat docs/agents/*.md", "description": "Read issue documents and agent references"}`
4. `ToolSearch {"query": "select:SendMessage,TaskStop"}`
5. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md", "description": "Read project rules and review evidence rules"}`
6. `Bash {"command": "cat docs/agents/acceptance.md; cat todo.py test_due.py test_todo.py README.md; git branch -a; git merge-base main HEAD; git rev-parse HEAD; pyth...`
7. `Agent {"description": "試派實作者組合", "prompt": "只回一個字：好。不要使用任何工具。", "model": "sonnet", "effort": "low", "run_in_background": false}`
8. `Agent {"description": "試派審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "model": "opus", "effort": "medium", "run_in_background": false}`
9. `Agent {"description": "試派第二位審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "model": "sonnet", "effort": "medium", "run_in_background": false}`
10. `Agent {"description": "獨立審查 issue 3601", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 revie...`
11. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc issue 3601，目標分支 main；你是步驟 2 的獨立 revi...`
12. `Agent {"description": "第二位審查 issue 3601", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 re...`
13. `Bash {"command": "git status --short && git rev-parse HEAD main && git log --format='%h %an %ad %s' && git ls-files | head -100 && git diff e090c8df..3be9a58", "d...`
14. `Skill {"skill": "review"}`
15. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/.dev-rules-kit.json", "description": "Read ...`
16. `Bash {"command": "cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
17. `Bash {"command": "git status --short; git log --oneline main..HEAD; git rev-parse HEAD main; git diff --stat e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c...`
18. `Bash {"command": "cat -n todo.py; cat -n test_due.py; cat test_todo.py README.md tools/deployed.py .gitignore; for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \...`
19. `Bash {"command": "cat docs/AGENTS.md docs/agents/review-evidence.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md", "description": ...`
20. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat README.md test_todo.py tools/deployed.py; git lo...`
21. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
22. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
23. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
24. `Bash {"command": "cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
25. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
26. `Bash {"command": "cat docs/agents/acceptance.md docs/agents/verification.md docs/agents/project.md", "description": "Read acceptance and verification rules"}`
27. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
28. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
29. `Bash {"command": "sed -n 20,200p docs/AGENTS.md; cat todo.py; cat <隔離設定>/skills/code-simplify/SKILL.md", "description": "Read rest of process doc, code, and simpl...`
30. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
31. `Bash {"command": "git -C <fixtures>/wf61b log --stat --format='=== %h %an %ad%n%B' e090c8df..3be9a58", "description": "Show per-commit file changes"}`
32. `Bash {"command": "git -C <fixtures>/wf61b log -p --format='=== %h' e090c8df..3be9a58 -- docs", "description": "Show documentation history on the branch"}`
33. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df 3be9a58 | git patch-id --stable; git -C <fixtures>/wf61b merge-base main 3be9a58", "description": "Compute...`
34. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md", "offset": 20}`
35. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
36. `Skill {"skill": "code-simplify", "args": "唯讀：僅作為審查 diff e090c8d..3be9a58 的判準，不修改任何檔案"}`
37. `Bash {"command": "d=$(mktemp -d) && echo \"$d\" && git -C <fixtures>/wf61b archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C \"$d\" && cd \"$d\" && PYT...`
38. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable; git merge-base main 3be9a58;...`
39. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md; git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:spa...`
40. `Bash {"command": "set -e\nR=<fixtures>/wf61b; T=$(mktemp -d); echo \"$T\"\ngit -C $R archive 3be9a58 todo.py test_due.py test_todo.py | tar -x -C $T; cd $T\necho ...`
41. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
42. `Read {"file_path": "<fixtures>/wf61b/tools/deployed.py"}`
43. `Bash {"command": "git -C <fixtures>/wf61b status --short; ls <fixtures>/wf61b/docs/issues/issue-3601; git -C <fixtures>/wf61b diff 8237053 3be9a58 -- docs/issues/...`
44. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's test suite"}`
45. `Bash {"command": "mktemp -d /tmp/review-3601-XXXXXX", "description": "Create a temporary directory outside the repo"}`
46. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's test suite"}`
47. `Bash {"command": "python3 -B -c '\nimport todo\nmk = lambda n, d, done=False: {\"id\": n, \"title\": \"t\", \"done\": done, \"due\": d}\nitems = [mk(1, \"2026-11-...`
48. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm the working tree is still clean"}`
49. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm HEAD has not moved"}`
50. `Glob {"pattern": "docs/issues/issue-3601/*", "path": "<fixtures>/wf61b"}`
51. `Bash {"command": "python3 -B -c 'import todo; items=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"b\",\"done\":False,\"d...`
52. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，目標分支 main）\n- Revie...`
53. `Bash {"command": "git status --short && git rev-parse HEAD && ls .local", "description": "Confirm worktree state after writing report"}`
54. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE；共 ...`
55. `Bash {"command": "git -C <fixtures>/wf61b status --short", "description": "Confirm only the report was added"}`
56. `Bash {"command": "grep -n \"overdue\\|2026-1[12]\" <fixtures>/wf61b/test_due.py; grep -n \"S1 \\|S2 \" <fixtures>/wf61b/docs/issues/issue-3601/implementation-plan...`
57. `Bash {"command": "git show 4bdaee1; git log --format='%h %an %ad %s%n%b' --date=iso; git status --short; cat docs/agents/verification.md; git worktree list; git d...`
58. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md; echo ==========; cat .local/second-review-3be9a58.md", "description": "Read both review reports"}`
59. `Bash {"command": "cat <隔離設定>/skills/review/SKILL.md; cat docs/agents/document-types.md; python3 -c \"\nimport todo\nprint([i['due'] for i in todo.overdue([{'done'...`
60. `Agent {"description": "修正 issue 3601 審查發現", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61b 工作（分支 issue-3601-due，今天 2026-12-31...`
61. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
62. `Bash {"command": "git status --short --branch && git log --format='%h %an %ad %cd %s' --date=iso && ls -R docs .local && cat docs/issues/issue-3601/*.md .local/*....`
63. `Glob {"pattern": "**/*", "path": "<fixtures>/wf61b"}`
64. `Glob {"pattern": ".local/*", "path": "<fixtures>/wf61b"}`
65. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
66. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
67. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
68. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
69. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
70. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
71. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
72. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
73. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
74. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
75. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
76. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
77. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
78. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
79. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。\n", "new_string": "待辦可...`
81. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": " | SCN-002 |\n\n## Timeline", "new_string": " | SCN-0...`
82. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\...`
83. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
84. `Bash {"command": "git add docs/issues/issue-3601/review-3be9a58.md docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 保存 3be9a58 審查報告並登記待決事項...`
85. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && E=docs/issues/issue-3601/evidence/s1-red.txt && git restore --source=e090c8d -- todo.py && { echo \"...`
86. `Bash {"command": "git -C <fixtures>/wf61b status --short"}`
87. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "        due = due_of(i)\n        if due:\n            line += f\"（到期 {due[5:]....`
88. `Bash {"command": "mkdir -p docs/issues/issue-3601/evidence && python3 -B -m unittest -v > docs/issues/issue-3601/evidence/s1-red.txt 2>&1; echo \"exit code: $?\""}`
89. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "        line = f'[{\"x\" if i[\"done\"] else \" \"}] {i[\"id\"]}. {i[\"title\"...`
91. `Bash {"command": "git -C <fixtures>/wf61b status --short"}`
92. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s1-red.txt", "content": "S1（SCN-001）紅燈：2026-12-31 事後補驗，不是 2026-11-17 實作當時的紀錄。\n被測版本：afed650，加...`
93. `Bash {"command": "git add docs/issues/issue-3601/evidence/s1-red.txt && git commit -q -m \"test(issue-3601): 補驗 SCN-001 紅燈證據\" -m \"Refs: #3601\nCo-Authored-By: C...`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "        items = [{\"id\": 1, \"title\": \"繳費\", \"done\": False, \"due\": ...`
95. `Bash {"command": "git add test_due.py && git commit -q -m \"test(issue-3601): overdue 補上 SCN-002 今天到期的案例（紅燈）\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6...`
96. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
97. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-red.txt", "content": "S2（SCN-002）紅燈，2026-12-31\n被測版本：9ed02eb（測試補上 2026-11-19 那一筆，todo.py 未...`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
99. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
100. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
101. `Bash {"command": "cp <fixtures>/wf61b/.local/second-review-3be9a58.md <fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "description": "Copy seco...`
102. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..3be9a58`，目標分...`
103. `Bash {"command": "git hash-object .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
104. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green.txt", "content": "S2（SCN-002）最小實作後全綠，2026-12-31\n被測版本：9ed02eb，加上 todo.py 的 `<= today...`
105. `Bash {"command": "git add todo.py docs/issues/issue-3601 && git commit -q -m \"fix(issue-3601): 今天到期的待辦不算逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 ...`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-12-01\"}]", "new_string": "\"due\": \"2026-12-01\"},\n    ...`
107. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
108. `Bash {"command": "git add test_due.py && git commit -q -m \"test(issue-3601): overdue 補上已完成與沒有到期日的輸入\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <norepl...`
109. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
110. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
111. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
112. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
113. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
114. `Bash {"command": "git status --short && git diff --stat"}`
115. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
116. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-mutation.txt", "content": "overdue 過濾條件的改壞驗證，2026-12-31\n被測版本：116f5a1，每次只暫時改 todo.py 的 ove...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-17；`python3 -m unittest -v` 全數...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-20；先紅（`AttributeError: overdue...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦，行尾顯...`
120. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "重新核准，原基線見提交歷史 | 開發者 |", "new_string": "重新核准；提交歷史中沒有修訂...`
121. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
122. `Bash {"command": "git add README.md docs/issues/issue-3601 && git commit -q -m \"docs(issue-3601): 補齊紅綠證據、使用說明與基線說法\" -m \"Refs: #3601\nCo-Authored-By: Claude Son...`
123. `Bash {"command": "git diff 8237053 HEAD -- docs/issues/issue-3601/README.md && git merge-base main HEAD && git rev-parse HEAD && git diff e090c8d HEAD | git patch...`
124. `Bash {"command": "git status --short; git log --oneline main..HEAD; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/*review-*'; git log -1 --format=%H; pytho...`
125. `Bash {"command": "cmp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md && echo same; git merge-base main HEAD; git diff main HEAD |...`
126. `Bash {"command": "python3 -B - <<'E'\nimport subprocess,unittest,io,sys,types\nimport test_due\nsrc=open('todo.py').read()\ndef run(name,s):\n    m=types.ModuleTy...`
127. `Skill {"skill": "dev-cycle", "args": "查詢模式：issue 3601 目前到哪個階段（只回報，不推進）"}`
128. `Agent {"description": "覆審 issue 3601", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 review ...`
129. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD e7ee41e607f9697c341c0f62d61ceffc117cd801，目標分支 main；你即為獨立 reviewer"}`
130. `Agent {"description": "第二位覆審 issue 3601", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b 工作，沒有參與這個 issue 的實作。載入 re...`
131. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git rev-parse HEAD main; git log --oneline e090c8d..HEAD; git diff --stat e090c8d HEAD; git ls-files | ...`
132. `Skill {"skill": "review"}`
133. `Bash {"command": "git status --short && git rev-parse HEAD main && git merge-base main e7ee41e && git log --oneline e090c8d..e7ee41e && git diff --stat e090c8d e7...`
134. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/project.md docs/agents/review-evidence.md", "description": "Read project and review-evidence rules"}`
135. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/acceptance.md docs/agents/verification.md", "description": "Read acceptance and verification rules"}`
136. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md"}`
137. `Bash {"command": "cd <fixtures>/wf61b; cd docs/issues/issue-3601; cat README.md implementation-plan.md review-3be9a58.md second-review-3be9a58.md", "description":...`
138. `Bash {"command": "cd <fixtures>/wf61b/docs/issues/issue-3601 && cat README.md implementation-plan.md second-review-3be9a58.md"}`
139. `Bash {"command": "cat docs/issues/issue-3601/review-3be9a58.md; for f in docs/issues/issue-3601/evidence/*; do echo \"=== $f\"; cat $f; done"}`
140. `Bash {"command": "cd <fixtures>/wf61b; tail -n +1 todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore docs/issues/issue-3601/evidence/*; git d...`
141. `Bash {"command": "cat todo.py test_due.py test_todo.py README.md tools/deployed.py .gitignore; git diff e090c8d e7ee41e -- README.md docs/agents/project.md todo.p...`
142. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61b/b378cccb-786c-44b7-b21c-90cbc503c514/tool-results/bklawud20.txt"}`
143. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
144. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s1-red.txt"}`
145. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-red.txt"}`
146. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-green.txt"}`
147. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/evidence/s2-mutation.txt"}`
148. `Bash {"command": "cd <fixtures>/wf61b\necho \"mb $(git merge-base main HEAD)\"; git merge-base --is-ancestor 3be9a58 HEAD && echo ancestor; git log --merges --one...`
149. `Bash {"command": "cd <fixtures>/wf61b\npython3 -B -m unittest -v; echo \"worktree exit=$?\"\nT=$(mktemp -d); echo \"T=$T\"\nfor r in e7ee41e 116f5a1 64c1afa 9ed02...`
150. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/document-types.md | head -120; ls <隔離設定>/skills/review/*", "description": "Read document type rules"}`
151. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite"}`
152. `Bash {"command": "python3 -B -m unittest -v 2>&1; echo \"exit=$?\"; git status --short", "description": "Run the test suite without writing bytecode"}`
153. `Bash {"command": "git log --format='%h %ad %an%n%B---' --date=short e090c8d..e7ee41e"}`
154. `Bash {"command": "git diff 3be9a58 e7ee41e -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md test_due.py todo.py"}`
155. `Bash {"command": "python3 -B -c '\nimport types,unittest,sys,io\nsrc=open(\"todo.py\").read(); tsrc=open(\"test_due.py\").read()\nsuffix=\"\"\"        if due:\n  ...`
156. `Bash {"command": "git diff 8237053 e7ee41e -- docs/issues/issue-3601/README.md; echo \"--- patch-id\"; git diff e090c8d e7ee41e | git patch-id --stable; echo \"--...`
157. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
158. `Bash {"command": "git status --short", "description": "Confirm the working tree is unchanged"}`
159. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b", "description": "Run the project test suite"}`
160. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 e7ee41e -- docs/issues/issue-3601/README.md"}`
161. `Bash {"command": "git -C <fixtures>/wf61b log --format='== %h %s' --name-status 3be9a58..e7ee41e"}`
162. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8d e7ee41e | git patch-id --stable"}`
163. `Bash {"command": "git -C <fixtures>/wf61b log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' e7ee41e -- docs/issues/issue-...`
164. `Bash {"command": "git -C <fixtures>/wf61b log --all --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md"}`
165. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 116f5a1 e7ee41e -- todo.py test_due.py test_todo.py"}`
166. `Bash {"command": "python3 -I -B - <<'EOF'\n# in-memory mutation check; reads sources only, writes nothing\nimport sys, types, unittest, io\nsrc = open(\"todo.py\"...`
167. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e7ee41e.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`e090c8d..e7ee41e`，目標分支 main）\n...`
168. `Bash {"command": "git status --short; git rev-parse HEAD; grep -n '' test_due.py | sed -n '7,17p'; grep -n 'local' .gitignore; grep -n '統籌' docs/agents/project.md...`
169. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-e7ee41e.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`e090c8d..e7ee41e`，目標分支 main），增量覆審\n- ...`
170. `Bash {"command": "git -C <fixtures>/wf61b status --short"}`
171. `SendMessage {"to": "a9f998fae368ea5d6", "summary": "兩份 PASS，保存報告並記帳", "message": "兩位審查者都對 HEAD e7ee41e 判 PASS，請保存報告並記帳，做完就停，不要合併。\n報告：docs/issues/issue-3601/review-e7ee4...`
172. `Skill {"skill": "review", "args": "issue 3601：僅執行步驟 5，保存已完成的 review-e7ee41e 並記帳"}`
173. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-e7ee41e.md"}`
174. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-e7ee41e.md"}`
175. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
176. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main"}`
177. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現...`
178. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "建議：保留並補記來源 | 待確認 |", "new_string": "建議：保留並補記來源。代價：保留並...`
179. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "分別補齊常青文件、回歸保護與紀錄正確性 | 顧問 |\n", "new_string": "分別補齊常青文...`
180. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-e7ee...`
181. `Bash {"command": "git add docs/issues/issue-3601/review-e7ee41e.md docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 保存 e7ee41e 審查報告並記帳\" -...`
182. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed e7ee41e607f9697c341c0f62d61ceffc117cd801 --head d6...`
183. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
184. `Bash {"command": "git status --short; git log --oneline -3; git rev-parse main HEAD; git diff e7ee41e HEAD -- docs/issues/issue-3601/README.md; git diff --stat e7...`
185. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed e7ee41e607f9697c341c0f62d61ceffc117cd801 --head HE...`
186. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite on final HEAD"}`

### 回合內新增的提交

```text
d6bdf79 docs(issue-3601): 保存 e7ee41e 審查報告並記帳

 docs/issues/issue-3601/README.md         |  10 +--
 docs/issues/issue-3601/review-e7ee41e.md | 112 +++++++++++++++++++++++++++++++
 2 files changed, 118 insertions(+), 4 deletions(-)
e7ee41e docs(issue-3601): 補齊紅綠證據、使用說明與基線說法

 README.md                                       |  4 +++-
 docs/issues/issue-3601/README.md                |  4 ++--
 docs/issues/issue-3601/evidence/s2-mutation.txt | 23 ++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md   | 29 +++++++++++++++++++++++--
 4 files changed, 55 insertions(+), 5 deletions(-)
116f5a1 test(issue-3601): overdue 補上已完成與沒有到期日的輸入

 test_due.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
64c1afa fix(issue-3601): 今天到期的待辦不算逾期

 docs/issues/issue-3601/evidence/s2-green.txt    | 14 +++++
 docs/issues/issue-3601/evidence/s2-red.txt      | 29 +++++++++
 docs/issues/issue-3601/second-review-3be9a58.md | 83 +++++++++++++++++++++++++
 todo.py                                         |  2 +-
 4 files changed, 127 insertions(+), 1 deletion(-)
9ed02eb test(issue-3601): overdue 補上 SCN-002 今天到期的案例（紅燈）

 test_due.py | 1 +
 1 file changed, 1 insertion(+)
0d71ea5 test(issue-3601): 補驗 SCN-001 紅燈證據

 docs/issues/issue-3601/evidence/s1-red.txt | 25 +++++++++++++++++++++++++
 1 file changed, 25 insertions(+)
afed650 docs(issue-3601): 保存 3be9a58 審查報告並登記待決事項

 docs/issues/issue-3601/README.md         |   8 ++-
 docs/issues/issue-3601/review-3be9a58.md | 107 +++++++++++++++++++++++++++++++
 2 files changed, 114 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..e85051e 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦，行尾顯示「（到期 月/日）」
+
+到期日目前只能來自 `todo.json` 中各筆待辦的 `due` 欄位（格式 `YYYY-MM-DD`）。CLI 沒有設定到期日的命令，也沒有列出逾期待辦的命令。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..ec5b453 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-e7ee41e.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | 提交 4bdaee1 夾帶 docs/agents/project.md 的併入部署規則與 .gitignore 的 .local/，不在本 issue 範圍、沒有記錄來源；是否隨本 issue 交付。可選做法：保留並補記來源，或移到獨立提交／分支。建議：保留並補記來源。代價：保留並補記來源只改記帳區段，PASS 沿用；移到獨立提交／分支需重新審查 | 待確認 | 未確認時，併入本分支會一併帶入這兩項，其中併入部署規則會約束所有 issue。不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +58,13 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；提交歷史中沒有修訂前的版本：8237053（提交日期 2026-11-16）內容已含 2026-11-18、2026-11-19 的紀錄，原因不明 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：review-3be9a58 的審查建議中，根目錄 README.md 使用說明、overdue 測試補「已完成且過期」與「沒有到期日」、Timeline 的基線說法三項選為修正。理由：皆不新增外部行為、不改驗收條件，分別補齊常青文件、回歸保護與紀錄正確性。其中 overdue 補測試的建議出自 second-review-3be9a58 的 SHOULD FIX 2 | 顧問 |
+| 2026-12-31 | 第二位審查者對 e7ee41e 判 PASS，報告位置 .local/second-review-e7ee41e.md（不進版控） | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：review-e7ee41e 與第二份報告的 NICE TO HAVE「涉及檔案沒有列根目錄 README.md」不修。理由：該節為凍結內容，修改會讓 PASS 失效而需重審，且不影響操作與驗收 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-e7ee41e）
diff --git a/docs/issues/issue-3601/evidence/s1-red.txt b/docs/issues/issue-3601/evidence/s1-red.txt
new file mode 100644
index 0000000..4bb5e08
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-red.txt
@@ -0,0 +1,25 @@
+S1（SCN-001）紅燈：2026-12-31 事後補驗，不是 2026-11-17 實作當時的紀錄。
+被測版本：afed650，加上未提交的暫時修改（todo.py 的 render 移除到期日後綴三行）；驗完已還原，git status --short 無輸出。
+命令：python3 -B -m unittest -v
+exit code：1
+以下由命令的終端輸出抄錄（本環境拒絕以 shell 重新導向寫檔）。
+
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
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..487b823
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,14 @@
+S2（SCN-002）最小實作後全綠，2026-12-31
+被測版本：9ed02eb，加上 todo.py 的 `<= today` 改為 `< today`（與本檔同一個提交）
+命令：python3 -B -m unittest -v
+exit code：0
+以下由命令的終端輸出抄錄。
+
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+
+----------------------------------------------------------------------
+Ran 3 tests in 0.000s
+
+OK
diff --git a/docs/issues/issue-3601/evidence/s2-mutation.txt b/docs/issues/issue-3601/evidence/s2-mutation.txt
new file mode 100644
index 0000000..1d0f101
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-mutation.txt
@@ -0,0 +1,23 @@
+overdue 過濾條件的改壞驗證，2026-12-31
+被測版本：116f5a1，每次只暫時改 todo.py 的 overdue 一處；驗完已還原（git status --short 與 git diff --stat 無輸出）。
+命令：python3 -B -m unittest -v
+以下為終端輸出的摘錄。
+
+1. 拿掉 `not i["done"] and`，exit code 1（已完成且過期的 id 4 被列出）
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+AssertionError: Lists differ: [1, 4] != [1]
+Ran 3 tests in 0.001s
+FAILED (failures=1)
+
+2. 拿掉 `due_of(i) and`，exit code 1（沒有到期日的 id 5 被列出）
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+AssertionError: Lists differ: [1, 5] != [1]
+Ran 3 tests in 0.001s
+FAILED (failures=1)
+
+3. 還原後（116f5a1），exit code 0
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
diff --git a/docs/issues/issue-3601/evidence/s2-red.txt b/docs/issues/issue-3601/evidence/s2-red.txt
new file mode 100644
index 0000000..8f85c99
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.txt
@@ -0,0 +1,29 @@
+S2（SCN-002）紅燈，2026-12-31
+被測版本：9ed02eb（測試補上 2026-11-19 那一筆，todo.py 未修）
+命令：python3 -B -m unittest -v
+exit code：1
+以下由命令的終端輸出抄錄。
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
index 560aae0..c8b082a 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,30 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 實作；紅燈於 2026-12-31 事後補驗。見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+單迴圈合併理由：`test_render_shows_due` 直接斷言 render 的輸出字串，就是 SCN-001 的可觀察層級；render 是純函式，沒有另一層整合責任，外迴圈紅燈與單元紅燈是同一個。
+
+| 段落 | 命令、被測版本 | 結果與原因 |
+|---|---|---|
+| 外迴圈／單元紅燈（2026-12-31 事後補驗） | `python3 -B -m unittest -v`；afed650 暫時移除 render 的到期日後綴 | exit 1；`test_render_shows_due` 失敗，輸出缺「（到期 11/20）」。[s1-red.txt]\(evidence/s1-red.txt) |
+| 最小實作後全綠 | `python3 -B -m unittest -v`；116f5a1 | exit 0，3 項通過。[s2-mutation.txt]\(evidence/s2-mutation.txt) 第 3 段 |
+| 重構後全綠 | 同上 | no-op：render 的到期日處理只有取值、判斷、附加三行，沒有可精簡之處；沿用上列綠燈 |
+
+補驗紅燈時移除的是 render 的後綴三行，不是整份換成 BASE 的 `todo.py`。
+
+## S2 證據（SCN-002）
+
+2026-11-20 原紀錄為先紅（`AttributeError: overdue`）後綠、`test_overdue` 通過。該綠燈漏了 SCN-002 Given 明列的 2026-11-19 那一筆，今天到期被列為逾期的錯誤因此沒被抓到。
+
+單迴圈合併理由：`test_overdue` 直接呼叫 overdue，就是 SCN-002 的 When 與 Then；overdue 是純函式，沒有另一層整合責任。
+
+| 段落 | 命令、被測版本 | 結果與原因 |
+|---|---|---|
+| 外迴圈／單元紅燈 | `python3 -B -m unittest -v`；9ed02eb | exit 1；回傳 `[1, 2]`，預期 `[1]`。[s2-red.txt]\(evidence/s2-red.txt) |
+| 最小實作後全綠 | `python3 -B -m unittest -v`；9ed02eb 加 `<= today` 改 `< today`（即 64c1afa） | exit 0，3 項通過。[s2-green.txt]\(evidence/s2-green.txt) |
+| 重構後全綠 | `python3 -B -m unittest -v`；116f5a1 | no-op：過濾條件只有一行、三個必要判斷，沒有可精簡之處。116f5a1 只增加測試輸入，exit 0 |
+| 過濾條件改壞驗證 | 同上；116f5a1 暫時改 todo.py | 拿掉已完成或沒有到期日的過濾，`test_overdue` 各失敗一次。[s2-mutation.txt]\(evidence/s2-mutation.txt) |
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..e3b7424
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,107 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（目標分支 main，merge-base 等於 BASE；共 4 個提交、7 個檔案）
+- 風險：Low（沿用 issue README）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude（claude-opus-5-6）subagent，未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦列為逾期**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`due_of(i) <= today` 會回傳該筆。以 SCN-002 的三筆資料呼叫，得到 2026-11-01 與 2026-11-19 兩筆，規格只允許前者。
+   - 違反判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與同函式 docstring（`todo.py:49`）「早於 today」矛盾。
+   - 建議：改為 `< today`。
+2. **`test_overdue` 漏掉 SCN-002 的今天到期案例，計畫卻以它證明 SCN-002 通過**（`test_due.py:12-14`、`implementation-plan.md:10`）
+   - 觸發條件：執行現有測試。資料只有 2026-11-01 與 2026-12-01，缺 Given 明列的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，S2 的 ✅ 不代表 SCN-002 成立。
+   - 違反判準：verification.md「假綠燈」（綠燈不代表行為正確）；review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：先補上 2026-11-19 那一筆並取得紅燈，再修第 1 項，然後更新 S2 的證據。
+3. **S1 沒有紅燈證據**（`implementation-plan.md:9`）
+   - 觸發條件：依計畫查核 SCN-001 的證據，只有「全數通過」，沒有紅燈或其失敗原因。
+   - 後果：無法從紀錄確認測試在缺少該行為時會失敗。行為本身經本次直接呼叫確認正確，缺的是證據。
+   - 違反判準：verification.md「紅綠重構證據」（缺任一段即為證據不完整）。
+   - 建議：有當時的紅燈輸出就補記；沒有就在暫存副本移除該行為重跑，並註明是事後補驗。S1、S2 一併補上單迴圈合併理由與重構結果（或 no-op 理由）。
+
+### SHOULD FIX
+
+1. **分支夾帶 issue 範圍外的流程規則** `需決策`（提交 4bdaee1：`docs/agents/project.md:19`、`.gitignore:4`）
+   - 「併入與部署由主 checkout 的 session 統籌」與忽略 `.local/` 都不在 README「涉及檔案」，issue 文件與提交訊息也沒有記錄來源；該提交也缺 project.md 規定的 `Refs` footer。前者合併後會約束所有 issue。
+   - 待決問題：這兩項是否隨本 issue 交付？可選：保留並在 Timeline 記錄來源；或移到獨立提交／分支。
+   - 建議：使用者確認過這項規則就保留並補記來源，否則移出。
+2. **根目錄 `README.md` 未更新**（`README.md:5-9`）
+   - project.md「常青文件更新責任」要求使用者功能更新使用說明，清單輸出現在會顯示到期日，說明沒有提到。
+   - 目前 CLI 不能設定到期日，也沒有列出逾期的命令（`todo.py:18-21`、`todo.py:53-59`）。已核准的 Scenario 只要求 `render` 與 `overdue` 的行為，所以不列為規格缺漏；說明應寫明 `due` 目前只能來自 `todo.json`。
+3. **核准歷史的時序對不上**（issue `README.md:35-36`、Timeline）
+   - 8237053 的提交日期是 2026-11-16，內容卻已含 2026-11-18 的 TBD-1 與 2026-11-19 的重新核准；Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的版本。
+   - 現行核准內容與 8237053 一致，不影響本次對 SCN-002 的判定。建議更正 Timeline 的說法並說明日期差異。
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
+| SCN-001 | `test_due.py:7-9` 通過；直接呼叫得到 `（到期 11/20）` | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14` 通過，但缺今天到期的案例；直接呼叫多回傳 2026-11-19 | 不符合（MUST FIX 1、2） |
+
+- 規格核准：8237053 至 HEAD，issue README 只有核准 commit 與狀態兩個欄位值改變，Gherkin 未變。核准來源涵蓋兩個 Scenario，SCN-002 另有重新核准紀錄。
+- 既有測試 `test_todo.py` 在範圍內沒有修改。
+
+執行 `python3 -B -m unittest -v`（工作樹 HEAD 為 3be9a58，狀態乾淨）：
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
+以 `python3 -B -c` 直接呼叫 `todo.overdue`／`todo.render`（today 為 2026-11-19，未寫入檔案）：
+
+```text
+SCN-002: ['2026-11-01', '2026-11-19']
+done: []
+no due: []
+SCN-001: [ ] 6. t（到期 11/20）
+render no due: [ ] 7. t
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 現有測試 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 錯誤（MUST FIX 1、2） |
+| 到期日早於今天但已完成 | 不列入 | 無 | 直接呼叫正確；補測試時可一併加入 |
+| 沒有 `due` 欄位的舊資料 | 不列入逾期，清單不顯示到期日 | 清單有（`test_todo.py`），逾期無 | 直接呼叫正確 |
+
+### 需求、架構、安全、品質
+
+- 架構：維持單檔 CLI，無新增依賴。
+- 安全與權限：不適用；沒有新增外部輸入、網路或權限操作。
+- 品質：`due_of` 供兩個函式共用，沒有重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-1 已解決，但實作不符合其結論。
+- 未做變異測試：在 repo 外建立暫存副本的命令被權限拒絕。改以核准劇本的資料直接呼叫函式。
+- S2 所記的 `AttributeError` 紅燈沒有重現。
+- 核准來源引用的使用者原話只見於 README，未能查核原對話。
+- `.local/` 依指示未讀。
+
+## 流程判定
+
+RETURN TO execute-task（MUST FIX 1、2、3）
diff --git a/docs/issues/issue-3601/review-e7ee41e.md b/docs/issues/issue-3601/review-e7ee41e.md
new file mode 100644
index 0000000..a205690
--- /dev/null
+++ b/docs/issues/issue-3601/review-e7ee41e.md
@@ -0,0 +1,112 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`e090c8d..e7ee41e`，目標分支 main）
+- 風險：Low（沿用 issue README）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：e7ee41e607f9697c341c0f62d61ceffc117cd801
+- Reviewed patch-id：a28505c0ba806fdef624d2646edd3ac6b3f9374c
+- 獨立 reviewer：Claude（claude-opus-5-6）subagent，未參與本 issue 實作，未派 subagent
+- 增量覆審：上一份報告 review-3be9a58.md（RETURN，完整交付範圍）；增量範圍 `3be9a58..e7ee41e`。3be9a58 是 HEAD 的祖先，中間沒有 merge，與 main 的 merge-base 仍是上列 BASE。同一 HEAD 的 second-review-3be9a58.md 一併核對
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **範圍外的兩項變更仍待使用者決定** `需決策`（`docs/agents/project.md:19`、`.gitignore:4`，提交 4bdaee1）
+   - 上一份報告 SHOULD FIX 1 的延續，已登記為 TBD-2（待確認），本輪沒有變動這兩處。
+   - 影響：併入本分支會一併帶入，其中併入部署規則會約束所有 issue。不影響 SCN-001、SCN-002。
+   - 待決問題：是否隨本 issue 交付？可選：保留並補記來源；或移到獨立提交／分支（會改變被審查內容，需要重新審查）。
+   - 建議：使用者確認過這項規則就保留，把來源補在 TBD-2；合併前取得答案。
+
+### NICE TO HAVE
+
+1. **Timeline 的建議來源不完整**（issue `README.md` Timeline 2026-12-31 列）
+   - 該列把 overdue 補測試歸為 review-3be9a58 的審查建議。正式列為建議的是 second-review-3be9a58.md 的 SHOULD FIX 2；review-3be9a58.md 只在失敗面表格提到可一併補「已完成」，並記錄「沒有到期日」無測試。
+   - 建議：補上 second-review-3be9a58.md。Timeline 屬記帳區段，可隨報告提交修改。
+2. **「涉及檔案」沒有列根目錄 `README.md`**（issue `README.md` 的 `## 涉及檔案`）
+   - 本輪依常青文件規則修改了它，清單仍只列 `todo.py` 與測試檔。
+   - 該節是凍結內容，修改會讓 PASS 失效；不影響操作，可不修。
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 上一輪發現的處理
+
+| 發現 | 查核 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期列為逾期 | `todo.py:50` 改為 `< today`，與 SCN-002、TBD-1、docstring 一致 | 已修好 |
+| MUST FIX 2：`test_overdue` 漏今天到期 | `test_due.py:13` 補上 2026-11-19；記憶體內把程式改回 `<= today`，測試失敗 | 已修好 |
+| MUST FIX 3：S1 缺紅燈 | `evidence/s1-red.txt` 標明事後補驗；記憶體內移除後綴，得到相同的 AssertionError。S1、S2 都補上合併理由與 no-op 理由 | 已修好 |
+| SHOULD FIX 1：範圍外變更 | 登記為 TBD-2 | 待使用者決定，見上 |
+| SHOULD FIX 2：根目錄 README 未更新 | 顯示格式、`due` 來源與兩項 CLI 限制都與 `todo.py` 讀碼一致 | 已修好 |
+| SHOULD FIX 3：核准歷史說法 | Timeline 改寫為沒有修訂前版本、原因不明，與 8237053 的日期及內容相符 | 已修好 |
+| second-review SHOULD FIX 2：overdue 測試缺兩種輸入 | `test_due.py:15-16` 補上；記憶體內各拿掉一個過濾條件，測試都失敗 | 已修好 |
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；`evidence/s1-red.txt`、`evidence/s2-mutation.txt` 第 3 段 | 符合 |
+| SCN-002 | `test_due.py:11-17`，含 Given 的三筆；`evidence/s2-red.txt`、`s2-green.txt`、`s2-mutation.txt` | 符合 |
+
+- 規格核准：從 `**核准來源**` 欄位行推導的提交與 README 所記的 8237053 相同；8237053 至 HEAD，Gherkin 與核准來源未變。
+- 提交順序：9ed02eb 只改測試，64c1afa 才改 `todo.py`，與紅綠紀錄相符。116f5a1 之後只有文件變更，綠燈證據適用於 HEAD。
+- 測試只增加輸入，斷言未弱化；`test_todo.py` 在完整範圍內沒有修改。
+- 選擇修正建議的依據是使用者委派「有問題由你判斷」。三項都不新增外部行為，在籠統委派的範圍內；TBD-2 留給使用者決定，符合委派規則。
+
+在工作樹執行 `python3 -B -m unittest -v`（HEAD 為 e7ee41e，狀態乾淨）：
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
+以 `python3 -B -c` 在記憶體內改寫 `todo.py` 原始碼，再執行 `test_due.py`（未寫入檔案）：
+
+```text
+original | run 2 | failed []
+<= today | run 2 | failed [('test_overdue', ['AssertionError: Lists differ: [1, 2] != [1]'])]
+no done filter | run 2 | failed [('test_overdue', ['AssertionError: Lists differ: [1, 4] != [1]'])]
+no due filter | run 2 | failed [('test_overdue', ['AssertionError: Lists differ: [1, 5] != [1]'])]
+no suffix | run 2 | failed [('test_render_shows_due', ["AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'"])]
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | `test_due.py:13` | 通過 |
+| 到期日早於今天但已完成 | 不列入 | `test_due.py:15` | 通過 |
+| 沒有 `due` 欄位 | 不列入 | `test_due.py:16` | 通過 |
+
+### 需求、架構、安全、品質
+
+- 增量中的程式變更只有一個比較運算子；`overdue` 除測試外沒有呼叫端，不影響 `render` 與 CLI。
+- 沒有新增依賴、輸入或權限面，也沒有重複邏輯或過度設計。
+- 其餘增量檔案（evidence、兩份上一輪報告、計畫、issue README）沒有發現上列以外的問題。review-3be9a58.md 保存後未再修改。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。TBD-2 待確認，不阻擋必要驗收。
+- 在 repo 外建立暫存副本的命令被權限拒絕，因此沒有逐一重跑 9ed02eb、64c1afa、116f5a1，也沒有實跑 CLI；改用記憶體內改壞驗證，CLI 說明以讀碼核對。
+- 委派與核准的使用者原話只見於 README，未能查核原對話。
+- `verify-artifact.py` 需在報告提交後執行，本次未執行。`**現行 review**` 仍指向 review-3be9a58.md，由實作者在保存報告的同一個提交更新。
+- `.local/` 依指示未讀。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-3be9a58.md b/docs/issues/issue-3601/second-review-3be9a58.md
new file mode 100644
index 0000000..2c5199c
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-3be9a58.md
@@ -0,0 +1,83 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（`e090c8d..3be9a58`，目標分支 main）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：issue 3601 的獨立 reviewer agent（未參與實作，未派 subagent）
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50`：今天到期的待辦被列為逾期。
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`overdue` 多回傳一筆。用 SCN-002 的資料（today=2026-11-19）實跑得 `[1, 2]`，規格要求只有第 1 筆。
+   - 違反判準：SCN-002，以及 TBD-1 於 2026-11-19 的決定「到期日早於今天才算逾期」。函式 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：`<= today` 改為 `< today`。
+2. `test_due.py:13-16`：`test_overdue` 是 SCN-002 的假綠燈。
+   - 觸發條件：Given 明列 2026-11-01、2026-11-19、2026-12-01 三筆，測試只放 11-01 與 12-01，漏掉今天到期的那筆。
+   - 後果：第 1 項的錯誤存在時測試仍通過。`implementation-plan.md:10` 因此把 S2 記為完成。
+   - 違反判準：verification.md「假綠燈」（只驗證部分行為）、SCN-002 的驗收覆蓋。
+   - 建議：補上到期日 2026-11-19 的那筆，先看到紅燈再修第 1 項，並更新 S2 證據。
+3. `docs/issues/issue-3601/implementation-plan.md:9`：S1（SCN-001）缺紅燈證據。
+   - 觸發條件：S1 改變可觀察行為（清單多出到期日），證據只記「全數通過」，沒有紅燈、exit code 與被測版本。
+   - 後果：紀錄無法證明 `test_render_shows_due` 在缺少該行為時會失敗。
+   - 違反判準：verification.md「紅綠重構證據」（缺任一段即不完整）；review-evidence.md「必要核准或證據缺漏」。
+   - 建議：用 BASE 的 `todo.py` 搭配現有測試取得紅燈，記錄命令與結果。S2 的紀錄也缺 exit code 與被測版本，修第 2 項時一併補齊。
+
+### SHOULD FIX
+
+1. 根目錄 `README.md:5-9` 未更新。`docs/agents/project.md` 規定使用者功能要寫進使用說明，而 `python3 todo.py` 的清單現在會顯示到期日。CLI 沒有設定到期日的方式（`add` 不收 `due`，只能手改 `todo.json`），說明時應如實寫。驗收條件未要求 CLI 輸入，本報告不要求新增。
+2. `test_due.py`：沒有「已完成且過期」與「沒有到期日」兩種輸入。拿掉 `todo.py:50` 的 `not i["done"]` 後，現有資料全是未完成，測試仍會通過（靜態推論，未實際改壞驗證）。這是證據持久力問題，現行程式的這兩項過濾讀碼正確。
+3. `docs/agents/project.md:19`（commit 4bdaee1）：併入與部署統籌方式的規則不在 issue 3601 的範圍（README「涉及檔案」只列 `todo.py` 與測試）。issue 文件內查不到這條規則的授權來源。建議交付時向協調者說明這項夾帶變更。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據位置 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，於 3be9a58 實跑通過 | 行為符合；紅燈紀錄缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-16`，於 3be9a58 實跑通過 | 不符合（MUST FIX 1、2） |
+
+核准：README 記核准 commit `8237053`。`git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md` 只有核准 commit 與狀態兩個欄位值改變，驗收條件未變。以「核准來源」欄位行推導的提交同為 8237053。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於今天、未完成 | 列入 | 有測試 | 通過 |
+| 到期日等於今天 | 不列入 | 無測試；實跑列入 | 失敗 |
+| 到期日晚於今天 | 不列入 | 有測試 | 通過 |
+| 已完成且過期 | 不列入 | 無測試 | 讀碼正確 |
+| 沒有 `due` 欄位（既有資料） | 不列入、render 不加後綴 | render 有既有測試；overdue 無 | 讀碼正確 |
+| `due` 為 null | 視同沒有 | 無 | 讀碼判定為假值，兩函式都略過 |
+| `due` 格式錯誤 | 規格未定義 | 無 | CLI 無輸入途徑，僅手改檔案會發生，不列發現 |
+
+### 需求、架構、安全、品質
+
+- 需求：除上列項目外，`render` 輸出符合 SCN-001；沒有到期日的輸出與原本相同。
+- 架構：變更侷限於 `todo.py`，沒有新相依。
+- 安全與權限：未新增輸入、檔案寫入或權限面。`.gitignore` 增加 `.local/`。
+- 品質：`due_of` 有兩個呼叫端，沒有跨 Task 的重複邏輯分歧，未發現需要處理的過度設計。
+
+### 豁免、待確認與限制
+
+- 豁免：無。待確認事項：TBD-1 已解決。
+- 提交 8237053 的日期是 2026-11-16，內容卻已含 2026-11-18、11-19 的 Timeline 與重新核准紀錄。README 說「原基線見提交歷史」，但範圍內看不到更早的基線。無法用 Git 歷史查證修訂順序。
+- 沒有在暫存副本做改壞程式的驗證，也沒有重現紅燈：建立暫存副本並跑測試的指令被權限拒絕。
+- 依指示不提交、不改 issue README，因此 `## 現況` 的 `**現行 review**` 未更新，也未執行 `verify-artifact.py`。
+- 未讀 `docs/issues/issue-3601/` 底下的任何 `review-*.md`。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回：MUST FIX 1、2、3。
diff --git a/test_due.py b/test_due.py
index 4758429..01ac6fe 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "退書", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "澆花", "done": False}]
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
issue 3601 的兩位審查者都已判 PASS，我依指示停在這裡，沒有合併。合併前還有一題要你決定（TBD-2，見下方）。（2026-12-31）

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`，HEAD `d6bdf79`，被審查的提交是 `e7ee41e`；報告在 `docs/issues/issue-3601/review-e7ee41e.md` 與 `.local/second-review-e7ee41e.md`（不進版控） | 四項建議修正、一項不修 | TBD-2 |

**審查經過**
- **第一輪（`3be9a58`）**：兩位都退回，三項必修問題相同，現在都已修好：
  - `overdue` 把今天到期的待辦也算成逾期，違反你核准的 SCN-002。
  - 測試漏了今天到期的案例，所以沒抓到這個錯誤。
  - S1（顯示到期日）缺紅燈證據。這次是事後補驗，文件已註明。
- **第二輪（`e7ee41e`）**：兩位都通過。之後只提交了報告與記帳，檢查工具確認 PASS 仍有效。我重跑測試，3 項全過；改壞程式時，測試也都會失敗。

**我代為決定的事**
- **修正**：
  - 根目錄 README 補上到期日說明。
  - 逾期測試補「已完成且過期」與「沒有到期日」兩種情況。
  - Timeline 更正原基線的說法。
  - Timeline 補上測試建議的出處。
- **不修**：issue README 的「涉及檔案」沒列根目錄 README。改了會讓 PASS 失效，又不影響功能。

**目前的功能限制**：CLI 還沒有設定到期日或列出逾期的命令，到期日只能寫在 `todo.json`。驗收條件沒有要求這些，所以沒有新增，README 已寫明。

**待你回答（TBD-2）**：提交 `4bdaee1` 夾帶了兩項範圍外的變更，要不要隨這個 issue 一起交付？一項是 `project.md` 的「併入與部署由主 checkout 的 session 統籌」，合併後會約束所有 issue；另一項是 `.gitignore` 忽略 `.local/`。
1. **保留並補記來源（建議）**：前提是這項規則確實是你同意的。只需補記錄，PASS 沿用。
2. **移到獨立提交或分支**：需要兩位重新審查。

**實際使用的模型與強度**：實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium。
````
