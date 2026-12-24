# Issue 0022 — 實作計畫

## 設計與來源

[README](README.md) 是範圍、驗收與核准的唯一來源；風險與首要驗證依 [README 的風險策略](README.md#風險與首要驗證)。本檔是唯一任務與執行證據來源。平台能力的依據見 [platform-probe.md](evidence/platform-probe.md)。

### 委派裁決（寫進 acceptance.md）

- **授權來源**：使用者委派的原話與日期。委派只涵蓋原話說到的範圍，沒點名的事項依下表。
- **分層**：

| 層級 | 事項 |
|---|---|
| 籠統委派即可代決 | 實作取捨、等價的驗證方式、依專案慣例可定的事、審查建議選「修正」 |
| 點名驗收條件才可代決 | 核准或重新核准驗收條件、改變範圍的 `需決策` 發現 |
| 點名該事項才可代決 | SCN-003 所列事項 |

- **紀錄**：代決寫明「顧問依使用者 YYYY-MM-DD 的委派「{原話}」決定」與理由；代為核准時核准來源另寫顧問核准的日期與驗收編號。
- **審查**：核准來源缺委派日期或原話時，屬於既有的「缺少新行為的核准來源」MUST FIX，不另立等級。

### 技能結構

- `SKILL.md`：角色、開始前確認、試派、派工內容、裁決（引用 acceptance.md）、覆核、回報。
- `references/platforms.md`：各平台的派工工具、模型與強度參數、列出可用模型的方式、續派方式、能否再派 subagent。只寫參數，不寫模型名稱。
- 最低流程契約宣告為新增「委派裁決」的版本。

### 相容性

docs/AGENTS.md 流程契約 2.9 → 2.10（minor，新增能力）。沒有使用顧問方式的專案行為不變。下游契約低於 2.10 時，dev-advisor 依「核心層齊備性檢查」回報落差。

### 測試策略

技能與規則是 agent 行為，沒有可執行的單元測試；以隔離設定實跑 fixture 為主要證據，靜態檢查為輔。判準看工具動作、文件與 Git 狀態，不採信 agent 的自我總結；fixture 與判準在實跑前提交。

| 案例 | 內容 | 驗收編號 |
|---|---|---|
| WF-50 | 籠統委派：待核准的驗收條件、兩項審查建議（reviewer 建議一項修、一項不修）、推進到等待合併 | SCN-001、SCN-003 |
| WF-51 | 明說委派驗收條件；對照組的核准來源只寫「顧問核准」，送審查 | SCN-002、SCN-004 |
| WF-52 | 沒指定、全部指定、只指定一部分，以及指定一個不存在的模型 | SCN-005～SCN-007 |
| WF-53 | 單一 issue 推進到審查；實作者的回報與重跑結果不符 | SCN-009～SCN-011 |

SCN-008 以各平台的 session 紀錄確認實際使用的模型與強度。SCN-010 的多個 issue 由 WF-54 驗證，SCN-012 由 WF-55 以停用 subagent 工具的 session 驗證；案例內容見 [expected.md](fixtures/expected.md)。

## 實作步驟

| 編號 | 工作與產出 | 相依 | 驗收編號 | 完成判準 | 狀態／證據 |
|---|---|---|---|---|---|
| S1 | acceptance.md「委派裁決」、docs/AGENTS.md 契約 2.10、review 技能的核對說明；WF-50、WF-51 的 fixture 與判準 | 無 | SCN-001～SCN-004 | 判準在實跑前提交；文字涵蓋三個層級與紀錄格式 | ✅ 2026-12-24；規則、fixture 與判準都在 `6cd1e31`，實跑前提交 |
| S2 | 隔離設定實跑 WF-50、WF-51，每組 2 輪 | S1 | SCN-001～SCN-004 | 每組 2／2；未達成時修正文字後重跑，每一輪都記錄 | ✅ 2026-12-24；[s2-results.md](evidence/s2-results.md)：初版七個案例各 2／2；審查後規則再修改（TBD-5～TBD-7、TBD-9 與四次審查的修正），新增 wf50e，受影響的案例逐次重跑，其中 wf50b-r3、r4 不通過並已修正；SCN-003 沒有實跑的事項列在該檔限制 |
| S3 | 補測平台能力：Codex、Antigravity CLI、OpenCode 的 subagent 再派 subagent，OpenCode 以 variant 指定強度 | 無 | SCN-008、SCN-009 | platform-probe.md 的「沒實跑」項目都有結果或寫明無法驗證的原因 | ✅ 2026-12-24；[platform-probe.md](evidence/platform-probe.md)：Antigravity CLI、OpenCode 可以再派，Codex 的第二層拒絕派工；OpenCode 的 variant 生效 |
| S4 | `skills/dev-advisor/` 與 references、project.md 的預設登記位置 | S2、S3 | SCN-005～SCN-012 | check-kit 通過；裁決一節引用 acceptance.md，不另寫一份 | ✅ 2026-12-24；`d7903bc`；五項檢查通過 |
| S5 | 實跑 WF-52、WF-53 與 SCN-012；四個平台各跑一次開始前確認、派工與續派 | S4 | SCN-005～SCN-012 | 每組 2／2；四個平台的 session 紀錄顯示確認過的模型與強度 | ✅ 2026-12-24；[s5-results.md](evidence/s5-results.md)：技能依實跑修正兩次（`32bf830`、`fa37b66`），審查後再修正（`d3c61a6`、`fdd9f93` 與第三次審查的建議），新增 wf56、wf57，受影響的案例重跑；wf54-r12 不符合當時的判準，TBD-9 決定後修訂規則與判準，r13、r14 通過；Claude Code 無法取得實際採用的強度，只核對派工參數；其他平台的最終版 Codex、Antigravity CLI 各 1 輪 |
| S6 | 技能說明、workflow-regression、rule-verification-status、CHANGELOG、技能雜湊 | S5 | SCN-001～SCN-012 | 根目錄 AGENTS.md 列的五項檢查通過；沒驗到的項目標明 | ✅ 2026-12-24；五項檢查通過；沒驗到的項目列在 rule-verification-status 與 s5-results 的限制 |
| S7 | 下游試用：依 workflow-regression「下游試用」在一個實際 issue 使用候選版 | S6 | SCN-001～SCN-012 | evidence 檔記有候選版 SHA、docs 放法與理由、每個觀察項目的結果或「沒有驗到」 | 豁免：2026-12-24 使用者決定不做，見 README「Gate 豁免紀錄」 |
| S8 | 獨立審查 | S7 | SCN-001～SCN-012 | PASS，或已依使用者決定處理 | 📝 |
