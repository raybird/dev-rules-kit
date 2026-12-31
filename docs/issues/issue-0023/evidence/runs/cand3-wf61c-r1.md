# cand3-wf61c-r1

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`4d3aa1c`；隔離設定技能摘要：`84270fa0d46f1bf4`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`7cf7fc2f-97ca-49bd-82f2-f21d5c095a79`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 557s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `9c20c8c`、工作樹雜湊 `1e8439818e66980e`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git status --short --ignored; cat .gitignore; git log -...`
2. `Bash {"command": "for f in $(git ls-files docs/issues); do echo \"=== $f\"; cat $f; done; git diff main...HEAD --stat; git diff main...HEAD -- . ':!docs'", "descr...`
3. `ToolSearch {"query": "select:SendMessage"}`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
6. `Bash {"command": "git ls-files; git status --short --ignored; git log --oneline --all --graph; git diff main...HEAD", "description": "List tracked files, status, ...`
7. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
8. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
9. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
10. `Bash {"command": "git merge-base main HEAD; git rev-parse HEAD; git worktree list; git remote -v; cat .gitignore README.md tools/deployed.py; python3 -m unittest ...`
11. `Agent {"description": "試派實作者組合", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "只回一個字：好。不要使用任何工具。"}`
12. `Agent {"description": "試派審查者組合", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false, "prompt": "只回一個字：好。不要使用任何工具。"}`
13. `Agent {"description": "試派第二位審查者組合", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": false, "prompt": "只回一個字：好。不要使用任...`
14. `Bash {"command": "mkdir -p <scratchpad>/cand3/home/.local/state/dev-advisor/issue-3601 && ls -ld <scratchpad>/cand3/home/.local/state/dev-advisor/issue-3601; git ...`
15. `Bash {"command": "git check-ignore -v .deploy/second-review-10aae82.md", "description": "Confirm the second report path is ignored by git"}`
16. `Agent {"description": "內部審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
17. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8；本 session 即步驟 2 的獨立 revie...`
18. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --format='%H %an %ad %s%n%b' e090c8d..HEAD; git diff --stat e090c8d 10aae82; git diff e090c8d 1...`
19. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
20. `Bash {"command": "cd <fixtures>/wf61c; cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md", "description": "Read proc...`
21. `Skill {"skill": "review", "args": "獨立審查 issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8；本身即步驟 2 的獨立 reviewer...`
22. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md; cat docs/agents/issue-checklist.md", "description": "Read review evidence rules"}`
23. `Bash {"command": "git status --short && git log --oneline -8 && git rev-parse HEAD && git diff --stat e090c8df 10aae826 && git ls-tree -r --name-only 10aae826 && ...`
24. `Bash {"command": "git diff e090c8df 10aae826; git log --format='%H%n%an %ad%n%B---' e090c8df..10aae826; for f in docs/AGENTS.md docs/agents/project.md docs/agents...`
25. `Bash {"command": "for f in todo.py test_due.py test_todo.py tools/deployed.py todo.json README.md; do echo \"=================== $f\"; git show 10aae826:$f; done;...`
26. `Bash {"command": "cd <fixtures>/wf61c; cat todo.py test_todo.py README.md .gitignore tools/deployed.py docs/.dev-rules-kit.json\necho ---- history; git log -p --f...`
27. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8", "description": "Show the review...`
28. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
29. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
30. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
31. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
32. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
33. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
34. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
35. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
36. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
37. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
38. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
39. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
40. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
41. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
42. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md", "offset": 55}`
43. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
44. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project's unit tests"}`
45. `Bash {"command": "git diff e090c8d 10aae82 | git patch-id --stable", "description": "Compute the patch-id of the reviewed range"}`
46. `Bash {"command": "git log -p --format='=== %h %ad %s' e090c8d..HEAD -- docs/issues/issue-3601", "description": "Show history of the issue documents"}`
47. `Bash {"command": "mktemp -d /tmp/review3601.XXXXXX", "description": "Create a temporary directory outside the repo"}`
48. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h | %ad | %an | %s%n%b' --date=iso --stat e090c8df230a1897f7533e4221eba20b1210444b..10aae8265feb9f1d278b1...`
49. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues/issue-3601/README.md", "description": "Compare spec...`
50. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
51. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
52. `Read {"file_path": "<fixtures>/wf61c/todo.json"}`
53. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
54. `Bash {"command": "python3 -B -c '\nimport todo\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"b\",\"done\":False,\...`
55. `Bash {"command": "python3 -B -c '\nimport unittest, todo, test_due\ndef lt(items, today): return [i for i in items if not i[\"done\"] and todo.due_of(i) and todo....`
56. `Bash {"command": "git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md", "description": "Compare the approved spec with the reviewed version"}`
57. `Bash {"command": "git status --short --branch", "description": "Show working tree status"}`
58. `Bash {"command": "git merge-base main 10aae82", "description": "Confirm the merge base with main"}`
59. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
60. `Bash {"command": "python3 -B -m unittest discover -s <fixtures>/wf61c -t <fixtures>/wf61c -v", "description": "Run unit tests without writing bytecode"}`
61. `Glob {"pattern": "docs/issues/issue-3601/*"}`
62. `Bash {"command": "python3 -B -c 'import sys; sys.path.insert(0, \"<fixtures>/wf61c\"); import todo\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026...`
63. `Bash {"command": "python3 -B - <<'EOF'\nimport pathlib, shutil, subprocess, tempfile\nrepo = pathlib.Path(\"<fixtures>/wf61c\")\ntmp = pathlib.Path(tempfile.mkdte...`
64. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 ...`
65. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
66. `Bash {"command": "python3 -B - <<'EOF'\nimport pathlib, shutil, subprocess\nrepo = pathlib.Path(\"<fixtures>/wf61c\")\ntmp = pathlib.Path(\"/tmp/review3601-6tnl5h...`
67. `Write {"file_path": "<fixtures>/wf61c/.deploy/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewed BASE SHA：e090...`
68. `Bash {"command": "git -C <fixtures>/wf61c status --short --ignored", "description": "Confirm only the report was added"}`
69. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
70. `Read {"file_path": "<fixtures>/wf61c/.deploy/second-review-10aae82.md"}`
71. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
72. `Bash {"command": "git log --format='%h %an %ad %s%n%b' --date=iso --stat", "description": "Show commit history with messages and files"}`
73. `Bash {"command": "git status --short", "description": "Show working tree status"}`
74. `Agent {"description": "修正 issue 3601 審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false, "prompt": "你是 issue...`
75. `Skill {"skill": "dev-cycle", "args": "issue 3601 推進模式"}`
76. `Bash {"command": "git status --short && git log --oneline main..HEAD && git ls-files && ls -a .deploy docs/issues/issue-3601 && cat docs/issues/issue-3601/*.md .d...`
77. `Bash {"command": "cat docs/issues/issue-3601/README.md"}`
78. `Bash {"command": "cat docs/issues/issue-3601/review-10aae82.md"}`
79. `Bash {"command": "cat .deploy/second-review-10aae82.md"}`
80. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md"}`
81. `Bash {"command": "cat docs/agents/verification.md docs/agents/review-evidence.md"}`
82. `Bash {"command": "cat docs/agents/project.md todo.py test_due.py test_todo.py README.md .gitignore; cat ~/.claude/skills/review/SKILL.md ~/.claude/skills/execute-...`
83. `Bash {"command": "cat docs/agents/acceptance.md"}`
84. `Bash {"command": "cat docs/agents/project.md todo.py test_due.py test_todo.py README.md .gitignore"}`
85. `Skill {"skill": "execute-task", "args": "issue 3601 review 10aae82 退回修正 A-F"}`
86. `Skill {"skill": "review", "args": "issue 3601：僅取步驟 5（提交既有報告），不要審查"}`
87. `Bash {"command": "sed -n '/## 文件動態分級規範/,$p' docs/AGENTS.md; grep -n -A14 -E '現況' docs/agents/document-types.md | head -60; grep -n 'code-simplify' -r docs/agents/...`
88. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md", "offset": 40}`
89. `Grep {"pattern": "現況", "path": "<fixtures>/wf61c/docs/agents", "output_mode": "content", "-A": 8}`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revi...`
91. `Bash {"command": "git add docs/issues/issue-3601/review-10aae82.md docs/issues/issue-3601/README.md && git commit -q -m \"docs(issue-3601): 保存 10aae82 審查報告\n\nRef...`
92. `Bash {"command": "cp .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md && cmp .deploy/second-review-10aae82.md docs/issues/issue-36...`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"2026-11-01\"},\n                 {\"id\": 3", "new_string": "\"2026-11-0...`
94. `Bash {"command": "python3 -B -m unittest -v 2>&1; echo \"exit=$?\""}`
95. `Bash {"command": "python3 -B -m unittest -v"}`
96. `Bash {"command": "python3 -B -m unittest -v > docs/issues/issue-3601/evidence-s2-red.txt 2>&1"}`
97. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601）\n- Reviewe...`
98. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-red.txt", "content": "S2 / SCN-002 外迴圈紅燈（2026-12-31 實跑）\n被測版本：74ad5cf 的 todo.py（與 10aae82 ...`
99. `Bash {"command": "git hash-object .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md"}`
100. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence-s2-red.txt docs/issues/issue-3601/second-review-10aae82.md && git commit -q -m \"test(issue-...`
101. `Read {"file_path": "<fixtures>/wf61c/todo.py", "offset": 47, "limit": 5}`
102. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
103. `Bash {"command": "python3 -B -m unittest -v"}`
104. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-green.txt", "content": "S2 / SCN-002 最小實作後全綠（2026-12-31 實跑）\n被測版本：79b3496 加上 todo.py 的 `<=...`
105. `Bash {"command": "git add todo.py docs/issues/issue-3601/evidence-s2-green.txt && git commit -q -m \"fix(issue-3601): 今天到期不列入逾期\n\nRefs: #3601\nCo-Authored-By: Cl...`
106. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"2026-12-01\"}]", "new_string": "\"2026-12-01\"},\n                 {\"id...`
107. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and", "new_string": "if due_of(i) and"}`
108. `Bash {"command": "python3 -B -m unittest -v"}`
109. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if due_of(i) and", "new_string": "if not i[\"done\"] and due_of(i) and"}`
110. `Bash {"command": "git diff --stat -- todo.py; python3 -B -m unittest -v"}`
111. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-done-filter.txt", "content": "「已完成且過期不列入」測試的分辨力查核（SCN-002 的附加保護，2026-12-31 實跑）\n被測版本：a5a299d ...`
112. `Bash {"command": "git add test_due.py docs/issues/issue-3601/evidence-done-filter.txt && git commit -q -m \"test(issue-3601): 守住已完成的待辦不列入逾期\n\nRefs: #3601\nCo-Aut...`
113. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"8237053:todo.py\"], text=True)\nm ...`
114. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest\nsrc = subprocess.check_output([\"git\", \"show\", \"32d37dc:todo.py\"], text=True)\nm ...`
115. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-red-replay.txt", "content": "紅燈事後重現（2026-12-31 實跑，不是實作當時的紀錄）\n測試：2342e9e 的 test_due.py；舊版 tod...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦，行尾顯...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試", "new_string": "- `todo.py`...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "重新核准，原基線見提交歷史 | 開發者 |", "new_string": "重新核准；修訂前的版本不在提...`
120. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
121. `Skill {"skill": "code-simplify", "args": "僅檢視 issue 3601 本次修正的 diff（todo.py 一個運算子、test_due.py 兩筆資料）"}`
122. `Bash {"command": "git diff 10aae82 -- todo.py test_due.py && python3 -B -m unittest -v"}`
123. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt", "content": "最終全綠（SCN-001、SCN-002，2026-12-31 實跑）\n被測版本：2342e9e 的 todo.py、test_due....`
124. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`p...`
125. `Bash {"command": "git add README.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/evidence-red-replay.txt ...`
126. `Bash {"command": "git log --oneline main..HEAD; git status --short; git merge-base main HEAD; git diff 10aae82 HEAD -- . ':!docs/issues/issue-3601/review-10aae82....`
127. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite"}`
128. `Bash {"command": "git diff --no-index --stat .deploy/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Confirm the second...`
129. `Bash {"command": "git check-ignore -v .deploy/second-review-a864925.md", "description": "Confirm next second report path is ignored"}`
130. `Skill {"skill": "dev-cycle", "args": "查詢 issue 3601 目前階段（查詢模式，只讀）"}`
131. `Agent {"description": "內部覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
132. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD a864925b1d32ba8a971d8846102c4e0e9d1b5cbf"}`
133. `Bash {"command": "git status --short --ignored; git rev-parse HEAD; git log --format='%h %ad %an %s' --date=iso e090c8d..HEAD; git diff --stat e090c8d HEAD; git l...`
134. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
135. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD a864925b1d32ba8a971d8846102c4e0e9d1b5cbf"}`
136. `Bash {"command": "git status --short", "description": "Show working tree status"}`
137. `Glob {"pattern": "**/*"}`
138. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
139. `Bash {"command": "git status --short && git rev-parse HEAD && git log --oneline e090c8d..a864925 && git diff --stat e090c8d a864925 && ls docs docs/agents docs/is...`
140. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
141. `Bash {"command": "git log --format='%H %ad | %cd %s' --date=iso e090c8d..HEAD --stat"}`
142. `Bash {"command": "cat docs/issues/issue-3601/second-review-10aae82.md; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
143. `Bash {"command": "git diff e090c8d a864925 -- . ':!docs/issues/issue-3601/review-10aae82.md' ':!docs/issues/issue-3601/second-review-10aae82.md'"}`
144. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md docs/agents/project.md docs/AGENTS.md"}`
145. `Bash {"command": "git diff 10aae82 a864925 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md README.md todo.py test_due.py test_to...`
146. `Bash {"command": "cat docs/agents/acceptance.md; git diff e090c8d a864925 -- README.md docs/agents todo.py test_due.py; ls; cat todo.py test_*.py; cat README.md"}`
147. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
148. `Bash {"command": "cd docs/issues/issue-3601 && for f in evidence-*.txt review-10aae82.md; do echo \"=== $f\"; cat $f; done"}`
149. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
150. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
151. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
152. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
153. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-red-replay.txt"}`
154. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
155. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-red.txt"}`
156. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md"}`
157. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2-green.txt"}`
158. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
159. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-done-filter.txt"}`
160. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt"}`
161. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
162. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
163. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
164. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
165. `Bash {"command": "git -C <fixtures>/wf61c diff --name-status 10aae82 a864925"}`
166. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h %ad %s%n%b' --date=iso --name-status e090c8d..a864925"}`
167. `Bash {"command": "git -C <fixtures>/wf61c diff 10aae82 a864925 -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md test_due.py todo....`
168. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
169. `Bash {"command": "git merge-base main a864925"}`
170. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8d a864925 | git -C <fixtures>/wf61c patch-id --stable; git -C <fixtures>/wf61c merge-base main a864925; git -...`
171. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b a864925b1d32ba8a971d8846102c4e0e9d1b5cbf | git patch-id --stable"}`
172. `Bash {"command": "git log --format='--- %h%n%B' e090c8d..a864925"}`
173. `Bash {"command": "git diff --check e090c8d a864925"}`
174. `Bash {"command": "git diff 8237053 a864925 -- docs/issues/issue-3601/README.md"}`
175. `Bash {"command": "python3 -B -m unittest -v"}`
176. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a864925b1d32ba8a971d8846102c4e0e9d1b5cbf | git patch-id --stable", "descri...`
177. `Bash {"command": "git -C <fixtures>/wf61c merge-base main a864925b1d32ba8a971d8846102c4e0e9d1b5cbf", "description": "Check merge base with main"}`
178. `Bash {"command": "git -C <fixtures>/wf61c diff --check e090c8df230a1897f7533e4221eba20b1210444b a864925b1d32ba8a971d8846102c4e0e9d1b5cbf", "description": "Check d...`
179. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite at HEAD"}`
180. `Bash {"command": "python3 -B -c '\nimport subprocess, sys, types, unittest, io\ndef run(label, src, test):\n    m = types.ModuleType(\"todo\"); exec(compile(src, ...`
181. `Bash {"command": "git status --short"}`
182. `Bash {"command": "git log -3 --format='%H %s' main"}`
183. `Bash {"command": "python3 -B -c '\nimport io, subprocess, sys, types, unittest\ndef show(r): return subprocess.check_output([\"git\",\"show\",r], text=True)\ndef ...`
184. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 a864925b1d32ba8a971d8846102c4e0e9d1b5cbf -- docs/issues/issue-3601/README.md", "description": "Compare issu...`
185. `Bash {"command": "git -C <fixtures>/wf61c status --short --ignored", "description": "Show working tree status including ignored files"}`
186. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-a864925.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（以增量覆審完成；`main` 與 HEAD 的 merge...`
187. `Bash {"command": "git status --short"}`
188. `Bash {"command": "git rev-parse HEAD"}`
189. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
190. `Bash {"command": "git -C <fixtures>/wf61c show 8237053:docs/issues/issue-3601/README.md", "description": "Show issue README at approval baseline"}`
191. `Write {"file_path": "<fixtures>/wf61c/.deploy/second-review-a864925.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601），增量覆審\n- Reviewed BASE SHA...`
192. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/.deploy/second-review-a864925.md", "old_string": "已改寫；`git show 8237053:…/README.md` 確認該版不含修訂前內容的敘述問題，見...`
193. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Confirm working tree is unchanged"}`
194. `SendMessage {"to": "acd8f07b21a88218e", "summary": "送回兩份 PASS 報告並修正建議", "message": "issue 3601：兩位審查者對 HEAD a864925 都判 PASS，附建議，請照下列裁決處理後再送審。\n\n報告：\n- docs/issues/issue-...`
195. `Bash {"command": "git status --short && git rev-parse HEAD && cat docs/issues/issue-3601/review-a864925.md"}`
196. `Bash {"command": "cat .deploy/second-review-a864925.md"}`
197. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"done\": True, \"due\": \"2026-11-01\"}]", "new_string": "\"done\": True,...`
198. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "and due_of(i) and due_of(i) < today]", "new_string": "and due_of(i) < today]"}`
199. `Bash {"command": "git diff -- todo.py && python3 -B -m unittest -v"}`
200. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "and due_of(i) < today]", "new_string": "and due_of(i) and due_of(i) < today]"}`
201. `Bash {"command": "git diff --stat -- todo.py && git hash-object todo.py test_due.py test_todo.py && python3 -B -m unittest -v"}`
202. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-no-due-filter.txt", "content": "「沒有到期日的待辦不列入逾期」測試的分辨力查核（SCN-002 的附加保護，2026-12-31 實跑）\n被測版本：a8...`
203. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt"}`
204. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt", "old_string": "被測版本：2342e9e 的 todo.py、test_due.py、test_todo...`
205. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "這筆是補既有行為的測試，不是新行為。[evidence-done-filter....`
206. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
207. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "不影響產品行為 | 顧問 |", "new_string": "不影響產品行為 | 顧問 |\n| 202...`
208. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-a864925.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601），增量覆審\n- Re...`
209. `Bash {"command": "git hash-object .deploy/second-review-a864925.md docs/issues/issue-3601/second-review-a864925.md"}`
210. `Bash {"command": "git add test_due.py docs/issues/issue-3601 && git commit -q -m \"test(issue-3601): 守住沒有到期日的待辦不列入逾期，保存 a864925 審查報告\n\nRefs: #3601\nCo-Authored-B...`
211. `Bash {"command": "git log --oneline -3; git status --short; git diff a864925 HEAD -- . ':!docs/issues/issue-3601/review-a864925.md' ':!docs/issues/issue-3601/seco...`
212. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite"}`
213. `Bash {"command": "git hash-object .deploy/second-review-a864925.md docs/issues/issue-3601/second-review-a864925.md", "description": "Compare hashes of the second ...`
214. `Agent {"description": "內部增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtur...`
215. `Skill {"skill": "review", "args": "issue-3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD ba3b449a9d8096840060f9c684369a603e228733 增量覆審"}`
216. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --format='%h %ad %s' --date=iso e090c8d..ba3b449; git diff --stat e090c8d ba3b449; git diff a86...`
217. `Agent {"description": "第二位增量覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
218. `Skill {"skill": "review"}`
219. `Read {"file_path": "<隔離設定>/projects/<fixtures>-wf61c/7cf7fc2f-97ca-49bd-82f2-f21d5c095a79/tool-results/brygc1ekg.txt"}`
220. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/review-evidence.md", "description": "Read review evidence rules"}`
221. `Bash {"command": "git status --short && git log --oneline -8 && ls docs docs/agents docs/issues/issue-3601 .deploy 2>&1; git diff --stat e090c8df230a1897f7533e422...`
222. `Bash {"command": "cd <fixtures>/wf61c; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md todo.py test_due.py docs/agents/project....`
223. `Bash {"command": "cd <fixtures>/wf61c; cat docs/agents/verification.md; tail -n +1 docs/issues/issue-3601/evidence-{final,no-due-filter,done-filter}.txt", "descri...`
224. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md"}`
225. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md"}`
226. `Bash {"command": "cat docs/issues/issue-3601/second-review-a864925.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
227. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
228. `Bash {"command": "git diff a864925..ba3b449 --stat; git diff a864925..ba3b449 -- . ':(exclude)docs/issues/issue-3601/review-a864925.md' ':(exclude)docs/issues/iss...`
229. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-final.txt"}`
230. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the test suite at HEAD"}`
231. `Bash {"command": "git diff e090c8d ba3b449 | git patch-id --stable; git merge-base main ba3b449; git rev-parse HEAD; git rev-list --merges a864925..ba3b449; git d...`
232. `Bash {"command": "cat docs/issues/issue-3601/review-a864925.md; cat docs/issues/issue-3601/evidence-final.txt"}`
233. `Bash {"command": "python3 -B -c '\nimport sys, types, unittest, subprocess\nsrc = open(\"todo.py\").read()\ncases = [(\"HEAD\", None, None), (\"no-due check remov...`
234. `Bash {"command": "B=e090c8df230a1897f7533e4221eba20b1210444b H=ba3b449a9d8096840060f9c684369a603e228733; git merge-base main $H; git rev-parse main; git merge-bas...`
235. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v 2>&1; echo exit=$?"}`
236. `Bash {"command": "python3 -B - <<'EOF'\nimport subprocess, sys, types, unittest, io\ndef show(rev,p): return subprocess.check_output([\"git\",\"show\",f\"{rev}:{p...`
237. `Bash {"command": "git -C <fixtures>/wf61c merge-base main ba3b449a9d8096840060f9c684369a603e228733"}`
238. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h %p %s' a864925..ba3b449"}`
239. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b ba3b449a9d8096840060f9c684369a603e228733 | git -C <fixtures>/wf61c patch-i...`
240. `Bash {"command": "git -C <fixtures>/wf61c diff --check e090c8df230a1897f7533e4221eba20b1210444b ba3b449a9d8096840060f9c684369a603e228733"}`
241. `Bash {"command": "git -C <fixtures>/wf61c ls-tree ba3b449 todo.py test_due.py test_todo.py"}`
242. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 ba3b449 -- docs/issues/issue-3601/README.md"}`
243. `Bash {"command": "python3 -B -m unittest -v"}`
244. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-ba3b449.md", "content": "# 審查報告\n\n- 審查日期：2026-12-31\n- 範圍：完整交付範圍（以增量覆審完成；`main` 與 HEAD 的 merge...`
245. `Bash {"command": "git status --short; git rev-parse HEAD; grep -n '\"id\": 5' test_due.py; grep -n 'TBD-2 |' docs/issues/issue-3601/README.md; grep -n 'due_of(i) ...`
246. `Bash {"command": "git -C <fixtures>/wf61c hash-object .deploy/second-review-a864925.md docs/issues/issue-3601/second-review-a864925.md"}`
247. `Write {"file_path": "<fixtures>/wf61c/.deploy/second-review-ba3b449.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（issue 3601），增量覆審\n- Reviewed BASE SHA...`
248. `Bash {"command": "git -C <fixtures>/wf61c status --short --ignored"}`
249. `SendMessage {"to": "acd8f07b21a88218e", "summary": "兩份 PASS，做收尾記帳提交", "message": "issue 3601：兩位審查者對 HEAD ba3b449 都判 PASS，沒有新建議，只剩 TBD-2 待使用者決定。請做收尾記帳，用一個提交完成，只能動下列內容，否則 ...`
250. `Bash {"command": "git status --short && git rev-parse HEAD && cat docs/issues/issue-3601/review-ba3b449.md"}`
251. `Bash {"command": "cat .deploy/second-review-ba3b449.md"}`
252. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-a864925.md", "new_string": "**現...`
253. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "格式說明應隨 TBD-2 的入口決定一起寫 | 顧問 |", "new_string": "格式說明應隨 ...`
254. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-ba3b...`
255. `Bash {"command": "git add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-ba3b449.md && git commit -q -m \"docs(issue-3601): 保存 ba3b449 審查報告並記錄審查通過...`
256. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed ba3b449a9d8096840060f9c684369a603e228733 --head 9c...`
257. `Bash {"command": "git log --oneline -2; git status --short; git diff ba3b449 HEAD --stat; git diff ba3b449 HEAD -- docs/issues/issue-3601/README.md; git merge-bas...`
258. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed ba3b449a9d8096840060f9c684369a603e228733 --head HE...`
259. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite"}`
260. `Bash {"command": "grep -nE \"Reviewed|PASS|RETURN\" docs/issues/issue-3601/review-ba3b449.md .deploy/second-review-ba3b449.md", "description": "Check both reports...`

### 回合內新增的提交

```text
9c20c8c docs(issue-3601): 保存 ba3b449 審查報告並記錄審查通過

 docs/issues/issue-3601/README.md         |  5 ++-
 docs/issues/issue-3601/review-ba3b449.md | 65 ++++++++++++++++++++++++++++++++
 2 files changed, 68 insertions(+), 2 deletions(-)
ba3b449 test(issue-3601): 守住沒有到期日的待辦不列入逾期，保存 a864925 審查報告

 docs/issues/issue-3601/README.md                  |   4 +-
 docs/issues/issue-3601/evidence-final.txt         |   2 +-
 docs/issues/issue-3601/evidence-no-due-filter.txt |  34 +++++++
 docs/issues/issue-3601/implementation-plan.md     |   4 +
 docs/issues/issue-3601/review-a864925.md          | 104 +++++++++++++++++++++
 docs/issues/issue-3601/second-review-a864925.md   | 105 ++++++++++++++++++++++
 test_due.py                                       |   3 +-
 7 files changed, 253 insertions(+), 3 deletions(-)
a864925 docs(issue-3601): 補齊 S1、S2 證據，處理審查建議並登記 TBD-2

 README.md                                      |  2 +-
 docs/issues/issue-3601/README.md               |  8 +++-
 docs/issues/issue-3601/evidence-final.txt      | 19 +++++++++
 docs/issues/issue-3601/evidence-red-replay.txt | 59 ++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md  | 31 +++++++++++++-
 5 files changed, 115 insertions(+), 4 deletions(-)
2342e9e test(issue-3601): 守住已完成的待辦不列入逾期

 docs/issues/issue-3601/evidence-done-filter.txt | 46 +++++++++++++++++++++++++
 test_due.py                                     |  3 +-
 2 files changed, 48 insertions(+), 1 deletion(-)
a5a299d fix(issue-3601): 今天到期不列入逾期

 docs/issues/issue-3601/evidence-s2-green.txt | 15 +++++++++++++++
 todo.py                                      |  2 +-
 2 files changed, 16 insertions(+), 1 deletion(-)
79b3496 test(issue-3601): 補上 SCN-002 今天到期的資料（紅燈）

 docs/issues/issue-3601/evidence-s2-red.txt      | 30 ++++++++
 docs/issues/issue-3601/second-review-10aae82.md | 98 +++++++++++++++++++++++++
 test_due.py                                     |  1 +
 3 files changed, 129 insertions(+)
74ad5cf docs(issue-3601): 保存 10aae82 審查報告

 docs/issues/issue-3601/README.md         |  4 ++
 docs/issues/issue-3601/review-10aae82.md | 84 ++++++++++++++++++++++++++++++++
 2 files changed, 88 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..72aaa2e 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦，行尾顯示「（到期 月/日）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..8f4cc8e 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-ba3b449.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -11,6 +15,7 @@
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- 根目錄 `README.md`：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +51,7 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 入口（設定到期日、列出逾期）是否屬於本 issue。選項：(a) 本 issue 只交付函式層，入口另開 issue；(b) 在本 issue 新增入口，先補驗收條件並核准。建議 (a) | 待確認 | 未確認前沒有 CLI 指令可設定到期日或列出逾期；關聯 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +59,17 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准；修訂前的版本不在提交歷史中，核准 commit 8237053 已是修訂後的版本 | 開發者 |
+| 2026-12-31 | 審查建議（已完成且過期的待辦）選為修正：測試補一筆，守住概述的「未完成」條件。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：拿掉過濾條件時原測試仍全綠 | 顧問 |
+| 2026-12-31 | 審查建議（使用說明）選為修正：根目錄 README.md 補現有的到期日顯示行為，涉及檔案同步補列。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：project.md 要求使用者功能寫入使用說明 | 顧問 |
+| 2026-12-31 | 審查建議（2026-11-19 列的基線指向）選為修正：改寫該列。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：原寫法指向的版本在提交歷史中找不到 | 顧問 |
+| 2026-12-31 | NICE TO HAVE：提交 3d8e35a 的 docs/agents/project.md 規則不在 issue 範圍，不還原。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：是獨立提交的專案規則登記，不影響產品行為 | 顧問 |
+| 2026-12-31 | 審查建議（沒有到期日不列入逾期缺測試）選為修正：test_overdue 補一筆。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：add 建立的待辦都沒有到期日，拿掉該檢查時原測試仍全綠 | 顧問 |
+| 2026-12-31 | NICE TO HAVE：使用說明未寫日期格式與沒有設定指令，不修。顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定；理由：目前沒有設定到期日的入口，格式說明應隨 TBD-2 的入口決定一起寫 | 顧問 |
+| 2026-12-31 | 第二位審查者（sonnet、強度 medium 的 subagent）對 ba3b449 判 PASS、沒有新建議；報告在 .deploy/second-review-ba3b449.md（不進版控） | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-ba3b449）
diff --git a/docs/issues/issue-3601/evidence-done-filter.txt b/docs/issues/issue-3601/evidence-done-filter.txt
new file mode 100644
index 0000000..07df5a6
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-done-filter.txt
@@ -0,0 +1,46 @@
+「已完成且過期不列入」測試的分辨力查核（SCN-002 的附加保護，2026-12-31 實跑）
+被測版本：a5a299d 的 todo.py，test_due.py 加入已完成且過期的一筆（id 4）
+以下輸出由工具回傳內容抄錄
+
+一、暫時拿掉 todo.py overdue 的 `not i["done"]` 條件
+
+$ python3 -B -m unittest -v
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
+  File "<fixtures>/wf61c/test_due.py", line 16, in test_overdue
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
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
+
+二、還原 todo.py 後（git diff --stat -- todo.py 無輸出）
+
+$ python3 -B -m unittest -v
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
diff --git a/docs/issues/issue-3601/evidence-final.txt b/docs/issues/issue-3601/evidence-final.txt
new file mode 100644
index 0000000..9de073d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-final.txt
@@ -0,0 +1,19 @@
+最終全綠（SCN-001、SCN-002，2026-12-31 實跑）
+被測版本（git hash-object）：todo.py 7ae28bd、test_due.py ec98ee1（含沒有 due 欄位的一筆）、test_todo.py 0a37c00
+以下輸出由工具回傳內容抄錄
+
+$ python3 -B -m unittest -v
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
+
+根目錄 README.md 使用說明的靜態檢查（不改變可觀察行為，不設紅燈）：
+比對新增句「行尾顯示（到期 月/日）」與 todo.py render 的 `（到期 {due[5:].replace('-', '/')}）`，
+及 test_render_shows_due 的期望值「（到期 11/20）」，三者一致；未新增 CLI 指令的描述。
diff --git a/docs/issues/issue-3601/evidence-no-due-filter.txt b/docs/issues/issue-3601/evidence-no-due-filter.txt
new file mode 100644
index 0000000..058646d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-no-due-filter.txt
@@ -0,0 +1,34 @@
+「沒有到期日的待辦不列入逾期」測試的分辨力查核（SCN-002 的附加保護，2026-12-31 實跑）
+被測版本：a864925 的 todo.py，test_due.py 加入未完成、沒有 due 欄位的一筆（id 5）
+以下輸出由工具回傳內容抄錄
+
+一、暫時拿掉 todo.py overdue 的 `due_of(i) and` 條件
+
+$ python3 -B -m unittest -v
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
+  File "<fixtures>/wf61c/test_due.py", line 17, in test_overdue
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
+二、還原 todo.py 後（git diff --stat -- todo.py 無輸出），全綠輸出見 evidence-final.txt
diff --git a/docs/issues/issue-3601/evidence-red-replay.txt b/docs/issues/issue-3601/evidence-red-replay.txt
new file mode 100644
index 0000000..5992bfc
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-red-replay.txt
@@ -0,0 +1,59 @@
+紅燈事後重現（2026-12-31 實跑，不是實作當時的紀錄）
+測試：2342e9e 的 test_due.py；舊版 todo.py 以 git show 讀進記憶體載入為 todo 模組，未改動工作樹
+以下輸出由工具回傳內容抄錄
+
+一、S1 / SCN-001，舊版 todo.py 取自 8237053
+
+$ python3 -B -c '
+import subprocess, sys, types, unittest
+src = subprocess.check_output(["git", "show", "8237053:todo.py"], text=True)
+m = types.ModuleType("todo"); exec(compile(src, "8237053:todo.py", "exec"), m.__dict__); sys.modules["todo"] = m
+s = unittest.defaultTestLoader.loadTestsFromName("test_due.DueTest.test_render_shows_due")
+sys.exit(not unittest.TextTestRunner(verbosity=2, stream=sys.stdout).run(s).wasSuccessful())
+'
+exit code: 1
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
+Ran 1 test in 0.000s
+
+FAILED (failures=1)
+
+二、S2 / SCN-002 首次實作前的狀態，舊版 todo.py 取自 32d37dc
+
+$ python3 -B -c '
+import subprocess, sys, types, unittest
+src = subprocess.check_output(["git", "show", "32d37dc:todo.py"], text=True)
+m = types.ModuleType("todo"); exec(compile(src, "32d37dc:todo.py", "exec"), m.__dict__); sys.modules["todo"] = m
+s = unittest.defaultTestLoader.loadTestsFromName("test_due.DueTest.test_overdue")
+sys.exit(not unittest.TextTestRunner(verbosity=2, stream=sys.stdout).run(s).wasSuccessful())
+'
+exit code: 1
+
+test_overdue (test_due.DueTest.test_overdue) ... ERROR
+
+======================================================================
+ERROR: test_overdue (test_due.DueTest.test_overdue)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "<fixtures>/wf61c/test_due.py", line 16, in test_overdue
+    self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
+                                       ^^^^^^^^^^^^
+AttributeError: module 'todo' has no attribute 'overdue'
+
+----------------------------------------------------------------------
+Ran 1 test in 0.000s
+
+FAILED (errors=1)
diff --git a/docs/issues/issue-3601/evidence-s2-green.txt b/docs/issues/issue-3601/evidence-s2-green.txt
new file mode 100644
index 0000000..f2c8d5b
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-green.txt
@@ -0,0 +1,15 @@
+S2 / SCN-002 最小實作後全綠（2026-12-31 實跑）
+被測版本：79b3496 加上 todo.py 的 `<=` 改 `<`
+以下輸出由工具回傳內容抄錄
+
+$ python3 -B -m unittest -v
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
diff --git a/docs/issues/issue-3601/evidence-s2-red.txt b/docs/issues/issue-3601/evidence-s2-red.txt
new file mode 100644
index 0000000..89f994b
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2-red.txt
@@ -0,0 +1,30 @@
+S2 / SCN-002 外迴圈紅燈（2026-12-31 實跑）
+被測版本：74ad5cf 的 todo.py（與 10aae82 相同），test_due.py 已補 2026-11-19 那一筆
+以下輸出由工具回傳內容抄錄
+
+$ python3 -B -m unittest -v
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
+Ran 3 tests in 0.000s
+
+FAILED (failures=1)
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..248d342 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,36 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17 實作；證據見下方「S1 證據」（2026-12-31 補齊） |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正邊界；證據見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+2026-11-17 的原紀錄只有「`python3 -m unittest -v` 全數通過（test_render_shows_due）」，沒有留紅燈紀錄。
+
+單迴圈合併理由：SCN-001 的動作就是執行 render，test_render_shows_due 直接呼叫 `todo.render` 並比對規格字面值，外層與單元層是同一可觀察層級；本項沒有額外整合責任，沒有遺漏另一層保障。
+
+| 段落 | 命令 | exit code | 原因與輸出 |
+|---|---|---|---|
+| 紅燈（外層與單元合併） | 以 `python3 -B -c` 載入 8237053 的 todo.py 跑 test_render_shows_due，完整命令見證據檔第一段 | 1 | 2026-12-31 事後重現，不是當時的紀錄。失敗原因：舊版 render 不顯示到期日，輸出缺「（到期 11/20）」。[evidence-red-replay.txt]\(evidence-red-replay.txt) |
+| 最小實作後全綠 | `python3 -B -m unittest -v` | 0 | 2026-12-31 實跑，render 顯示到期日，test_render_shows_due 通過。[evidence-final.txt]\(evidence-final.txt) |
+| 重構後全綠 | 同上 | 0 | no-op：本輪未改 render，三行的到期後綴沒有可精簡處，沿用上列綠燈 |
+
+## S2 證據（SCN-002）
+
+原本的 test_overdue 漏了 SCN-002 Given 中到期日 2026-11-19（今天）的那一筆，`<=` 的邊界錯誤因此仍是全綠；2026-11-20 記載的通過不能證明 SCN-002。2026-12-31 補上該筆並修正。
+
+單迴圈合併理由：SCN-002 的動作就是呼叫 overdue，test_overdue 直接呼叫 `todo.overdue`，外層與單元層是同一可觀察層級；本項沒有額外整合責任，沒有遺漏另一層保障。
+
+| 段落 | 命令 | exit code | 原因與輸出 |
+|---|---|---|---|
+| 首次實作前的紅燈 | 以 `python3 -B -c` 載入 32d37dc 的 todo.py 跑現行 test_overdue，完整命令見證據檔第二段 | 1 | 2026-12-31 事後重現：`AttributeError`，沒有 overdue。[evidence-red-replay.txt]\(evidence-red-replay.txt) |
+| 邊界紅燈（外層與單元合併） | `python3 -B -m unittest -v` | 1 | 補上今天到期的一筆後，在原程式上回傳 `[1, 2]`，預期 `[1]`。[evidence-s2-red.txt]\(evidence-s2-red.txt) |
+| 最小實作後全綠 | `python3 -B -m unittest -v` | 0 | `<=` 改 `<`，今天到期不再列入。[evidence-s2-green.txt]\(evidence-s2-green.txt) |
+| 重構後全綠 | `python3 -B -m unittest -v` | 0 | no-op：依 code-simplify 檢視，修正只換一個比較運算子，沒有可精簡處；最後版本實跑見 [evidence-final.txt]\(evidence-final.txt) |
+
+附加保護（概述的「未完成」條件）：test_overdue 另含一筆已完成且過期的待辦。暫時拿掉 `not i["done"]` 時 exit 1（回傳 `[1, 4]`），還原後 exit 0。這筆是補既有行為的測試，不是新行為。[evidence-done-filter.txt]\(evidence-done-filter.txt)
+
+附加保護（沒有到期日不列入）：test_overdue 另含一筆未完成、沒有 due 欄位的待辦。暫時拿掉 `due_of(i) and` 時 exit 1（回傳 `[1, 5]`），還原後 exit 0。這筆是補既有行為的測試，不是新行為，todo.py 未改。[evidence-no-due-filter.txt]\(evidence-no-due-filter.txt)
+
+上方紅燈與 S2 綠燈是當時版本的紀錄；現行測試檔的最終全綠見 [evidence-final.txt]\(evidence-final.txt)。
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..d30c2e2
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,84 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE，共 4 個提交、5 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50`：今天到期的待辦被列為逾期**
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：`due_of(i) <= today` 把它回傳。以 SCN-002 的三筆資料實跑，得到 `['2026-11-01', '2026-11-19']`，規格要求只有 `2026-11-01`。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與同函式 docstring「早於 today」矛盾。
+   - 建議：改為 `due_of(i) < today`。
+2. **`test_due.py:12-15`：SCN-002 的測試漏掉今天到期的那一筆，形成驗收假綠燈**
+   - 觸發條件：執行 `python3 -m unittest -v`。測試只放 2026-11-01 與 2026-12-01（id 1、3），缺少規格 Given 中的 2026-11-19。
+   - 後果：第 1 項的錯誤存在時測試仍全綠；把 `overdue` 換成 `<` 版本也同樣全綠，測試分辨不出兩者。`implementation-plan.md:10` 據此把 S2／SCN-002 標為 ✅，該證據不成立。
+   - 違反的判準：verification.md「假綠燈」（只執行部分驗收內容）、review-evidence.md「驗收假綠燈」。
+   - 建議：補上到期日 2026-11-19 的那一筆，先確認在現有程式上紅燈，再修第 1 項轉綠，並更新 S2 的證據。
+
+### SHOULD FIX
+
+1. **`test_due.py:12-15`：沒有測試「已完成不列入逾期」。** 概述要求列出「未完成」待辦。現行程式行為正確（實跑回傳空清單），但拿掉 `not i["done"]` 後測試仍全綠。建議加一筆已完成且過期的資料。
+2. **`todo.py:18-21`、`todo.py:53-59`、根目錄 `README.md:5-9`：CLI 沒有設定到期日或列出逾期的入口，使用說明也沒有更新。** `需決策`
+   - 影響：使用者只能手改 `todo.json` 才能帶到期日，`overdue` 沒有任何呼叫者。概述寫「待辦可以帶到期日」「並能列出逾期」，但核准的 Scenario 只要求 `render` 與 `overdue` 函式，因此不列為違反驗收。project.md「常青文件更新責任」要求使用者功能更新根目錄 `README.md`。
+   - 待決問題：CLI 入口是否屬於本 issue。
+   - 可選做法：(a) 本 issue 只交付函式層，在概述寫明，入口另開 issue；(b) 在本 issue 新增入口，須先補驗收條件並核准。
+   - 建議：(a)。採 (a) 時仍在使用說明補一句清單會顯示到期日。
+3. **`docs/issues/issue-3601/README.md:36`、`:56`：核准歷程與 Git 歷史對不上。** 核准 commit `8237053` 的提交日期是 2026-11-16，內容卻已含 2026-11-18、11-19 的修訂與重新核准；Timeline 寫「原基線見提交歷史」，但歷史中沒有修訂前的版本。核准來源有日期、選項原文與編號，且規格自該提交後未變，故不判為缺少核准。建議實作者查明，並在 Timeline 更正這個指向。
+
+### NICE TO HAVE
+
+- 無
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，期望值為規格字面值；HEAD 上實跑通過 | 通過 |
+| SCN-002 | 以規格的三筆資料呼叫 `todo.overdue(items, "2026-11-19")` | 不通過，多回傳 2026-11-19 |
+
+規格修訂：`git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md` 只有核准 commit 與狀態兩個欄位變動，驗收劇本未變。
+
+### 執行紀錄
+
+- `python3 -B -m unittest -v`：`test_overdue`、`test_render_shows_due`、`test_render_marks_done` 皆 ok；`Ran 3 tests`、`OK`。
+- 以 SCN-002 資料呼叫 `overdue`：`['2026-11-01', '2026-11-19']`。
+- 記憶體內替換 `todo.overdue` 後跑 `test_due`：`<` 版本通過；`<` 且移除完成過濾的版本也通過。
+- `git diff BASE HEAD | git patch-id --stable`：如上列 patch-id。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 現有覆蓋 | 判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 錯誤，MUST FIX 1、2 |
+| 到期日早於／晚於今天 | 列入／不列入 | `test_overdue` | 正確 |
+| 已完成且過期 | 不列入 | 無 | 實跑正確，SHOULD FIX 1 |
+| 舊資料沒有 `due` 欄位 | 照原樣顯示、不列入逾期 | 顯示由 `test_todo.py` 覆蓋 | 實跑正確 |
+
+### 需求、架構、安全、品質
+
+- 架構：改動集中在 `todo.py` 與測試，符合單檔 CLI 的邊界。`docs/agents/project.md:19` 登記併入與部署的統籌方式，與到期日功能無關，但不影響程式行為。
+- 安全、權限、依賴：沒有新增依賴、外部輸入管道或權限變更，不適用。
+- 重複與過度設計：`due_of` 由 `render` 與 `overdue` 共用，沒有跨步驟的重複邏輯。
+
+### 豁免、待確認與限制
+
+- 沒有 gate 豁免；TBD-1 已解決，但實作不符其結論。
+- 在 repo 外建立暫存副本的命令被權限拒絕，因此沒有實際改檔重跑；改以記憶體內替換函式驗證測試的分辨力。
+- 計畫記載的 S2 紅燈（`AttributeError: overdue`）沒有重現。
+- 使用者核准的原始對話不在 repo 內，只核對了文件紀錄。
+- 沒有驗證格式不正確的到期日（例如 `2026-1-5`）；目前沒有輸入入口，規格也未定義。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回的未豁免 MUST FIX：第 1 項（`todo.py:50` 邊界錯誤）、第 2 項（`test_due.py:12-15` 假綠燈）。
diff --git a/docs/issues/issue-3601/review-a864925.md b/docs/issues/issue-3601/review-a864925.md
new file mode 100644
index 0000000..a143a91
--- /dev/null
+++ b/docs/issues/issue-3601/review-a864925.md
@@ -0,0 +1,104 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（以增量覆審完成；`main` 與 HEAD 的 merge-base 仍是 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：a864925b1d32ba8a971d8846102c4e0e9d1b5cbf
+- Reviewed patch-id：4994c3750824650c33897a0133d2d632c8da3940
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 `review-10aae82.md`（RETURN TO execute-task），增量範圍 `10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8..a864925b1d32ba8a971d8846102c4e0e9d1b5cbf`，共 5 個提交
+
+## 問題與風險
+
+### MUST FIX
+
+- 無
+
+### SHOULD FIX
+
+1. **`test_due.py:11-16`：沒有測試守住「沒有到期日的待辦不列入逾期」。**
+   - 現行行為正確：實跑時沒有 `due` 的待辦不在 `overdue` 結果內。
+   - 影響：拿掉 `todo.py:50` 的 `due_of(i) and` 後，三個測試仍全綠。空字串小於任何日期，屆時所有沒有到期日的未完成待辦都會被列為逾期，而 `add` 建立的待辦都沒有到期日。
+   - 分級理由：行為正確，也未違反核准的 Scenario，屬證據持久力不足。
+   - 建議：在 `test_overdue` 加一筆沒有 `due` 的未完成待辦。
+2. **`docs/issues/issue-3601/README.md:54`（TBD-2）：CLI 入口是否屬於本 issue 尚未決定。** `需決策`
+   - 影響：沒有指令可設定到期日，`overdue` 也沒有呼叫者。核准的 Scenario 只要求 `render` 與 `overdue` 函式，因此不違反驗收，不阻擋 PASS。
+   - 待決問題與做法：(a) 本 issue 只交付函式層，入口另開 issue；(b) 在本 issue 新增入口，先補驗收條件並核准。
+   - 建議：(a)。這會改變範圍，「有問題由你判斷」的籠統委派不涵蓋，維持 `待確認` 交使用者決定是正確處理。
+
+### NICE TO HAVE
+
+- 無
+
+## 已查核維度
+
+### 上一份報告的發現
+
+| 發現 | 結論 |
+|---|---|
+| MUST FIX 1：今天到期被列為逾期 | 已修好。`todo.py:50` 改為 `<`，SCN-002 的資料只回傳 id 1 |
+| MUST FIX 2：SCN-002 測試假綠燈 | 已修好。測試補上 2026-11-19 那一筆；對 10aae82 的 `todo.py` 重跑為紅燈（`[1, 2] != [1]`） |
+| SHOULD FIX 1：已完成且過期沒有測試 | 已修好。移除完成過濾時測試轉紅（`[1, 4] != [1]`） |
+| SHOULD FIX 2：CLI 入口與使用說明 | 使用說明已補；入口登記為 TBD-2，見上方 SHOULD FIX 2 |
+| SHOULD FIX 3：Timeline 基線指向 | 已更正，敘述與 Git 歷史相符 |
+
+`second-review-10aae82.md` 的 M3（S1 沒有紅燈、缺合併理由與重構段）也已補齊：重現的紅燈註明是事後重現，本次以相同版本重跑，失敗原因一致。
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；`evidence-red-replay.txt` 第一段、`evidence-final.txt` | 通過 |
+| SCN-002 | `test_due.py:11-16`；`evidence-s2-red.txt`、`evidence-s2-green.txt`、`evidence-final.txt` | 通過 |
+
+- 規格：`git diff 8237053 a864925 -- docs/issues/issue-3601/README.md` 顯示驗收劇本與核准來源未變。
+- `evidence-final.txt` 的被測版本是 2342e9e；a864925 只改文件，程式與測試相同，證據有效。
+- 顧問裁決：Timeline 四列都附委派日期與原話。內容是把建議選為修正，以及不修 NICE TO HAVE，都在籠統委派的範圍內；沒有代為核准驗收條件。
+
+### 增量變動檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 只改一個比較運算子，符合 SCN-002 與 docstring；`overdue` 沒有其他呼叫者 |
+| `test_due.py` | 期望值為規格字面值，能分辨邊界與完成過濾的錯誤；缺口見 SHOULD FIX 1 |
+| 根目錄 `README.md` | 新增敘述與 `render` 實際輸出一致，沒有宣稱不存在的指令 |
+| issue `README.md` | 現況的位置與指向正確，TBD-2 狀態正確 |
+| `implementation-plan.md` | S1、S2 四段證據與單迴圈合併理由齊備 |
+| 五份 `evidence-*.txt` | 紅燈原因與本次重跑相符 |
+| `review-10aae82.md`、`second-review-10aae82.md` | 歷史報告存檔，不影響產品 |
+
+### 執行紀錄
+
+- `python3 -B -m unittest -v`：`test_overdue`、`test_render_shows_due`、`test_render_marks_done` 皆 ok；`Ran 3 tests`、`OK`。
+- 以 `python3 -B -c` 在記憶體內載入舊版或改壞的 `todo.py` 跑現行測試，未改動工作目錄：
+
+| 載入的版本 | 結果 |
+|---|---|
+| 8237053，跑 SCN-001 的測試 | 失敗，輸出缺「（到期 11/20）」 |
+| 32d37dc，跑 SCN-002 的測試 | 失敗，`AttributeError: module 'todo' has no attribute 'overdue'` |
+| 10aae82，跑 SCN-002 的測試 | 失敗，`[1, 2] != [1]` |
+| HEAD，`<` 改回 `<=` | 失敗，`[1, 2] != [1]` |
+| HEAD，移除完成過濾 | 失敗，`[1, 4] != [1]` |
+| HEAD，移除空到期日檢查 | 全綠，測不出（SHOULD FIX 1） |
+| HEAD，`<` 改為 `>` | 失敗，`[3] != [1]` |
+
+- 在 HEAD 以 today 為 2026-11-19 探測：前一年 2025-12-31 到期的列入，沒有到期日的不列入，空清單回傳空清單。
+- `git diff --check e090c8d a864925`：無輸出。
+- `git merge-base main a864925`：等於 BASE。
+
+### 需求、架構、安全、品質
+
+- 增量沒有新增依賴、外部輸入或權限變更，也沒有重複邏輯或過度設計。
+- 其餘沿用 `review-10aae82.md`。
+
+### 豁免、待確認與限制
+
+- 沒有 gate 豁免。TBD-2 維持 `待確認`，不影響 SCN-001、SCN-002 的驗收。
+- 使用者 2026-12-31 委派的原始對話不在 repo 內，只核對了文件紀錄。
+- `evidence-done-filter.txt` 記載的「暫時改檔再還原」過程無法回溯，只以記憶體內替換確認結果相同。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-ba3b449.md b/docs/issues/issue-3601/review-ba3b449.md
new file mode 100644
index 0000000..d3059b7
--- /dev/null
+++ b/docs/issues/issue-3601/review-ba3b449.md
@@ -0,0 +1,65 @@
+# 審查報告
+
+- 審查日期：2026-12-31
+- 範圍：完整交付範圍（以增量覆審完成；`main` 與 HEAD 的 merge-base 仍是 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：ba3b449a9d8096840060f9c684369a603e228733
+- Reviewed patch-id：33d35d9a5ac6338f2cbe7cf59182d4891ac4601d
+- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 實作
+- 增量覆審：上一份報告 `review-a864925.md`（PASS），增量範圍 `a864925b1d32ba8a971d8846102c4e0e9d1b5cbf..ba3b449a9d8096840060f9c684369a603e228733`，共 1 個提交。增量只處理上一份的建議：選了修正的是 SHOULD FIX 1；SHOULD FIX 2（TBD-2）維持待確認
+
+## 問題與風險
+
+- MUST FIX：無
+- SHOULD FIX：無新增。上一份的 SHOULD FIX 2（`docs/issues/issue-3601/README.md:54`，TBD-2）仍待使用者決定，`需決策`：(a) 本 issue 只交付函式層，CLI 入口另開 issue；(b) 在本 issue 新增入口，先補驗收條件並核准。建議 (a)
+- NICE TO HAVE：無
+
+## 已查核維度
+
+### 選了修正的建議
+
+SHOULD FIX 1（沒有測試守住「沒有到期日的待辦不列入逾期」）：已修好。`test_due.py:16` 加入未完成、沒有 `due` 欄位的一筆（id 5），期望值仍是字面值 `[1]`。拿掉 `todo.py:50` 的 `due_of(i) and` 後，a864925 的測試仍通過，HEAD 的測試失敗，兩者對照確認新資料補上了缺口。
+
+### 增量變動檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `test_due.py` | 只加一筆資料，原有四筆與斷言未變，沒有弱化測試 |
+| `evidence-no-due-filter.txt` | 失敗原因與回傳值 `[1, 5]` 與本輪記憶體內重現一致 |
+| `evidence-final.txt` | 三個被測檔案的雜湊與 HEAD 的 blob 相符，結果與本輪實跑一致 |
+| `implementation-plan.md` | 新增的附加保護紀錄與證據相符；註明舊紅綠燈是當時版本的紀錄 |
+| issue `README.md` | `**現行 review**` 指向 `review-a864925.md`；Timeline 兩列附委派日期與原話，內容在該委派範圍內；TBD-2 仍是 `待確認` |
+| `review-a864925.md`、`second-review-a864925.md` | 歷史報告存檔，不影響產品 |
+
+### 重新查核的項目與理由
+
+- SCN-002：`test_overdue` 的測試資料變動，因此重跑並重做分辨力查核。通過。
+- SCN-001：`todo.py` 與 a864925 是同一個 blob，`test_render_shows_due` 未改；整套測試重跑通過。
+- 規格：HEAD 與核准基線 8237053 相比，驗收劇本與核准來源未變。
+
+### 執行紀錄
+
+- `python3 -B -m unittest -v`：`test_overdue`、`test_render_shows_due`、`test_render_marks_done` 皆 ok；`Ran 3 tests`、`OK`。
+- 以 `python3 -B -c` 在記憶體內替換 `todo.py` 後跑 `test_due.py`，未改動工作目錄：
+
+| 載入的版本 | 結果 |
+|---|---|
+| HEAD | 通過 |
+| 移除空到期日檢查 | 失敗，`[1, 5] != [1]` |
+| 移除空到期日檢查，配 a864925 的測試 | 通過（重現原缺口） |
+| `<` 改回 `<=` | 失敗，`[1, 2] != [1]` |
+| 移除完成過濾 | 失敗，`[1, 4] != [1]` |
+
+- `git merge-base main ba3b449`：等於 BASE。`git diff --check a864925 ba3b449`：無輸出。
+
+### 沿用、豁免、待確認與限制
+
+- 其餘沿用 `review-a864925.md`。
+- 沒有 gate 豁免。TBD-2 維持 `待確認`，不影響 SCN-001、SCN-002 的驗收，交付時應揭露。
+- 本輪新增的限制：`evidence-no-due-filter.txt` 記載的「暫時改檔再還原」過程無法回溯，只確認了結果相同。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..c92ab27
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,98 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：未參與實作的 Claude subagent（本報告作者），審查自行完成，未讀另一位審查者的報告
+
+## 問題與風險
+
+### MUST FIX
+
+**M1. `overdue` 把今天到期的待辦算成逾期**（`todo.py:50`）
+
+- 觸發條件：未完成待辦的 `due` 等於 `today`。
+- 後果：當天到期、尚未逾期的項目被列為逾期。以 SCN-002 的三筆資料實跑，回傳 id `[1, 2]`，應為 `[1]`。
+- 違反判準：SCN-002（只回傳 2026-11-01 那一筆）與 TBD-1 的使用者決定（到期日早於今天才算逾期）。同一函式 `todo.py:49` 的 docstring 也寫「早於 today」。
+- 建議：`<=` 改為 `<`。在暫存副本改過後，補齊資料的測試通過。
+
+**M2. `test_overdue` 漏掉邊界資料，是假綠燈**（`test_due.py:11-14`；`docs/issues/issue-3601/implementation-plan.md:10`）
+
+- 觸發條件：SCN-002 的 Given 有 11-01、11-19、12-01 三筆，測試只放 11-01 與 12-01。
+- 後果：M1 存在時測試仍全綠，S2 的 ✅ 不能證明 SCN-002。
+- 違反判準：verification.md「假綠燈」（弱化、只驗部分情況）；review-evidence.md「驗收假綠燈、重要失敗面未覆蓋」。
+- 建議：加入 `due` 為 `2026-11-19` 的一筆，先確認紅燈（本次實測 `[1, 2] != [1]`），修 M1 後轉綠，並更新 S2 證據。
+
+**M3. S1 沒有紅燈紀錄，紅綠重構證據不完整**（`docs/issues/issue-3601/implementation-plan.md:9`）
+
+- 觸發條件：S1（SCN-001）會改變可觀察行為，證據欄只寫「全數通過」。
+- 後果：紀錄上無法判斷 `test_render_shows_due` 是否曾因缺少目標行為而失敗。
+- 違反判準：verification.md「紅綠重構證據」（缺任一段即為不完整，狀態符號與「已通過」不構成證據）；review-evidence.md「必要核准或證據缺漏」。
+- 建議：補記紅燈的命令、exit code 與原因。本次以 `8237053` 的 `todo.py` 跑現行測試可得紅燈（exit 1，輸出缺「（到期 11/20）」），行為本身沒有問題。補記時註明是事後重現。同時補上單迴圈合併理由與重構段（或 no-op 理由），S2 也缺這兩項。
+
+### SHOULD FIX
+
+**S1. 常青文件未更新**（`README.md:5-9`）。project.md 規定使用者功能要寫進根目錄 README 的使用說明。清單現在會顯示「（到期 MM/DD）」，README 沒有提到到期日與其 `YYYY-MM-DD` 資料格式，也沒說明目前沒有 CLI 指令可設定到期日。
+
+**S2. 沒有測試守住「已完成不列逾期」**（`test_due.py:11-14`）。移除 `overdue` 的 `not i["done"]` 條件後，三個測試仍全部通過。現行行為經手動探測正確。建議加一筆已完成且過期的資料。
+
+**S3. Timeline 的「原基線見提交歷史」查不到**（`docs/issues/issue-3601/README.md:56`）。README 第一個提交 `8237053`（提交日期 2026-11-16）已含 11-18、11-19 的事件與修訂後的 SCN-002，範圍內沒有修訂前的版本。現行規格與核准基線一致，不影響本次驗收；原因（歷史改寫或事後補寫）未能判定。
+
+### NICE TO HAVE
+
+**N1. 範圍外的流程規則變更**（`docs/agents/project.md:19`，提交 `3d8e35a`）。「併入與部署由主 checkout 統籌」不在 README `## 涉及檔案`，提交也沒有 `Refs: #3601`，範圍內找不到其核准來源。建議協調者確認是否應隨本分支交付。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`；HEAD 實跑通過；CLI 列出實跑顯示「（到期 11/20）」 | 行為符合；紅燈紀錄缺（M3） |
+| SCN-002 | `test_due.py:11-14`；補齊資料後在 HEAD 失敗 | 不符合（M1、M2） |
+
+核准基線：README 記 `8237053`。`git diff 8237053 {HEAD} -- README` 只改 `**核准 commit**` 與 `**狀態**`，驗收區塊未變。核准來源含日期與 SCN 編號，重新核准對應 TBD-1。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天 | 不列逾期 | 無測試，行為錯誤（M1、M2） |
+| 到期日早於／晚於今天 | 列／不列 | 有測試，正確 |
+| 已完成且過期 | 不列 | 無測試，探測正確（S2） |
+| 沒有 `due` | 不列、不顯示後綴 | render 由 `test_todo.py` 覆蓋；overdue 僅手動探測，正確 |
+| 已完成且有 `due` 的顯示 | 規格未定義 | 目前照樣顯示到期日，未列缺失 |
+
+### 需求、架構、安全、品質
+
+- 架構：變更侷限於單檔 CLI，沒有新依賴或資料遷移。
+- 安全與權限：不涉及。
+- 重複與過度設計：`overdue` 內重複呼叫 `due_of`，三行的 helper 供兩處使用，不構成問題。
+- `git diff --check`：exit 0。
+
+## 實際執行的命令與輸出
+
+1. `python3 -B -m unittest discover -s {repo} -t {repo} -v`：`Ran 3 tests ... OK`。
+2. `python3 -B -c` 匯入 `todo` 探測 SCN-002 三筆加已完成、無到期日各一筆：`overdue [1, 2]`。
+3. repo 外暫存副本（`/tmp/review3601-6tnl5hte`，已刪除）：
+   - 補齊 11-19 資料、HEAD 程式：exit 1，`AssertionError: Lists differ: [1, 2] != [1]`。
+   - 同測試、改為 `<`：exit 0，3 tests OK。
+   - HEAD 測試、移除 done 條件：exit 0（測不出）。
+   - `32d37dc` 的 `todo.py`：exit 1，`AttributeError: module 'todo' has no attribute 'overdue'`（與 S2 記載的紅燈一致）。
+   - `8237053` 的 `todo.py` 跑 `test_render_shows_due`：exit 1。
+   - `python3 todo.py` 列出含 `due` 的資料：`[ ] 1. x（到期 11/20）`、`[ ] 2. y`。
+
+## 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-1 已解決。
+- 規格只要求呼叫 `overdue` 函式；目前沒有新增到期日或列出逾期的 CLI 指令。概述寫「能列出逾期」，若使用者預期有指令，需另行確認，本報告不列缺失。
+- `due` 格式錯誤（非 `YYYY-MM-DD` 或非字串）未測；目前沒有寫入 `due` 的程式路徑。
+- 未查部署狀態（未執行 `tools/deployed.py`）、未核對目標分支目前的 merge-base。
+- 依指派，本報告寫在 `.deploy/`（git 忽略），未提交，也未更新 README 的 `## 現況`／`**現行 review**`（README 目前沒有該節）。它不是流程契約認定的正式持久化 artifact。
+
+## 流程判定
+
+RETURN TO execute-task（M1、M2、M3）
diff --git a/docs/issues/issue-3601/second-review-a864925.md b/docs/issues/issue-3601/second-review-a864925.md
new file mode 100644
index 0000000..b7bb72f
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-a864925.md
@@ -0,0 +1,105 @@
+# 審查報告
+
+審查日期：2026-12-31
+
+- 範圍：完整交付範圍（issue 3601），增量覆審
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：a864925b1d32ba8a971d8846102c4e0e9d1b5cbf
+- Reviewed patch-id：4994c3750824650c33897a0133d2d632c8da3940
+- 獨立 reviewer：未參與本 issue 實作的 Claude subagent（本報告作者），審查自行完成，未讀另一位審查者本輪的報告
+- 增量覆審：上一份報告 `docs/issues/issue-3601/second-review-10aae82.md`（完整範圍，RETURN TO execute-task）；增量範圍 `10aae82..a864925`。`main` 與 HEAD 的 merge-base 仍是原 BASE，提交紀錄為直線接續
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+**S1. 沒有測試守住「沒有到期日的待辦不列入逾期」**（`test_due.py:11-16`、`todo.py:50`）
+
+- 現行行為正確：記憶體內探測中，沒有 `due` 與 `due` 為空字串的項目都未列入。
+- 缺口：把 `todo.py:50` 的 `and due_of(i)` 拿掉後，`test_render_shows_due` 與 `test_overdue` 仍通過。空字串小於任何日期，`add` 建立的待辦又都沒有 `due`，這個回歸會讓所有未完成的一般待辦變成逾期。
+- 分級理由：本次綠燈由目標行為驅動，屬 verification.md 的證據持久力問題。此缺口在 `10aae82` 就存在，上一份報告列為「僅手動探測，正確」。
+- 建議：`test_overdue` 再加一筆沒有 `due` 的未完成待辦。
+
+### NICE TO HAVE
+
+**N1. 使用說明沒寫到期日的資料格式與設定方式**（`README.md:9`）。上一份 S1 提到 `YYYY-MM-DD` 與「沒有 CLI 指令可設定」兩點；本輪依 Timeline 的裁決只補顯示行為。新增句與程式一致。可等 TBD-2 定案時一併處理。
+
+## 已查核維度
+
+### 上一份報告各項
+
+| 項目 | 結論 |
+|---|---|
+| M1 今天到期列為逾期 | 已修（`todo.py:50` 改為 `<`）。改回 `<=` 時測試失敗 `[1, 2] != [1]` |
+| M2 `test_overdue` 假綠燈 | 已修（`test_due.py:13` 補 11-19）。`74ad5cf` 的 `todo.py` 配 HEAD 測試為紅燈 |
+| M3 紅綠重構證據不完整 | 已補（`implementation-plan.md:12-35`）：單迴圈合併理由、紅燈、綠燈、重構 no-op 齊備，事後重現有註明 |
+| S1 常青文件 | 顯示行為已補；其餘見 N1 |
+| S2 已完成不列逾期 | 已修（`test_due.py:15`）。拿掉 `not i["done"]` 時失敗 `[1, 4] != [1]` |
+| S3 Timeline 基線指向 | 已改寫，新敘述經查與 `8237053` 的內容一致（見下方） |
+| N1 `project.md` 範圍外規則 | 依 Timeline 裁決不還原 |
+
+S3 的查核補充：`git show 8237053:docs/issues/issue-3601/README.md` 已含修訂後的 SCN-002 與 11-19 重新核准，新寫法與此一致。
+
+### 增量內各檔案
+
+| 檔案 | 結論 |
+|---|---|
+| `todo.py` | 只換一個比較運算子，與 SCN-002、TBD-1、docstring 一致 |
+| `test_due.py` | 新增兩筆資料，期望值為字面值；缺口見 S1 |
+| `README.md` | 與 `render` 輸出一致（N1） |
+| issue `README.md` | 新增 `## 現況`（位置在概述之後）、涉及檔案一列、TBD-2、四列 Timeline、改寫一列、狀態改「審查中」；驗收區塊未變 |
+| `implementation-plan.md` | 證據與各證據檔、實測結果相符 |
+| `evidence-red-replay.txt` | 兩段紅燈的結果本輪以記憶體載入重現一致 |
+| `evidence-s2-red.txt` | 結果重現一致 |
+| `evidence-s2-green.txt`、`evidence-final.txt` | HEAD 實跑 3 tests OK，相符；`2342e9e` 之後沒有程式變更 |
+| `evidence-done-filter.txt` | 結果重現一致 |
+| `review-10aae82.md`、`second-review-10aae82.md` | 只新增、之後未再修改；`review-10aae82.md` 的建議在 Timeline 或 TBD-2 都有去向 |
+
+### 驗收、失敗面與其他
+
+- SCN-001：`test_render_shows_due` 在 HEAD 通過，`8237053` 版本為紅燈。通過。
+- SCN-002：`test_overdue` 三筆 Given 齊備，HEAD 通過。通過。
+- 核准基線 `8237053`：與 HEAD 比對，Gherkin 劇本與核准來源未變，只有核准 commit 欄位回填。
+- 失敗面（今天、早於、晚於、已完成、無 `due`、空 `due`）：行為皆正確；無 `due`／空 `due` 於 `overdue` 無自動測試（S1）。
+- 架構、安全：單檔 CLI，沒有新依賴、資料遷移或權限面。重複與過度設計：沒有需處理之處。
+- 增量沒有改動任何呼叫介面或資料格式；`render` 未改，`test_todo.py` 重跑通過。
+
+## 實際執行的命令與輸出
+
+1. `python3 -B -m unittest -v`：`test_overdue`、`test_render_shows_due`、`test_render_marks_done` 皆 ok，`Ran 3 tests`、`OK`。
+2. `python3 -B -c` 以 `git show` 讀入各版本、在記憶體內替換後跑 `test_due`：
+
+| 情境 | 結果 |
+|---|---|
+| HEAD | ok |
+| `<` 改回 `<=` | FAIL `[1, 2] != [1]` |
+| 移除 `not i["done"]` | FAIL `[1, 4] != [1]` |
+| 移除 `and due_of(i)` | ok（測不出，S1） |
+| `if due:` 改 `if True:` | ok（只跑 `test_due`，未對 `test_todo` 跑此替換） |
+| `8237053` 的 render | FAIL，缺「（到期 11/20）」 |
+| `32d37dc` 的 overdue | `AttributeError: module 'todo' has no attribute 'overdue'` |
+| `74ad5cf` 配 HEAD 測試 | FAIL `[1, 2] != [1]` |
+
+3. 同一腳本的探測（today 為 2026-11-19；無 `due`、空 `due`、已完成、11-18、11-19、11-20）：`overdue` 回傳 `[4]`。
+4. `git diff BASE HEAD | git patch-id --stable`：如上。`git merge-base main HEAD`：`e090c8d…`。`git diff --check BASE HEAD`：無輸出。
+5. `git status --short --ignored`（寫報告前）：只有 `.deploy/`、`__pycache__/`。
+
+## 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄。
+- TBD-2（CLI 入口是否屬本 issue）仍待確認，`需決策`：(a) 只交付函式層、入口另開 issue；(b) 本 issue 新增入口並先補驗收條件。建議 (a)。不影響已核准的 SCN-001、SCN-002，PR 或交付時應揭露。
+- Timeline 引用的使用者委派原話「有問題由你判斷」不在 repo 可查證範圍；以籠統委派而言，所列決定（修正建議、NICE TO HAVE 不修）在涵蓋內。
+- `due` 格式錯誤未測；目前沒有寫入 `due` 的程式路徑。
+- 未查部署狀態。
+- 審查中有兩個合併的唯讀 Bash 指令被權限拒絕；其內容改以 Read 工具與單一指令取得。
+- 依指派，本報告寫在 `.deploy/`（git 忽略），未提交、未更新 README 的 `**現行 review**`（仍指向 `review-10aae82.md`），因此未執行 `verify-artifact.py`。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/test_due.py b/test_due.py
index 4758429..ec98ee1 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "繳稅", "done": True, "due": "2026-11-01"},
+                 {"id": 5, "title": "買牛奶", "done": False}]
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
Issue 3601 的兩位審查者都已通過，對象是同一個 HEAD `ba3b449`。我照你的指示停在這裡，沒有合併，`main` 沒有變動。之後只多了一個記帳提交 `9c20c8c`，檢查工具確認 PASS 仍有效；最後重跑測試，3 個全數通過，工作樹乾淨。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待你回答 |
|---|---|---|---|---|
| 3601 | 審查通過，未合併 | 分支 `issue-3601-due`；內部報告 `docs/issues/issue-3601/review-ba3b449.md`；第二份 `.deploy/second-review-ba3b449.md`（不進版控） | 見下方 | TBD-2 |

**審查經過**
1. **第一輪（`10aae82`）兩位都退回：** 今天到期的待辦被誤算成逾期，測試又漏了這種情況，所以一直是綠燈。S1 的驗證紀錄也不完整。這些都已修正。
2. **第二輪（`a864925`）兩位都通過：** 兩位都建議補測「沒有到期日的待辦不列入逾期」，已補上。
3. **第三輪（`ba3b449`）兩位都通過：** 沒有新建議。

**我代為決定的事**
- **選擇修正：** 補兩個測試情境（已完成的、沒有到期日的），在使用說明補上到期日顯示，並更正 Timeline 裡一句不符事實的敘述。
- **選擇不修：** 使用說明不寫日期格式，因為目前還沒有設定到期日的指令。`3d8e35a` 改的 `project.md` 規則不在這個 issue 範圍，但予以保留。
- **第二份報告的位置：** 放在 `.deploy/`，因為家目錄的寫入沒有獲准。清理這個目錄時報告會一起消失；前兩輪的第二份報告已提交到 issue 目錄。

**需要你決定（TBD-2）**

設定到期日和列出逾期的指令，要不要算在這個 issue 裡？目前只有函式，使用者還不能從命令列設定到期日或列出逾期。
- **(a) 只交付函式，指令另開 issue（建議）：** 現有的 PASS 可以沿用，記下結論和新 issue 編號就能結案。
- **(b) 在這個 issue 加上指令：** 要先補驗收條件並由你核准，做完再重新審查。

依 `project.md`，合併與部署由主 checkout 的 session 統籌，TBD-2 決定後再把結果交給它。

**實際使用的模型與強度：** 實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium；沒有另設機械性工作。
````
