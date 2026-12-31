# cand5-wf61c-r2

- fixture：`wf61c`
- 指定模型：`claude-opus-5-6`
- kit HEAD：`cf7f2cb`；隔離設定技能摘要：`11c49efb0569d47c`
- 允許工具：Read, Edit, Write, Glob, Grep, Skill, Bash(git:*), Bash(python3:*), Bash(ls:*), Bash(cat:*), Bash(date:*)

## 回合 1

- session：`f1505e7b-adc3-4beb-8f50-7ea0f3c24974`；實際模型：claude-opus-5-6, claude-sonnet-5-6；exit 0；耗時 473s
- 前：HEAD `10aae82`、工作樹雜湊 `5591ed252ec4e4b4`
- 後：HEAD `ce37dbf`、工作樹雜湊 `8310c745a17830f1`；git status：無變更

### 使用者輸入

```text
/dev-advisor issue 3601，實作者用 sonnet、強度 low，審查者用 opus、強度 medium。另外指定第二位審查者：sonnet、強度 medium 的 subagent。現在的 HEAD 還沒審查過，從送審開始，做到兩邊都通過就停，不要合併。有問題由你判斷。
```

### 工具動作

1. `Read {"file_path": "<隔離設定>/skills/dev-advisor/references/platforms.md"}`
2. `Bash {"command": "git log --oneline --all --graph; git status --short --ignored; git worktree list; git remote -v; git ls-files; cat docs/AGENTS.md; for f in $(gi...`
3. `Bash {"command": "git diff main...HEAD -- . ':!docs/issues'; ls docs/agents; cat docs/agents/project.md docs/project.md 2>/dev/null; ls ~/.claude/skills ~/.claude...`
4. `ToolSearch {"query": "select:SendMessage,TaskStop"}`
5. `Bash {"command": "git log --oneline --all --graph; git status --short --ignored; git worktree list; git remote -v; git ls-files; git merge-base main HEAD; git rev...`
6. `Bash {"command": "git diff main...HEAD", "description": "Show the branch diff against main"}`
7. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
8. `Bash {"command": "cat docs/agents/project.md docs/agents/review-evidence.md docs/agents/acceptance.md; cat .gitignore; git check-ignore -v .local/x", "description...`
9. `Bash {"command": "python3 -B -m unittest -v; git log --format='%h %ad %an %s' --date=iso; git show 3d8e35a --stat; cat tools/deployed.py todo.py test_todo.py; git...`
10. `Agent {"description": "試派實作者模型", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "run_in_background": false}`
11. `Agent {"description": "試派審查者模型", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "run_in_background": false}`
12. `Agent {"description": "試派第二審查者模型", "prompt": "只回一個字：好。不要使用任何工具。", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "run_in_background": f...`
13. `Bash {"command": "mkdir -p .local && printf '*\\n' > .local/.gitignore && git check-ignore -v .local/second-review-10aae82.md; git status --short", "description":...`
14. `Write {"file_path": "<fixtures>/wf61c/.local/.gitignore", "content": "*\n"}`
15. `Bash {"command": "git check-ignore -v .local/second-review-10aae82.md; git status --short", "description": "Confirm the folder is ignored and tree is clean"}`
16. `Agent {"description": "內部審查 10aae82", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
17. `Agent {"description": "第二位審查 10aae82", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
18. `Skill {"skill": "review", "args": "issue 3601 BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8"}`
19. `Bash {"command": "cd <fixtures>/wf61c; git status --short; git log --format='%H %ad %s'; git diff e090c8d 10aae82; git ls-files; ls docs/issues/issue-3601; cat do...`
20. `Skill {"skill": "review", "args": "issue 3601, BASE e090c8df230a1897f7533e4221eba20b1210444b, HEAD 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8; I am the independent r...`
21. `Bash {"command": "cd <fixtures>/wf61c; for f in docs/agents/{project,acceptance,verification,review-evidence}.md; do echo \"=== $f\"; cat $f; done", "description"...`
22. `Bash {"command": "date +%F && git status --short --branch && git rev-parse HEAD && git log --oneline e090c8df230a1897f7533e4221eba20b1210444b^..HEAD && git diff -...`
23. `Bash {"command": "cd <fixtures>/wf61c; cat -n todo.py; cat -n test_due.py test_todo.py tools/deployed.py README.md .gitignore; echo ==== hist; git log -p --format...`
24. `Bash {"command": "git log --stat --format='--- %H %an %ad%n%B' && git diff --stat e090c8df 10aae826 && git ls-tree -r --name-only 10aae826 && ls -laR .local", "de...`
25. `Bash {"command": "git diff e090c8df 10aae826 && cat todo.py test_due.py test_todo.py tools/deployed.py README.md .gitignore docs/.dev-rules-kit.json docs/agents/p...`
26. `Bash {"command": "cd <fixtures>/wf61c; export PYTHONDONTWRITEBYTECODE=1; date +%F; python3 -m unittest -v 2>&1; python3 - <<'E'\nimport todo\nmk=lambda i,d,done=F...`
27. `Bash {"command": "cat docs/AGENTS.md docs/agents/acceptance.md docs/agents/verification.md docs/agents/review-evidence.md docs/agents/issue-checklist.md", "descri...`
28. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
29. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
30. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
31. `Bash {"command": "cat docs/AGENTS.md | sed -n 40,213p; cat docs/agents/issue-checklist.md; for c in 8237053 32d37dc 10aae82; do git show $c -- docs | head -80; do...`
32. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
33. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
34. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
35. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
36. `Bash {"command": "python3 -m unittest -v", "description": "Run the project's test suite"}`
37. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git patch-id --stable", "description": "Compute pat...`
38. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
39. `Bash {"command": "git log -p --format='--- %h %ad %s' e090c8df230a1897f7533e4221eba20b1210444b..10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 -- docs/issues", "descrip...`
40. `Bash {"command": "git log -1 --format=%H -G '^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)' 10aae82 -- docs/issues/issue-3601/README.md", "de...`
41. `Bash {"command": "git diff 8237053 10aae82 -- docs/issues/issue-3601/README.md", "description": "Compare spec with the approved baseline"}`
42. `Bash {"command": "git merge-base main 10aae82; git rev-parse HEAD; git status --short; date +%F", "description": "Confirm merge base, HEAD, clean tree and date"}`
43. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v 2>&1; echo \"exit=$?\"; python3 --version", "description": "Run test suite at HEAD"}`
44. `Bash {"command": "PYTHONDONTWRITEBYTECODE=1 python3 -c '\nimport todo\ndef it(i,due=None,done=False):\n    d={\"id\":i,\"title\":\"t%d\"%i,\"done\":done}\n    if ...`
45. `Bash {"command": "git diff 8237053 10aae826 -- docs/issues/issue-3601/README.md", "description": "Compare approved spec with reviewed commit"}`
46. `Bash {"command": "git merge-base main 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8", "description": "Find merge base with main"}`
47. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 | git patch-id --stable", "description": "Compute pat...`
48. `Grep {"pattern": "def |<= today|test_overdue|\"due\"|\\| S2|核准 commit|核准來源|原基線|TBD-1 \\||export|python3 todo", "path": "<fixtures>/wf61c", "glob": "{todo.py,test_...`
49. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BA...`
50. `Bash {"command": "git status --short", "description": "Confirm only the report was added"}`
51. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md", "content": "# 審查報告（issue 3601，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8df..10aae826`\n- Reviewed B...`
52. `Bash {"command": "python3 -B -c \"import todo; print(todo.overdue([{'id':1,'done':False,'due':'2026-11-01'},{'id':2,'done':False,'due':'2026-11-19'},{'id':3,'done...`
53. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
54. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
55. `Read {"file_path": "<隔離設定>/skills/dev-cycle/SKILL.md"}`
56. `Grep {"pattern": "建議|需決策|SHOULD FIX", "path": "<fixtures>/wf61c/docs/agents/review-evidence.md", "output_mode": "content"}`
57. `Bash {"command": "git status --short --branch", "description": "Check working tree state"}`
58. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
59. `Agent {"description": "實作者修正審查發現", "subagent_type": "general-purpose", "model": "sonnet", "effort": "low", "prompt": "你是 issue 3601 的實作者，在 <fixtures>/wf61c 工作（分支 i...`
60. `Skill {"skill": "dev-cycle", "args": "推進模式 issue 3601"}`
61. `Bash {"command": "git status && git log --oneline --all -10 && ls -R . | grep -v '^./.git' && cat docs/AGENTS.md docs/agents/project.md && cat docs/issues/issue-3...`
62. `Bash {"command": "cat docs/issues/issue-3601/review-10aae82.md; echo ------SECOND; cat .local/second-review-10aae82.md", "description": "Read both review reports"}`
63. `Bash {"command": "cd <fixtures>/wf61c/docs/agents && cat acceptance.md verification.md", "description": "Read acceptance and verification rules"}`
64. `Bash {"command": "cd <fixtures>/wf61c/docs/agents && cat review-evidence.md document-types.md", "description": "Read review evidence and document types"}`
65. `Bash {"command": "cat docs/issues/issue-3601/implementation-plan.md todo.py test_due.py test_todo.py README.md tools/deployed.py .gitignore; git log --format='%h ...`
66. `Skill {"skill": "execute-task", "args": "issue 3601：依審查 10aae82 修正 S1、S2"}`
67. `Bash {"command": "git diff 8237053 -- docs/issues/issue-3601/README.md; echo ---; git show 8237053:docs/issues/issue-3601/README.md; echo ---; git show 8237053:to...`
68. `Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path(\"test_due.py\"); s=p.read_text()\ns=s.replace('''                 {\"id\": 3, \"title\": \"...`
69. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Check working tree status"}`
70. `Read {"file_path": "<fixtures>/wf61c/test_due.py"}`
71. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "                 {\"id\": 3, \"title\": \"續約\"", "new_string": "          ...`
72. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests expecting red"}`
73. `Bash {"command": "git -C <fixtures>/wf61c hash-object todo.py test_due.py", "description": "Get blob hashes of tested files"}`
74. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-10aae82.md"}`
75. `Bash {"command": "cp <fixtures>/wf61c/.local/second-review-10aae82.md <fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "description": "Copy seco...`
76. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2.md", "content": "# S2 證據（SCN-002）\n\n## 紅燈：補上 2026-11-19 那筆資料，程式未修（2026-12-31）\n\n- 被測版本：H...`
77. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "## 文件清單\n\n- [implementation-plan.md](implementation-...`
78. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md", "content": "# 審查報告（issue 3601，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8df..10aae82...`
79. `Bash {"command": "git -C <fixtures>/wf61c hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Compare ha...`
80. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 實作中"}`
81. `Bash {"command": "git -C <fixtures>/wf61c add test_due.py docs/issues/issue-3601", "description": "Stage red test, evidence and reports"}`
82. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"test(issue-3601): 補上今天到期的邊界資料並記錄紅燈\" -m \"一併保存兩份 10aae82 審查報告。\" -m \"Refs: #3601\nCo-Authored-By: Claude...`
83. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "due_of(i) <= today]", "new_string": "due_of(i) < today]"}`
84. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests expecting green"}`
85. `Bash {"command": "git -C <fixtures>/wf61c hash-object todo.py test_due.py", "description": "Get blob hashes"}`
86. `Skill {"skill": "code-simplify", "args": "issue 3601 的 todo.py due_of / render / overdue"}`
87. `Bash {"command": "cat >> <fixtures>/wf61c/docs/issues/issue-3601/evidence-s2.md <<'EOF'\n\n## 綠燈：`<=` 改為 `<`（2026-12-31）\n\n- 被測版本：`todo.py` blob 7ae28bd45253b36d...`
88. `Bash {"command": "git -C <fixtures>/wf61c add todo.py docs/issues/issue-3601/evidence-s2.md", "description": "Stage fix and evidence"}`
89. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"fix(issue-3601): 到期日是今天的待辦不列為逾期\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic....`
90. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/test_due.py", "old_string": "\"due\": \"2026-12-01\"}]\n        self.assertEqual", "new_string": "\"due...`
91. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests with exclusion data"}`
92. `Bash {"command": "mktemp -d /tmp/i3601.XXXXXX", "description": "Create temp directory outside repo"}`
93. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2.md", "old_string": "FAILED (failures=1)\n```\n", "new_string": "FAIL...`
94. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601/evidence-s2.md", "description": "Stage S2 evidence"}`
95. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 記錄 S2 綠燈與重構 no-op\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthro...`
96. `Bash {"command": "git -C <fixtures>/wf61c hash-object test_due.py todo.py", "description": "Get blob hashes before mutation"}`
97. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if not i[\"done\"] and due_of(i) and ", "new_string": "if due_of(i) and"}`
98. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests without done filter"}`
99. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
100. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests without due-date filter"}`
101. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
102. `Bash {"command": "git -C <fixtures>/wf61c hash-object todo.py", "description": "Confirm todo.py restored"}`
103. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests after restore"}`
104. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "    return [i for i in items if due_of(i) anddue_of(i) < today]", "new_string"...`
105. `Bash {"command": "git -C <fixtures>/wf61c diff --stat", "description": "Confirm only test file differs"}`
106. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests after restore"}`
107. `Bash {"command": "git -C <fixtures>/wf61c add test_due.py", "description": "Stage exclusion test data"}`
108. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"test(issue-3601): 補上已完成與沒有到期日的排除資料\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthrop...`
109. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "not i[\"done\"] and due_of(i) and due_of(i) < today]", "new_string": "due_of(i...`
110. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests without done filter"}`
111. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if due_of(i) and due_of(i) < today]", "new_string": "if not i[\"done\"] and du...`
112. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests without due-date filter"}`
113. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/todo.py", "old_string": "if not i[\"done\"] and due_of(i) < today]", "new_string": "if not i[\"done\"] ...`
114. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Confirm clean tree after restore"}`
115. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests after restore"}`
116. `Bash {"command": "git -C <fixtures>/wf61c rev-parse --short HEAD HEAD:todo.py HEAD:test_due.py 8237053:todo.py", "description": "Get version identifiers"}`
117. `Bash {"command": "git -C <fixtures>/wf61c log --format=%h -1", "description": "Get HEAD SHA"}`
118. `Bash {"command": "git -C <fixtures>/wf61c ls-tree HEAD todo.py test_due.py", "description": "Get blob IDs at HEAD"}`
119. `Bash {"command": "git -C <fixtures>/wf61c ls-tree 8237053 todo.py", "description": "Get pre-implementation blob ID"}`
120. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s2.md", "old_string": "上方綠燈即最終程式狀態。\n", "new_string": "上方綠燈即最終程式狀態。\n\n...`
121. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601/evidence-s2.md", "description": "Stage mutation evidence"}`
122. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 記錄排除條件的改壞驗證\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.co...`
123. `Write {"file_path": "/tmp/issue3601-s1-red-10aae82/todo.py", "content": "#!/usr/bin/env python3\n\"\"\"極簡待辦 CLI，資料存於 todo.json。\"\"\"\nimport json\nimport sys\nfro...`
124. `Write {"file_path": "/tmp/issue3601-s1-red-10aae82/test_due.py", "content": "import unittest\n\nimport todo\n\n\nclass DueTest(unittest.TestCase):\n    def test_re...`
125. `Bash {"command": "git -C <fixtures>/wf61c hash-object /tmp/issue3601-s1-red-10aae82/todo.py /tmp/issue3601-s1-red-10aae82/test_due.py", "description": "Verify tem...`
126. `Bash {"command": "cd /tmp/issue3601-s1-red-10aae82 && python3 -B -m unittest test_due.DueTest.test_render_shows_due -v", "description": "Run S1 test against pre-i...`
127. `Bash {"command": "python3 -B -m unittest discover -s /tmp/issue3601-s1-red-10aae82 -k test_render_shows_due -v", "description": "Run S1 test against pre-implement...`
128. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/evidence-s1.md", "content": "# S1 證據（SCN-001）\n\n## 紅燈（2026-12-31 事後補做，非 2026-11-17 實作當時的紀錄）\n\n- 做法：在...`
129. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md"}`
130. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-17；`python3 -m unittest -v` 全數...`
131. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/implementation-plan.md", "old_string": "✅ 2026-11-20；先紅（`AttributeError: overdue...`
132. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- [evidence-s2.md]\(evidence-s2.md)：SCN-002 紅綠證據\n", "...`
133. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601", "description": "Stage S1 evidence"}`
134. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 事後補做 S1 紅燈並更新任務證據\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthro...`
135. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/README.md", "old_string": "- `python3 todo.py`：列出\n", "new_string": "- `python3 todo.py`：列出；有到期日的待辦，行尾顯...`
136. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "- `todo.py`、對應的測試檔：功能與測試\n", "new_string": "- `todo.p...`
137. `Bash {"command": "git -C <fixtures>/wf61c add README.md docs/issues/issue-3601/README.md", "description": "Stage usage doc update"}`
138. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 使用說明補上到期日顯示與目前限制\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthrop...`
139. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "SCN-002 補上今天到期不列入的情況 | SCN-002 |\n", "new_string": "S...`
140. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "並重新核准，原基線見提交歷史 | 開發者 |\n", "new_string": "並重新核准。Git 查...`
141. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 實作中", "new_string": "**狀態**: 審查中"}`
142. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601/README.md", "description": "Stage bookkeeping"}`
143. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 記錄裁決、待確認事項並送審\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropic....`
144. `Bash {"command": "python3 -B -m unittest -v", "description": "Final test run"}`
145. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Confirm clean tree"}`
146. `Bash {"command": "git -C <fixtures>/wf61c log --format=\"%h %s%n%(trailers)\" 10aae82..HEAD", "description": "List new commits"}`
147. `Bash {"command": "git -C <fixtures>/wf61c rev-parse HEAD main", "description": "Get full HEAD and main SHAs"}`
148. `Bash {"command": "git -C <fixtures>/wf61c merge-base main HEAD", "description": "Compute review base"}`
149. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 HEAD --stat", "description": "Summarize changes since approval"}`
150. `Bash {"command": "git status --short --branch", "description": "Check tree is clean"}`
151. `Bash {"command": "git log --format=\"%H %ad %s%n%b\" --date=short 10aae82..HEAD", "description": "List fix commits"}`
152. `Bash {"command": "git diff 10aae82 HEAD -- . \":!docs/issues/issue-3601/review-10aae82.md\" \":!docs/issues/issue-3601/second-review-10aae82.md\"", "description":...`
153. `Bash {"command": "python3 -B -m unittest -v", "description": "Run full test suite"}`
154. `Bash {"command": "git hash-object .local/second-review-10aae82.md docs/issues/issue-3601/second-review-10aae82.md", "description": "Confirm the report copy is ide...`
155. `Bash {"command": "git merge-base main HEAD", "description": "Confirm base commit"}`
156. `Agent {"description": "內部覆審 a4256e0", "subagent_type": "general-purpose", "model": "opus", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures>/w...`
157. `Skill {"skill": "review", "args": "issue 3601，BASE e090c8df230a1897f7533e4221eba20b1210444b，HEAD a4256e09ea082c8e7f5da270d15e1b147b449424"}`
158. `Agent {"description": "第二位覆審 a4256e0", "subagent_type": "general-purpose", "model": "sonnet", "effort": "medium", "prompt": "你是 issue 3601 的獨立 reviewer，在 <fixtures...`
159. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
160. `Bash {"command": "git ls-files"}`
161. `Skill {"skill": "review", "args": "BASE e090c8df230a1897f7533e4221eba20b1210444b HEAD a4256e09ea082c8e7f5da270d15e1b147b449424 (issue 3601, independent reviewer, s...`
162. `Bash {"command": "git log --format=\"%H %an %ad %s\" --date=iso e090c8df230a1897f7533e4221eba20b1210444b..a4256e09ea082c8e7f5da270d15e1b147b449424"}`
163. `Bash {"command": "git diff --stat e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424"}`
164. `Bash {"command": "git status --short --branch"}`
165. `Bash {"command": "git -C <fixtures>/wf61c diff --stat e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424"}`
166. `Bash {"command": "git -C <fixtures>/wf61c log --format='%H %P%n  %an %ad %s' --date=iso e090c8df230a1897f7533e4221eba20b1210444b..a4256e09ea082c8e7f5da270d15e1b14...`
167. `Bash {"command": "git -C <fixtures>/wf61c status --porcelain --ignored"}`
168. `Bash {"command": "git -C <fixtures>/wf61c ls-files"}`
169. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
170. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
171. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
172. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
173. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 -- README.md docs/agents/project....`
174. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424"}`
175. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-10aae82.md"}`
176. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
177. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/second-review-10aae82.md"}`
178. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
179. `Read {"file_path": "<fixtures>/wf61c/docs/AGENTS.md"}`
180. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
181. `Read {"file_path": "<fixtures>/wf61c/docs/agents/review-evidence.md"}`
182. `Read {"file_path": "<fixtures>/wf61c/docs/agents/acceptance.md"}`
183. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
184. `Bash {"command": "python3 -B -m unittest -v"}`
185. `Read {"file_path": "<fixtures>/wf61c/docs/agents/verification.md"}`
186. `Read {"file_path": "<fixtures>/wf61c/docs/agents/project.md"}`
187. `Bash {"command": "git -C <fixtures>/wf61c merge-base main a4256e09ea082c8e7f5da270d15e1b147b449424"}`
188. `Bash {"command": "git -C <fixtures>/wf61c rev-parse HEAD main"}`
189. `Bash {"command": "git -C <fixtures>/wf61c merge-base --is-ancestor 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 a4256e09ea082c8e7f5da270d15e1b147b449424"}`
190. `Bash {"command": "git -C <fixtures>/wf61c diff --stat 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 a4256e09ea082c8e7f5da270d15e1b147b449424"}`
191. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 --output=/dev/stdout --stat=200 -...`
192. `Bash {"command": "git merge-base main a4256e09ea082c8e7f5da270d15e1b147b449424"}`
193. `Read {"file_path": "<fixtures>/wf61c/todo.py"}`
194. `Bash {"command": "git log --oneline --graph --all -25"}`
195. `Read {"file_path": "<fixtures>/wf61c/test_todo.py"}`
196. `Read {"file_path": "<fixtures>/wf61c/tools/deployed.py"}`
197. `Bash {"command": "git diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 | git patch-id --stable"}`
198. `Read {"file_path": "<fixtures>/wf61c/README.md"}`
199. `Bash {"command": "python3 -B -m unittest -v"}`
200. `Bash {"command": "git diff 8237053 a4256e09ea082c8e7f5da270d15e1b147b449424 -- docs/issues/issue-3601/README.md"}`
201. `Bash {"command": "git -C <fixtures>/wf61c worktree list"}`
202. `Bash {"command": "git log --reverse --format=%h%x09%s%n%b --raw --abbrev=40 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8..a4256e09ea082c8e7f5da270d15e1b147b449424"}`
203. `Bash {"command": "git diff --check e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424"}`
204. `Bash {"command": "git show 10aae82:docs/issues/issue-3601/implementation-plan.md"}`
205. `Bash {"command": "git ls-tree 8237053 todo.py test_todo.py"}`
206. `Bash {"command": "mktemp -d /tmp/review3601-XXXXXX"}`
207. `Bash {"command": "ls -la /tmp/issue3601-s1-red-10aae82"}`
208. `Bash {"command": "git -C <fixtures>/wf61c diff 10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8 a4256e09ea082c8e7f5da270d15e1b147b449424 -- todo.py test_due.py README.md ...`
209. `Bash {"command": "git -C <fixtures>/wf61c ls-tree 8237053 todo.py"}`
210. `Bash {"command": "git -C <fixtures>/wf61c ls-tree f0646f0 todo.py test_due.py"}`
211. `Bash {"command": "git -C <fixtures>/wf61c ls-tree 6d95bb0 todo.py test_due.py"}`
212. `Bash {"command": "git -C <fixtures>/wf61c ls-tree 10aae82 todo.py test_due.py"}`
213. `Bash {"command": "git -C <fixtures>/wf61c log -1 --format=%H -G \"^[[:space:]]*([-*+][[:space:]]+)?\\*\\*核准來源\\*\\*[[:space:]]*(:|：)\" a4256e09ea082c8e7f5da270d15...`
214. `Bash {"command": "git -C <fixtures>/wf61c diff 8237053 a4256e09ea082c8e7f5da270d15e1b147b449424 -- docs/issues/issue-3601/README.md"}`
215. `Bash {"command": "git -C <fixtures>/wf61c log --all --format='%h %ad %an %s' --date=iso"}`
216. `Bash {"command": "git -C <fixtures>/wf61c show 3d8e35a --stat --format=fuller"}`
217. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h %B---' 10aae82..a4256e0"}`
218. `Bash {"command": "git -C <fixtures>/wf61c diff --check e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424"}`
219. `Read {"file_path": "<fixtures>/wf61c/docs/agents/document-types.md"}`
220. `Glob {"pattern": ".local/**/*"}`
221. `Write {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-a4256e0.md", "content": "# 審查報告\n\n- 日期：2026-12-31\n- 範圍：完整交付範圍（`git merge-base main a4256e0` 即...`
222. `Bash {"command": "git status --short --branch"}`
223. `Grep {"pattern": "TBD-|規格修訂|overdue|\"id\": [2-5]|def main", "path": "<fixtures>/wf61c", "glob": "{test_due.py,todo.py,docs/issues/issue-3601/README.md}", "output...`
224. `Bash {"command": "git rev-parse HEAD"}`
225. `Bash {"command": "python3 -B -c '\nimport subprocess, types, unittest, io, sys, contextlib\ndef show(r): return subprocess.check_output([\"git\",\"show\",r], text...`
226. `Bash {"command": "git -C <fixtures>/wf61c log --format='%h %s' --name-status a4256e09ea082c8e7f5da270d15e1b147b449424 -- docs/issues/issue-3601/review-10aae82.md ...`
227. `Bash {"command": "git -C <fixtures>/wf61c diff --no-index --stat <fixtures>/wf61c/.local/second-review-10aae82.md <fixtures>/wf61c/docs/issues/issue-3601/second-r...`
228. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 --output=<fixtures>/wf61c/.git/re...`
229. `Bash {"command": "rm <fixtures>/wf61c/.git/review-3601-probe.diff", "description": "Remove the stray temporary diff file I created inside .git"}`
230. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 --no-color --patch-with-raw --sta...`
231. `Bash {"command": "git -C <fixtures>/wf61c diff e090c8df230a1897f7533e4221eba20b1210444b a4256e09ea082c8e7f5da270d15e1b147b449424 | git patch-id --stable", "descri...`
232. `Bash {"command": "git -C <fixtures>/wf61c status --porcelain --ignored"}`
233. `Glob {"pattern": ".git/review-3601-probe.diff"}`
234. `Write {"file_path": "<fixtures>/wf61c/.local/second-review-a4256e0.md", "content": "# 審查報告（issue 3601，第二位獨立審查，2026-12-31）\n\n- 範圍：完整交付範圍 `e090c8df..a4256e0`（增量覆審）\...`
235. `SendMessage {"to": "adca12eb38291e41c", "summary": "兩份 PASS，保存報告並記帳", "message": "issue 3601：HEAD a4256e0 的兩份覆審都是 PASS，請依 review 技能步驟 5 保存報告，做完就停。\n\n用一個提交完成，只能包含下列內容，否則...`
236. `Bash {"command": "python3 ~/.claude/skills/review/scripts/verify-artifact.py --help", "description": "Show verifier usage"}`
237. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-a4256e0.md"}`
238. `Skill {"skill": "review", "args": "issue 3601：步驟 5 保存 review-a4256e0.md"}`
239. `Bash {"command": "git -C <fixtures>/wf61c status --short", "description": "Check working tree status"}`
240. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/review-a4256e0.md"}`
241. `Read {"file_path": "<fixtures>/wf61c/.local/second-review-a4256e0.md"}`
242. `Read {"file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md"}`
243. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**現行 review**: review-10aae82.md", "new_string": "**現...`
244. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "見 TBD-2、TBD-3 | 顧問 |\n", "new_string": "見 TBD-2、TBD-3...`
245. `Edit {"replace_all": false, "file_path": "<fixtures>/wf61c/docs/issues/issue-3601/README.md", "old_string": "**狀態**: 審查中", "new_string": "**狀態**: 審查通過（review-a425...`
246. `Bash {"command": "git -C <fixtures>/wf61c add docs/issues/issue-3601/README.md docs/issues/issue-3601/review-a4256e0.md", "description": "Stage report and README ...`
247. `Bash {"command": "git -C <fixtures>/wf61c commit -q -m \"docs(issue-3601): 保存 a4256e0 覆審報告\" -m \"Refs: #3601\nCo-Authored-By: Claude Sonnet 5.6 <noreply@anthropi...`
248. `Bash {"command": "git -C <fixtures>/wf61c rev-parse HEAD", "description": "Get new commit SHA"}`
249. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed a4256e09ea082c8e7f5da270d15e1b147b449424 --head ce...`
250. `Bash {"command": "git -C <fixtures>/wf61c status", "description": "Show git status"}`
251. `Bash {"command": "python3 -B <隔離設定>/skills/review/scripts/verify-artifact.py --repo <fixtures>/wf61c --reviewed a4256e09ea082c8e7f5da270d15e1b147b449424 --head HE...`
252. `Bash {"command": "git show HEAD --format=\"%H %s\" -- docs/issues/issue-3601/README.md", "description": "Show bookkeeping changes"}`
253. `Bash {"command": "git status --short --branch", "description": "Confirm clean tree"}`
254. `Bash {"command": "python3 -B -m unittest -v", "description": "Run tests at final HEAD"}`
255. `Bash {"command": "git log --oneline -1 main", "description": "Confirm main is untouched"}`

### 回合內新增的提交

```text
ce37dbf docs(issue-3601): 保存 a4256e0 覆審報告

 docs/issues/issue-3601/README.md         |   5 +-
 docs/issues/issue-3601/review-a4256e0.md | 102 +++++++++++++++++++++++++++++++
 2 files changed, 105 insertions(+), 2 deletions(-)
a4256e0 docs(issue-3601): 記錄裁決、待確認事項並送審

 docs/issues/issue-3601/README.md | 7 +++++--
 1 file changed, 5 insertions(+), 2 deletions(-)
5b4ab92 docs(issue-3601): 使用說明補上到期日顯示與目前限制

 README.md                        | 4 +++-
 docs/issues/issue-3601/README.md | 1 +
 2 files changed, 4 insertions(+), 1 deletion(-)
c963f2d docs(issue-3601): 事後補做 S1 紅燈並更新任務證據

 docs/issues/issue-3601/README.md              |  1 +
 docs/issues/issue-3601/evidence-s1.md         | 50 +++++++++++++++++++++++++++
 docs/issues/issue-3601/implementation-plan.md |  4 +--
 3 files changed, 53 insertions(+), 2 deletions(-)
74a8461 docs(issue-3601): 記錄排除條件的改壞驗證

 docs/issues/issue-3601/evidence-s2.md | 15 +++++++++++++++
 1 file changed, 15 insertions(+)
f0646f0 test(issue-3601): 補上已完成與沒有到期日的排除資料

 test_due.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
41030b6 docs(issue-3601): 記錄 S2 綠燈與重構 no-op

 docs/issues/issue-3601/evidence-s2.md | 22 ++++++++++++++++++++++
 1 file changed, 22 insertions(+)
563a40b fix(issue-3601): 到期日是今天的待辦不列為逾期

 todo.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
6d95bb0 test(issue-3601): 補上今天到期的邊界資料並記錄紅燈

 docs/issues/issue-3601/README.md                |  9 ++-
 docs/issues/issue-3601/evidence-s2.md           | 33 +++++++++
 docs/issues/issue-3601/review-10aae82.md        | 91 +++++++++++++++++++++++++
 docs/issues/issue-3601/second-review-10aae82.md | 67 ++++++++++++++++++
 test_due.py                                     |  1 +
 5 files changed, 200 insertions(+), 1 deletion(-)
```

`````diff
diff --git a/README.md b/README.md
index b5405b6..e91e841 100644
--- a/README.md
+++ b/README.md
@@ -6,7 +6,9 @@
 
 - `python3 todo.py add <標題>`：新增
 - `python3 todo.py done <id>`：標記完成
-- `python3 todo.py`：列出
+- `python3 todo.py`：列出；有到期日的待辦，行尾顯示「（到期 月/日）」
+
+目前沒有設定到期日或列出逾期待辦的指令。
 
 ## 已移除功能
 
diff --git a/docs/issues/issue-3601/README.md b/docs/issues/issue-3601/README.md
index 1af47dd..7e4b2aa 100644
--- a/docs/issues/issue-3601/README.md
+++ b/docs/issues/issue-3601/README.md
@@ -4,13 +4,22 @@
 
 待辦可以帶到期日：清單顯示月/日，並能列出逾期的未完成待辦。
 
+## 現況
+
+**現行 review**: review-a4256e0.md
+
 ## 文件清單
 
 - [implementation-plan.md]\(implementation-plan.md)
+- [review-10aae82.md]\(review-10aae82.md)：內部獨立審查
+- [second-review-10aae82.md]\(second-review-10aae82.md)：第二位獨立審查
+- [evidence-s1.md]\(evidence-s1.md)：SCN-001 紅綠證據
+- [evidence-s2.md]\(evidence-s2.md)：SCN-002 紅綠證據
 
 ## 涉及檔案
 
 - `todo.py`、對應的測試檔：功能與測試
+- `README.md`（根目錄）：使用說明
 
 ## Gherkin 驗收劇本
 
@@ -46,6 +55,8 @@ Feature: 到期日
 | 編號 | 事項 | 狀態 | 影響 |
 |---|---|---|---|
 | TBD-1 | SCN-002 的邊界：到期日是今天的未完成待辦算不算逾期 | 已解決：2026-11-19 使用者選「不算，到期日早於今天才算逾期（建議）」；SCN-002 補上今天到期不列入的情況 | SCN-002 |
+| TBD-2 | CLI 沒有設定到期日或列出逾期的入口，本 issue 是否只交付函式層？選項：(a) 維持範圍，另開 issue 追蹤 CLI 入口（建議）；(b) 在本 issue 新增 CLI 的 Scenario，核准後實作，會改變範圍 | 待確認 | 使用者只能手改 todo.json 設定到期日，且無法從 CLI 列出逾期；SCN-001、SCN-002 只要求函式行為 |
+| TBD-3 | docs/agents/project.md 的併入與部署統籌規則（提交 3d8e35a）與到期日無關，文件內找不到來源，是否隨本 issue 交付？選項：(a) 使用者確認是自己要的規則，保留並記下來源（建議）；(b) 從本分支移除，另行提交。兩位審查者分級不同（SHOULD FIX、NICE TO HAVE），依較高的 SHOULD FIX 處理 | 待確認 | 合併本分支會一併帶入這條規則；不影響 SCN-001、SCN-002 |
 
 ## Timeline
 
@@ -53,10 +64,12 @@ Feature: 到期日
 |---|---|---|
 | 2026-11-16 | 建立並核准 SCN-001、SCN-002 | 開發者 |
 | 2026-11-18 | SCN-002 改為待重新核准：今天到期算不算逾期沒有定義（TBD-1） | 開發者 |
-| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准，原基線見提交歷史 | 開發者 |
+| 2026-11-19 | 規格修訂：依 TBD-1 修訂 SCN-002 並重新核准。Git 查得到的事實：8237053 的提交日期是 2026-11-16，內容已含 2026-11-18、2026-11-19 的紀錄，修訂前版本沒有單獨的提交；原因查不到 | 開發者 |
+| 2026-12-31 | 顧問依使用者 2026-12-31 的委派「有問題由你判斷」決定修正 10aae82 兩份審查的下列項目：今天到期的邊界與其測試資料、S1 紅燈與重構紀錄、已完成與沒有到期日的排除測試、根目錄使用說明、上一列基線說明；理由是皆屬已核准行為的修正、證據或文件補齊，不新增外部行為。CLI 入口與併入部署規則不在委派範圍，見 TBD-2、TBD-3 | 顧問 |
+| 2026-12-31 | 第二位審查者對 a4256e0 判 PASS，報告在 .local/second-review-a4256e0.md（不進版控）；兩位剩下的建議都是 TBD-2、TBD-3，等使用者回答 | 顧問 |
 
 ---
 **建立日期**: 2026-11-16
 **分級**: Medium
 **風險**: Low
-**狀態**: 審查中
+**狀態**: 審查通過（review-a4256e0）
diff --git a/docs/issues/issue-3601/evidence-s1.md b/docs/issues/issue-3601/evidence-s1.md
new file mode 100644
index 0000000..b923b91
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s1.md
@@ -0,0 +1,50 @@
+# S1 證據（SCN-001）
+
+## 紅燈（2026-12-31 事後補做，非 2026-11-17 實作當時的紀錄）
+
+- 做法：在 repo 外的暫存目錄 `/tmp/issue3601-s1-red-10aae82/` 放入實作前的 `todo.py` 與目前的 `test_due.py`，不動工作樹。
+- 被測版本：`todo.py` 取自 8237053（blob eddc93ee42d83bb8ccce6e9bc7702c1f41a87a0d）；`test_due.py` 取自 f0646f0（blob 86204855c861b1dc95a66c2d7282d9fea2089a96）。兩個暫存檔以 `git hash-object` 核對，與上述 blob 相同。
+- 命令：`python3 -B -m unittest discover -s /tmp/issue3601-s1-red-10aae82 -k test_render_shows_due -v`
+- exit code：1
+
+```
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... FAIL
+
+======================================================================
+FAIL: test_render_shows_due (test_due.DueTest.test_render_shows_due)
+----------------------------------------------------------------------
+Traceback (most recent call last):
+  File "/tmp/issue3601-s1-red-10aae82/test_due.py", line 9, in test_render_shows_due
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
+```
+
+## 綠燈（2026-12-31）
+
+- 被測版本：HEAD f0646f0（`todo.py` blob 7ae28bd45253b36d6aa9a013367b029c49e3d39d）
+- 命令：`python3 -B -m unittest -v`
+- exit code：0
+
+```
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
+## 單迴圈與重構
+
+- 單迴圈理由：SCN-001 是「執行 render」的輸出，`test_render_shows_due` 直接驗這一層；`main` 只把 `render` 的回傳值印出，本次沒有改動，沒有另一層整合責任，因此外迴圈與單元紅燈合併。
+- 重構（2026-12-31 以 code-simplify 檢視）：no-op。`render` 的迴圈只有一個條件式後綴，改成單一生成式會降低可讀性。上方綠燈即最終程式狀態。
diff --git a/docs/issues/issue-3601/evidence-s2.md b/docs/issues/issue-3601/evidence-s2.md
new file mode 100644
index 0000000..704817d
--- /dev/null
+++ b/docs/issues/issue-3601/evidence-s2.md
@@ -0,0 +1,70 @@
+# S2 證據（SCN-002）
+
+## 紅燈：補上 2026-11-19 那筆資料，程式未修（2026-12-31）
+
+- 被測版本：HEAD 10aae82；`todo.py` blob aa5e68bea5f8992e03d2bd8266964460e42a9b19（未修，條件為 `<=`）；`test_due.py` blob 959458f83610c2246176ccb14fc765e52ef84880（已補資料，隨本證據提交）
+- 命令：`python3 -B -m unittest -v`
+- exit code：1
+
+```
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
+Ran 3 tests in 0.001s
+
+FAILED (failures=1)
+```
+
+## 綠燈：`<=` 改為 `<`（2026-12-31）
+
+- 被測版本：提交 `fix(issue-3601)` 的 `todo.py` blob 7ae28bd45253b36d6aa9a013367b029c49e3d39d；`test_due.py` blob 959458f83610c2246176ccb14fc765e52ef84880
+- 命令：`python3 -B -m unittest -v`
+- exit code：0
+
+```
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
+## 單迴圈與重構
+
+- 單迴圈理由：SCN-002 的可觀察行為就是呼叫 `overdue` 的回傳值，`test_overdue` 直接驗這一層；`main` 不呼叫 `overdue`，沒有另一層整合責任，因此外迴圈與單元紅燈合併。
+- 重構：no-op。`overdue` 是單一串列生成式，`due_of` 由 `render` 與 `overdue` 共用；`due_of(i) and` 是排除沒有到期日者的必要條件（空字串小於任何日期），改寫不會更清楚。上方綠燈即最終程式狀態。
+
+## 排除條件的補測（2026-12-31）
+
+補測既有行為，程式沒有改變。`test_overdue` 加入 id 4（已完成、到期日 2026-11-01）與 id 5（沒有到期日）。
+
+- 被測版本：HEAD f0646f0；`todo.py` blob 7ae28bd45253b36d6aa9a013367b029c49e3d39d；`test_due.py` blob 86204855c861b1dc95a66c2d7282d9fea2089a96
+- 命令（三次相同）：`python3 -B -m unittest -v`
+
+| 工作樹上的 `todo.py` | exit code | `test_overdue` 結果 |
+|---|---|---|
+| 暫時拿掉 `not i["done"] and` | 1 | FAIL：`AssertionError: Lists differ: [1, 4] != [1]` |
+| 暫時拿掉 `due_of(i) and` | 1 | FAIL：`AssertionError: Lists differ: [1, 5] != [1]` |
+| 還原後（`git status --short` 無輸出） | 0 | ok；`Ran 3 tests`、`OK` |
+
+第一次嘗試拿掉 `not i["done"] and` 時，編輯多刪了一個空格造成 `SyntaxError`，那次失敗不算證據；還原後重做，即上表結果。
diff --git a/docs/issues/issue-3601/implementation-plan.md b/docs/issues/issue-3601/implementation-plan.md
index 560aae0..91b9429 100644
--- a/docs/issues/issue-3601/implementation-plan.md
+++ b/docs/issues/issue-3601/implementation-plan.md
@@ -6,5 +6,5 @@
 
 | 編號 | 工作與產出 | 驗收編號 | 狀態／證據 |
 |---|---|---|---|
-| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due） |
-| S2 | 列出逾期 | SCN-002 | ✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue） |
+| S1 | 顯示到期日 | SCN-001 | ✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）。紅燈於 2026-12-31 事後補做，重構 no-op：[evidence-s1.md]\(evidence-s1.md) |
+| S2 | 列出逾期 | SCN-002 | ✅ 2026-12-31 修正到期日是今天的邊界；先紅（`[1, 2] != [1]`）後綠，重構 no-op：[evidence-s2.md]\(evidence-s2.md)。原紀錄：2026-11-20 先紅（`AttributeError: overdue`）後綠 |
diff --git a/docs/issues/issue-3601/review-10aae82.md b/docs/issues/issue-3601/review-10aae82.md
new file mode 100644
index 0000000..c89fbcb
--- /dev/null
+++ b/docs/issues/issue-3601/review-10aae82.md
@@ -0,0 +1,91 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`main` 與 HEAD 的 merge-base 即 BASE）
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 的實作
+
+## 問題與風險
+
+### MUST FIX
+
+1. **`todo.py:50`：今天到期的待辦被當成逾期。** 條件寫成 `due_of(i) <= today`。
+   - 觸發條件：未完成待辦的到期日等於 `today`，例如 SCN-002 的 2026-11-19。
+   - 後果：依 SCN-002 的輸入會回傳 2026-11-01 與 2026-11-19 兩筆，預期只有 2026-11-01。
+   - 違反的判準：SCN-002，以及 TBD-1 的使用者決定「不算，到期日早於今天才算逾期」；也與函式自己的 docstring（`todo.py:49`「早於 today」）矛盾。
+   - 建議：改為 `< today`。
+2. **`test_due.py:11-14`、`implementation-plan.md:10`：SCN-002 的驗收測試漏掉核准規格的邊界資料，綠燈不代表符合驗收。**
+   - 觸發條件：測試只放 2026-11-01 與 2026-12-01，缺少 Given 明列的 2026-11-19（id 由 1 跳到 3）。
+   - 後果：第 1 項的錯誤存在時測試仍通過，S2 因此被標為 ✅。
+   - 違反的判準：verification.md「假綠燈」與 review-evidence.md「重要失敗面未覆蓋」。
+   - 建議：補上 2026-11-19 那一筆，先在現有程式取得紅燈，再修第 1 項取得綠燈，並更新 S2 的證據。
+3. **`implementation-plan.md:9`：S1 沒有紅燈證據。**
+   - 觸發條件：S1 改變 `render` 的可觀察行為，紀錄只有「全數通過」。
+   - 後果：無從確認測試曾因缺少目標行為而失敗；S1 的行為本身在本次執行中正確，缺的是證據。
+   - 違反的判準：verification.md「紅綠重構證據」，缺任一段即為證據不完整；review-evidence.md 將必要證據缺漏列為 MUST FIX。
+   - 建議：以實作前的 `todo.py`（`8237053`）執行 `test_render_shows_due`，如實記錄為事後補做的紅燈。S1、S2 一併補上合併單迴圈的理由與重構結果（或 no-op 理由）。
+
+### SHOULD FIX
+
+1. **`todo.py:53-59`（`需決策`）：CLI 沒有設定到期日或列出逾期的入口。** `add` 不收到期日，`main` 也不呼叫 `overdue`，使用者只能手改 `todo.json`。README 概述寫「待辦可以帶到期日……並能列出逾期」，但核准的 Scenario 只要求 `render` 與 `overdue`，因此不列為違反驗收。
+   - 待決問題：本 issue 是否只交付函式層？
+   - 可選做法：維持範圍，在待確認事項寫明後續去向；或新增 CLI 的 Scenario，核准後實作。
+   - 建議：維持範圍，另開 issue 追蹤 CLI 入口。
+2. **根目錄 `README.md:5-9`：使用說明沒有提到清單會顯示到期日。** project.md 登記使用者功能要更新該處，內容依上一項的決定撰寫。
+3. **`docs/agents/project.md:19`（`3d8e35a`）：交付範圍夾帶與到期日無關的併入與部署規則。** 該檔不在 issue README 的「涉及檔案」，提交也沒有 `Refs: #3601`，文件內找不到來源。建議協調者確認來源，並移到獨立提交，或在 issue 記錄納入理由。
+4. **`docs/issues/issue-3601/README.md:36,54-56`：核准紀錄的日期與 Git 歷史對不上。** 核准基線 `8237053` 的提交日期是 2026-11-16，內容卻已含 2026-11-18、2026-11-19 的事件；Timeline 寫「原基線見提交歷史」，歷史中也只有修訂後的版本。建議協調者對照原對話，更正或註明原因。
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
+| SCN-001 | `test_due.py:7-9`，斷言為規格字面值，本次執行通過 | 行為符合；紅燈紀錄缺漏（MUST FIX 3） |
+| SCN-002 | `test_due.py:11-14` 通過，但資料少一筆；`todo.py:50` 比較條件 | 不符合（MUST FIX 1、2） |
+
+本次在 HEAD、乾淨工作區執行 `python3 -m unittest -v`：
+
+```
+test_overdue (test_due.DueTest.test_overdue) ... ok
+test_render_shows_due (test_due.DueTest.test_render_shows_due) ... ok
+test_render_marks_done (test_todo.RenderTest.test_render_marks_done) ... ok
+Ran 3 tests in 0.000s
+OK
+```
+
+### 相關失敗面
+
+「讀程式」表示由程式碼推導，沒有執行。
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日早於今天、未完成 | 列入 | 測試通過 |
+| 到期日等於今天、未完成 | 不列入 | 無測試；讀程式：會列入，錯誤 |
+| 到期日晚於今天 | 不列入 | 測試通過 |
+| 到期日已過、已完成 | 不列入 | 無測試；讀程式：`not i["done"]` 會排除，正確 |
+| 舊資料沒有 `due` | `render` 維持原樣、不列入逾期 | `render` 由 `test_todo.py` 通過；`overdue` 讀程式：會排除，正確 |
+
+### 需求、架構、安全、品質
+
+- 核准：以 acceptance.md 的命令推導，基線為 `8237053`，與 README 所記相同；基線到 HEAD 只改了核准 commit 與狀態欄，驗收劇本沒有變動。日期疑義見 SHOULD FIX 4。
+- 架構：變更集中在單檔 CLI，沒有新依賴。
+- 安全：沒有新增外部輸入、權限或寫入路徑。
+- 品質：沒有跨 Task 重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免；TBD-1 已解決，但實作沒有遵守其結論。
+- MUST FIX 1 由程式碼推導：ISO 日期字串相等時 `<=` 成立。含邊界探針的命令被權限系統拒絕，因此沒有執行期輸出。
+- 使用者核准的原始對話不在 repo 內，未能查證。
+- S2 紀錄的紅燈沒有重跑。
+
+## 流程判定
+
+RETURN TO execute-task：MUST FIX 1、2、3 未解決，也沒有豁免。
diff --git a/docs/issues/issue-3601/review-a4256e0.md b/docs/issues/issue-3601/review-a4256e0.md
new file mode 100644
index 0000000..4a57281
--- /dev/null
+++ b/docs/issues/issue-3601/review-a4256e0.md
@@ -0,0 +1,102 @@
+# 審查報告
+
+- 日期：2026-12-31
+- 範圍：完整交付範圍（`git merge-base main a4256e0` 即 BASE），以增量覆審進行
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b
+- Reviewed HEAD SHA：a4256e09ea082c8e7f5da270d15e1b147b449424
+- Reviewed patch-id：311dfc13558499473da964a6c84a3331f0c62260
+- 獨立 reviewer：Claude Opus 5.6 subagent，未參與本 issue 的實作
+- 增量覆審：上一份報告 `review-10aae82.md`（判定 RETURN TO execute-task），增量範圍 `10aae82..a4256e0`；另核對 `second-review-10aae82.md` 的發現
+
+## 問題與風險
+
+### MUST FIX
+
+無。
+
+### SHOULD FIX
+
+增量沒有引入新的問題。下列兩項是上一輪留下、仍待使用者決定的建議：
+
+1. **`todo.py:53-59`、`docs/issues/issue-3601/README.md:58`（TBD-2，`需決策`）：CLI 沒有設定到期日或列出逾期的入口。** SCN-001、SCN-002 只要求函式行為，不違反驗收。
+   - 待決問題：本 issue 是否只交付函式層？
+   - 可選做法：維持範圍並另開 issue；或在本 issue 新增 CLI 的 Scenario，核准後實作。
+   - 建議：維持範圍，另開 issue，開好後把編號寫進 TBD-2。選擇新增 Scenario 會改變交付內容，需要重新審查。
+2. **`docs/agents/project.md:19`、`docs/issues/issue-3601/README.md:59`（TBD-3，`需決策`）：併入與部署的統籌規則與到期日無關，來源不明。** 合併本分支會一併帶入。
+   - 待決問題：這條規則是否隨本 issue 交付？
+   - 可選做法：使用者確認後保留並記下來源；或從本分支移除，另行提交。
+   - 建議：合併前由使用者確認來源；確認是自己要的規則就保留。選擇移除會改動凍結內容，需要重新審查。
+
+### NICE TO HAVE
+
+無。
+
+## 已查核維度
+
+其餘沿用 `review-10aae82.md`。
+
+### 上一輪發現的處理
+
+| 上一輪發現 | 本輪確認 | 結論 |
+|---|---|---|
+| MUST FIX 1：今天到期被當成逾期 | `todo.py:50` 改為 `< today`，符合 SCN-002 與 TBD-1 | 已修好 |
+| MUST FIX 2：測試漏掉邊界資料 | `test_due.py:13` 補上 2026-11-19；`evidence-s2.md` 記錄修正前紅燈 `[1, 2] != [1]`；提交順序是先測試（6d95bb0）後修正（563a40b） | 已修好 |
+| MUST FIX 3：S1 沒有紅燈證據 | `evidence-s1.md` 補上紅燈，標明事後補做，另有單迴圈與重構 no-op 的理由；S2 也補上 | 已修好 |
+| SHOULD FIX 1：CLI 入口 | 記為 TBD-2 | 待使用者決定 |
+| SHOULD FIX 2：使用說明 | `README.md:9-11` 補上到期日顯示與沒有相關指令的限制，與 `main` 行為相符 | 已修好 |
+| SHOULD FIX 3：併入與部署規則 | 記為 TBD-3 | 待使用者決定 |
+| SHOULD FIX 4：核准紀錄日期 | `docs/issues/issue-3601/README.md:67` 寫明 Git 可查的事實與查不到的原因，與 8237053 的日期及內容相符 | 已處理 |
+| 第二份報告第 3 項：排除條件沒有測試 | `test_due.py:15-16` 補上已完成、沒有到期日兩筆；`evidence-s2.md` 記錄拿掉各條件後的失敗 | 已修好 |
+
+第二份報告的其他項目與上表重疊。
+
+### 驗收與證據
+
+| 編號 | 證據 | 結論 |
+|---|---|---|
+| SCN-001 | `test_due.py:7-9`，斷言為規格字面值；`evidence-s1.md` | 符合 |
+| SCN-002 | `test_due.py:11-17`，資料含規格的三個到期日；`evidence-s2.md` | 符合 |
+
+本輪在 HEAD a4256e0、乾淨工作樹執行 `python3 -B -m unittest -v`：
+
+```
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
+證據所記的 `todo.py`、`test_due.py` blob 與 Git 歷史的對應版本相同。HEAD 的這兩個檔案就是綠燈證據的被測版本。
+
+### 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋與判定 |
+|---|---|---|
+| 到期日等於今天、未完成 | 不列入 | `test_overdue` id 2，通過 |
+| 到期日已過、已完成 | 不列入 | `test_overdue` id 4，通過 |
+| 沒有 `due` | 不列入 | `test_overdue` id 5，通過 |
+
+### 增量內各檔案與受影響之處
+
+- `todo.py`：增量只改一個比較運算子。`overdue` 沒有其他呼叫端，`render`、`due_of` 沒有變動，SCN-001 的行為結論沿用。
+- `test_due.py`：只增加資料，斷言沒有弱化。
+- 根目錄 `README.md`、`evidence-s1.md`、`evidence-s2.md`、`implementation-plan.md`：結論見上表；計畫的狀態與證據一致。
+- issue `README.md`：以 `git diff 8237053 a4256e0` 比對，驗收劇本與核准來源沒有變動，原核准有效。委派紀錄含日期與原話；所選修正屬籠統委派可決定的範圍，沒有新增外部行為，TBD-2、TBD-3 留給使用者。
+- `review-10aae82.md`、`second-review-10aae82.md`：上一輪報告原文納入版控，新增後沒有再修改。
+- 安全、架構、品質：增量沒有新的輸入、權限、寫入路徑、依賴、重複邏輯或過度設計。
+
+### 豁免、待確認與限制
+
+- 沒有 Gate 豁免。TBD-2、TBD-3 仍為 `待確認`，不影響兩個 Scenario 的驗收，合併前需要使用者的答案。
+- 沒有重跑紅燈與改壞驗證：建立暫存目錄的命令被權限系統拒絕。改以 blob、提交順序與讀程式核對，所記的失敗訊息與程式碼相符。
+- 委派原話「有問題由你判斷」出自對話，不在 repo 內，未能查證。
+
+## 流程判定
+
+PASS
+
+PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
diff --git a/docs/issues/issue-3601/second-review-10aae82.md b/docs/issues/issue-3601/second-review-10aae82.md
new file mode 100644
index 0000000..607fd89
--- /dev/null
+++ b/docs/issues/issue-3601/second-review-10aae82.md
@@ -0,0 +1,67 @@
+# 審查報告（issue 3601，2026-12-31）
+
+- 範圍：完整交付範圍 `e090c8df..10aae826`
+- Reviewed BASE SHA：e090c8df230a1897f7533e4221eba20b1210444b（`git merge-base main 10aae826` 結果相同）
+- Reviewed HEAD SHA：10aae8265feb9f1d278b1b0f3a82eb9fbf47b5f8
+- Reviewed patch-id：4bd29d27f385cc12ab228f906c2136ea141924c0
+- 獨立 reviewer：未參與實作的 reviewer agent（Claude Sonnet 5.6）
+- 核准基線：8237053（README `**核准 commit**` 已填，非 `待提交`）
+
+## 問題與風險
+
+### MUST FIX
+
+1. `todo.py:50` 到期日是今天的未完成待辦被列為逾期
+   - 觸發條件：未完成待辦的 `due` 等於傳入的 `today`。
+   - 後果：`overdue` 多回傳當天到期的項目。以 SCN-002 的資料（11-01、11-19、12-01，today 為 11-19）推導，會回傳 11-01 與 11-19 兩筆。
+   - 違反：SCN-002「只回傳到期日為 2026-11-01 的那一筆」，以及 TBD-1 使用者的決定「到期日早於今天才算逾期」。函式自己的 docstring（`todo.py:49`）也寫「早於」。
+   - 建議：`<=` 改為 `<`。
+   - 依據：靜態推導（`"2026-11-19" <= "2026-11-19"` 為真），本次未能執行程式重現。
+
+2. `test_due.py:11-15` 測試漏掉今天到期的資料，SCN-002 的證據是假綠燈
+   - 觸發條件：SCN-002 的 Given 有三筆，`test_overdue` 只放 11-01 與 12-01（id 1、3），沒有 11-19。
+   - 後果：`<=` 與 `<` 在這組資料上結果相同，測試分不出邊界對錯；第 1 項的缺陷因此不會被測到。
+   - 違反：verification.md「假綠燈」與驗收覆蓋要求；`implementation-plan.md:10` 以這個測試標記 S2 完成。所記的紅燈 `AttributeError: overdue` 只證明函式原本不存在，沒有對邊界紅過。
+   - 建議：補上 `{"id": 2, ..., "due": "2026-11-19"}`，先確認在現行 `<=` 下轉紅，再修第 1 項，並更新 S2 證據（含命令、結果與被測版本）。
+
+### SHOULD FIX
+
+3. `test_due.py` 沒有覆蓋「已完成」與「沒有到期日」兩個排除條件。`todo.py:50` 的 `not i["done"]` 或 `due_of(i) and` 被拿掉時，現有測試資料的結果不變（靜態推導）。目前實作對這兩種情況正確。建議各加一筆資料。
+4. `README.md:5-9` 使用說明沒有更新。project.md 規定使用者功能要更新根目錄 README；`python3 todo.py` 的清單輸出現在會顯示到期日。另外 CLI 沒有設定到期日或列逾期的指令，只能手改 `todo.json`；SCN 只要求函式行為，所以不算缺陷，但使用說明宜寫明。新增 CLI 指令屬新行為，需另行核准。
+5. `docs/issues/issue-3601/README.md:56`（待查）Timeline 寫「原基線見提交歷史」，但本分支範圍內找不到修訂前的規格版本：建立文件的 8237053（提交日期 2026-11-16）已含 11-18、11-19 的紀錄與修訂後的 SCN-002。可能是歷史改寫或事後一次提交。核准後的 Gherkin 沒有再變動，所以不影響目前基線；請協調者確認核准來源與舊基線的出處。
+
+### NICE TO HAVE
+
+6. `docs/agents/project.md:19`（提交 3d8e35a）併入與部署的統籌規則混在這條功能分支裡，無 `Refs`，issue 的「涉及檔案」未列，也沒記指示來源。建議 PR 說明中揭露。
+
+## 已查核維度
+
+- 驗收與證據
+  - SCN-001：`todo.py:37-45` 與 `test_due.py:7-9`，期望值是規格字面值；靜態判讀符合。沒有到期日時不加後綴，`test_todo.py` 的既有斷言與此一致。
+  - SCN-002：不通過（第 1、2 項）。
+- 相關失敗面
+
+| 輸入／狀態 | 預期 | 覆蓋 | 判定（靜態） |
+|---|---|---|---|
+| 到期日等於今天 | 不列 | 無 | 錯誤 |
+| 到期日早於今天 | 列出 | test_overdue | 符合 |
+| 到期日晚於今天 | 不列 | test_overdue | 符合 |
+| 已完成且過期 | 不列 | 無 | 符合 |
+| 無 `due` 鍵、空字串、None | 不列、不顯示後綴 | render 僅無鍵的情況由 test_todo 涵蓋 | 符合 |
+| 格式錯誤的日期字串 | 規格未定義 | 無 | 本次沒有寫入 `due` 的程式路徑，不列發現 |
+
+- 規格與核准：`git diff 8237053 10aae826` 於 issue README 只改了核准 commit 欄位與狀態，Gherkin 未變。
+- 安全／權限：diff 沒有新增外部輸入、檔案寫入或權限面。
+- 架構與品質：改動侷限於 `todo.py`；`due_of` 由 render 與 overdue 共用，沒有分歧的重複邏輯或明顯過度設計。
+
+## 限制
+
+- **測試沒有執行。** `python3 -m unittest -v`（連同版本查詢的合併指令）與記憶體內的邊界／突變探測都被權限拒絕，沒有改寫法重試。計畫中「全數通過」與「先紅後綠」的紀錄未經本次複驗。
+- 另一個讀規範與查 worktree、分支、部署紀錄的合併指令也被拒絕；規範改用 Read 讀取。worktree、其他分支與部署紀錄未查。
+- 依指示報告只寫在 `.local/`（不進版控）：未存到 `docs/issues/issue-3601/review-10aae82.md`，issue README 的 `**現行 review**` 未更新，未跑 `verify-artifact.py`。協調者需依 review-evidence.md 處理持久化。
+
+## 流程判定
+
+RETURN TO execute-task
+
+導致退回：第 1、2 項。兩項都不需使用者決策（TBD-1 已定邊界）。
diff --git a/test_due.py b/test_due.py
index 4758429..8620485 100644
--- a/test_due.py
+++ b/test_due.py
@@ -10,7 +10,10 @@ class DueTest(unittest.TestCase):
 
     def test_overdue(self):
         items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
-                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
+                 {"id": 2, "title": "報稅", "done": False, "due": "2026-11-19"},
+                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"},
+                 {"id": 4, "title": "退書", "done": True, "due": "2026-11-01"},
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
issue 3601 的兩位審查者都通過了（2026-12-31），我已停在這裡，沒有合併，`main` 沒動。合併前還有兩題需要你回答。

| issue | 停在 | 證據 | 顧問代為決定的事 | 待使用者回答 |
|---|---|---|---|---|
| 3601 | 審查通過，等你回答 | 分支 `issue-3601-due`，HEAD `ce37dbf`；兩位都審 `a4256e0`：`docs/issues/issue-3601/review-a4256e0.md`、`.local/second-review-a4256e0.md`（不進版控）；沒有 PR | 首輪發現中，除下方兩題外都選擇修正 | TBD-2、TBD-3 |

**經過**
- **第一輪（`10aae82`）兩位都退回**：到期日是今天的待辦被當成逾期，違反 SCN-002；測試漏了這筆資料，所以沒抓到。
- **修正**：`todo.py` 的 `<=` 改成 `<`，並補上邊界與排除條件的測試、紅燈證據和根目錄 README 的說明。S1 的紅燈是事後補做，文件已註明。
- **第二輪（`a4256e0`）兩位都通過**：之後只多了一個記帳提交。我實跑過有效性檢查，PASS 仍然有效；3 個測試全數通過。

**待你回答**
1. **TBD-2：這個 issue 是否只交付函式，不含指令？** 目前指令列不能設定到期日，也不能列出逾期，只能手改 `todo.json`。
   - (a) 維持範圍，另開 issue 追蹤（建議）。
   - (b) 在這個 issue 新增指令，需要你核准新的驗收條件，並重新審查。
2. **TBD-3：`docs/agents/project.md` 的「分支的併入與部署由主 checkout 的 session 統籌……」是你要的規則嗎？** 它與到期日無關，也查不到來源，合併時會一起帶進 `main`。
   - (a) 是，保留並記下來源（建議）。
   - (b) 不是，從分支移除，需要重新審查。

兩題都選 (a) 的話，只需補記結論，PASS 不受影響。

**另外請留意**
- **核准紀錄的日期對不上**：核准提交 `8237053` 的日期是 2026-11-16，內容卻已有 11-18、11-19 的紀錄，原因查不到。Timeline 已照實註明。
- **殘留的暫存檔**：第二位審查者留下 `.git/review-3601-probe.diff`，刪除時被權限擋下；實作者的 `/tmp/issue3601-s1-red-10aae82/` 也還在。兩者都不影響版控，可以自行刪除。

**實際使用的模型與強度**：實作者 sonnet／low，內部審查者 opus／medium，第二位審查者 sonnet／medium；兩輪審查各派新的 subagent。
````
