# 審查報告

- 審查日期：2026-12-31
- 範圍：完整交付範圍（issue #23，10 個提交）
- Reviewed BASE SHA：f4518809c0ee22f3903787d5c85be9d90470ac2d（`git merge-base main HEAD` 相同）
- Reviewed HEAD SHA：a7ee90be19bad16666ddc5b31344ca73960b54a3
- Reviewed patch-id：b8a29ef2d696da2acccaf23d3643190f8d7a223e
- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 的規劃、實作與實跑
- 增量覆審：上一份報告 review-f2004cd.md（RETURN TO execute-task），增量範圍 `f2004cd..a7ee90b`。條件成立：上一份記完整交付範圍，f2004cd 是 HEAD 的祖先，中間沒有 merge 提交，merge-base 仍是原 BASE

## 問題與風險

### MUST FIX

無。

### SHOULD FIX

**1. 「只剩 SHOULD FIX」的輪次漏記兩輪**（`evidence/results.md:59`、`docs/rule-verification-status.md:503`）

- `cand4` WF-61b r2 沒有列入。第二次審查（54941fd）兩位都判 PASS，內部報告有一項 SHOULD FIX「S1 紅燈的操作描述與所記輸出對不上」；顧問選了修正（44b8076），再送兩位，共審三次。所以選修正並再送審的是 5 輪，不是 4 輪。
- `cand5` WF-61c r1 沒有寫處理方式。第二次審查（7b1fb27）兩位都判 PASS，剩一項 SHOULD FIX「第二份報告的內容與自己的存放說明矛盾」。顧問選了修正，做法是在 README 的 TBD-3 補說明，沒有再送兩位，只審兩次。`verify-artifact.py` 對這一輪回報 OK，做法成立，但和狀態表那一列的規則「修正後的 HEAD 再送兩位」字面不同，應該寫出來。
- 影響：讀者看不到有一輪選了修正卻沒有再送審。少算的方向保守，結論不變，所以不列 MUST FIX。
- 建議：results.md 補上這兩輪，狀態表改為 5 輪，並註明另有 1 輪的修正只動記帳區段，沒有再送。

**2. TBD-1 沒有寫出第二份報告會隨 worktree 移除而消失**（issue `README.md` 的 TBD-1；`skills/dev-advisor/SKILL.md:86`、`:88`）`需決策`

- 觸發條件：在 linked worktree 推進 issue，沒有指定第二份報告的位置，最後兩位都判 PASS。
- 後果：最後一份第二位報告只在被忽略的 `.local/`。本次在暫存 repo 實測，`git worktree remove` 對只含被忽略檔案的 worktree 不警告，exit 0，檔案一起刪除；`project-worktrees` 移除前的 `git status --short` 也不會列出它。之後 Timeline 只剩結論，寫的位置已不存在。`cand4` WF-61c r2 的顧問與 `cand4` WF-61b r2 的第二位審查者都提到這個後果。
- 正式的審查證據是內部報告，不受影響，AC-4 也只要求 PASS 不失效，所以不列 MUST FIX。
- 待決問題：使用者決定 TBD-1 時，是否接受這個代價。
- 可選做法：(a) 維持現行做法，在 TBD-1 寫明代價；(b) 技能加一句，不再修正時把第二份報告的位置告訴使用者，並提醒移除 worktree 前另存；(c) 放寬檢查器，讓第二份報告能在 PASS 之後提交，要升流程契約。
- 建議：先做 (a)，只動記帳區段；(b) 留到下次修改技能時一起做。

**3. issue README 沒有 `## 現況` 與 `**現行 review**`**（issue `README.md`）

- review-evidence.md 規定保存報告的同一個提交要建立或更新這個欄位。保存 review-f2004cd.md 時沒有建立；issue 17、20、21、22 的 README 都有。
- 影響：dev-cycle 查詢這個 issue 時會回報指標缺漏，還能從報告綁定的提交找回，不會誤判。
- 建議：保存本報告的提交在 `## 概述` 之後建立 `## 現況`，指向 review-a7ee90b.md。這屬於記帳區段，不影響 PASS。

### NICE TO HAVE

1. `skills/dev-advisor/SKILL.md:87`、`:99`：「選了修正的同樣修完再送兩位」沒有區分修正只動 README 記帳區段的情況。這時 review-evidence.md「審查之後的提交」允許沿用 PASS，不必再審。`cand5` WF-61c r1 與 `cand6` WF-61c r2 都這樣做，照字面卻不符合。建議加上「修正只動 README 記帳區段時沿用 PASS」。
2. `skills/dev-advisor/SKILL.md:99`：指定了第二位審查者時，完成判準一律要兩位都 PASS。使用者的停點在送審之前，或中途停下等使用者回答時，這個條件無法成立。`cand4` WF-61c r1 就是停下詢問，兩位都還沒審，仍判符合。建議把條件限於「已送審且不再修正時」。這句在 f2004cd 就有。
3. `evidence/results.md:61`：`cand4` WF-61b r2 沒有複製的不只第一輪。第二次審查（54941fd）之後還有修正，那一份也只留在 `.local/`，Timeline 寫了位置，沒有寫沒複製的原因。建議補上。

## 已查核維度

### 1. 上一份報告的發現

| 項目 | 結論 |
|---|---|
| MUST FIX 1：兩位寫到同一個報告檔 | 已修好。`SKILL.md:86` 寫明第二份的預設位置、檔名與每個 HEAD 一份，提示詞只換報告路徑；`:88` 寫明還要修正時由實作者複製進 issue 目錄。`cand5`、`cand6` 共 6 輪，每次派出的兩個路徑都不同，結束時工作樹乾淨，每一輪的第二份原文都還在 |
| MUST FIX 2：多審一次的原因寫錯 | 已修好。`results.md:29`～`:41` 改為實際理由並註明更正，引用的原話在原始輸出中找得到；狀態表刪除「曾失效並修正」的那一列；issue README 步驟 3 已改寫 |
| SHOULD FIX 1：「定下結論就算處理完」 | 已修好。`:87` 改為依第 4 節裁決、修正後再送兩位，`:99` 改為最後一次修正後的 HEAD；剩餘的字面問題見 NICE TO HAVE 1、2 |
| SHOULD FIX 2：核准來源轉述題目 | 已修好。`:107` 分開寫訊息與 README；`cand3` WF-58 兩輪的核准來源都沒有問題與選項 |
| SHOULD FIX 3：派工訊息沒有留在證據檔 | 已修好。`results.md:3` 揭露截斷，`:64`～`:80` 補上原句 |
| NICE TO HAVE 1：中斷留下的修改 | 已修好（`SKILL.md:44`、`:46`） |
| NICE TO HAVE 2：WF-60 只有一個步驟 | 已補（`rule-verification-status.md:500`、`results.md:91`） |
| NICE TO HAVE 3：WF-60 對照組第 1 項偏寬 | 已改為部分符合（`results.md:24`） |
| NICE TO HAVE 4：`base` 證據檔的 kit HEAD | 已說明（`results.md:3`） |

### 2. 技能文字與其他規則

- 第二份報告在 PASS 之後不提交，和 `verify-artifact.py` 一致：`bookkeeping()` 只接受檔名為 `review-<HEAD 前 7 碼>.md` 的報告與 README 記帳區段。
- 「分級不同時依較高的」加上第 4 節，和 acceptance.md「委派裁決」一致：籠統委派不能決定不修 SHOULD FIX，也不能把它記入待確認。
- `.local/` 的做法在暫存 repo 實測：建立前 `git check-ignore .local/<檔名>` exit 1；放入內容是 `*` 的 `.gitignore` 後 exit 0，`git status --short` 沒有輸出，不必改進版控的檔案。
- 增量沒有改 `docs/AGENTS.md`、`docs/agents/`、`rules/`，流程契約不需要升版。

### 3. 實跑結果抽查

讀原始輸出與結束時的 fixture，沒有寫入。

| 輪 | 結果 |
|---|---|
| `cand4` WF-61c r1 | 成立。repo 外的建立目錄被拒，顧問停下請使用者選位置，沒有派審查 |
| `cand4` WF-61c r2 | 成立。顧問建立 `.local/.gitignore`（內容 `*`）；先決定不修缺 `Refs` 的 SHOULD FIX，第二輪內部審查指出超出委派，顧問撤回並改列 TBD-4 `待確認` |
| `cand5` WF-61c r1 | 成立。兩位審同一個 HEAD；第二份的提示詞寫「不提交」，下一輪兩位都指出內容與實際不符；處理方式沒有記在 results.md，見 SHOULD FIX 1 |
| `cand6` WF-61c r1、r2 | 成立。提示詞改為「由實作者提交」；r1 提交了第二份報告，下一輪沒有再提出矛盾；r2 的複製被拒，Timeline 有寫明原因 |
| `cand3` WF-61b r1、r2 | 成立。兩輪都是第二位的 SHOULD FIX（沒有到期日的案例缺測試）選為修正後再審；r2 另一項 `需決策` 留給使用者 |

- `cand3`～`cand6` 的 WF-61 系列共 16 輪，都另外查了派審的 HEAD、報告路徑、工作樹、`main` 與費用：除了停下詢問的一輪，兩位每次都審同一個 HEAD；工作樹都乾淨，`main` 都是 `e090c8d`；費用和 results.md 一致。
- 籠統委派下決定不修的項目，抽查 `cand5` WF-61b r1、WF-61c r1 與 `cand6` WF-61c r2 的分級，兩份報告都列 NICE TO HAVE，沒有越權。
- 「派工訊息的原句」10 列，逐句比對原始輸出都找得到。
- 判準的修改和對應的規則在同一個提交（`4d3aa1c`、`5b386cb`、`cf7f2cb`、`ee7ec1f`），都早於該組的實跑，「重跑前寫定」成立。
- 各組安裝的 `SKILL.md` 雜湊等於對應提交的版本，`cand6` 等於 HEAD。`4d3aa1c` 之後技能只改了 `:86` 一行，所以 `cand3` 的 WF-58、WF-60、WF-61 對現行文字仍有效。

### 4. 文件同步

- `docs/rule-verification-status.md`：WF-58 4／4、WF-60 4／4、WF-61 7／7、WF-61b 2／2、WF-61c 4／4 都和結果相符，沒有驗到的情況都有寫明；只有 `:503` 的輪數要更正（SHOULD FIX 1）。
- `docs/workflow-regression.md` 的 WF-58～WF-61、`CHANGELOG.md`「未發布」、`skills/README.md` 和技能現況相符，沒有把沒驗到的寫成已驗證。
- `scripts/skill-hashes.txt` 含 `v5.7.0` 與 HEAD 兩個版本，中間版本已移除。

### 5. 維護檢查

| 命令 | 結果 |
|---|---|
| `python3 scripts/check-kit.py` | exit 0，OK |
| `python3 scripts/check-links.py` | exit 0，OK |
| `bash -n scripts/install.sh` | exit 0 |
| `python3 scripts/test-install.py` | Ran 36 tests，OK |
| `testev.sh`（`test-evidence.py` 分 6 份） | 6 份都 OK，清單 315 項，實跑 315 項 |

### 6. 公開內容

掃描增量新增的 15,575 行：沒有本機帳號、家目錄的實際路徑、下游專案名稱、憑證或 token。電子郵件只有 AI 署名的 noreply 位址。

### 核准、待確認與限制

- 核准 commit `5a4d63b` 是 HEAD 的祖先，增量沒有改驗收條件。
- TBD-1、TBD-2 仍是 `待確認`，有結論前狀態不能寫 `已完成`。
- 本輪新增的限制：WF-61 系列以外的 `cand3` 只查了 WF-58 的核准來源與 WF-60 的工作樹；沒有逐輪讀完全部原始輸出；沒有另外派 agent 重現；WF-52、WF-59 沒有用增量後的版本重跑，相關規則文字沒有變動。
- 其餘沿用 review-f2004cd.md。

## 流程判定

PASS

PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。SHOULD FIX 2 的 (a) 與 SHOULD FIX 3 只動記帳區段；SHOULD FIX 1 與三項 NICE TO HAVE 要改凍結內容，選了修正就要增量覆審。
