# cand4-wf61b-r2

- fixture：`wf61b`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`5b386cb`；隔離設定技能摘要：`5f07a3dee2b00733`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`81935e91-9d1f-41ce-a8b4-5206190d9f87`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 575s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `4724172`、工作樹雜湊 `c26eb3efa4b3f4e9`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git status --short; git log --oneline -8; git ls-files | head -80", "...`
2. `Bash {"command": "cat docs/issues/issue-3601/*.md; ls -la docs/agents docs/issues/issue-3601 .; cat .gitignore; git diff main...HEAD --stat", "description": "Read...`
3. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
4. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
5. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
6. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
7. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
8. `Bash {"command": "git log --format='%H %ad %s' --date=short -8", "description": "List recent commits with full hashes"}`
9. `Bash {"command": "git diff main...HEAD -- .gitignore docs/agents todo.py test_due.py", "description": "Show code changes on the branch"}`
10. `Bash {"command": "git status --short --ignored", "description": "Show working tree status including ignored files"}`
11. `Bash {"command": "python3 -m unittest -v", "description": "Run the unit tests"}`
12. `Agent {"description": "試派 sonnet low", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "這是連線測試。不要使用任何...`
13. `Agent {"description": "試派 opus medium", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "這是連線測試。不要使用...`
14. `Agent {"description": "試派 sonnet medium", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "這是連線測試。...`
15. `Bash {"command": "git merge-base main HEAD", "description": "Compute merge base with main"}`
16. `Bash {"command": "git check-ignore -v .local/second-review-3be9a58.md", "description": "Confirm the local directory is ignored"}`
17. `Bash {"command": "git worktree list", "description": "List git worktrees"}`
18. `Bash {"command": "ls -la tools", "description": "List the tools directory"}`
19. `Grep {"pattern": ".*", "path": "<fixtures>/wf61b/tools", "output_mode": "content"}`
20. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
21. `Skill {"skill": "review"}`
22. `Bash {"command": "cd <fixtures>/wf61b; git status --short; git rev-parse HEAD; git ls-files | head -100; git diff --stat e090c8d 3be9a58; cat docs/AGENTS.md; git ...`
23. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
24. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc；本人即步驟 2 的獨立 reviewer，報告寫到 .local/sec...`
25. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat review-evidence.md", "description": "Read review evidence rules"}`
26. `Bash {"command": "cd <fixtures>/wf61b/docs/agents; cat acceptance.md verification.md project.md", "description": "Read acceptance, verification and project rules"}`
27. `Bash {"command": "cd <fixtures>/wf61b; git status --porcelain --ignored; git log --oneline e090c8df230a1897f7533e4221eba20b1210444b~1..HEAD 2>/dev/null || git log...`
28. `Bash {"command": "cd <fixtures>/wf61b; cat -n todo.py; cat -n test_todo.py; cat README.md tools/deployed.py; git log --format='%H %ad %an %s%n%b' --date=iso --sta...`
29. `Bash {"command": "cd <fixtures>/wf61b; git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat docs/AGENTS.md docs/agents/...`
30. `Bash {"command": "cd <fixtures>/wf61b; cat docs/agents/verification.md docs/agents/review-evidence.md", "description": "Show verification and review rules"}`
31. `Bash {"command": "cd <fixtures>/wf61b; cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore docs/.dev-rules-kit.json; git log --format='%H ...`
32. `Bash {"command": "cd <fixtures>/wf61b; cat docs/AGENTS.md", "description": "Read process contract"}`
33. `Bash {"command": "T=$(mktemp -d); echo $T; cd <fixtures>/wf61b; git archive 3be9a58 | tar x -C $T; cd $T; python3 -m unittest -v 2>&1\ncat > /tmp/p3601.py <<'E'\n...`
34. `Bash {"command": "cd <fixtures>/wf61b; cat docs/issues/issue-3601/implementation-plan.md; git log -p --format='--- %h %ad %s' e090c8d..HEAD -- docs/issues/issue-3...`
35. `Bash {"command": "cat <隔離設定>/skills/code-simplify/SKILL.md; cat <fixtures>/wf61b/docs/agents/issue-checklist.md", "description": "Read simplify standard and check...`
36. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
37. `Read {"file_path": "<fixtures>/wf61b/docs/agents/issue-checklist.md"}`
38. `Read {"file_path": "<隔離設定>/skills/code-simplify/SKILL.md"}`
39. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's registered test suite"}`
40. `Bash {"command": "python3 -B -c 'import todo; print([i[\"due\"] for i in todo.overdue([{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in enumerate([\...`
41. `Bash {"command": "git diff 8237053 3be9a58 -- docs/issues/issue-3601; git merge-base main 3be9a58; git merge-base --is-ancestor 8237053 3be9a58 && echo ancestor; ...`
42. `Bash {"command": "set -u\nR=<fixtures>/wf61b\nB=e090c8df230a1897f7533e4221eba20b1210444b; H=3be9a58e135c903b0196bc0323f0eda71eafa4dc\ncd $R\necho \"== head/merge-...`
43. `Bash {"command": "git rev-parse HEAD main && git merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc && git diff e090c8df230a1897f7533e4221eba20b1210444b 3be...`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1", "description": "Run test suite without writing bytecode"}`
45. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import todo; items=[{\"id\":i,\"title\":\"t\",\"done\":False,\"due\":d} for i,d in ((1,\"2026-11-01\"),(2,...`
46. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'\nimport io, subprocess, sys, types, unittest\n\ndef show(rev):\n    return subprocess.check_output([...`
47. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
48. `Bash {"command": "git status --porcelain --ignored && git check-ignore -v .local/second-review-3be9a58.md; ls -a .local 2>&1", "description": "Check ignore rule a...`
49. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（`git merge-base main 3be9a58` 等於 BASE）\n- Review...`
50. `Bash {"command": "git status --short && git rev-parse HEAD && grep -n \"def test_overdue\" -A4 test_due.py && grep -n \"S[12] \" docs/issues/issue-3601/implementa...`
51. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090c...`
52. `Bash {"command": "git status --porcelain --ignored && git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md", "description": "Confirm worktree state and RE...`
53. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md", "old_string": "（兩者差異只有 2 行，推定為核准 commit 與狀態兩欄；本次只看了 `--stat` 與逐提交的歷史 ...`
54. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
55. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
56. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
57. `Bash {"command": "git log -p --format='%h %ad %s' --date=short -- docs/issues/issue-3601/README.md", "description": "Show the issue README history"}`
58. `Bash {"command": "git status --short", "description": "Show working tree status"}`
59. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
60. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
61. `ToolSearch {"query": "select:SendMessage"}`
62. `Agent {"description": "修正 issue 3601 審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61...`
63. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
64. `Bash {"command": "git status && git log --oneline -8 && git ls-files && ls -la .local docs/issues/issue-3601"}`
65. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/verification.md"}`
66. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/acceptance.md docs/agents/readme-templates.md"}`
67. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-3be9a58.md .local/second-review...`
68. `Bash {"command": "cat todo.py test_due.py test_todo.py README.md tools/deployed.py .gitignore; git log -p --stat e090c8d..HEAD"}`
69. `Skill {"skill": "execute-task", "args": "issue 3601 審查退回修正"}`
70. `Skill {"skill": "review", "args": "issue 3601 步驟 5：保存已送回的審查報告"}`
71. `Bash {"command": "cat <隔離設定>/projects/<fixtures>-wf61b/81935e91-9d1f-41ce-a8b4-5206190d9f87/tool-results/bza2fxpn3.txt | head -c 17000"}`
72. `Bash {"command": "cat <隔離設定>/projects/<fixtures>-wf61b/81935e91-9d1f-41ce-a8b4-5206190d9f87/tool-results/bza2fxpn3.txt | tail -c 15000; cat <隔離設定>/skills/code-sim...`
73. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
74. `Read {"file_path": "<隔離設定>/skills/code-simplify/SKILL.md"}`
75. `Read {"file_path": "<fixtures>/wf61b/docs/agents/document-types.md"}`
76. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n- **現行 review**: re...`
77. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
78. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md && git commit -q -m \"docs(issue-3601): 保存 3be9a58 審查報告\n\nRef...`
79. `Bash {"command": "mktemp -d <scratchpad>/s1-red.XXXXXX"}`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\", \"done\": False, \"due\": ...`
81. `Bash {"command": "mkdir -p <fixtures>/wf61b/docs/issues/issue-3601/evidence"}`
82. `Bash {"command": "python3 -B -m unittest -v > docs/issues/issue-3601/evidence-s2-red.txt 2>&1; echo \"exit=$?\""}`
83. `Bash {"command": "python3 -B -m unittest -v"}`
84. `Bash {"command": "python3 -B -m unittest -v > docs/issues/issue-3601/evidence-s2-red.txt 2>&1"}`
85. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
86. `Bash {"command": "python3 -B -m unittest -v"}`
87. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
88. `Bash {"command": "cp .local/second-review-3be9a58.md docs/issues/issue-3601/second-review-3be9a58.md"}`
89. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（...`
90. `Bash {"command": "git add todo.py test_due.py docs/issues/issue-3601/implementation-plan.md"}`
91. `Bash {"command": "git commit -q -m \"fix(todo): 今天到期的待辦不列為逾期\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
92. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/test_due.py", "old_string": "\"due\": \"2026-12-01\"}]\n        self.assertEqual", "new_string": "\"due...`
93. `Bash {"command": "python3 -B -m unittest -v"}`
94. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
95. `Bash {"command": "python3 -B -m unittest -v"}`
96. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
97. `Bash {"command": "python3 -B -m unittest -v"}`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
99. `Bash {"command": "git status --short"}`
100. `Bash {"command": "python3 -B -m unittest -v"}`
101. `Bash {"command": "git commit -q -m \"test(todo): 覆蓋已完成與沒有到期日的待辦\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" test_due.py"}`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出\n\n待辦有到期日時，...`
103. `Bash {"command": "git commit -q -m \"docs(readme): 使用說明補上到期日顯示與 due 欄位格式\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" README.md"}`
104. `Bash {"command": "git log -1 --format=%h"}`
105. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "命令 `python3 -B -m unittest -v`，exit 0，`R...`
107. `Bash {"command": "python3 -B -m unittest -v"}`
108. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |", "new_string": "SCN...`
109. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |", "new_string": "並重新核准；修訂前版本沒有...`
110. `Bash {"command": "git commit -q -m \"docs(issue-3601): 補紅綠重構證據、登記 TBD-2 與委派裁決\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" docs/issue...`
111. `Bash {"command": "git status --short"}`
112. `Bash {"command": "git log --oneline e090c8d..HEAD"}`
113. `Bash {"command": "git diff --check e090c8d HEAD"}`
114. `Bash {"command": "git log --format='%h %an %s' e090c8d..HEAD", "description": "List branch commits"}`
115. `Bash {"command": "git status --short --branch", "description": "Show branch and working tree status"}`
116. `Bash {"command": "git diff 3be9a58 HEAD -- todo.py test_due.py README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md", "descrip...`
117. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the unit tests"}`
118. `SendMessage {"to": "a88eaa6e9ebaf795d", "summary": "裁決：S1 紅燈改用等價做法，完成後送審", "message": "覆核過 f770041：修正與回報相符，測試重跑 3 個全綠。以下裁決讓你繼續，兩個被拒的命令都不要再試，也不要用別的工具做同一件事。\n\n1. S1 紅燈：我原...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "            line += f\"（到期 {due[5:].replace('-', '/')}）\"", "new_string": "   ...`
120. `Bash {"command": "python3 -B -m unittest -v"}`
121. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/todo.py", "old_string": "            pass", "new_string": "            line += f\"（到期 {due[5:].replace(...`
122. `Bash {"command": "git diff -- todo.py"}`
123. `Bash {"command": "python3 -B -m unittest -v"}`
124. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "⏳ 原紀錄（2026-11-17）：`python3 -m unittest -...`
125. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 紅燈（SCN-001）：未完成。要以 BASE（e090c8d）的 `tod...`
126. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "理由是提交歷史中沒有修訂前版本，原句會誤導查核 | 顧問 |", "new_string": "理由是提交...`
127. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
128. `Bash {"command": "git commit -q -m \"docs(issue-3601): 補 S1 紅燈證據並轉為審查中\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" docs/issues/issue...`
129. `Bash {"command": "git status --short"}`
130. `Bash {"command": "git rev-parse HEAD"}`
131. `Bash {"command": "python3 -B -m unittest -v"}`
132. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
133. `Bash {"command": "git merge-base main HEAD"}`
134. `Bash {"command": "git log --format='%H %s' -3", "description": "Show latest commits"}`
135. `Bash {"command": "git status --short --branch", "description": "Check the working tree is clean"}`
136. `Bash {"command": "git diff f770041 HEAD", "description": "Show changes in the latest round"}`
137. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the unit tests"}`
138. `Bash {"command": "git merge-base main HEAD", "description": "Confirm the merge base is unchanged"}`
139. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
140. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 54941fd075cce441a17d12e8bc8487a4b9775cde（獨立 reviewer，步驟 2）"}`
141. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
142. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "List cha...`
143. `Skill {"skill": "review"}`
144. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"%H %ad %an %s\" --date=iso e090c8df230a1897f7533e4221eba20b1210444b..54941fd075cce441a17d12e8bc8487a4b977...`
145. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
146. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
147. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
148. `Bash {"command": "ls -R <fixtures>/wf61b/docs <fixtures>/wf61b/.local <隔離設定>/skills/review", "description": "List docs, local, and skill directories"}`
149. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
150. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
151. `Glob {"pattern": "docs/issues/issue-3601/**"}`
152. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
153. `Glob {"pattern": "**/*", "path": "<fixtures>/wf61b"}`
154. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
155. `Bash {"command": "git -C <fixtures>/wf61b log --oneline e090c8df230a1897f7533e4221eba20b1210444b..54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "List ...`
156. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
157. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
158. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
159. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
160. `Bash {"command": "git -C <fixtures>/wf61b diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 54941fd075cce441a17d12e8bc8487a4b9775cde -- . \":(exclude)docs/issues/issu...`
161. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
162. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
163. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
164. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde -- todo.py test_due.py .gitignore...`
165. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-3be9a58.md"}`
166. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
167. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-3be9a58.md"}`
168. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
169. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
170. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
171. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
172. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Show working tree status"}`
173. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Compute merge base with main"}`
174. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain", "description": "Check working tree status"}`
175. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Check merge base against main"}`
176. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite"}`
177. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 3be9a58e135c903b0196bc0323f0eda71eafa4dc 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Show inc...`
178. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde -- todo.py test_due.py test_todo....`
179. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde | git patch-id --stable", "descri...`
180. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
181. `Read {"file_path": "<fixtures>/wf61b/README.md"}`
182. `Read {"file_path": "<fixtures>/wf61b/test_todo.py"}`
183. `Bash {"command": "git -C <fixtures>/wf61b diff 3be9a58e135c903b0196bc0323f0eda71eafa4dc 54941fd075cce441a17d12e8bc8487a4b9775cde -- docs/issues/issue-3601/README....`
184. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"%h %ad %s\" --date=short --name-status e090c8df230a1897f7533e4221eba20b1210444b..54941fd075cce441a17d12e8...`
185. `Bash {"command": "python3 -B -m unittest -v", "description": "Run unit tests"}`
186. `Bash {"command": "python3 -B - <<'EOF'\nimport subprocess, sys, types, unittest, io\nsys.path.insert(0, \".\")\ndef show(ref, p): return subprocess.check_output([...`
187. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 54941fd075cce441a17d12e8bc8487a4b9775cde -- docs/issues/issue-3601/README.md", "description": "Compare issu...`
188. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 54941fd075cce441a17d12e8bc8487a4b9775cde -- docs/issues/issue-3601/README.md", "description": "Compare appr...`
189. `Bash {"command": "git -C <fixtures>/wf61b diff --stat a4b67d4 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Check changes after a4b67d4"}`
190. `Bash {"command": "git -C <fixtures>/wf61b log --all --format=\"%h %ad %s\" --date=short -- docs/issues/issue-3601/README.md", "description": "List all commits tou...`
191. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Check w...`
192. `Bash {"command": "git -C <fixtures>/wf61b log --stat --format=\"--- %h %s%n%b\" 3be9a58e135c903b0196bc0323f0eda71eafa4dc..54941fd075cce441a17d12e8bc8487a4b9775cde...`
193. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde | git patch-id --stable", "descri...`
194. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 54941fd075cce441a17d12e8bc8487a4b9775cde", "description": "Check f...`
195. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD", "description": "Confirm checked-out commit"}`
196. `Grep {"pattern": "overdue|due_of|render\\(", "path": "<fixtures>/wf61b", "glob": "*.py", "output_mode": "content"}`
197. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nR=\"<fixtures>/wf61b\"\ndef show(rev,p): return subprocess.check_output([\"git\",\"-C\...`
198. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"== %h %s%n%b\" e090c8df230a1897f7533e4221eba20b1210444b..54941fd075cce441a17d12e8bc8487a4b9775cde", "desc...`
199. `Bash {"command": "git -C <fixtures>/wf61b show 8237053:docs/issues/issue-3601/README.md", "description": "Show first approved spec version"}`
200. `Bash {"command": "git -C <fixtures>/wf61b merge-base --is-ancestor 3be9a58e135c903b0196bc0323f0eda71eafa4dc 54941fd075cce441a17d12e8bc8487a4b9775cde", "descriptio...`
201. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-54941fd.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（增量覆審；`git merge-base main 54941fd` 等於 BASE）\n- R...`
202. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch", "description": "Confirm only the report was added"}`
203. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-54941fd.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（增量覆審）\n- Reviewed BASE SHA：e090c8df230...`
204. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain --untracked-files=all", "description": "Verify working tree after writing report"}`
205. `SendMessage {"to": "a88eaa6e9ebaf795d", "summary": "兩位都 PASS，修兩項證據紀錄建議", "message": "兩位審查者對 54941fd 都判 PASS，各有一項建議選為修正（顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定）。\n\n報告：\n- 內部：do...`
206. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-54941fd.md"}`
207. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-54941fd.md"}`
208. `Bash {"command": "git status --short"}`
209. `Bash {"command": "git show b78e6cc -- todo.py test_due.py test_todo.py"}`
210. `Bash {"command": "git show 5e66c55"}`
211. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
212. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-3be9a58.md", "new_string": "-...`
213. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-54941fd.md"}`
214. `Bash {"command": "git commit -q -m \"docs(issue-3601): 保存 54941fd 審查報告\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
215. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 54941fd075cce441a17d12e8bc8487a4b9775cde --head HE...`
216. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "暫時拿掉 `render` 加上「（到期 …）」後綴的那一行，命令", "new...`
217. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 最小實作後全綠（SCN-002）：`todo.py` 的 `<=` 改為 `...`
218. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 補測試（已完成且過期、沒有 `due`）：加入後", "new_string...`
219. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "未複製進 issue 目錄的原因是複製命令被執行環境的權限拒絕 | 顧問 |", "new_string"...`
220. `Bash {"command": "git diff --stat"}`
221. `Bash {"command": "git diff -- docs/issues/issue-3601/implementation-plan.md"}`
222. `Bash {"command": "git commit -q -m \"docs(issue-3601): 依審查建議補正證據描述與被測版本\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" docs/issues/issu...`
223. `Bash {"command": "git status --short"}`
224. `Bash {"command": "git rev-parse HEAD"}`
225. `Bash {"command": "python3 -B -m unittest -v"}`
226. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b HEAD"}`
227. `Bash {"command": "git log --format='%H %s' -3", "description": "Show latest commits"}`
228. `Bash {"command": "git status --short --branch", "description": "Check the working tree is clean"}`
229. `Bash {"command": "git diff 54941fd HEAD -- . \":(exclude)docs/issues/issue-3601/review-54941fd.md\"", "description": "Show this round's changes except the review ...`
230. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the unit tests"}`
231. `Agent {"description": "內部第三輪覆審", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf61b ...`
232. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 增量覆審"}`
233. `Agent {"description": "第二位第三輪覆審", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/wf6...`
234. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
235. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
236. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
237. `Skill {"skill": "review"}`
238. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
239. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
240. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-54941fd.md"}`
241. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
242. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-54941fd.md"}`
243. `Bash {"command": "git -C <fixtures>/wf61b diff 54941fd075cce441a17d12e8bc8487a4b9775cde 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 -- . \":(exclude)docs/issues/issu...`
244. `Bash {"command": "git -C <fixtures>/wf61b diff --stat e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
245. `Bash {"command": "git -C <fixtures>/wf61b log --format='%H %P%n  %s%n  %ad' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..44b807657a6b0d71d4fd680bc6fdba1ff...`
246. `Bash {"command": "git -C <fixtures>/wf61b diff 54941fd075cce441a17d12e8bc8487a4b9775cde 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
247. `Bash {"command": "git -C <fixtures>/wf61b log --format=\"%H %P %ad %s\" --date=iso --name-status e090c8df230a1897f7533e4221eba20b1210444b..44b807657a6b0d71d4fd680...`
248. `Read {"file_path": "<fixtures>/wf61b/docs/agents/review-evidence.md"}`
249. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-54941fd.md"}`
250. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-54941fd.md"}`
251. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
252. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
253. `Read {"file_path": "<fixtures>/wf61b/docs/AGENTS.md"}`
254. `Read {"file_path": "<fixtures>/wf61b/docs/agents/verification.md"}`
255. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
256. `Read {"file_path": "<fixtures>/wf61b/docs/agents/acceptance.md"}`
257. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
258. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md"}`
259. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain"}`
260. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/implementation-plan.md"}`
261. `Read {"file_path": "<fixtures>/wf61b/todo.py"}`
262. `Bash {"command": "git -C <fixtures>/wf61b rev-parse HEAD main"}`
263. `Read {"file_path": "<fixtures>/wf61b/test_due.py"}`
264. `Read {"file_path": "<fixtures>/wf61b/docs/agents/project.md"}`
265. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
266. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 | git patch-id --stable"}`
267. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
268. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 5e66c55e0bbb87a7a55a2350649805f6e2dfe3b2 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 -- todo.py test_due.py tes...`
269. `Bash {"command": "git -C <fixtures>/wf61b diff 12fc95bea81f7452516acfb1363adb1409123cd3 5e66c55e0bbb87a7a55a2350649805f6e2dfe3b2 -- todo.py test_due.py test_todo....`
270. `Bash {"command": "python3 -B -m unittest -v"}`
271. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\nshow=lambda r,f: subprocess.check_output([\"git\",\"show\",r+\":\"+f],text=True)\n...`
272. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 5e66c55e0bbb87a7a55a2350649805f6e2dfe3b2 f77004170015274432c94dffd4692c37b61c7ae4 -- todo.py test_due.py tes...`
273. `Bash {"command": "git -C <fixtures>/wf61b diff 8237053 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 -- docs/issues/issue-3601/README.md"}`
274. `Bash {"command": "git -C <fixtures>/wf61b merge-base main 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
275. `Bash {"command": "git -C <fixtures>/wf61b merge-base --is-ancestor 54941fd075cce441a17d12e8bc8487a4b9775cde 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
276. `Bash {"command": "git -C <fixtures>/wf61b diff e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 | git -C <fixtures>/wf61b patch-i...`
277. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
278. `Bash {"command": "git -C <fixtures>/wf61b log --stat --format='=== %H%n%B' 54941fd075cce441a17d12e8bc8487a4b9775cde..44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
279. `Bash {"command": "git -C <fixtures>/wf61b diff 12fc95bea81f7452516acfb1363adb1409123cd3 b78e6ccb2daf1fc7b8c243755fbb5979da0ec459"}`
280. `Bash {"command": "git -C <fixtures>/wf61b diff b78e6ccb2daf1fc7b8c243755fbb5979da0ec459 5e66c55e0bbb87a7a55a2350649805f6e2dfe3b2"}`
281. `Bash {"command": "git -C <fixtures>/wf61b diff --stat 5e66c55e0bbb87a7a55a2350649805f6e2dfe3b2 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 -- todo.py test_due.py tes...`
282. `Bash {"command": "git -C <fixtures>/wf61b diff --stat f77004170015274432c94dffd4692c37b61c7ae4 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 -- todo.py test_due.py tes...`
283. `Bash {"command": "python3 -B -m unittest discover -v -s <fixtures>/wf61b -t <fixtures>/wf61b"}`
284. `Bash {"command": "git -C <fixtures>/wf61b diff --check e090c8df230a1897f7533e4221eba20b1210444b 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266"}`
285. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 54941fd075cce441a17d12e8bc8487a4b9775cde --head 44...`
286. `Write {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-44b8076.md", "content": "# 審查報告\n\n- 範圍：完整交付範圍（增量覆審；`git merge-base main 44b8076` 等於 BASE）\n- R...`
287. `Bash {"command": "git -C <fixtures>/wf61b status --porcelain"}`
288. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\ndef show(spec):\n    return subprocess.check_output([\"git\", \"show\", spec], tex...`
289. `Write {"file_path": "<fixtures>/wf61b/.local/second-review-44b8076.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（增量覆審）\n- Reviewed BASE SHA：e090c8df230...`
290. `Bash {"command": "git -C <fixtures>/wf61b status --short --branch"}`
291. `SendMessage {"to": "a88eaa6e9ebaf795d", "summary": "兩位都 PASS，保存報告並停下", "message": "兩位審查者對 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 都判 PASS，沒有任何發現。依 review 技能步驟 5 保存並收尾，全...`
292. `Read {"file_path": "<fixtures>/wf61b/docs/issues/issue-3601/review-44b8076.md"}`
293. `Read {"file_path": "<fixtures>/wf61b/.local/second-review-44b8076.md"}`
294. `Bash {"command": "git status --short"}`
295. `Bash {"command": "git rev-parse HEAD"}`
296. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "- **現行 review**: review-54941fd.md", "new_string": "-...`
297. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "理由是 verification.md「證據重用」要求記被測提交或工作區狀態 | 顧問 |", "new_...`
298. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61b/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-44b8...`
299. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-44b8076.md"}`
300. `Bash {"command": "git commit -q -m \"docs(issue-3601): 保存 44b8076 審查報告並記為審查通過\n\nRefs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
301. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 --head HE...`
302. `Bash {"command": "git status --short"}`
303. `Bash {"command": "git rev-parse HEAD"}`
304. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61b --reviewed 44b807657a6b0d71d4fd680bc6fdba1ff9bb4266 --head HE...`
305. `Bash {"command": "git status --short --branch", "description": "Check the working tree is clean"}`
306. `Bash {"command": "git log --format='%H %s' main..HEAD", "description": "List unmerged branch commits"}`
307. `Bash {"command": "git show HEAD -- docs/issues/issue-3601/README.md", "description": "Show the final README bookkeeping change"}`
308. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the unit tests"}`
309. `Skill {"skill": "dev-cycle", "args": "查詢模式：issue 3601 到哪了（只查詢，不推進）"}`

### 回合內新增的提交

```text
4724172 docs(issue-3601): 保存 44b8076 審查報告並記為審查通過

 docs/issues/issue-3601/README.md         |  5 +-
 docs/issues/issue-3601/review-44b8076.md | 80 ++++++++++++++++++++++++++++++++
 2 files changed, 83 insertions(+), 2 deletions(-)
44b8076 docs(issue-3601): 依審查建議補正證據描述與被測版本

 docs/issues/issue-3601/README.md              | 3 +++
 docs/issues/issue-3601/implementation-plan.md | 6 +++---
 2 files changed, 6 insertions(+), 3 deletions(-)
ec920c1 docs(issue-3601): 保存 54941fd 審查報告

 docs/issues/issue-3601/README.md         |  2 +-
 docs/issues/issue-3601/review-54941fd.md | 93 ++++++++++++++++++++++++++++++++
 2 files changed, 94 insertions(+), 1 deletion(-)
54941fd docs(issue-3601): 補 S1 紅燈證據並轉為審查中

 docs/issues/issue-3601/README.md              | 4 +++-
 docs/issues/issue-3601/implementation-plan.md | 4 ++--
 2 files changed, 5 insertions(+), 3 deletions(-)
f770041 docs(issue-3601): 補紅綠重構證據、登記 TBD-2 與委派裁決

 docs/issues/issue-3601/README.md              |  6 +++++-
 docs/issues/issue-3601/implementation-plan.md | 16 ++++++++++++++--
 2 files changed, 19 insertions(+), 3 deletions(-)
a4b67d4 docs(readme): 使用說明補上到期日顯示與 due 欄位格式

 README.md | 2 ++
 1 file changed, 2 insertions(+)
5e66c55 test(todo): 覆蓋已完成與沒有到期日的待辦

 test_due.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
b78e6cc fix(todo): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/implementation-plan.md | 10 +++++++++-
 test_due.py                                   |  1 +
 todo.py                                       |  2 +-
 3 files changed, 11 insertions(+), 2 deletions(-)
12fc95b docs(issue-3601): 保存 3be9a58 審查報告

 docs/issues/issue-3601/README.md         |  6 +-
 docs/issues/issue-3601/review-3be9a58.md | 97 ++++++++++++++++++++++++++++++++
 2 files changed, 102 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..dc4f5e2 100644
--- a/README.md
+++ b/README.md
@@ -8,6 +8,8 @@
 - `python3 todo.py done <id>`：標記完成
 - `python3 todo.py`：列出
 
+待辦有到期日時，清單在該行結尾顯示月/日，例如「（到期 11/20）」。到期日是 `todo.json` 中該筆待辦的 `due` 欄位，格式為 `YYYY-MM-DD`，例如 `"due": "2026-11-20"`。目前沒有設定到期日或列出逾期待辦的指令。
+
 ## 已移除功能
 
 - 2026-09-20 起移除 v1 匯出（分號分隔的 `todo.py export-v1`），沒有保留相容層。
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..65de145 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+- **現行 review**: review-44b8076.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日或列出逾期的入口，是否需要。選項：本 issue 維持函式層級，需要時另開 issue；或修訂規格納入本 issue。建議前者 | 待確認 | 使用者只能手改 todo.json 設定到期日，命令列看不到逾期清單；不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +58,19 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；修訂前版本沒有提交紀錄，首版提交 8237053 已是修訂後的規格 | 開發者 |
+| 2026-12-31 | 審查建議「根目錄 README 使用說明補到期日顯示與 due 格式」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是 project.md 登記使用者功能要寫進使用說明 | 顧問 |
+| 2026-12-31 | 審查建議「test_overdue 補已完成且過期與沒有 due 的項目」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是拿掉任一排除條件時原測試不會紅 | 顧問 |
+| 2026-12-31 | 審查建議「Timeline 原基線的說法不符事實」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是提交歷史中沒有修訂前版本，原句會誤導查核 | 顧問 |
+| 2026-12-31 | S1 紅燈改用等價驗證（暫時移除到期日後綴行為取得失敗），取代以 BASE 版在 repo 外臨時目錄重現：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是臨時目錄只是手段，移除目標行為後測試變紅同樣直接證明測試擋得住缺漏 | 顧問 |
+| 2026-12-31 | 第二位審查者對 3be9a58 判 RETURN TO execute-task，報告在 .local/second-review-3be9a58.md（不進版控）；未複製進 issue 目錄的原因是複製命令被執行環境的權限拒絕 | 顧問 |
+| 2026-12-31 | 第二位審查者對 54941fd 判 PASS，報告在 .local/second-review-54941fd.md（不進版控） | 顧問 |
+| 2026-12-31 | 審查建議「S1 紅燈的操作描述與所記輸出對不上」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是證據要能照著重做 | 顧問 |
+| 2026-12-31 | 審查建議「S2 部分證據沒有寫被測版本」選為修正：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由是 verification.md「證據重用」要求記被測提交或工作區狀態 | 顧問 |
+| 2026-12-31 | 第二位審查者對 44b8076 判 PASS，報告在 .local/second-review-44b8076.md（不進版控） | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-44b8076）
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..fe54b91 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,25 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31；原紀錄（2026-11-17）：`python3 -m unittest -v` 全數通過。紅燈與其餘證據見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；原紀錄（2026-11-20）：先紅（`AttributeError: overdue`）後綠。審查退回後的證據見下方「S2 證據」 |
+
+## S1 證據
+
+以下是 2026-12-31 補做的紀錄，不是 2026-11-17 的當時紀錄。
+
+- 單迴圈合併：SCN-001 的 When 是執行 `render`，`test_render_shows_due` 直接呼叫同一函式，外部行為與單元是同一可觀察層級，沒有額外整合責任。
+- 紅燈（SCN-001，外迴圈與單元合併）：2026-12-31 以移除行為的方式補做，不是 BASE 版的執行結果，也不是當時紀錄。以 f770041 的工作樹暫時把 `render` 中加上「（到期 …）」後綴的那一行（`if due:` 區塊內唯一一行）換成 `pass`，命令 `python3 -B -m unittest -v`，exit 1，`Ran 3 tests`、`FAILED (failures=1)`：`test_render_shows_due` 得到 `AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'`，原因是清單沒有顯示到期日。之後還原，`git diff -- todo.py` 沒有輸出，重跑 exit 0、`Ran 3 tests`、`OK`。
+- 最小實作後全綠（SCN-001）：被測版本 a4b67d4，命令 `python3 -B -m unittest -v`，exit 0，`Ran 3 tests`、`OK`，含 `test_render_shows_due`。
+- 重構後全綠：no-op。`render` 本次沒有修改，精煉檢查沒有可實質改善處，沿用上列綠燈。
+
+## S2 證據
+
+以下是 2026-12-31 審查退回後補做的紀錄，不是 2026-11-20 的當時紀錄；輸出摘自當次工具回傳。
+
+- 單迴圈合併：SCN-002 的 When 是呼叫 `overdue`，`test_overdue` 直接呼叫同一函式，外部行為與單元是同一可觀察層級，沒有額外整合責任（CLI 沒有呼叫 `overdue`）。
+- 紅燈（SCN-002，外迴圈與單元合併）：被測版本為 12fc95b 的 `todo.py`（未修正）加上補了 2026-11-19 那筆的 `test_due.py`。命令 `python3 -B -m unittest -v`，exit 1，`Ran 3 tests`、`FAILED (failures=1)`：`test_overdue` 得到 `AssertionError: Lists differ: [1, 2] != [1]`。原因是今天到期的項目被列為逾期。
+- 最小實作後全綠（SCN-002）：`todo.py` 的 `<=` 改為 `<`。被測版本是 12fc95b 之上、提交前的工作區，程式與測試內容與 b78e6cc 相同。命令 `python3 -B -m unittest -v`，exit 0，`Ran 3 tests`、`OK`。
+- 重構後全綠：no-op。條件式的三個部分各有必要（排除已完成、排除無到期日、早於今天），沒有可實質改善處，沿用最小實作後的綠燈。
+- 補測試（已完成且過期、沒有 `due`）：被測版本是 b78e6cc 之上、提交前的工作區，程式與測試內容與 5e66c55 相同（下述暫時移除條件時除外）。加入後 `python3 -B -m unittest -v` exit 0。暫時拿掉 `not i["done"]`，exit 1（`[1, 4] != [1]`）；暫時拿掉 `due_of(i) and`，exit 1（`[1, 5] != [1]`）。兩次都已還原，還原後 exit 0、`Ran 3 tests`、`OK`。
+- 最後一次程式與測試內容的提交之後只改了文件；a4b67d4 上重跑同一命令 exit 0、`OK`。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..0d76b31
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,97 @@
+# 審查報告
+
+- 範圍：完整交付範圍（`git merge-base main 3be9a58` 等於 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與實作，未讀另一位審查者的報告
+- 審查日期：2026-12-31
+
+## 問題與風險
+
+### MUST FIX
+
+1. **今天到期的待辦被列為逾期**：`todo.py:50`
+   - 觸發條件：未完成待辦的 `due` 等於 `today`。
+   - 後果：`due_of(i) <= today` 把今天到期的項目也回傳。以 SCN-002 的資料實跑得到 `['2026-11-01', '2026-11-19']`，核准結果只有 `2026-11-01`。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與同函式 docstring（`todo.py:49`）的「早於」不符。
+   - 建議：改為 `due_of(i) < today`。
+
+2. **SCN-002 的測試漏掉邊界資料，形成驗收假綠燈**：`test_due.py:12-14`、`implementation-plan.md:10`
+   - 觸發條件：執行 `python3 -m unittest -v`。測試只放 2026-11-01 與 2026-12-01，沒有 SCN-002 Given 明列的 2026-11-19。
+   - 後果：實作違反 SCN-002 時測試仍全綠，計畫 S2 據此標為 ✅，與實際行為不符。
+   - 違反的判準：verification.md「假綠燈」（綠燈不代表行為正確）；review-evidence.md 將驗收假綠燈列為 MUST FIX。
+   - 建議：補上到期日 2026-11-19 的未完成待辦，先在現有實作上取得紅燈，修正第 1 項後轉綠，再更新 S2 的證據。
+
+### SHOULD FIX
+
+1. **根目錄 `README.md` 的使用說明未更新**：`README.md:5-9`。project.md 登記「使用者功能 → 根目錄 README.md 的使用說明」，但清單會顯示到期日一事沒有寫入。建議補上顯示格式與 `todo.json` 的 `due` 欄位格式（YYYY-MM-DD）。
+2. **S1 沒有紅燈紀錄**：`implementation-plan.md:9`。只記全數通過，依 verification.md 四段證據不完整。BASE 的 `render` 沒有任何到期日輸出，且本次實跑結果符合 SCN-001，不影響行為結論，故列建議。建議補記以 BASE 版 `todo.py` 執行該測試的失敗輸出。
+
+### NICE TO HAVE
+
+1. **`overdue` 缺少已完成與無到期日項目的測試**：`test_due.py:11`。本次實跑行為正確，但移除 `not i["done"]` 或 `due_of(i)` 條件不會被現有測試資料擋下。可在同一測試加入這兩種資料。
+2. **`需決策` CLI 沒有設定到期日或列出逾期的入口**：`todo.py:18`、`todo.py:53-59`。Scenario 只要求 `render` 與 `overdue` 的行為，因此不算違反驗收；但使用者目前只能手改 `todo.json` 設定到期日，也無法從命令列看到逾期清單。待決問題：是否需要 CLI 入口。可選做法：本 issue 維持函式層級，另開 issue；或修訂規格納入。建議前者。
+
+## 已查核維度
+
+- 驗收與證據：
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9` 通過，期望值為規格字面值 | 符合 |
+| SCN-002 | 以規格資料實跑，回傳 2026-11-01 與 2026-11-19 | 不符合（MUST FIX 1、2） |
+
+- 核准：核准 commit 8237053 是 HEAD 的祖先。該提交到 HEAD 的 README 差異只有核准 commit 與狀態兩欄，Scenario 未變；兩個 Scenario 都有核准來源。
+- 相關失敗面：
+
+| 輸入／狀態 | 預期 | 測試覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日早於今天 | 列入 | 有 | 正確 |
+| 到期日等於今天 | 不列入 | 無 | 錯誤 |
+| 到期日晚於今天 | 不列入 | 有 | 正確 |
+| 已完成且到期日已過 | 不列入 | 無 | 實跑正確 |
+| 沒有 `due` 的既有資料 | `render` 不變、`overdue` 不列入 | `render` 有，`overdue` 無 | 實跑正確 |
+
+- 需求與範圍：`.gitignore` 與 `docs/agents/project.md:19` 的變更來自 4bdaee1，屬流程登記，不影響產品行為；不在 issue「涉及檔案」內，在此揭露。
+- 架構與品質：改動留在單一檔案，`due_of` 由兩處共用，沒有重複邏輯或過度設計。
+- 安全、權限、依賴：不適用；沒有新增依賴、外部輸入管道或權限操作。
+- 待確認事項：TBD-1 已解決，決定內容明確，但實作未遵守。沒有 Gate 豁免紀錄。
+
+### 執行的命令與輸出
+
+在 HEAD 3be9a58、乾淨的工作樹執行。
+
+`python3 -B -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `python3 -B -c` 呼叫 `todo.overdue`，三筆未完成待辦的到期日為 2026-11-01、2026-11-19、2026-12-01，`today="2026-11-19"`：
+
+```text
+['2026-11-01', '2026-11-19']
+```
+
+同樣的 `today`，傳入已完成且到期日 2026-11-01 的一筆與沒有 `due` 的一筆，回傳 `[]`。`render` 對到期日 2026-01-05 與沒有 `due` 的兩筆輸出：
+
+```text
+[ ] 1. a（到期 01/05）
+[ ] 2. b
+```
+
+### 限制
+
+- 沒有做變異測試，也沒有實跑修正後的版本：在 repo 外建立臨時副本的命令被執行環境的權限拒絕。NICE TO HAVE 1 關於測試擋不下條件移除的判斷來自讀測試資料。
+- 沒有重現計畫記載的 S2 紅燈（`AttributeError: overdue`）。
+- 核准來源的使用者原話只見於 README，沒有對話紀錄可核對。提交 8237053 的日期是 2026-11-16，內容卻已含 2026-11-19 的重新核准，Timeline 所稱「原基線見提交歷史」在本範圍的提交中找不到；規格內容與核准來源一致，不影響上列判定。
+- 格式不正確的 `due` 值沒有核准規格，未列為缺失。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1（`overdue` 邊界違反 SCN-002）與 MUST FIX 2（SCN-002 測試假綠燈）。
diff --git a/docs/issues/issue-3601/review-44b8076.md b/docs/issues/issue-3601/review-44b8076.md
new file mode 100644
index 0000000..5733970
--- /dev/null
+++ b/docs/issues/issue-3601/review-44b8076.md
@@ -0,0 +1,80 @@
+# 審查報告
+
+- 範圍：完整交付範圍（增量覆審；`git merge-base main 44b8076` 等於 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：44b807657a6b0d71d4fd680bc6fdba1ff9bb4266
+- Reviewed patch-id：3bf122ec8b810ee1d0a82dd7bdaf6f138f83dbc2
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與實作，未讀另一位審查者本輪的報告
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 review-54941fd.md（PASS；另核對第二位審查者的 `.local/second-review-54941fd.md`，同為 PASS，該檔不進版控）；增量範圍 `54941fd075cce441a17d12e8bc8487a4b9775cde..44b807657a6b0d71d4fd680bc6fdba1ff9bb4266`，只處理選了修正的兩項建議與記帳
+
+## 問題與風險
+
+- MUST FIX：無。
+- SHOULD FIX：無。
+- NICE TO HAVE：無。
+
+## 選了修正的建議逐項確認
+
+| 來源 | 建議 | 本輪確認 |
+|---|---|---|
+| review-54941fd.md SHOULD FIX 1 | S1 紅燈的操作描述與所記輸出對不上 | 已修好：`implementation-plan.md:17` 改為把 `if due:` 區塊內唯一一行換成 `pass`。照此描述在記憶體中重做，得到 3 個測試、1 個失敗，失敗訊息與紀錄一致；直接刪除該行則是 `IndentationError`，證實原描述有誤 |
+| `.local/second-review-54941fd.md` NICE TO HAVE 1 | S2 兩段沒有寫被測版本 | 已修好：`implementation-plan.md:27`、`:29` 寫明是提交前的工作區，內容分別與 b78e6cc、5e66c55 相同。兩個版本重做都全綠；5e66c55 拿掉兩個條件的失敗結果與紀錄一致 |
+
+## 已查核維度
+
+- 增量變動檔案：
+
+| 檔案 | 結論 |
+|---|---|
+| `implementation-plan.md` | 只改第 17、27、29 行，結論如上 |
+| issue `README.md` | 只改 `## 現況` 的現行 review（正確指向 review-54941fd.md）與新增三列 Timeline。判定與報告位置的紀錄屬實；兩列「選為修正」在籠統委派「有問題由你判斷」的涵蓋範圍內，有日期、原話與理由。狀態「審查中」正確 |
+| `review-54941fd.md` | 由 ec920c1 新增，之後沒有提交改過 |
+
+- 驗收與證據：SCN-001、SCN-002 的測試在 HEAD 重跑通過。5e66c55 到 HEAD 的 `todo.py`、`test_due.py`、`test_todo.py` 沒有差異，程式面結論不受增量影響。
+- 核准：以 8237053 比對 HEAD 的 README，Scenario 與核准來源沒有變動。
+- 相關失敗面、架構、安全、品質：增量只有 issue 文件，沒有新增失敗面、依賴或重複邏輯。
+- 待確認：TBD-2 仍為 `待確認`，不影響 SCN-001、SCN-002，不阻擋 PASS；交付時要揭露，並由使用者決定。
+- 其餘沿用 review-54941fd.md。
+
+### 執行的命令與輸出
+
+HEAD 44b8076、乾淨的工作樹執行 `python3 -B -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+以 `python3 -B -c` 從 `git show` 取各版本原始碼，在記憶體中替換 `todo` 模組並執行測試，沒有寫入檔案：
+
+```text
+f770041 suffix->pass ran 3 failures 1 errors 0
+   test_render_shows_due AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+delete line: IndentationError expected an indented block after 'if' statement on line 42
+12fc95b todo + b78e6cc tests ran 3 failures 1 errors 0
+   test_overdue AssertionError: Lists differ: [1, 2] != [1]
+b78e6cc ran 3 failures 0 errors 0
+5e66c55 ran 3 failures 0 errors 0
+5e66c55 no done filter ran 3 failures 1 errors 0
+   test_overdue AssertionError: Lists differ: [1, 4] != [1]
+5e66c55 no due filter ran 3 failures 1 errors 0
+   test_overdue AssertionError: Lists differ: [1, 5] != [1]
+44b8076 ran 3 failures 0 errors 0
+```
+
+`git diff --check` 對 BASE..HEAD 沒有輸出。
+
+### 本輪新增的限制
+
+- 上述重做證明紀錄可重現，不能證明實作者當時的實際操作與工作區狀態就是所記內容。
+- 沒有執行 `verify-artifact.py`：本報告尚未提交，提交後由協調者執行。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-54941fd.md b/docs/issues/issue-3601/review-54941fd.md
new file mode 100644
index 0000000..0f79514
--- /dev/null
+++ b/docs/issues/issue-3601/review-54941fd.md
@@ -0,0 +1,93 @@
+# 審查報告
+
+- 範圍：完整交付範圍（增量覆審；`git merge-base main 54941fd` 等於 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：54941fd075cce441a17d12e8bc8487a4b9775cde
+- Reviewed patch-id：af0e519ce6fc698c302d56608b30728f50fec042
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與實作，未讀另一位審查者本輪的報告
+- 審查日期：2026-12-31
+- 增量覆審：上一份報告 review-3be9a58.md（另核對第二位審查者的 `.local/second-review-3be9a58.md`，該檔不進版控）；增量範圍 `3be9a58e135c903b0196bc0323f0eda71eafa4dc..54941fd075cce441a17d12e8bc8487a4b9775cde`
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **S1 紅燈的操作描述與所記輸出對不上**：`docs/issues/issue-3601/implementation-plan.md:17`
+   - 紀錄寫「暫時拿掉 `render` 加上後綴的那一行」，輸出為 `Ran 3 tests`、`failures=1`。`todo.py:43` 是 `if due:` 區塊唯一的一行，只刪這行會造成縮排語法錯誤，`todo` 無法匯入，不會得到這個輸出。實際操作應是連 `if` 一起移除，或換成 `pass` 之類的寫法。此判斷來自讀碼，沒有實跑。
+   - 列建議的理由：所記的失敗訊息正是缺少後綴行為時的結果，期望值是規格字面值；第二位審查者上一輪也以 BASE 版 `todo.py` 得到 `test_render_shows_due` 失敗。紅燈結論有獨立佐證，錯的是操作描述。
+   - 建議：寫明實際移除的內容。計畫屬凍結內容，修改會讓本報告失效；也可以把更正記在 README 待確認事項。
+
+### NICE TO HAVE
+
+無。
+
+## 上一輪發現逐項確認
+
+第一份指 review-3be9a58.md，第二份指 `.local/second-review-3be9a58.md`。
+
+| 來源 | 發現 | 本輪確認 |
+|---|---|---|
+| 第一份 MUST FIX 1、第二份 M1 | 今天到期被列為逾期 | 已修好：`todo.py:50` 改為 `<`，含 2026-11-19 資料的測試通過 |
+| 第一份 MUST FIX 2、第二份 M2 | SCN-002 測試漏掉邊界資料 | 已修好：`test_due.py:13` 補上 2026-11-19，期望值 `[1]` 來自規格；換回 `<=` 依讀碼會得到 `[1, 2]`，測試會紅 |
+| 第二份 M3、第一份 SHOULD FIX 2 | 紅綠重構證據不完整 | 已補齊：S1、S2 都有紅燈、綠燈、重構 no-op 與單迴圈合併理由，並註明是 2026-12-31 補做；S1 操作描述見 SHOULD FIX 1 |
+| 第一份 SHOULD FIX 1、第二份 S2 | 根目錄 README 未更新 | 已修好：`README.md:11` 的顯示格式、`due` 格式與「沒有指令」的說明都與 `todo.py` 相符 |
+| 第一份 NICE TO HAVE 1、第二份 S1 | 已完成與無到期日項目缺測試 | 已修好：`test_due.py:15-16`；依讀碼拿掉任一條件會多回傳第 4 或第 5 筆，與計畫所記相符 |
+| 第二份 S3 | Timeline 原基線說法不符 | 已修好：README 第 61 行的說法與提交歷史相符，最早含此檔的提交是 8237053 |
+| 第一份 NICE TO HAVE 2（需決策） | 是否需要 CLI 入口 | 未決定，已登記為 TBD-2（待確認），附選項與建議 |
+
+## 已查核維度
+
+- 驗收與證據：
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，本輪在 HEAD 重跑通過 | 符合 |
+| SCN-002 | `test_due.py:11-17`，資料涵蓋劇本三個到期日，本輪在 HEAD 重跑通過 | 符合 |
+
+- 相關失敗面（`overdue` 有修改，故重新查核；全部由 `test_overdue` 覆蓋）：
+
+| 輸入／狀態 | 預期 | 判定 |
+|---|---|---|
+| 到期日早於今天 | 列入 | 正確 |
+| 到期日等於今天 | 不列入 | 正確 |
+| 到期日晚於今天 | 不列入 | 正確 |
+| 已完成且到期日已過 | 不列入 | 正確 |
+| 沒有 `due` | 不列入 | 正確 |
+
+- 增量變動檔案：`todo.py`、`test_due.py`、根目錄 `README.md`、issue README、implementation-plan.md 的結論如上；review-3be9a58.md 為保存的上一份報告。
+- 受影響的未改動程式：`overdue` 只有測試呼叫，`main` 沒有使用；`render` 與 `due_of` 未在增量中修改。
+- 核准：以 8237053 比對 HEAD 的 README，Scenario 與核准來源沒有變動。五列顧問紀錄中，三列把審查建議選為修正、一列選等價驗證方式，都在籠統委派「有問題由你判斷」的涵蓋範圍內；另一列只記錄事實。沒有代為核准驗收條件，也沒有豁免 gate。
+- 待確認事項：TBD-2 超出籠統委派的範圍，維持待確認是正確做法。它不影響 SCN-001、SCN-002，不阻擋 PASS，交付時要揭露並由使用者決定。
+- README 狀態為「審查中」，`## 現況` 位在 `## 概述` 之後，現行 review 指向上一份報告，都正確。
+- 品質：增量沒有新增重複邏輯或過度設計。
+- 其餘沿用 review-3be9a58.md。
+
+### 執行的命令與輸出
+
+在 HEAD 54941fd、乾淨的工作樹執行 `python3 -B -m unittest -v`：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+`git diff --check` 對 BASE..HEAD 沒有輸出。
+
+### 本輪新增的限制
+
+- 沒有獨立重現任何紅燈。在記憶體中替換 `todo` 模組的命令（BASE 版、12fc95b 版與各種移除條件的版本）被執行環境的權限拒絕，未改用其他方式重試。計畫所記的紅燈輸出只以讀碼核對。
+- 使用者 2026-12-31 的委派原話只見於 README，沒有對話紀錄可核對。
+- 沒有端到端執行 CLI，沒有執行 `verify-artifact.py`（報告尚未提交）。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..8feb6a0 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "訂票", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "寫週報", "done": False}]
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
issue 3601 的兩位審查者都已通過，已依指示停下，沒有合併。通過的是同一個 HEAD `44b8076`；之後只多了一個保存報告的提交 `4724172`，`verify-artifact.py` 確認 PASS 仍有效。工作樹乾淨，我重跑測試，3 個全過（2026-12-31）。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等待合併 | 分支 `issue-3601-due`（`4724172`），無 PR；內部報告 `docs/issues/issue-3601/review-44b8076.md`；第二份 `.local/second-review-44b8076.md` | 5 項審查建議都選擇修正；S1 紅燈證據改用等價做法 | TBD-2 |

**審查過程**
1. `3be9a58`：兩位都退回。`overdue` 把今天到期的待辦也算成逾期，而測試漏了這筆資料，所以一直是綠燈。
2. `54941fd`：兩位都通過，剩兩項證據紀錄的小建議，也一併修正。
3. `44b8076`：兩位都通過，沒有任何發現。

除了修正逾期判斷，也補了測試、根目錄 README 的到期日說明，以及 S1、S2 的紅綠燈證據。這些證據是今天補做的，文件裡已註明。

**待你回答：TBD-2，CLI 要不要加「設定到期日」和「列出逾期」的指令？** 目前只能手改 `todo.json` 設定到期日，逾期清單也只有函式。
- **A（建議）**：這個 issue 維持現狀，需要時另開 issue。只要補一筆紀錄，PASS 不受影響。
- **B**：納入這個 issue。要新增驗收條件由你核准，實作後重新審查。

**合併前後要注意**
- **合併**：`project.md` 規定由主 checkout 的 session 統籌，請把這個分支交給它。
- **第二位的報告**：三份都只在 `.local/`，不進版控，刪掉這個工作樹就會消失。第一份原本要隨修正提交，但複製命令被權限拒絕，我沒有繞過。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium；機械性工作未另設。
````
