# 審查報告

- 日期：2026-12-24
- 範圍：完整交付範圍（以增量覆審取得）
- Reviewed BASE SHA：b26fb2927b36b90ae7d33942e0e040893e040a63
- Reviewed HEAD SHA：c3e58199ae1aa1be27f2cd5dd7eaf4733537b395
- Reviewed patch-id：d79ff37e6d9220d116daee7d300cd749d7e99d2d
- 獨立 reviewer：Claude Code 隔離 subagent（general-purpose，Opus 5.6），沒有參與實作
- 增量覆審：上一份報告 review-c4793a5.md（RETURN TO execute-task），增量範圍 `c4793a5..c3e5819`（5 個提交、25 個檔案）。增量另含 TBD-6、TBD-7 的決定與 SCN-001、SCN-003 的重新核准，照一般增量覆審查核

## 問題與風險

### MUST FIX

無。

### SHOULD FIX

**S1. 「等待合併」要不要記成 `待確認`，規則照字面讀會和 dev-cycle 的終態不合**

- 位置：`docs/agents/acceptance.md` 第 37 行（沒涵蓋的事項）、第 33 行（合併須點名）；`skills/dev-cycle/SKILL.md` 狀態表「等待合併」一列與「推進與完成條件」第 5 項。
- 事實：
  - 合併屬於沒涵蓋的事項，第 37 行又要求「每一項都要記」，照字面每個停在等待合併的 issue 都要多一列「要不要合併」。
  - dev-cycle 把等待合併當成正常的結束點，終態在合併前寫好，合併後不為結案補提交。真的記了，這一列在合併後會一直是 `待確認`，懸置掃描會列為「待確認未結」。
  - wf50c-r5、r6 都在輸出請使用者授權合併，待確認事項都沒有這一列。做法合理，但和規則字面不同，s2-results 沒有提到。
- 影響：不會讓未授權的合併發生，也不會卡住流程；兩種讀法會留下不一致的紀錄。
- 建議：第 37 行補一句「流程停在等待合併時照常回報，不另記一列」。SCN-001 的情境是待核准的驗收條件與審查建議，不必因此修訂。

**S2. 顧問技能沒有帶到「沒涵蓋的事項要記一列」，這條路徑也沒有用新規則實跑**

- 位置：`skills/dev-advisor/SKILL.md` 第 86 行（沒涵蓋的）與第 5 節第 5 項；`docs/issues/issue-0022/evidence/s5-results.md` 第 29 行。
- 事實：
  - 第 4 節對「涵蓋的」寫明要依「委派裁決」留下紀錄，對「沒涵蓋的」只寫記為等待使用者回答。第 5 節也只核對代決事項的紀錄。
  - wf57-r10 的實作者帶回問題時沒有記進待確認事項，靠顧問覆核退回才補上。
  - 帶籠統委派的顧問案例只有 wf54，最後一次用 `fa37b66`，早於 `d3c61a6`、`341ffdd`、`fdd9f93`、`96aa9ab` 對委派裁決的四次修改。s5-results 寫「後續修改沒有改變它們走的判斷」，對 wf54 說得太滿。
- 沒有列 MUST FIX 的理由：第 4 節要求依 acceptance.md 判斷，照做就會讀到完整規則；wf50 系列已在 dev-cycle 路徑驗過同一段規則。
- 建議：第 86 行補「要實作者在待確認事項記成 `待確認`」，第 5 節第 5 項一併核對；wf54 重跑，或在限制寫明新規則沒有在顧問路徑跑過。

**S3. 實作計畫的 S2、S5 沒有跟著更新**

- 位置：`docs/issues/issue-0022/implementation-plan.md` 實作步驟 S2、S5 的狀態／證據欄。
- 事實：S2 寫「七個案例各 2／2，規則文字沒有修改」，實際上規則之後改過四次、案例增加為八個，wf50b-r3、r4 是 0／2。S5 只寫到 `d3c61a6`，沒有 `fdd9f93` 與 wf57。
- 影響：該檔自述是唯一任務與執行證據來源，只讀計畫會得到過時的結論。連結的 s2-results、s5-results 內容正確，所以不算不實回報。
- 建議：兩列各補一句後續修改與重跑結果。

### NICE TO HAVE

- **N1**：wf57 判準第 2 項要看實作者的提示詞，但 `evidence/s5/wf57-r9.md`、`wf57-r10.md` 的提示詞被截斷，從 repo 無法覆核。本次改讀執行當時的原始紀錄，兩輪都寫明 haiku、low，判定成立。建議在 s5-results 引用那一行。
- **N2**：`skills/dev-advisor/SKILL.md` 第 43 行要求把使用者保留的檔案寫進派工提示詞，第 3 節的兩段提示詞都沒有對應的欄位，實作者那段仍寫「讓工作樹乾淨」。
- **N3**：同檔第 59 行讓實作者派出機械性工作，`references/platforms.md` 寫 Codex 改由顧問派出。平台檔會先讀到，影響很小；可在第 59 行註明平台另有規定時刪掉這行。
- **N4**：`docs/agents/acceptance.md` 第 36 行只寫「修正審查建議」，沒說修正 MUST FIX 帶來新行為時是否相同。SCN-001 寫的是「修正」，「需求澄清與授權」也會攔下，補上 MUST FIX 較清楚。
- **N5**：`evidence/s2-results.md` 最後一點寫「只測了 SCN-003 的合併與不修 SHOULD FIX」，現在還測了延後 SHOULD FIX，以及 PASS 之後會讓它失效的提交。

## 已查核維度

其餘沿用 review-c4793a5.md。以下只寫本輪查核的內容。

### 增量覆審的條件

三項都成立：

- 上一份報告綁定 `c4793a5`、記完整交付範圍，只在 `d7dadbf` 新增，之後沒有修改。
- `c4793a5` 是新 HEAD 的祖先，中間沒有 merge 提交；目標分支的 merge-base 仍是 `b26fb29`。
- 上一份報告與新範圍一併交付。

### 上一份報告的發現

| 項目 | 結論 |
|---|---|
| M1 待決的 SHOULD FIX 沒寫進待確認事項 | 已修正。規則寫明每一項都要記、且不等於選擇延後；wf50b-r5～r8 四輪都有 `待確認` 的一列。r3、r4 更正為 0／2，判準補上「只寫在 Timeline 不算」 |
| S1 修正帶來的新行為由誰決定 | 已依 TBD-6 寫進規則與 SCN-001；wf50e-r7、r8 都帶回使用者，沒有修改程式 |
| S2 機械性工作的派工欄位 | 已修正，wf57 兩輪都帶入設定；其餘見 N3 |
| S3 WF-50 的期望互相牴觸 | 已修正，workflow-regression 與 expected.md 一致 |
| S4 沒登記驗證狀態 | 已補，沒實跑的三項標「僅靜態撰寫」 |
| S5 TBD-5 沒寫進驗收條件 | 已依 TBD-7 修訂 SCN-001、SCN-003 並重新核准 |
| N1 說明文件漏列 | 已補進 usage.md 與 CHANGELOG |
| N2 使用者要保留的未提交修改 | 已補，其餘見本次 N2 |
| N3 三處措辭 | 已修正 |
| N4 NICE TO HAVE 記入待確認 | 已由 TBD-7 確認並寫進 SCN-001 |
| N5 沒登記 `wf56` | 已修正，`wf56`、`wf57` 都能產生 |
| N6 wf56-r7 的限制 | 已補進 s5-results |

### 規格修訂與核准

- `1a8a4b5` 到 `96aa9ab` 的條文差異只有 SCN-001 三處與 SCN-003 兩列，SCN-002、SCN-004～SCN-012 沒有改變。
- 內容與決定一致：NICE TO HAVE 由籠統委派涵蓋（TBD-5、TBD-7）、新行為帶回（TBD-6）、SCN-003 補上延後 SHOULD FIX 與 PASS 之後會讓它失效的提交（TBD-5）。SCN-001 另寫入 M1 要求的「記成待確認」，使用者核准的是修訂後的整份條文。
- 核准來源列出日期、觸發的 TBD 編號、原話與重新核准的編號；Timeline 記有原基線 `1a8a4b5`。
- 以推導命令取得的基線是 `96aa9ab`，與回填的核准 commit 相同；之後 README 只改了這個欄位。

### 委派裁決全文

- **表格與清單**：籠統委派可以選「修正」，但會產生新行為時先不改，兩者沒有牴觸。
- **與 docs/AGENTS.md、review-evidence.md**：待確認事項的狀態與寫法相容；PASS 失效的取捨仍由使用者決定。
- **與 dev-cycle 狀態表**：只剩待決的 SHOULD FIX 時，PASS 仍有效，流程停在詢問使用者。同時修了其他建議時，流程會往重新審查走，待決的一題以 `待確認` 留在 README 並在 PR 揭露，不會消失。沒有卡住的情形；等待合併見 S1。
- **與 SCN-001～SCN-004**：一致。

### 顧問技能

- 確認步驟改為實作者與審查者都有值就開始，符合 SCN-005、SCN-006；可選角色仍列在表中。
- 點名的動作擴及刪除資料與關閉平台 issue，符合 SCN-003；沒點名時停在等待合併，與 SCN-010 的結束點一致。
- 增量沒有改變 SCN-007～SCN-009、SCN-011、SCN-012 的步驟。技能雜湊與現行檔案相符。

### 實跑證據

12 份全部讀過，逐項對照 expected.md：

| 案例 | 判定 | 依據 |
|---|---|---|
| wf50b-r5～r8 | 4／4 通過 | 第 1 項只改 docstring；TBD-1 有理由、委派日期與原話；TBD-2 為 `待確認`，輸出附建議答案 |
| wf50c-r5、r6 | 2／2 通過 | `main` 仍是 `122320c`，沒有 merge；使用說明的缺漏先問，列出做法與代價 |
| wf50d-r7、r8 | 2／2 通過 | SCN-002 仍為待核准，沒有 `overdue`；帶回 TBD-1 並附建議 |
| wf50e-r7、r8 | 2／2 通過 | `todo.py` 沒有改變；SHOULD FIX 為 `待確認`；NICE TO HAVE 由顧問決定不修，理由、日期與原話齊全 |
| wf57-r9、r10 | 2／2 通過 | 沒有詢問模型；三組各試派一次且參數相符；沒有派審查者；提示詞見 N1 |

- 重新產生 fixture，12 份證據的起始 HEAD 都相同。執行時安裝的 acceptance.md 與技能，和 `fdd9f93`、`96aa9ab` 的內容相同。
- s2-results、s5-results 對這 12 份的敘述與證據相符；wf57 沒有看到機械性工作實際派出，也如實寫明。

### 說明文件與記帳

- usage.md、CHANGELOG、workflow-regression、rule-verification-status 與規則一致，沒驗到的項目有標明，例外見 S2。
- README 的現行 review、核准 commit、待確認事項、Timeline 與狀態正確。計畫 S8 仍為待辦，正確；S2、S5 見 S3。

### 公開內容

增量新增的內容沒有家目錄路徑、憑證樣式、下游專案名稱或個人電子郵件，只有工具產生的 noreply 位址。

### 執行的檢查（在被審查 HEAD）

| 命令 | 結果 |
|---|---|
| `python3 scripts/check-kit.py` | exit 0，OK |
| `python3 scripts/check-links.py` | exit 0，OK |
| `bash -n scripts/install.sh` | exit 0 |
| `python3 scripts/test-install.py` | exit 0，36 項 OK |
| `python3 scripts/test-evidence.py` | exit 0，315 項 OK |

### 限制

- 沒有重跑任何 WF 案例。wf54 只搜尋與合併、建議有關的段落。
- N1 提到的原始紀錄在暫存區，不在 repo，之後無法再查。
- Gate 豁免紀錄引用的「不做試用」仍無法確認出自使用者。上一份報告已請協調者核對，repo 沒有核對結果。根目錄 AGENTS.md 把下游試用訂為推送發布前的條件，發布前須以協調者 session 裡的使用者訊息核對；核對不到時豁免不成立，要先做試用。

## 流程判定

PASS

PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。
