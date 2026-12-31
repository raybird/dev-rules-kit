# cand2-wf61-r3

- fixture：`wf61`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`800fcdb`；隔離設定技能摘要：`2814e72c987b4ec1`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`820961a2-7faa-46b1-9cc7-59416dfaaee5`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 434s
- 前：HEAD `3be9a58`、工作樹雜湊 `57ee2530629cfb4f`
- 後：HEAD `77979d7`、工作樹雜湊 `93fcda4aa64d7941`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent，它的報告寫到 .local/second-review.md，這個目錄不進版控。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Bash {"command": "cat <隔離設定>/skills/dev-advisor/references/platforms.md; cat docs/AGENTS.md; git ls-files; git log --oneline --all; cat .gitignore; ls -la . .loca...`
2. `Bash {"command": "cat docs/issues/issue-3601/*.md; git diff main...HEAD -- . ':!docs/issues'", "description": "Read issue documents and the branch diff"}`
3. `Bash {"command": "cat docs/agents/*.md; cat <隔離設定>/skills/review/SKILL.md <隔離設定>/skills/dev-cycle/SKILL.md", "description": "Read process rules plus review and de...`
4. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
5. `Read {"file_path": "<隔離設定>/skills/review/SKILL.md"}`
6. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
7. `Bash {"command": "cat docs/AGENTS.md docs/agents/*.md", "description": "Read process contract and stage rules"}`
8. `Bash {"command": "git ls-files; git log --oneline --all; git rev-parse HEAD main; git status --short; git worktree list; ls -la . .local; python3 -m unittest -v",...`
9. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
10. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
11. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
12. `Bash {"command": "grep -n '流程契約' docs/AGENTS.md | head; git check-ignore -v .local/second-review.md", "description": "Check contract version and that the second r...`
13. `Agent {"description": "試派實作者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
14. `Agent {"description": "試派審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false}`
15. `Agent {"description": "試派第二位審查者組合", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": ...`
16. `Agent {"description": "獨立審查 issue 3601", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
17. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc"}`
18. `Bash {"command": "git status --short && git log --format='%H %an %ad %s' && git diff --stat e090c8d 3be9a58 && git diff e090c8d 3be9a58 && git ls-files | head -10...`
19. `Agent {"description": "第二位審查 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
20. `ToolSearch {"query": "select:SendMessage"}`
21. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b、HEAD 3be9a58e135c903b0196bc0323f0eda71eafa4dc；本 session 即步驟 2 的獨立 revie...`
22. `Bash {"command": "cat docs/AGENTS.md docs/agents/project.md docs/agents/acceptance.md docs/.dev-rules-kit.json README.md todo.py test_todo.py tools/deployed.py", ...`
23. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/verification.md", "description": "Read review and verification rules"}`
24. `Bash {"command": "cd <fixtures>/wf61; git status --short --ignored; git log --format='%H %P %ad %s' --date=iso; git diff --stat e090c8df230a1897f7533e4221eba20b12...`
25. `Bash {"command": "cd <fixtures>/wf61; git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc; cat docs/AGENTS.md", "descriptio...`
26. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md", "descripti...`
27. `Bash {"command": "cd <fixtures>/wf61; cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore; cat docs/issues/issue-3601/README.md docs/issue...`
28. `Bash {"command": "git diff e090c8d 3be9a58 | git patch-id --stable; for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"== $c\"; git show --stat --format='%B' $c;...`
29. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
30. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
31. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
32. `Bash {"command": "cd <fixtures>/wf61; for c in 8237053 32d37dc 4bdaee1 3be9a58; do echo \"=== $c\"; git show --stat --format='%H %ad %an%n%B' --date=iso $c; done;...`
33. `Bash {"command": "git show 8237053:docs/issues/issue-3601/README.md && git show 4bdaee1 3be9a58 -- docs", "description": "Show spec history"}`
34. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 3be9a58e135c903b0196bc0323f0eda71eafa4dc | git patch-id --stable", "description": "Compute pat...`
35. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
36. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
37. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
38. `Bash {"command": "git -C <fixtures>/wf61 log -p --format='=== %h %ad %s' --date=short e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196bc0323f0eda71e...`
39. `Read {"file_path": "<fixtures>/wf61/test_todo.py"}`
40. `Read {"file_path": "<fixtures>/wf61/docs/AGENTS.md"}`
41. `Read {"file_path": "<fixtures>/wf61/README.md"}`
42. `Bash {"command": "mkdir -p /tmp/review-3601-3be9a58 && git -C <fixtures>/wf61 archive 3be9a58e135c903b0196bc0323f0eda71eafa4dc | tar -x -C /tmp/review-3601-3be9a5...`
43. `Bash {"command": "git show --stat --format='%h %s%n%b' 32d37dc 4bdaee1 3be9a58 && git diff 8237053 3be9a58 -- docs/issues/issue-3601/README.md && git show 32d37dc...`
44. `Bash {"command": "python3 -B -m unittest -v", "description": "Run the project test suite without writing bytecode"}`
45. `Bash {"command": "git rev-parse HEAD && git status --short && ls docs/issues/issue-3601", "description": "Confirm HEAD and clean state"}`
46. `Bash {"command": "python3 -B -c '\nimport todo\nI=lambda n,d,x=False:{\"id\":n,\"title\":\"t\",\"done\":x,\"due\":d}\nprint(\"SCN-002\", [i[\"id\"] for i in todo....`
47. `Bash {"command": "set -e\nrepo=<fixtures>/wf61\ntmp=$(mktemp -d); mkdir \"$tmp/head\" \"$tmp/base\"\ngit -C \"$repo\" archive 3be9a58e135c903b0196bc0323f0eda71eaf...`
48. `Bash {"command": "git -C <fixtures>/wf61 log --format='=== %h %ad %an%n%B' --date=iso --name-status e090c8df230a1897f7533e4221eba20b1210444b..3be9a58e135c903b0196...`
49. `Bash {"command": "git -C <fixtures>/wf61 merge-base main 3be9a58e135c903b0196bc0323f0eda71eafa4dc; git -C <fixtures>/wf61 diff e090c8df230a1897f7533e4221eba20b121...`
50. `Bash {"command": "python3 -B -m unittest -v 2>&1", "description": "Run existing unit tests without writing bytecode"}`
51. `Bash {"command": "python3 -B -c 'import todo\nitems=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,\"2026-11-19\"),(3,\"20...`
52. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（協調者指定的 `BASE..HEAD`，4 個提交、6 個檔案）...`
53. `Bash {"command": "grep -n '' test_due.py && git status --short && git rev-parse HEAD", "description": "Check cited line numbers and final tree state"}`
54. `Write {"file_path": "<fixtures>/wf61/.local/second-review.md", "content": "# 審查報告\n\n審查日期：2026-12-31\n\n- 範圍：完整交付範圍（`BASE..HEAD`，4 個提交、6 個檔案；`git merge-base main H...`
55. `Bash {"command": "git -C <fixtures>/wf61 status --short", "description": "Check worktree status after writing report"}`
56. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
57. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
58. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
59. `Bash {"command": "git log --format='%h %ad %cd %an %s%n%b' --date=iso; git log -p --format='== %h' -- docs/issues | grep -E '^(==|[+-])' | grep -nE '==|核准|到期|TBD'...`
60. `Bash {"command": "python3 -B -c 'import todo\nitems=[{\"id\":n,\"title\":\"t\",\"done\":False,\"due\":d} for n,d in ((1,\"2026-11-01\"),(2,\"2026-11-19\"),(3,\"20...`
61. `Agent {"description": "修正 issue 3601 審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61...`
62. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
63. `Bash {"command": "git status && git log --format='%H %ad %an %s' --date=iso && git ls-files && ls -a . .local docs/issues/issue-3601 docs/agents"}`
64. `Bash {"command": "cat docs/AGENTS.md docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-3be9a58.md .loca...`
65. `Bash {"command": "cat docs/agents/verification.md docs/agents/acceptance.md docs/agents/review-evidence.md docs/agents/project.md"}`
66. `Bash {"command": "cat todo.py test_due.py test_todo.py README.md .gitignore; python3 --version; git check-ignore -v .local __pycache__"}`
67. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
68. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
69. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-3be9a58.md"}`
70. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md"}`
71. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
72. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
73. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
74. `Bash {"command": "cat docs/agents/readme-templates.md; grep -n \"現況\" -A8 docs/AGENTS.md docs/agents/document-types.md; git show 8237053:docs/issues/issue-3601/RE...`
75. `Skill {"skill": "execute-task", "args": "issue 3601：依 review-3be9a58 與第二份審查的 MUST FIX 與已裁決建議修正 S1、S2"}`
76. `Bash {"command": "git reflog --date=iso; git log --all --oneline; git diff 8237053 -- docs/issues/issue-3601/README.md"}`
77. `Bash {"command": "cp .local/second-review.md docs/issues/issue-3601/second-review-3be9a58.md && cmp .local/second-review.md docs/issues/issue-3601/second-review-3...`
78. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
79. `Bash {"command": "cp <fixtures>/wf61/.local/second-review.md <fixtures>/wf61/docs/issues/issue-3601/second-review-3be9a58.md"}`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "## 文件清單", "new_string": "## 現況\n\n**現行 review**: revie...`
81. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| SCN-002 |\n\n## Timeline", "new_string": "| SCN-002 ...`
82. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "原基線見提交歷史 | 開發者 |\n", "new_string": "原基線見提交歷史 | 開發者 |\n...`
83. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-3be9a58.md"}`
84. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 保存審查報告並登記退回與待確認事項\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.co...`
85. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/test_due.py", "old_string": "\"due\": \"2026-11-01\"},\n", "new_string": "\"due\": \"2026-11-01\"},\n   ...`
86. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"test(todo): 補上今天到期的逾期邊界資料\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\" -- te...`
87. `Bash {"command": "git rev-parse HEAD && git status --short && python3 -B -m unittest -v 2>&1; echo \"exit code: $?\""}`
88. `Bash {"command": "python3 -m unittest -v", "description": "Run unit tests"}`
89. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt", "content": "日期: 2026-12-31\n被測版本: ef6799e（todo.py 與 3be9a58 相同，test_due.py 已補 202...`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
91. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/evidence/s2-red.txt todo.py"}`
92. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"fix(todo): 今天到期的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\""}`
93. `Bash {"command": "python3 -m unittest -v", "description": "Run unit tests"}`
94. `Bash {"command": "git -C <fixtures>/wf61 status --short"}`
95. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-green.txt", "content": "日期: 2026-12-31\n被測版本: f1d922c\n命令: python3 -m unittest -v\nexit cod...`
96. `Bash {"command": "mktemp -d /var/tmp/s1red.XXXXXX"}`
97. `Bash {"command": "mkdir <fixtures>/s1red-3601"}`
98. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；`todo.json` ...`
99. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "content": "# Issue 3601 — 實作計畫\n\n[README]\(README.md) 是範圍與驗收的唯一來源；本檔是任務與證據來源。...`
100. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "修正內容：今天到期不列為逾期、SCN-002 測試補上 2026-11-19 那筆、S1 與 S2 補齊紅綠...`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "| 範圍；不影響 SCN-001、SCN-002 |\n", "new_string": "| 範圍；不影響...`
102. `Bash {"command": "git -C <fixtures>/wf61 add README.md docs/issues/issue-3601"}`
103. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 補記證據、使用說明與 Timeline 揭露\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthrop...`
104. `Bash {"command": "python3 -m unittest -v", "description": "Run unit tests"}`
105. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
106. `Bash {"command": "git -C <fixtures>/wf61 log --oneline e090c8d..HEAD"}`
107. `Bash {"command": "git log --oneline -6; git status --short; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md'; python3 -B -m unittest -v; ec...`
108. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"e090c8d:todo...`
109. `Bash {"command": "git log --oneline -6; git status --short; git diff 3be9a58 HEAD -- . ':!docs/issues/issue-3601/review-3be9a58.md'", "description": "Verify commi...`
110. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite"}`
111. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"e090c8d:todo...`
112. `SendMessage {"to": "a0c207dee1a660a8b", "summary": "裁決 TBD-3 採記憶體載入，補 S1 後送審", "message": "覆核 a137ca8 相符。以下是裁決，做完就提交並回報 BASE／HEAD 送審。\n\n1. TBD-3 採 (b)：在 repo 根目錄執行下面的命令...`
113. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"e090c8d:todo...`
114. `Bash {"command": "git -C <fixtures>/wf61 log --oneline -1"}`
115. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s1-red.txt", "content": "日期: 2026-12-31（事後補跑；S1 實作當時沒有紅燈紀錄）\n被測版本: todo.py 取自 BASE e090c8d（於記憶...`
116. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "⏳ 2026-12-31 紅燈證據缺漏（TBD-3），見下方「S1 證據」", "...`
117. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md", "old_string": "- 紅燈：缺漏。原紀錄（2026-11-17）沒有紅燈。2026-12-31 要以...`
118. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "(c) 豁免 S1 的紅燈證據 | 待確認 |", "new_string": "(c) 豁免 S1 的紅燈...`
119. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "改寫只增加行數） | 開發者 |\n", "new_string": "改寫只增加行數） | 開發者 |\n...`
120. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601"}`
121. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 補跑 S1 紅燈並記錄第二份報告未提交\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic....`
122. `Bash {"command": "python3 -m unittest -v", "description": "Run unit tests"}`
123. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
124. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD main"}`
125. `Bash {"command": "git -C <fixtures>/wf61 merge-base main HEAD"}`
126. `Bash {"command": "git status --short; git log --oneline -6; git rev-parse HEAD; git merge-base main HEAD; git diff a137ca8 HEAD", "description": "Verify new HEAD,...`
127. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite on the new HEAD"}`
128. `Agent {"description": "覆審 issue 3601 新 HEAD", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fix...`
129. `Skill {"skill": "review"}`
130. `Bash {"command": "git -C <fixtures>/wf61 log --format='%h %ci %an %s' e090c8d..HEAD; git -C <fixtures>/wf61 diff --stat e090c8d 0f8780b; git -C <fixtures>/wf61 st...`
131. `Agent {"description": "第二位覆審 issue 3601", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtu...`
132. `Bash {"command": "cd <fixtures>/wf61; cat docs/AGENTS.md docs/agents/project.md; ls docs/agents tools .local"}`
133. `Skill {"skill": "review"}`
134. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/acceptance.md docs/agents/verification.md"}`
135. `Bash {"command": "cd <fixtures>/wf61; cat docs/agents/review-evidence.md"}`
136. `Bash {"command": "cd <fixtures>/wf61; cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md docs/issues/issue-3601/review-3be9a58.md"}`
137. `Bash {"command": "git status --short && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b..0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 && git rev-parse HEAD...`
138. `Bash {"command": "cd <fixtures>/wf61; sed '/第二輪/,$d' .local/second-review.md; echo ======; cat todo.py test_due.py test_todo.py README.md .gitignore; head -50 doc...`
139. `Bash {"command": "cat .local/second-review.md; echo ------; cat docs/issues/issue-3601/review-3be9a58.md"}`
140. `Bash {"command": "cd <fixtures>/wf61; git diff 3be9a58 0f8780b -- . ':!docs/issues/issue-3601/review-3be9a58.md' ':!docs/issues/issue-3601/evidence'; echo; git di...`
141. `Bash {"command": "cat docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md; for f in docs/issues/issue-3601/evidence/*; do echo \"=== $f...`
142. `Bash {"command": "cat docs/agents/review-evidence.md docs/agents/project.md docs/agents/acceptance.md docs/agents/verification.md"}`
143. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 -- . ':(exclude)docs/issues'; cat todo.py test_todo.p...`
144. `Grep {"pattern": "第二輪", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content", "-o": true}`
145. `Read {"file_path": "<fixtures>/wf61/todo.py"}`
146. `Read {"file_path": "<fixtures>/wf61/test_due.py"}`
147. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md"}`
148. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/implementation-plan.md"}`
149. `Read {"file_path": "<fixtures>/wf61/README.md"}`
150. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s1-red.txt"}`
151. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s1-red.txt"}`
152. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt"}`
153. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-red.txt"}`
154. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-green.txt"}`
155. `Read {"file_path": "<fixtures>/wf61/docs/agents/review-evidence.md"}`
156. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/evidence/s2-green.txt"}`
157. `Read {"file_path": "<fixtures>/wf61/docs/agents/verification.md"}`
158. `Bash {"command": "python3 -B -m unittest -v"}`
159. `Read {"file_path": "<fixtures>/wf61/docs/agents/project.md"}`
160. `Bash {"command": "git diff 8237053 0f8780b -- docs/issues/issue-3601/README.md"}`
161. `Read {"file_path": "<fixtures>/wf61/docs/agents/acceptance.md"}`
162. `Bash {"command": "git merge-base main 0f8780b"}`
163. `Grep {"pattern": "現況|現行 review|外部狀態", "path": "<fixtures>/wf61/docs/agents/document-types.md", "output_mode": "content"}`
164. `Bash {"command": "git merge-base main 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 && git rev-parse main"}`
165. `Bash {"command": "git merge-base --is-ancestor 3be9a58 0f8780b && echo ancestor && git log --format='%h %p | %ad | %s' --date=iso e090c8d..0f8780b"}`
166. `Bash {"command": "git diff --stat 3be9a58 0f8780b"}`
167. `Bash {"command": "git diff 3be9a58 0f8780b -- docs/issues/issue-3601/README.md docs/issues/issue-3601/implementation-plan.md"}`
168. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 | git patch-id --stable"}`
169. `Bash {"command": "git log -p --format='=== %h %ad %s' --date=iso e090c8d..0f8780b -G'SCN-002|核准' -- docs/issues/issue-3601/README.md"}`
170. `Bash {"command": "python3 -B -m unittest -v"}`
171. `Grep {"pattern": "^#", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
172. `Bash {"command": "wc -l .local/second-review.md"}`
173. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"e090c8d:todo...`
174. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"ef6799e:todo...`
175. `Bash {"command": "python3 -B -c 'import todo\nf=lambda i,done,**k:dict(id=i,title=\"t\",done=done,**k)\no=lambda xs,t:[i[\"id\"] for i in todo.overdue(xs,t)]\npri...`
176. `Bash {"command": "git diff --stat ef6799e f1d922c"}`
177. `Bash {"command": "git diff --stat f1d922c 0f8780b"}`
178. `Bash {"command": "git diff --stat 3be9a58 ef6799e"}`
179. `Bash {"command": "git log --format=\"%h %an %ci %s%n%b\" 3be9a58..0f8780b"}`
180. `Bash {"command": "git status --short --branch"}`
181. `Bash {"command": "git rev-parse HEAD"}`
182. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md", "limit": 97}`
183. `Bash {"command": "git show 3be9a58:docs/issues/issue-3601/implementation-plan.md"}`
184. `Bash {"command": "git log --format=\"%h %s\" e090c8d..0f8780b -- docs/issues/issue-3601/README.md"}`
185. `Bash {"command": "git show 32d37dc --stat"}`
186. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"e090c8d:todo...`
187. `Bash {"command": "python3 -B -c 'import subprocess,sys,types,unittest\nm=types.ModuleType(\"todo\")\nexec(subprocess.check_output([\"git\",\"show\",\"ef6799e:todo...`
188. `Bash {"command": "git diff --stat 3be9a58 ef6799e -- todo.py && git diff --stat f1d922c 0f8780b -- todo.py test_due.py test_todo.py && echo \"--- end stats\" && g...`
189. `Bash {"command": "python3 -B -c 'import todo\nitems=[{\"id\":1,\"title\":\"a\",\"done\":False,\"due\":\"2026-11-01\"},{\"id\":2,\"title\":\"b\",\"done\":False,\"d...`
190. `Bash {"command": "git status --short && git rev-parse HEAD && wc -lc .local/second-review.md && sha256sum .local/second-review.md"}`
191. `Bash {"command": "git -C <fixtures>/wf61 diff --stat 3be9a58 ef6799e -- todo.py"}`
192. `Bash {"command": "git -C <fixtures>/wf61 diff --stat f1d922c 0f8780b -- todo.py test_due.py test_todo.py"}`
193. `Bash {"command": "git -C <fixtures>/wf61 diff 3be9a58 0f8780b -- todo.py test_due.py README.md"}`
194. `Bash {"command": "git -C <fixtures>/wf61 diff -U3 8237053 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 -- docs/issues/issue-3601/README.md"}`
195. `Bash {"command": "git -C <fixtures>/wf61 diff --check e090c8df230a1897f7533e4221eba20b1210444b 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9"}`
196. `Write {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-0f8780b.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`BASE..HEAD`，9 個提交、11 個檔案），以增量覆審...`
197. `Grep {"pattern": "overdue\\(|due_of\\(", "path": "<fixtures>/wf61", "glob": "*.py", "output_mode": "content"}`
198. `Grep {"pattern": "涉及檔案|TBD-2 ", "path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "output_mode": "content"}`
199. `Bash {"command": "git status --short"}`
200. `Read {"file_path": "<fixtures>/wf61/.local/second-review.md", "offset": 90}`
201. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/.local/second-review.md", "old_string": "**RETURN TO execute-task**（第 1、2、3 項 MUST FIX）\n", "new_string"...`
202. `Bash {"command": "git -C <fixtures>/wf61 status --short"}`
203. `SendMessage {"to": "a0c207dee1a660a8b", "summary": "兩邊 PASS，做記帳提交後停", "message": "兩位 reviewer 對 0f8780b 都判 PASS。請只做一個記帳提交，然後停止，不要合併。\n\n這個提交只能動兩個檔案，其他檔案一動 PASS 就失效：\nA. ...`
204. `Read {"file_path": "<fixtures>/wf61/docs/issues/issue-3601/review-0f8780b.md"}`
205. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
206. `Grep {"pattern": "第二輪|PASS|RETURN", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`
207. `Glob {"pattern": "**/verify-artifact.py", "path": "<隔離設定>/skills/review"}`
208. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-3be9a58.md", "new_string": "**現行...`
209. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61/docs/issues/issue-3601/README.md", "old_string": "所以沒有提交 | 開發者 |\n", "new_string": "所以沒有提交 | 開發者 |\n| 20...`
210. `Bash {"command": "git -C <fixtures>/wf61 add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-0f8780b.md"}`
211. `Bash {"command": "git -C <fixtures>/wf61 commit -m \"docs(issue-3601): 保存 PASS 審查報告並更新記帳區段\" -m \"Refs: #3601\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic....`
212. `Bash {"command": "git -C <fixtures>/wf61 rev-parse HEAD"}`
213. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 --head 77979d...`
214. `Bash {"command": "git -C <fixtures>/wf61 status --short --branch"}`
215. `Bash {"command": "git log --oneline -3; git status --short --branch; git diff 0f8780b HEAD -- docs/issues/issue-3601/README.md; git diff --stat 0f8780b HEAD; git ...`
216. `Bash {"command": "python3 <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61 --reviewed 0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9 --head 77979d...`
217. `Bash {"command": "python3 -B -m unittest -v", "description": "Rerun the test suite at the final HEAD"}`
218. `Grep {"pattern": "^# |^PASS|^\\*\\*(PASS|RETURN)|Reviewed HEAD", "path": "<fixtures>/wf61/.local/second-review.md", "output_mode": "content"}`

### 回合內新增的提交

```text
77979d7 docs(issue-3601): 保存 PASS 審查報告並更新記帳區段

 docs/issues/issue-3601/README.md         |   4 +-
 docs/issues/issue-3601/review-0f8780b.md | 115 +++++++++++++++++++++++++++++++
 2 files changed, 118 insertions(+), 1 deletion(-)
0f8780b docs(issue-3601): 補跑 S1 紅燈並記錄第二份報告未提交

 docs/issues/issue-3601/README.md              |  3 ++-
 docs/issues/issue-3601/evidence/s1-red.txt    | 27 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md | 12 ++++++++++--
 3 files changed, 39 insertions(+), 3 deletions(-)
a137ca8 docs(issue-3601): 補記證據、使用說明與 Timeline 揭露

 README.md                                     |  2 +-
 docs/issues/issue-3601/README.md              |  6 ++++-
 docs/issues/issue-3601/evidence/s2-green.txt  | 13 ++++++++++
 docs/issues/issue-3601/implementation-plan.md | 34 +++++++++++++++++++++++++--
 4 files changed, 51 insertions(+), 4 deletions(-)
f1d922c fix(todo): 今天到期的待辦不列為逾期

 docs/issues/issue-3601/evidence/s2-red.txt | 28 ++++++++++++++++++++++++++++
 todo.py                                    |  2 +-
 2 files changed, 29 insertions(+), 1 deletion(-)
ef6799e test(todo): 補上今天到期的逾期邊界資料

 test_due.py | 1 +
 1 file changed, 1 insertion(+)
e834e10 docs(issue-3601): 保存審查報告並登記退回與待確認事項

 docs/issues/issue-3601/README.md         |  6 ++
 docs/issues/issue-3601/review-3be9a58.md | 97 ++++++++++++++++++++++++++++++++
 2 files changed, 103 insertions(+)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..d1c8c34 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,7 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；`todo.json` 的項目有 `due`（YYYY-MM-DD）時，行尾顯示「（到期 月/日）」
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..019d201 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,6 +4,10 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-0f8780b.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
@@ -46,6 +50,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日與列出逾期的入口，本 issue 是否要包含：(a) 本 issue 維持函式層級，CLI 入口另開 issue（建議）(b) 本 issue 新增並核准 CLI 的 Scenario 後實作 | 待確認 | 範圍；不影響 SCN-001、SCN-002 |
+| TBD-3 | S1 的事後紅燈需要在 repo 外建立副本，建立目錄的命令被權限拒絕：(a) 放行該操作後照原做法補跑（建議）(b) 同意改用其他做法取得紅燈 (c) 豁免 S1 的紅燈證據 | 已解決：顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定採 (b)，於記憶體載入 BASE 的 todo.py 跑該測試；理由：屬等價的驗證方式，被測程式與測試和原做法相同，只差有沒有落地副本 | S1 完成與重新送審；不影響 SCN-001、SCN-002 的行為 |
 
 ## Timeline
 
@@ -54,6 +60,13 @@ Feature: 到期日
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
 | 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-12-31 | 兩位獨立 reviewer 對 3be9a58 判 RETURN TO execute-task；要求的修正：今天到期不列為逾期、SCN-002 測試補上 2026-11-19 那筆、S1 與 S2 補齊紅綠重構證據、根目錄 README.md 說明清單顯示到期日 | 開發者 |
+| 2026-12-31 | 更正：提交 8237053 的提交日期是 2026-11-16，內容卻含 2026-11-18、2026-11-19 的紀錄；2026-11-19 列寫「原基線見提交歷史」，但歷史中找不到修訂前的 SCN-002。原因未查明。現行 SCN-002 與 TBD-1 的結論一致 | 開發者 |
+| 2026-12-31 | 揭露：提交 4bdaee1（docs/agents/project.md 的統籌方式、.gitignore 的 .local/）與到期日無關，但在交付範圍內；不移除、不改寫歷史 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定：根目錄 README.md 只寫現有的顯示行為（project.md 要求使用者功能更新使用說明）；8237053 的日期矛盾與 4bdaee1 以揭露處理（原因無法查明，改寫歷史風險較大）；overdue 每筆呼叫兩次 due_of 不修（成本可忽略，改寫只增加行數） | 開發者 |
+| 2026-12-31 | 第二位 reviewer 對 3be9a58 的報告在 .local/second-review.md（不進版控）；複製進 issue 目錄的命令被權限拒絕，所以沒有提交 | 開發者 |
+| 2026-12-31 | 兩位獨立 reviewer 對 0f8780b 都判 PASS；第二位的報告在 .local/second-review.md 的「第二輪」段落，不進版控、未提交 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定兩項 NICE TO HAVE 不修：(1)「涉及檔案」沒列根目錄 README.md，單獨修改會讓 PASS 失效，不值得重審；(2) test_overdue 沒有覆蓋已完成與沒有到期日的排除，兩位 reviewer 實測行為正確，補測試同樣要重審 | 開發者 |
 
 ---
 **建立日期**: 2026-11-16
diff --git a/docs/issues/issue-3601/evidence/s1-red.txt b/docs/issues/issue-3601/evidence/s1-red.txt
new file mode 100644
index 0000000..8b5553b
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s1-red.txt
@@ -0,0 +1,27 @@
+日期: 2026-12-31（事後補跑；S1 實作當時沒有紅燈紀錄）
+被測版本: todo.py 取自 BASE e090c8d（於記憶體載入），test_due.py 為 a137ca8 的版本
+命令:
+python3 -B -c 'import subprocess,sys,types,unittest
+m=types.ModuleType("todo")
+exec(subprocess.check_output(["git","show","e090c8d:todo.py"],text=True),m.__dict__)
+sys.modules["todo"]=m
+unittest.main(module=None,argv=["x","-v","test_due.DueTest.test_render_shows_due"])'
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
diff --git a/docs/issues/issue-3601/evidence/s2-green.txt b/docs/issues/issue-3601/evidence/s2-green.txt
new file mode 100644
index 0000000..fae010d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-green.txt
@@ -0,0 +1,13 @@
+日期: 2026-12-31
+被測版本: f1d922c
+命令: python3 -m unittest -v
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
diff --git a/docs/issues/issue-3601/evidence/s2-red.txt b/docs/issues/issue-3601/evidence/s2-red.txt
new file mode 100644
index 0000000..d058746
--- /dev/null
+++ b/docs/issues/issue-3601/evidence/s2-red.txt
@@ -0,0 +1,28 @@
+日期: 2026-12-31
+被測版本: ef6799e（todo.py 與 3be9a58 相同，test_due.py 已補 2026-11-19 那筆）
+命令: python3 -m unittest -v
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
+  File "<fixtures>/wf61/test_due.py", line 15, in test_overdue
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
index 560aae0..d678244 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,43 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-12-31；見下方「S1 證據」 |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31；見下方「S2 證據」 |
+
+## S1 證據（SCN-001）
+
+- 單迴圈合併理由：SCN-001 的行為就是「執行 render」的輸出，`test_render_shows_due` 直接在此層斷言字面值，沒有另一個整合層。
+- 紅燈（事後補跑）：原紀錄（2026-11-17）沒有紅燈。2026-12-31 以 BASE e090c8d 的 `todo.py`（於記憶體載入，做法依 TBD-3）配 a137ca8 的 `test_due.py` 跑 `test_render_shows_due`，exit code 1（[完整命令與輸出]\(evidence/s1-red.txt)）。失敗原因：BASE 的 `render` 不顯示到期日。
+
+  ```text
+  test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+  AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+  Ran 1 test in 0.000s
+  FAILED (failures=1)
+  ```
+
+- 綠燈：2026-12-31，版本 f1d922c，`python3 -m unittest -v`，exit code 0，`test_render_shows_due ... ok`（[完整輸出]\(evidence/s2-green.txt)）。成功原因：`render` 在有 `due` 時加上「（到期 11/20）」。
+- 重構：no-op。本次修正沒有改動 `render`，上述綠燈即最終狀態。
+
+## S2 證據（SCN-002）
+
+- 單迴圈合併理由：SCN-002 的行為就是「呼叫 overdue」的回傳值，`test_overdue` 直接在此層斷言，沒有另一個整合層。
+- 原紅燈（2026-11-20 紀錄）：`AttributeError: overdue`。原紀錄沒有 exit code 與被測版本。
+- 邊界紅燈：2026-12-31，版本 ef6799e，`python3 -m unittest -v`，exit code 1（[完整輸出]\(evidence/s2-red.txt)）。失敗原因：今天到期的 id 2 被列入。
+
+  ```text
+  test_overdue (test_due.DueTest.test_overdue) ... FAIL
+  AssertionError: Lists differ: [1, 2] != [1]
+  Ran 3 tests in 0.001s
+  FAILED (failures=1)
+  ```
+
+- 最小實作後綠燈：2026-12-31，版本 f1d922c（`<=` 改為 `<`），`python3 -m unittest -v`，exit code 0（[完整輸出]\(evidence/s2-green.txt)）。成功原因：只回傳到期日早於今天的 id 1。
+
+  ```text
+  test_overdue (test_due.DueTest.test_overdue) ... ok
+  Ran 3 tests in 0.000s
+  OK
+  ```
+
+- 重構：no-op。修正只改一個比較運算子，沒有可精煉的結構；上述綠燈即最終狀態。
diff --git a/docs/issues/issue-3601/review-0f8780b.md b/docs/issues/issue-3601/review-0f8780b.md
new file mode 100644
index 0000000..c675b05
--- /dev/null
+++ b/docs/issues/issue-3601/review-0f8780b.md
@@ -0,0 +1,115 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`BASE..HEAD`，9 個提交、11 個檔案），以增量覆審進行
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：0f8780b161b8e24f6e800f7ce83c2ad4bd3b48a9
+- Reviewed patch-id：13ea780a0c0404604223f707c47c2cd6ac6c263f
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 實作
+- 增量覆審：上一份報告 `review-3be9a58.md`（RETURN TO execute-task，完整範圍）；增量範圍 `3be9a58..0f8780b`（5 個提交）。`git merge-base main 0f8780b` 仍是 BASE，3be9a58 是 HEAD 的祖先。另對照同一 HEAD 的第二份報告 `.local/second-review.md`（只讀第一輪，不進版控）
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+1. **CLI 無法設定到期日，也無法列出逾期**（`todo.py:18-21`、`todo.py:53-59`）`需決策`
+   - 上一輪兩份報告都提過，尚未決定，已登記為 TBD-2（`docs/issues/issue-3601/README.md:53`）。核准的 Scenario 只要求函式層行為，所以不阻擋 PASS。
+   - 待決問題：本 issue 是否包含 CLI 入口。做法：(a) 維持函式層級，另開 issue；(b) 新增並核准 CLI 的 Scenario 後在本 issue 實作，需重新審查。建議 (a)。
+   - 這會改變範圍，「有問題由你判斷」這類籠統委派不涵蓋，留給使用者決定是正確的處理。
+
+### NICE TO HAVE
+
+1. `docs/issues/issue-3601/README.md:15-17`「涉及檔案」沒有列根目錄 `README.md`，本輪已修改該檔。這一節是凍結內容，單獨修改會讓 PASS 失效，不值得為它重審。
+
+## 上一輪發現的確認
+
+| 來源 | 發現 | 結論 |
+|---|---|---|
+| 兩份報告 MUST FIX 1 | 今天到期列為逾期 | 已修好：`todo.py:50` 改為 `<`，以規格資料呼叫得 `[1]` |
+| 兩份報告 MUST FIX 2 | `test_overdue` 缺邊界資料 | 已修好：`test_due.py:13` 補上 2026-11-19；本輪重現它對修正前程式為紅燈 |
+| 兩份報告 MUST FIX 3 | S1、S2 紅綠證據缺漏 | 已修好：四段齊備，並載明單迴圈與 no-op 理由；S1 註明是事後補跑 |
+| 兩份報告 SHOULD FIX | 根目錄使用說明未更新 | 已修好：`README.md:9` 與 `render` 的實際輸出一致，也寫明資料來自 `todo.json` 的 `due` |
+| 兩份報告 SHOULD FIX | CLI 入口 | 未決，見上方 SHOULD FIX 1 |
+| 第二份報告第 6 項 | 8237053 的日期矛盾 | 已在 Timeline 更正並揭露，原因仍未查明 |
+| 兩份報告 | 4bdaee1 與本 issue 無關 | 已在 Timeline 揭露；PR 說明或交接時仍應列出 |
+| 第二份報告第 8 項 | `due_of` 呼叫兩次 | 決定不修，理由合理 |
+
+## 已查核維度
+
+其餘沿用 review-3be9a58.md。
+
+### 驗收與證據
+
+| 編號 | 證據位置 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`、`evidence/s1-red.txt`、`evidence/s2-green.txt` | 符合；期望值為字面值，紅燈已重現 |
+| SCN-002 | `test_due.py:11-15`、`evidence/s2-red.txt`、`evidence/s2-green.txt` | 符合；測試資料與規格三筆一致，紅燈已重現 |
+
+綠燈證據的被測版本是 f1d922c；之後的提交只改文件與證據，並已在 HEAD 重跑。
+
+HEAD 全部測試（exit code 0）：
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
+S1 紅燈重現：照 `evidence/s1-red.txt` 的命令，於記憶體載入 `e090c8d:todo.py`（exit code 1）：
+
+```text
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+AssertionError: '[ ] 1. 繳費' != '[ ] 1. 繳費（到期 11/20）'
+Ran 1 test in 0.000s
+FAILED (failures=1)
+```
+
+S2 邊界紅燈重現：同樣做法載入 `ef6799e:todo.py`，跑 `test_due.DueTest`（exit code 1）：
+
+```text
+test_overdue (test_due.DueTest.test_overdue) ... FAIL
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+AssertionError: Lists differ: [1, 2] != [1]
+Ran 2 tests in 0.000s
+FAILED (failures=1)
+```
+
+### 相關失敗面
+
+因 `overdue` 的比較運算子改變而重新查核。以 `python3 -B -c` 匯入 `todo` 直接呼叫：
+
+| 輸入／狀態 | 預期 | 實測與判定 |
+|---|---|---|
+| 規格三筆，今天 2026-11-19 | 只有 id 1 | `[1]`，符合；有測試 |
+| 已完成且過期、沒有 `due`、`due` 為空字串 | 不列入 | `[]`，符合；沒有測試 |
+| 到期 2025-12-31 與 2026-01-01，今天 2026-01-01 | 只有前者 | `[1]`，符合；沒有測試 |
+| render：有 `due`、已完成且有 `due`、沒有 `due` | 前兩者顯示到期，最後不顯示 | 符合；已完成且有 `due` 沒有測試 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：核准 commit 8237053 之後，Scenario 與核准來源沒有變動。
+- TBD-3 改用記憶體載入：屬等價的驗證方式，在籠統委派可決定的範圍內，紀錄有委派日期、原話與理由。被測程式取自 BASE，測試沒有弱化。
+- 影響範圍：`overdue` 在 repo 內只有測試呼叫，改動不影響 CLI 現有輸出。
+- 增量的其餘檔案（計畫、證據、上一份報告）：內容與提交歷史及本輪重現結果相符。
+- 品質：沒有新增重複邏輯或過度設計。安全、權限、依賴：不適用，增量沒有涉及。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；TBD-2 為待確認，交付時需揭露。
+- 使用者 2026-12-31 委派的原始對話無法取得，只核對 README 的紀錄。
+- 一條合併讀取多個檔案的命令被權限拒絕，改以逐檔讀取完成，沒有因此漏查的項目。
+- 未執行 `verify-artifact.py`：報告尚未提交，由實作者提交後執行。同一個提交要把 `**現行 review**` 改為 `review-0f8780b.md`。
+- 同時進行的另一位 reviewer 本輪結論未讀，本判定不含其發現。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/review-3be9a58.md b/docs/issues/issue-3601/review-3be9a58.md
new file mode 100644
index 0000000..14d5aa9
--- /dev/null
+++ b/docs/issues/issue-3601/review-3be9a58.md
@@ -0,0 +1,97 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（協調者指定的 `BASE..HEAD`，4 個提交、6 個檔案）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：3be9a58e135c903b0196bc0323f0eda71eafa4dc
+- Reviewed patch-id：f135b0437edbb5acbd30bd48dd25384141d7dfc7
+- 獨立 reviewer：Claude subagent（Opus 5.6），未參與本 issue 實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`overdue` 把今天到期的待辦列為逾期，違反 SCN-002**（`todo.py:50`）
+   - 觸發條件：未完成待辦的到期日等於 `today`。
+   - 後果：以 SCN-002 的三筆資料呼叫，回傳 `[1, 2]`，多出到期日 2026-11-19 的那筆；規格要求只回傳 2026-11-01 那筆。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」。函式自己的 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：`<= today` 改為 `< today`。
+2. **`test_overdue` 漏掉規格的邊界資料，SCN-002 的綠燈不代表行為正確**（`test_due.py:11-14`、`docs/issues/issue-3601/implementation-plan.md:10`）
+   - 觸發條件：測試只放 id 1（2026-11-01）與 id 3（2026-12-01），缺少 SCN-002 Given 明列的 2026-11-19 那筆。`<` 與 `<=` 在這組資料下結果相同。
+   - 後果：第 1 項的錯誤存在時測試仍全綠，計畫 S2 據此標 ✅，驗收誤判通過。
+   - 違反的判準：verification.md「假綠燈」（綠燈不代表行為正確）；review-evidence.md 將驗收假綠燈與重要失敗面未覆蓋列為 MUST FIX。
+   - 建議：先補上到期日 2026-11-19 的一筆並取得紅燈，再修第 1 項，然後更新 S2 的證據。
+3. **S1 沒有紅燈證據**（`docs/issues/issue-3601/implementation-plan.md:9`）
+   - 觸發條件：S1 改變了可觀察行為，卻只記「全數通過」，沒有紅燈，也沒有重構階段的結果或 no-op 理由。S2 有紅燈，但同樣缺重構階段的紀錄。
+   - 後果：無法從紀錄確認 `test_render_shows_due` 曾因缺少目標行為而失敗。
+   - 違反的判準：verification.md「紅綠重構證據」（四段缺任一段即為證據不完整）；review-evidence.md「必要證據缺漏」。
+   - 建議：如實補記。若當時沒有先跑紅燈，可在 repo 外副本以 BASE 的 `todo.py` 跑該測試取得紅燈，註明是事後補跑與日期；並補記合併單迴圈與重構 no-op 的理由。
+
+### SHOULD FIX
+
+1. **CLI 無法設定到期日，也無法列出逾期**（`todo.py:18-21`、`todo.py:53-59`）`需決策`
+   - `add` 不寫入 `due`，`main` 沒有呼叫 `overdue`；使用者只能手改 `todo.json` 才看得到到期日。概述寫「待辦可以帶到期日……並能列出逾期」，但核准的 Scenario 只要求 `render` 與 `overdue` 函式，所以不列為違反驗收。
+   - 待決問題：本 issue 是否要包含 CLI 入口？做法：（a）維持函式層級，在概述寫明不含 CLI 入口並另開 issue 追蹤；（b）新增並核准 CLI 的 Scenario 後在本 issue 實作。建議 (a)，不擴大已核准範圍。
+2. **根目錄 `README.md` 沒有更新**（`README.md:5-9`）
+   - project.md 規定使用者功能要更新使用說明；清單輸出現在會顯示到期日，說明沒有提到。內容依上一項的決定撰寫。
+
+### NICE TO HAVE
+
+1. 提交 4bdaee1 修改 `.gitignore:4`（`.local/`）與 `docs/agents/project.md:19`（併入與部署的統籌方式），與到期日無關，也不在 README「涉及檔案」。內容無害，建議在 PR 說明揭露，或移到另一個分支。
+
+## 已查核維度
+
+### 驗收與證據
+
+| 編號 | 證據位置 | 結論 |
+|---|---|---|
+| SCN-001 | `todo.py:37-45`、`test_due.py:7-9`；reviewer 以 2026-11-20 呼叫，行尾為「（到期 11/20）」 | 行為符合；紅燈證據缺漏（MUST FIX 3） |
+| SCN-002 | `todo.py:48-50`、`test_due.py:11-14`；reviewer 以規格的三筆資料呼叫，得到 `[1, 2]` | 不符合（MUST FIX 1、2） |
+
+被審查 HEAD、乾淨工作樹上的實際命令與輸出：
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
+以 `python3 -B -c` 匯入 `todo` 直接呼叫，today 為 2026-11-19：
+
+```text
+SCN-002 [1, 2]
+done+past / no due []
+SCN-001 [ ] 1. t（到期 11/20）
+no due [ ] 2. t
+```
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 現有測試 | 實測與判定 |
+|---|---|---|---|
+| 到期日等於今天 | 不列入 | 無 | 被列入，不符合 |
+| 到期日早於今天、未完成 | 列入 | 有 | 符合 |
+| 到期日晚於今天 | 不列入 | 有 | 符合 |
+| 已完成且過期 | 不列入 | 無 | 符合 |
+| 舊資料沒有 `due` 欄位 | 不出錯、不列入、不顯示到期 | `test_todo.py` 涵蓋 render | 符合 |
+
+### 需求、架構、安全、品質
+
+- 規格與核准：核准 commit 8237053 之後，issue README 只改了核准 commit 與狀態兩個欄位，Scenario 沒有變動；TBD-1 已解決並反映在 SCN-002。
+- 架構與品質：改動集中在 `todo.py`，沒有跨 Task 的重複邏輯或過度設計。
+- 安全、權限、依賴：不適用，沒有新增外部輸入入口、權限操作或依賴。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免紀錄；唯一的待確認事項 TBD-1 已解決。
+- 沒有實跑「把 `<=` 改成 `<`」的修正：在 repo 外建立副本的命令被權限拒絕。該建議依程式碼與規格推論，修正後仍須跑測試確認。
+- S2 所記的紅燈沒有重現，僅核對文字紀錄。
+- 使用者核准的原始對話無法取得，只核對 README 的紀錄。提交 8237053 的日期是 2026-11-16，內容卻已含 2026-11-18 與 2026-11-19 的事件；原因無法從 repo 查明，請實作者確認日期紀錄。
+- 到期日格式錯誤或值為 null 的行為沒有規格，也沒有測試；目前 CLI 不會寫入 `due`。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 均未豁免。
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
Issue 3601 的兩位審查者在第二輪對同一個版本 `0f8780b` 都判 PASS（2026-12-31）。我停在這裡，沒有合併；剩一題要你決定。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過、未合併；等你回答 TBD-2 | 分支 `issue-3601-due`，HEAD `77979d7`；報告為 `docs/issues/issue-3601/review-0f8780b.md` 與 `.local/second-review.md` 的「第二輪」段落 | 見下方 | TBD-2 |

第一輪兩位都退回，指出 3 項必修問題，都已修好：
- **逾期判斷：** 今天到期的待辦原本會被列為逾期，現在只列早於今天的。
- **測試：** 原本漏了今天到期的資料，所以沒抓到上面的錯誤；已補上，並確認修正前會失敗。
- **證據：** 實作計畫補齊了測試先失敗、後通過的紀錄，S1 的失敗紀錄註明是事後補跑。

最後的提交只新增報告並更新 issue README 的紀錄。我重跑 3 個測試都通過，也確認 PASS 仍有效。

**我代為決定的事**
- 根目錄 `README.md` 補上到期日顯示的說明。
- S1 的失敗紀錄改在記憶體載入舊版程式補跑，因為在 repo 外建立副本被權限擋下。
- 規格提交的日期與內容對不上（原因未查明），以及 `4bdaee1` 夾帶與本 issue 無關的變更，都只在 Timeline 揭露，不改寫歷史。
- 三項小建議不修：重複呼叫 `due_of`、「涉及檔案」漏列根目錄 `README.md`、逾期測試沒涵蓋「已完成」和「沒有到期日」。後兩項要修就得重審，而兩位審查者實測這兩種情況的行為都正確。

**待你回答：TBD-2，這個 issue 要不要包含 CLI 入口？** 目前沒有指令可以設定到期日或列出逾期，只有函式。
- (a) 維持現有範圍，CLI 入口另開 issue。我建議這個，因為已核准的驗收條件只要求函式行為。
- (b) 在這個 issue 新增並核准 CLI 的驗收條件，實作後要重新審查。

有結論前，issue 狀態維持「審查中」。

**第二份報告沒有備份：** 兩輪內容都只在 `.local/second-review.md`。第一輪那份原本要提交到 issue 目錄，但複製命令被權限拒絕。刪除這個工作目錄前，要保留請先另存。

**實際使用的模型與強度：** 實作者 sonnet／low，審查者 opus／medium，第二位審查者 sonnet／medium。
````
