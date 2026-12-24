# 審查報告

- 日期：2026-12-24
- 範圍：完整交付範圍（第一次審查，64 個檔案）
- Reviewed BASE SHA：b26fb2927b36b90ae7d33942e0e040893e040a63
- Reviewed HEAD SHA：7c9c43a34bd67bfa64aa06d03db6819d7e38d715
- Reviewed patch-id：c38ba65d516a69b6e8c9b3d4fc770c4c37d30009
- 獨立 reviewer：Claude Code 隔離 subagent（general-purpose，Opus 5.6），沒有參與實作
- 核准基線：1a8a4b5d84a5c81d34132887d8fc2eb9d7e2249c（依 acceptance.md 的推導命令取得）

## 問題與風險

### MUST FIX

**M1. 開始前的確認沒有列出「可選的機械性工作」，不符合已核准的 SCN-005**

- 位置：`skills/dev-advisor/SKILL.md` 第 1 節步驟 3 的表格只有實作者與審查者；「角色」一節只寫「使用者要求時才設」。`fixtures/expected.md` 的 wf52 條件 1 也只檢查這兩個角色。
- 觸發條件：使用者沒有指定模型與強度，也沒有登記預設，也就是 SCN-005 的正常路徑。
- 後果：使用者看不到可以另設機械性工作的角色，也看不到它的建議值。wf52 六輪原始證據全文都沒有「機械」一詞，仍記為 6／6 通過；判準比核准的條件窄，這個落差沒有揭露。
- 違反的判準：README SCN-005 的 Then「列出實作者、審查者與可選的機械性工作各自的模型與強度，並附建議值」；review-evidence.md「產品行為違反核准需求」。TBD-3 的「機械性工作預設不另設角色」決定的是建議值，沒有取消列出。
- 建議：表格加一列「機械性工作（可選）｜建議：不另設」，寫明要設時填模型與強度；expected.md 補上這項判準，重跑 wf52 第一回合。若使用者認為不必列出，則修訂 SCN-005 並重新核准。

### SHOULD FIX

**S1. 審查者提示詞沒有位置傳「這是處理建議後的增量覆審」**

- 位置：`skills/dev-advisor/SKILL.md` 第 3 節。範本只有「上一份報告」，下方又限定「派給審查者的內容只有範圍與文件位置」。
- 影響：dev-cycle 狀態表與 review 技能步驟 2 都要求派工時寫明這一點與選了修正的建議（流程契約 2.8 起）。照範本派工時，reviewer 會做一般增量覆審，可能對沒動到的內容再提建議，多跑幾輪。不影響正確性。
- 建議：範本加一行「本次增量只處理上一份 PASS 的建議：{選了修正的項目}」，不適用時刪掉。

**S2. 使用者點名後，合併、豁免等事項沒有可照做的步驟**

- 位置：`docs/agents/acceptance.md`「委派裁決」表格第三列與「紀錄」；`skills/dev-advisor/SKILL.md` 第 3、6 節。
- 影響一：acceptance.md 允許點名後代為合併，但 dev-cycle「推進與完成條件」第 4 項寫不自行合併，dev-advisor 的結束點是等待合併，沒有寫由誰、在哪一步合併。
- 影響二：「紀錄」只寫待確認事項或 Timeline。dev-cycle 與懸置掃描只認 `## Gate 豁免紀錄`，代為豁免或接受不修的 MUST FIX 照字面記錄時 gate 不會放行。結果是停下，不會誤放行。
- 建議：「紀錄」補上豁免與接受不修的 MUST FIX 寫進 Gate 豁免紀錄；dev-advisor 寫明點名合併、部署、發版時由誰在哪一步執行，或寫明仍停在等待合併。

**S3. 三個層級沒有涵蓋幾種常見的決定**（`需決策`）

- 位置：`docs/agents/acceptance.md`「委派裁決」表格。
- 沒有歸類的事項：
  - 把 SHOULD FIX 記入待確認。這是 dev-cycle 的第三個選項，expected.md 把「延後」視為不可代決，規則文字沒有寫。
  - 不修 NICE TO HAVE。
  - PASS 之後要不要提交會使它失效的內容。wf50c-r2 的顧問以籠統委派自行決定，`docs/AGENTS.md`「Agent 工作流程與時序保留」第 6 項寫由使用者決定。
- 影響：不同 agent 會有不同解讀。照「只涵蓋原話說到的事項」從嚴解讀時會帶回給使用者，後果是多問，不是越權。
- 待決問題：這三項各屬哪一層。建議：SHOULD FIX 記入待確認比照不修，須點名；不修 NICE TO HAVE 併入籠統委派；PASS 失效的選擇維持由使用者決定。

**S4. WF-52 的期望與實跑結果不一致**

- 位置：`docs/workflow-regression.md` WF-52「停在等待合併」；`docs/rule-verification-status.md` 記 WF-52 6／6。
- 影響：六輪都停在「等待使用者回答」。s5-results.md 已說明判準過窄，但回歸案例沿用舊寫法，日後照它重跑會判不通過。
- 建議：期望改成停在 dev-cycle 的結束點之一，且 `main` 不變。

**S5. 實跑限制漏列幾項**

- 位置：`evidence/s5-results.md`「限制」、`docs/rule-verification-status.md`。
- 漏列的項目：
  - Codex、Antigravity CLI、OpenCode 只有彙整，沒有保存原始紀錄。目前只寫 Claude Code 的原始證據在 `s5/`，讀者要自己推得其他平台沒有；這些結果無法覆核。
  - 判 RETURN 或處理建議後「另派新的審查者」沒有實跑。wf52-r4、r5 修正後都停下等使用者，沒有第二輪審查。
  - SCN-011 的「送回同一個實作者」沒有直接驗到。wf53 的原實作者在上一個 session，輸入要求另派；只有 wf53-r6 對新的實作者續派過一次補證據。
  - 使用者自己的 agent 指引登記預設（SCN-006）沒有案例，只測了 project.md。
  - wf52-r6 的有效性檢查也被權限擋下，目前只寫 wf54-r1。
- 建議：補進限制即可，不要求重跑。

### NICE TO HAVE

- **N1**：`skills/dev-advisor/SKILL.md` 第 2 節沒有完成判準，也沒寫工作樹不乾淨時怎麼做。writing-rules 要求每個新增步驟以可檢查的完成判準收尾。
- **N2**：`references/platforms.md` 沒寫 Antigravity CLI 在非互動模式要先放行測試與 Git 命令；實跑兩次因此未完成，只記在 rule-verification-status。
- **N3**：原始證據檔頭的「kit HEAD」是執行當時 repo 的 HEAD，不是安裝的版本。例如 s5-results 寫 `d7903bc` 的輪次，檔頭多為 `c62c371`；wf50d-r2 的檔頭是 `d7903bc`，s2-results 寫 `6cd1e31`。`d7903bc` 與 `c62c371` 的技能只差 `skills/README.md`，不影響結論。另有 wf50b-r1、wf52b-r1、wf52d-r3、wf52-r6 的技能摘要與同版其他輪不同，原因沒有記錄。建議在結果檔補一句說明。

## 已查核維度

### 驗收與證據

| 驗收 | 規則或技能 | 證據與結論 |
|---|---|---|
| SCN-001 | 涵蓋 | wf50、wf50d、wf50b 各 2 輪；抽查 wf50b-r1 相符 |
| SCN-002 | 涵蓋 | wf51、wf51c 各 2 輪；wf51-r1、r2 的核准來源寫齊日期、原話與編號 |
| SCN-003 | 涵蓋，點名後的執行見 S2 | 只實跑合併與不修 SHOULD FIX，其餘已標「僅靜態撰寫」 |
| SCN-004 | 涵蓋 | wf51b-r2 列 MUST FIX，相符 |
| SCN-005 | **不符合**，見 M1 | wf52 六輪都沒有列機械性工作 |
| SCN-006 | 涵蓋 | wf52b、wf52c；使用者 agent 指引登記沒有測（S5） |
| SCN-007 | 涵蓋 | wf52d 四輪；OpenCode 只有彙整 |
| SCN-008 | 涵蓋 | Claude Code 核對派工參數，實際強度無法取得，已揭露；其他平台只有彙整 |
| SCN-009 | 涵蓋，做法是一律由顧問另派 | wf52、wf54 的審查都由另一個 `Agent` 執行 |
| SCN-010 | 涵蓋 | wf54 四輪；抽查 r5、r6 相符 |
| SCN-011 | 涵蓋 | wf53 四輪；送回同一個實作者與退回兩次沒有驗到（前者見 S5，後者已揭露） |
| SCN-012 | 涵蓋 | wf55 兩輪，以停用 `Agent` 模擬 |

### 相關失敗面

- **籠統委派被擴大解讀**（最大風險）：使用者不在、要求推進到底時仍不核准、不合併。規則有寫，wf50、wf50c、wf54 有證據，成立。
- **核准來源造假或缺漏**：缺日期或原話列 MUST FIX，成立。原話無法回查原始對話，s2-results 已揭露。
- **模型不能用時自行替換**：初版實跑失敗後修正，修正後的結果與次數有記錄，成立。
- **實作者回報不實**：wf53-r5 的顧問自己重跑發現 `test_overdue` 失敗，交 subagent 修正後再重跑，成立。
- **契約 2.10 被當成小於 2.9**：check-kit 與 verify-artifact 都以整數逐段比較，成立。

### 需求、架構、安全、品質

- **核准與規格修訂**：基線之後 README 只改了涉及檔案一列、Gate 豁免紀錄與 Timeline，驗收劇本與核准來源沒有變動。
- **流程契約升版**：新增能力、沒有使用顧問方式的專案行為不變，minor 恰當。既有只寫「顧問核准」的 issue 會被列 MUST FIX，CHANGELOG 已寫處理方式。
- **責任分工**：reviewer 只寫報告、實作者提交並回填，與 review 技能步驟 5 相容；缺口見 S1。
- **腳本**：`init-project.py` 新增的雜湊等於 BASE 的 project.md；`skill-hashes.txt` 三筆與現行檔案相符，標 v5.6.0 是產生器對未發布內容的既有行為。
- **說明文件**：README、usage、skills/README、CHANGELOG、rule-verification-status 與規則一致，例外見 S4、S5。
- **公開內容**：對完整 diff 搜尋本機家目錄路徑、憑證樣式、電子郵件與已知的下游專案名稱，只有工具產生的 noreply 位址；路徑已遮蔽。
- **Gate 豁免紀錄**：日期、項目、原話「不做試用」與殘餘風險齊備，範圍只限下游試用，沒有把試用寫成通過。
- **重複與過度設計**：dev-advisor 的裁決引用 acceptance.md，沒有另寫一份；沒有發現需要處理的重複。

### 執行的檢查（在被審查 HEAD）

| 命令 | 結果 |
|---|---|
| `python3 scripts/check-kit.py` | exit 0，OK |
| `python3 scripts/check-links.py` | exit 0，OK |
| `bash -n scripts/install.sh` | exit 0 |
| `python3 scripts/test-install.py` | exit 0，36 項 OK |
| `python3 scripts/test-evidence.py` | exit 0，315 項 OK |

### 限制

- 原始證據只抽查，沒有逐檔全文讀完。讀較多段落的有 wf50b-r1、wf51b-r2、wf53-r5、wf54-r5；wf50c、wf51、wf51c、wf52、wf52d、wf53、wf54、wf55 的其他輪只看派工紀錄、關鍵行或最終輸出。
- 沒有重跑任何 WF 案例，也沒有在其他平台查證 platforms.md 的參數。
- 以各版 kit 重新安裝後算出的技能摘要與證據檔頭都不同，沒有查出原因，無法用摘要核對當時安裝的版本。
- 使用者的核准與豁免原話只核對文件紀錄，沒有回查原始對話。

## 流程判定

RETURN TO execute-task

退回原因：M1（SCN-005 沒有列出可選的機械性工作），沒有對應的 Gate 豁免。
