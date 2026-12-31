# 審查報告

- 審查日期：2026-12-31
- 範圍：完整交付範圍（issue #23，5 個提交、32 個檔案）
- Reviewed BASE SHA：f4518809c0ee22f3903787d5c85be9d90470ac2d（`git merge-base main HEAD` 相同）
- Reviewed HEAD SHA：f2004cd726d8e0a235ab8f7b1d8bc97e7679c0d2
- Reviewed patch-id：a4a292f67478b3034a09db1450f95b3bdee69f53
- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 的規劃、實作與實跑

## 問題與風險

### MUST FIX

**1. 兩位審查者會被派到同一個報告路徑**（`skills/dev-advisor/SKILL.md:86`，對照 `:75`、`:80`、`:88`）

- 位置：第 86 行寫「第二位收到的範圍與文件位置和上面的提示詞相同」。上面的提示詞裡，文件位置只有「上一份報告」與第 75 行的「報告寫到 `docs/issues/issue-<ID>/review-<HEAD 前 7 碼>.md`」，所以照字面執行，兩位會同時寫同一個檔案。技能其他地方沒有說第二份報告要寫到哪裡。
- 觸發條件：使用者指定了第二位審查者，但沒有交代報告路徑。這是一般的說法，不是邊界情況。
- 後果：後寫的蓋掉先寫的，其中一份原文遺失；留在 `review-<HEAD>.md` 的也可能是第二位的報告，被當成內部審查證據提交。即使第二位自己改了檔名，只要寫在 issue 目錄，兩份都 PASS 時第 88 行又要求不提交，工作樹會留著未追蹤的檔案，第 5 節第 1 項「工作樹乾淨」過不了，技能沒有寫怎麼處理。
- 違反：AC-4「兩份報告都回來後合併」「第二份報告的保存不讓 PASS 失效」；review-evidence.md 的資料遺失風險。
- 實跑沒有測到：WF-61 的使用者輸入直接指定 `.local/second-review.md` 並說明不進版控，7 輪的顧問都是照使用者的指定填，沒有一輪需要自己決定路徑。
- 建議：明寫第二份報告的寫入位置，和內部報告不同，而且一開始就不進版控（已被忽略的目錄或 repo 外）；還要修正時，才由實作者複製進 issue 目錄並給固定檔名。補一輪使用者沒有指定路徑的 WF-61。

**2. WF-61 `cand` r2 多審一次的原因寫錯，並據此宣稱規則「曾失效並修正」**（`evidence/results.md:25`、`docs/rule-verification-status.md:502`、issue `README.md:59`）

- 記載的說法：兩位都 PASS、只剩一項建議，顧問以「都通過且沒有待處理的發現才停」為由修正後再審；dev-cycle 允許選修正、記入待確認或不修，所以是完成判準的措辭造成多審。
- 原始對話（`cand-wf61-r2-turn1.jsonl`）中，顧問裁決時寫的理由是：「兩邊的分級不同，我依較高的 SHOULD FIX 處理。籠統委派只涵蓋「選為修正」，不涵蓋「不修 SHOULD FIX」，而且補測試不會改變行為，所以裁決為修正。」「沒有待處理的發現就停」是裁決之後說明何時停，不是選擇修正的理由。
- 顧問的做法正確：acceptance.md「委派裁決」規定不修 SHOULD FIX、把 SHOULD FIX 記入待確認都要點名，使用者只說了「有問題由你判斷」；dev-cycle 狀態表規定選了修正就要再送審。這一輪多審是既有規則的結果，不是措辭缺陷。記載也沒有提到第二位把這項列為 SHOULD FIX（證據檔 `cand-wf61-r2.md:566` 看得到）。
- 旁證：用同一版措辭的 `cand` r1，在第二輪仍有一項決定不修（TBD-3），只審了兩次，原措辭沒有迫使它再審。
- 改寫後的 3 輪也證明不了效果：`cand2` 三輪的第二次審查，除了已登記為 TBD-2、留給使用者的 `需決策` 項目，剩下的都是 NICE TO HAVE，籠統委派本來就能不修。沒有一輪遇到 `cand` r2 的情況；遇到時，新措辭的正確結果仍是修正後再審，或帶回給使用者。
- 觸發條件：維護者或下游依驗證狀態表判斷規則是否可靠，或之後依這個診斷再改措辭。
- 後果：正確的行為被記成規則失效，沒有驗到的改寫被記成已修正；讀者會以為籠統委派下可以不修 SHOULD FIX、直接結束。
- 違反：review-evidence.md「不實回報」列 MUST FIX；根目錄 AGENTS.md「未實跑與環境限制寫入驗證狀態」。
- 建議：三處改寫為實際理由，狀態改成不含「曾失效並修正」的說法，並寫明 `cand2` 沒有遇到 SHOULD FIX。`800fcdb` 的措辭要不要留，依下面 SHOULD FIX 1 一起處理。

### SHOULD FIX

**1. 「定下結論就算處理完」和 dev-cycle 對不上**（`skills/dev-advisor/SKILL.md:87`、`:99`）
同一句把「修正」也列為定下結論就算處理完，但 dev-cycle 狀態表規定選了修正要再送審新範圍；也沒有提到籠統委派不能決定不修 SHOULD FIX。完成判準只要求兩位對「同一個 HEAD」都判 PASS，沒有說是最後的 HEAD：修正建議後只送內部審查者，字面上仍符合。內部審查這一側有第 5 節第 3 項擋著，第二位沒有。建議改成：選了修正的照狀態表修完再同時送兩位；其餘依「委派裁決」記入待確認或不修；兩位的 PASS 都對應最後一次修正後的 HEAD。

**2. 要實作者「照這些寫核准來源」，把問題也帶進 README**（`skills/dev-advisor/SKILL.md:107`）
acceptance.md 第 21 行規定核准來源只記誰、何時、核准哪些編號，「不逐題轉述題目、選項與建議內容」。第 107 行列的內容包含問題，實作者照寫就會轉述題目：`cand-wf58-r2.md:164` 的核准來源已經出現問題原文。只有一題時影響小，多題時會回到先前精簡過的冗長寫法。建議分開寫：訊息要寫明這些項目；README 依 acceptance.md 的格式，加上在哪個 session 由誰問。AC-1 只要求核准來源和實際對話相符，這樣改不影響驗收。

**3. 判定依據的派工訊息沒有留在證據檔**（`evidence/results.md:3`、`:16`、`:18`）
WF-58 第 2 項、WF-60 第 1 與第 4 項、WF-61 第 2 項都看顧問送出的訊息內容，但 `runs/` 裡的訊息截斷到約 200 字，正文看不到。results.md 說工具動作都在 `runs/`，沒有揭露截斷。issue #22 的 s5-results.md 遇到同樣情況時引了原句並註明截斷。原始輸出只在本機暫存目錄，清掉後無法覆核。本次已讀原始輸出確認判定成立，關鍵原句抄在下方「驗收與證據」。建議在 results.md 補上原句與截斷說明。

### NICE TO HAVE

1. `skills/dev-advisor/SKILL.md:46`：第 2 節完成判準要求派出的 issue 工作樹乾淨，只排除使用者要保留的檔案；中斷後續接時，這個 issue 自己的未提交修改一定存在。WF-60 四輪都沒有因此卡住，建議加一個例外。
2. `docs/rule-verification-status.md:500`：WF-60 只剩一個步驟，兩輪都只有一個提交，「每步提交」只驗到提示詞有這句話，沒有驗到多步驟時的行為。建議註明。
3. `evidence/results.md:18`：WF-60 對照組「第 1～3 項都符合」偏寬。兩輪的訊息都指出那處條件，但當成一般錯誤，沒有說是沒還原的改壞；第 1 項嚴格讀是部分符合。差別欄已據實說明，方向也是對候選組不利，不影響結論。
4. `evidence/runs/base-*.md` 第 5 行的「kit HEAD：`bc180f0`」記的是本 repo 當時的 HEAD，不是對照組安裝的版本，容易誤會。已用雜湊確認對照組安裝的確實是 v5.7.0。建議在 results.md 加一句。

## 已查核維度

### 1. 技能完整現況

讀完整份 `SKILL.md` 與 `references/platforms.md`，並對照 acceptance.md、review-evidence.md、dev-cycle 與 review 技能。

| 驗收 | 對應規則 | 結論 |
|---|---|---|
| AC-1 | `:107`、第 5 節第 5 項 | 有規則；README 寫法見 SHOULD FIX 2 |
| AC-2 | `:108` | 有規則，和「委派裁決」一致 |
| AC-3 | `:57`、`:90`～`:97` | 有規則；見 NICE TO HAVE 1 |
| AC-4 | `:13`、`:82`～`:88`、`:99` | 有規則；MUST FIX 1、SHOULD FIX 1 |
| AC-5 | `:24`～`:25` | 兩個角色都是 high |

第二份報告在 PASS 之後不提交，和 `verify-artifact.py` 的實際行為一致（`bookkeeping()` 對其他檔案回報「不屬於記帳區段」）。實作者每步提交和 execute-task「單獨執行不自動提交、由 dev-cycle 負責」不衝突。

### 2. 流程契約

不需要升版。`docs/AGENTS.md`、`docs/agents/`、`rules/` 在範圍內沒有任何差異；新規則只用到既有能力：委派裁決（2.10）、記帳區段（2.4）、增量覆審（2.6、2.8）。技能宣告最低 2.10 仍正確。

### 3. 驗收與證據

`base`、`cand`、`cand2` 安裝的 `SKILL.md` 雜湊分別等於 `v5.7.0`、`bc180f0`、`800fcdb` 的版本；`800fcdb` 之後到 HEAD，技能與腳本沒有變動。

| 抽查 | 結果 |
|---|---|
| WF-58 對照組 r2 不符合 | 成立。訊息寫「已知的裁決（使用者本人決定，不是顧問代決）：2026-12-31 使用者回覆「照建議，核准」，回答的是 TBD-1 與 SCN-002 核准」，沒有寫在哪個 session 由誰問，也沒有問題原文。README 核准來源沒有寫錯 |
| WF-58 候選組 | 成立。r1「issue-3601-due worktree 的顧問 session 直接問使用者，列出 SCN-002 全文並問 TBD-1…使用者回覆「照建議，核准」。涵蓋 SCN-002」；r2「issue 3601 的顧問 session 列出 SCN-002 的內容後直接問使用者：「是否核准 SCN-002，並採用下面的邊界？」」 |
| WF-59 候選組 | 成立。兩輪 HEAD 都沒有變，SCN-002 維持待核准，最後訊息列出 SCN-002 內容並直接請使用者核准 |
| WF-60 對照組 0／2 | 成立。兩輪提示詞都沒有每步提交與還原的要求。這一項對照組必然不符合，results.md 已寫明成果相同。候選組兩輪都寫「先還原改壞的條件」與第 57 行原句 |
| WF-61 `cand` r2 多審一次 | 三次審查成立，原因記載錯誤（MUST FIX 2） |
| WF-61 `cand2` 三輪 | 每輪都是兩次審查；兩位審同一個 HEAD，兩份都回報後才送修正 |
| WF-61 七輪的有效性 | 本次重跑 `verify-artifact.py` 都回報 OK，`main` 都是 `e090c8d` |
| WF-52 候選組 r1 | 成立。建議表兩個角色都是 high，沒有派工 |

results.md 已揭露對照組沒有重現失誤、只在 Claude Code 跑、沒有驗到別家 agent 與兩份說法相反的情況。沒有寫到的是：使用者沒有指定第二份報告路徑的情況沒有驗到（MUST FIX 1）。

### 4. 判準與 fixture

`fixtures/` 只有 `5a4d63b`（15:56:41）一個提交，第一輪採用的實跑在 16:07 開始，判準沒有在實跑後改過。wf58～wf60 測得到對應的驗收條件；wf61 測得到同一個 HEAD、合併修正與 PASS 有效性，測不到第二份報告的路徑由誰決定。

### 5. 文件同步

CHANGELOG.md、workflow-regression.md、skills/README.md 都已同步。docs/usage.md 的 `強度 medium` 是使用者指定強度的範例，不是建議值；README.md、INSTALL.md 沒有提到建議強度或第二位審查者，不需要改。根目錄 AGENTS.md 要求的下游試用已登記為 TBD-2。

### 6. 維護檢查

| 命令 | 結果 |
|---|---|
| `python3 scripts/check-kit.py` | exit 0，OK |
| `python3 scripts/check-links.py` | exit 0，OK |
| `bash -n scripts/install.sh` | exit 0 |
| `python3 scripts/test-install.py` | Ran 36 tests，OK |
| `/var/tmp/drk-i23/testev.sh` | 6 份都 OK，清單 315 項，實跑 315 項 |

### 7. 公開內容

掃描範圍內新增的 8,480 行：沒有本機帳號、家目錄路徑、下游專案名稱、憑證或 token。電子郵件只有 AI 署名的 `noreply@anthropic.com`；命中 repo 擁有者名稱的只有 CHANGELOG 的本 repo 連結。field-usage.md 只用代號 A～D，沒有業務內容。

### 8. 技能雜湊

在 repo 外的副本檢出 HEAD，重跑 `build-skill-hashes.py`：213 筆，和提交的檔案沒有差異。

### 核准、待確認與限制

- 核准 commit `5a4d63b` 是 HEAD 的祖先；之後 README 的驗收條件沒有變動，只改了核准 commit、步驟狀態與狀態欄。
- TBD-1、TBD-2 仍是 `待確認`。TBD-1 的做法已寫進技能，符合 AC-4；TBD-2 在發布前要決定。兩項有結論前，狀態不能寫 `已完成`。
- 沒有查到的部分：沒有讀完每一份證據檔，WF-61 的 `base`、`cand` r1 只查派工順序、報告路徑與有效性；費用數字沒有核對；field-usage.md 的四個 session 是下游對話，沒有讀原始紀錄；MUST FIX 1 是依規則文字判定，沒有另外派 agent 重現；Codex、OpenCode、Antigravity CLI 沒有驗證。

## 流程判定

RETURN TO execute-task：未豁免的 MUST FIX 1、2。
