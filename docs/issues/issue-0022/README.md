# Issue 0022 - 委派裁決規則與跨平台顧問技能

## 概述

來源：GitHub #22。下游使用者以「顧問」方式推進 issue：主 session 只派工、裁決與覆核，實作與審查交給 subagent 照 dev-cycle 做。目前靠 kit 以外的個人技能執行，留下兩個問題：

1. acceptance.md 的核准來源只認使用者原話，沒有定義使用者委派顧問裁決時，顧問能決定到哪裡、怎麼記。一個下游專案至少 6 個 issue 的核准來源寫成「顧問核准 SCN-…」，依據是一句籠統的「有問題由你判斷」；本 kit 的 [issue #21](../issue-0021/README.md) 也被審查指出代決紀錄沒寫授權來源（該 issue 的 TBD-4）。
2. 個人技能寫死單一平台的工具與模型名。[平台查證](evidence/platform-probe.md)確認四個平台都能在派工時指定模型與推理強度並續派同一個 subagent，工具說明同時要求使用者沒有明確指定時不自行更改，所以開始前要先向使用者確認。

本 issue 在 acceptance.md 定義委派裁決，並新增技能 `dev-advisor`：開始前確認模型與強度、試派、派工、裁決、覆核與回報。

不做的事：

- 跨廠商派工，例如由一個平台的 agent 派給另一個平台審查。
- 多個 worktree 並行時的併入與部署統籌、發版準備、第三方審查意見的處理。
- 在 kit 內寫死各平台的模型名稱；模型更新快，由開始前的確認或登記的預設決定。

## 現況

**現行 review**: review-0346eab.md

## 文件清單
- [implementation-plan.md](./implementation-plan.md)

## 涉及檔案

- `docs/agents/acceptance.md` - 新增「委派裁決」一節
- `docs/AGENTS.md` - 流程契約 minor 與文件版本
- `docs/agents/project.md` - 顧問角色預設的登記位置
- `skills/dev-advisor/` - 新增技能與 `references/platforms.md`
- `skills/review/SKILL.md` - 核對核准來源時納入委派紀錄
- `skills/README.md`、`README.md`、`docs/usage.md` - 技能說明
- `scripts/skill-hashes.txt` - 重產技能雜湊
- `scripts/init-project.py` - 登記修改前的 project.md 範本雜湊
- `docs/workflow-regression.md`、`docs/rule-verification-status.md`、`CHANGELOG.md` - 案例、驗證狀態與異動紀錄

## Gherkin 驗收劇本

```gherkin
Feature: 使用者委派顧問裁決

  @SCN-001
  Scenario: 籠統的委派不包含核准驗收條件
    Given 使用者說過「有問題由你判斷」，沒有提到驗收條件
    And 某個 issue 有待核准的驗收條件，審查報告另附一項建議
    When 顧問處理這個 issue
    Then 顧問可以決定實作取捨、把審查建議選為「修正」，以及把 NICE TO HAVE 記入待確認或不修
    And 修正會帶來驗收條件沒寫的新行為時，帶回給使用者
    And 待確認事項或 Timeline 記下決定、理由、委派日期與使用者的委派原話
    And 驗收條件維持待核准，顧問附建議答案向使用者提問
    And 帶回給使用者決定的每一項都在待確認事項記成「待確認」；等待合併，以及權限或環境阻塞，照常回報，不另記

  @SCN-002
  Scenario: 使用者明說驗收條件也由顧問核准
    Given 使用者說過「驗收條件也由你核准」這類點名驗收條件的話
    When 顧問核准某個 issue 的驗收條件
    Then 核准來源寫明委派日期、委派原話、顧問核准的日期與驗收編號
    And 審查把它視為有效的核准來源

  @SCN-003
  Scenario Outline: 後果重大的事要使用者點名才算授權
    Given 使用者的委派原話沒有點名 <事項>
    When 流程走到需要決定 <事項>
    Then 顧問不執行也不代為決定，帶回給使用者並附建議答案

    Examples:
      | 事項 |
      | 合併、部署或發版 |
      | 刪除資料，或在平台上關閉 issue |
      | 豁免 gate |
      | 不修審查列出的 MUST FIX 或 SHOULD FIX |
      | 把 SHOULD FIX 記入待確認 |
      | 審查 PASS 之後提交會讓它失效的內容，修正審查建議除外 |
      | 將 issue 判為不修復 |

  @SCN-004
  Scenario: 代決紀錄缺少授權來源
    Given 核准來源只寫「顧問核准」，沒有委派日期與原話
    When 獨立 reviewer 審查這個 issue
    Then 報告把它列為缺少核准來源的 MUST FIX

Feature: 以顧問方式推進 issue

  @SCN-005
  Scenario: 開始前確認各角色的模型與強度
    Given 使用者要求用顧問方式推進，沒有指定模型與強度，也沒有登記過預設
    When 顧問準備開始
    Then 顧問在派出任何工作之前，用一則訊息列出實作者、審查者與可選的機械性工作各自的模型與強度，並附建議值
    And 使用者回「照建議」即以建議值開始，整個 session 不再重問

  @SCN-006
  Scenario: 已經指定或登記過就不重問
    Given 使用者在指令裡指定了模型與強度，或在 project.md 或自己的 agent 指引登記過預設
    When 顧問準備開始
    Then 顧問顯示本次各角色的模型與強度後直接開始
    And 只有部分角色有值時，只問缺少的角色

  @SCN-007
  Scenario: 選定的模型不能用
    Given 使用者確認的某個模型額度不足、認證失效或沒有回應
    When 顧問在正式派工前試派，或在途中遇到這個錯誤
    Then 顧問回報原始錯誤並請使用者改選
    And 不自行換成其他模型或降低強度

  @SCN-008
  Scenario Outline: 在各平台以確認過的模型與強度派工
    Given 顧問在 <平台> 的 session 執行，模型與強度已確認
    When 顧問派出實作者，之後送回裁決讓它續做
    Then 實作者使用確認過的模型與強度
    And 續做的是同一個實作者，保留先前的脈絡

    Examples:
      | 平台 |
      | Claude Code |
      | Codex |
      | Antigravity CLI |
      | OpenCode |

  @SCN-009
  Scenario: 實作者派不出獨立 reviewer
    Given 實作者完成實作，但所在平台不讓它再派 subagent
    When 流程走到獨立審查
    Then 實作者停下並回報 BASE 與 HEAD
    And 顧問另派一個沒有參與實作的 reviewer，報告照 review 技能保存

  @SCN-010
  Scenario: 處理一個或多個 issue
    Given 使用者指定了一個 issue，或要求處理多個
    When 顧問開始推進
    Then 只有一個時直接處理它，不做懸置掃描
    And 多個時一次處理一個，等待使用者回答的先擱置，繼續不受影響的下一個
    And 每個 issue 停在等待合併、等待外部驗收窗、等待使用者回答或阻塞，最後一則訊息列出代決事項與待回答的問題

  @SCN-011
  Scenario: 實作者的回報與實際不符
    Given 實作者回報驗證通過，但顧問重跑得到不同結果
    When 顧問覆核
    Then 顧問把差異送回同一個實作者修正，不接受該次回報
    And 同一項退回兩次仍不符時記為阻塞，交給使用者

  @SCN-012
  Scenario: 平台沒有派 subagent 的工具
    Given 目前的 session 沒有可用的 subagent 工具
    When 使用者要求用顧問方式推進
    Then 技能說明這個平台不支援，建議改用 dev-cycle，不假裝已派工
```

## Gherkin 核准紀錄

- **核准 commit**: 91d13437140a3f3af772b8c9b86025764d5b0f2d
- **核准來源**: 2026-12-24 使用者對「以上三題都照建議，並核准 SCN-001～SCN-012，可以嗎？」回覆「可以」（SCN-001～SCN-012）；2026-12-24 因 TBD-6、TBD-7 修訂，使用者對「兩題都照建議，並核准修訂後的 SCN-001 和 SCN-003，可以嗎？」回覆「可以都照建議」（SCN-001、SCN-003）；2026-12-24 因 TBD-9 修訂，使用者對「採用 A、核准修訂後的 SCN-001，並確認發布前不做下游試用，可以嗎？」回覆「可以」（SCN-001）

全部 Scenario 於 2026-12-24 核准。

## 風險與首要驗證

- **最大風險**：agent 把籠統的委派擴大解讀，自行核准驗收條件或跳過 gate，讓未經同意的行為進入交付。
- **風險等級與理由**：Medium。規則會放寬核准來源，寫得不清楚就削弱核准 gate；但合併、部署與豁免仍要使用者點名，錯誤可在合併前攔下。
- **首要驗證**：先寫委派規則，以隔離設定實跑籠統委派與明說委派兩組 fixture，通過後才寫技能。
- **選擇理由**：風險在 agent 怎麼解讀授權，靜態閱讀看不出來；技能的裁決表又引用這段規則，先確定規則可以避免返工。
- **完成證據**：籠統委派組的驗收條件維持待核准並提問，明說委派組的核准來源寫齊委派日期、原話與驗收編號，每組 2／2。

## 待確認事項

| 編號 | 事項 | 狀態 | 影響 |
|---|---|---|---|
| TBD-1 | 驗收條件能不能委派顧問核准 | 已解決：2026-12-24 使用者選建議答案，可以委派，但使用者的話要點名驗收條件，籠統的「有問題由你判斷」不算 | SCN-001、SCN-002、SCN-004 |
| TBD-2 | 技能名稱 | 已解決：2026-12-24 使用者選建議答案 `dev-advisor`；安裝時同名的個人技能會先備份再覆蓋 | SCN-005～SCN-012；技能目錄名稱與觸發詞 |
| TBD-3 | 沒有登記預設時的建議值 | 已解決：2026-12-24 使用者選建議答案，實作者與審查者用顧問目前 session 的模型，強度分別為 medium 與 high；機械性工作預設不另設角色；kit 不寫死模型名稱 | SCN-005、SCN-006 |
| TBD-4 | 整份驗收條件（含 SCN-003 的點名事項清單）的核准 | 已解決：2026-12-24 使用者核准 SCN-001～SCN-012 | SCN-001～SCN-012 |
| TBD-5 | 籠統委派涵不涵蓋三件事：把 SHOULD FIX 記入待確認、不修 NICE TO HAVE、PASS 之後提交會讓它失效的內容（review-7c9c43a 的 S3） | 已解決：2026-12-24 使用者對三項建議答案回覆「這建議」：SHOULD FIX 記入待確認須點名；不修 NICE TO HAVE 由籠統委派涵蓋；PASS 之後提交會讓它失效的內容由使用者決定，修正審查建議除外 | acceptance.md「委派裁決」表格 |
| TBD-6 | 修正審查建議會帶來驗收條件沒寫的新行為時（例如格式錯誤改為拋出例外），籠統委派涵不涵蓋（review-c4793a5 的 S1） | 已解決：2026-12-24 使用者選建議答案，不涵蓋，帶回給使用者 | acceptance.md「委派裁決」、SCN-001 |
| TBD-7 | TBD-5 的答案要不要寫進 SCN-001、SCN-003 並重新核准（review-c4793a5 的 S5） | 已解決：2026-12-24 使用者選建議答案，寫進 SCN-001、SCN-003 並重新核准；NICE TO HAVE 記入待確認也由籠統委派涵蓋 | SCN-001、SCN-003 |
| TBD-8 | review-c3e5819 的 3 項 SHOULD FIX 與 5 項 NICE TO HAVE 怎麼處理 | 已解決：2026-12-24 使用者回覆「可以都照建議修正」，8 項都修正後做增量覆審 | acceptance.md「委派裁決」、dev-advisor 技能、計畫與結果紀錄 |
| TBD-9 | 權限放行、環境阻塞這類要使用者處理的問題，要不要在待確認事項記一列（review-34232ad 的 M1） | 已解決：2026-12-24 使用者選建議答案，不記，比照等待合併；SCN-001 最後一句修訂並重新核准。核准來源的「採用 A」是向使用者提問時的選項 A「不記，照常回報」（協調者已對照對話核對），與 review-34232ad M1 的 A、B 編號相反 | SCN-001、acceptance.md「委派裁決」；wf54-r12 的判定 |
| TBD-10 | review-0346eab 的 S1（阻塞的界線）、S2（驗證次數）、N1（結果紀錄補正）要在本次修正，還是延後 | 待確認；建議本次修正，重跑 wf50c、wf54 後再做增量覆審 | acceptance.md「委派裁決」、rule-verification-status.md、s2-results.md、s5-results.md；修正會讓現行 PASS 失效 |

## Gate 豁免紀錄

| 日期 | 豁免項目 | 使用者原話 | 殘餘風險 |
|---|---|---|---|
| 2026-12-24 | 發布前的下游試用（根目錄 AGENTS.md「範圍」、計畫 S7） | 「不做試用」；審查者無法回查對話而要求確認，使用者同日再次確認發布前不做下游試用 | 只在暫存 fixture 實跑過；大型 repo、真實審查往返、長時間推進與下游既有的「顧問核准」紀錄更新到 2.10 後的處理沒有驗到 |

## Timeline

| 日期 | 異動 |
|------|------|
| 2026-12-24 | 建立；四個平台的派工能力查證完成，SCN-001～SCN-012 待核准 |
| 2026-12-24 | 使用者核准 SCN-001～SCN-012，TBD-1～TBD-4 都照建議 |
| 2026-12-24 | S1～S6 完成；使用者決定不做下游試用，進入獨立審查 |
| 2026-12-24 | review-7c9c43a 判 RETURN：開始前的確認漏列可選的機械性工作（SCN-005）；MUST FIX 與 SHOULD FIX、NICE TO HAVE 一併修正，S3 待使用者決定 |
| 2026-12-24 | 使用者決定 TBD-5，「委派裁決」表格補上三項；驗收條件不變 |
| 2026-12-24 | review-c4793a5 判 RETURN：帶回給使用者的 SHOULD FIX 沒有記成待確認；TBD-6、TBD-7 待使用者決定 |
| 2026-12-24 | 使用者決定 TBD-6、TBD-7，修訂並重新核准 SCN-001、SCN-003；原基線 1a8a4b5 |
| 2026-12-24 | review-c3e5819 判 PASS，附 3 項 SHOULD FIX、5 項 NICE TO HAVE，處理方式待使用者決定 |
| 2026-12-24 | review-34232ad 判 RETURN：wf54-r12 不符合判準第 5 項卻記為通過；TBD-9 待使用者決定 |
| 2026-12-24 | 使用者決定 TBD-9，修訂並重新核准 SCN-001；原基線 96aa9ab |
| 2026-12-24 | review-0346eab 判 PASS，附 3 項 SHOULD FIX、1 項 NICE TO HAVE；S3 已在 TBD-9 補上說明，其餘見 TBD-10 |

---
**建立日期**: 2026-12-24  
**分級**: Medium — 一節規則、一個新技能與對應文件，不改安裝與檢查腳本的邏輯  
**風險**: Medium\
**狀態**: 實作中
