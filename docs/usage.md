# 使用指南

一般局部修改可直接描述目標與檢查方式，agent 依通用規則完成。需要跨 session 追蹤 issue、分批規劃與 PR 審查時使用以下閉環。

## 初始化與更新

先安裝[技能](../skills/README.md#安裝方式)，需要時再裝[規則](../rules/README.md#安裝方式)，然後從 kit 根目錄執行（clone 的目錄，或下載安裝的 `~/.local/share/dev-rules-kit/current`；也可以請 agent 照 [INSTALL.md](../INSTALL.md) 代勞）：

```bash
python3 scripts/init-project.py /path/to/project
```

專案目錄須已存在。首次部署建立核心規範、`docs/agents/project.md` 與部署基線；把專案驗證命令、邊界與本地 gate 放 project.md。

不用 issue 流程的專案只需要 project.md，做法見 [INSTALL.md](../INSTALL.md#3-初始化或更新專案文件) 第 3 步。

```bash
python3 scripts/init-project.py /path/to/project --update --dry-run
python3 scripts/init-project.py /path/to/project --update
python3 scripts/init-project.py /path/to/project --check
```

更新保留既有 project.md，只更新與上次部署基線一致的核心。核心有本地修改、缺少可信基線或 symlink／hardlink 衝突時，整批停止。`--check` 驗證核心與 kit 一致及客製檔存在，不驗證客製語意；核心只是落後本 kit、本地沒改過時列為「落後本 kit」，執行 `--update` 即可，真的有本地修改才列為「衝突」；project.md 仍是範本原文時另印提醒，不影響結果。初次從舊版遷移依 [AGENTS.md](AGENTS.md#客製邊界與同步策略) 人工分離客製內容。

文件版本描述編輯歷程，流程契約描述技能相容性。同 major、專案 minor 不低於技能需求即可；純文字更新不要求所有技能同步跳號。升級前仍查 [CHANGELOG](../CHANGELOG.md)。

## 日常推進

```text
/new-issue issue:101 主題:修正空字串驗證 內容:空字串應顯示必填錯誤，有值時維持原行為。
/dev-cycle 101
```

已明確提供的結果與範圍可作核准來源；缺少會影響結果的決策才詢問：彼此獨立的短題合併詢問，需要取捨或有相依的題目單獨問，各題附建議答案，回「照建議」即採用；想一題一題回答時直接說。答案寫進驗收條件，核准紀錄每次核准只記一句（日期、核准的原話與驗收編號）；全部核准後不留核准表。Small 以 README 的 AC 與步驟記錄；Medium 增加 implementation-plan；Large 在同一計畫細化 Phase／Task，分析文件依實際調查或取捨需要建立。

```text
new-issue → decompose（Large，在原計畫細化）
          → execute-task（包含 code-simplify 與驗證）
          → create-commit（還有 Task 時回到 execute-task）
          → 全部 Task 完成後 review
              ├─ 需決策 → 協調者逐題確認，再依決策修正或記錄
              ├─ 退回 → 修正、驗證、提交，再審查
              ├─ 通過但有建議 → 一次問完；選了修正的修完後再審查
              └─ 通過 → create-pr → 等待合併
```

dev-cycle 自動選下一個已核准、相依滿足的 Task；分批核准或重新核准不阻塞無相依的已核准項目。Large 新核准的 Scenario 會先補拆，再實作。PR 前現存驗收須全部已核准或逐項豁免。

完成任務時，證據保存在原任務或 artifact，對話只回報結果與位置。不同測試層級保留各自紅綠燈；同層重複保障可合併，不受 Small／Medium／Large 限制。純重構比較前後同組測試，文件用適用的靜態或人工驗證。

## 用顧問方式推進

```text
/dev-advisor 101
/dev-advisor 101，實作者用 sonnet、強度 medium，審查者用 opus、強度 high
處理 101 和 102，用 dev-advisor，有問題由你判斷
/dev-advisor 101，另外指定第二位審查者：<哪個 agent、模型與強度>
```

主 session 當顧問，實作與審查交給 subagent。開始前先確認各角色的模型與強度：這次指定的優先，其次是 project.md 或你自己的 agent 指引登記的預設，都沒有時才問，回「照建議」即可。每組模型先試派一次，不能用時回報錯誤請你改選，不自行換模型。另外可以指定機械性工作用較省的模型，預設不另設。指定第二位審查者時，兩位同時審同一個 HEAD，意見合併後一次修正；第二份報告沒有指定位置時放在不進版控的 `.local/`，要長期保留請另存。沒有 subagent 工具的平台改用 dev-cycle。

顧問能代為決定的事由你的話決定（流程契約 2.10 起）：「有問題由你判斷」涵蓋實作取捨、把審查建議選為修正，以及 NICE TO HAVE 要不要修；修正會多出驗收條件沒寫的新行為時仍會先問你；核准驗收條件要說「驗收條件也由你核准」；合併、部署、發版、豁免 gate、不修 MUST FIX、不修或延後 SHOULD FIX、審查通過後提交會讓審查失效的內容等，要點名那件事；點名合併時，顧問在審查通過並覆核後執行。帶回來問你的事會附建議答案，並記在 issue README 的待確認事項。代決都記下委派日期與你的原話，見 [委派裁決](agents/acceptance.md#委派裁決)。

## 查詢與等待

```text
issue 101 到哪了
繼續處理 issue 101，並回報進度
有哪些 issue 還沒收尾
```

第一句只查詢、不補寫 metadata；README `## 現況` 記的合併、部署等外部狀態會先重跑查證命令，以實查為準，與文件不符時回報差異。第二句是推進，會沿用已有授權；不是看到「進度」就停止執行。第三句沒指定 issue，dev-cycle 唯讀掃描所有 issue，列出已合併但狀態未更新、到期的等待窗口、結案後仍有待觀察、未追蹤的待確認事項，以及平台與文件狀態不一致；結果依「必須處理／建議整理／無法判定」分組，專案排除規則不會藏住列為必須處理的缺漏。大專案可在 project.md 登記掃描命令、含已關閉 issue 的平台查詢與掃描起點，見 dev-cycle 技能的 `references/pending-scan.md`；沒登記而讀不完時，摘要會列出已判定、未判定的筆數與範圍。

等待外部驗收窗時，先完成當下能做的工作，再記預定窗口（日期或觸發事件）與判準，回報後結束本次調用。等待合併同樣回報後結束，不輪詢空轉、不自動合併。流程契約 2.7 起，審查通過且沒有待觀察項目時，在分支上就把 `**狀態**` 寫成 `已完成`，合併後不再為結案補提交；有待觀察項目時照舊依等待外部驗收窗處理，合併後記錄觀察證據的提交同時寫 `已完成`；是否結案以合併判定為準，還沒合併時 dev-cycle 回報待合併。重新呼叫時從文件、Git／PR 與持久化證據恢復。

決定不修復時保留該終態、理由、殘餘影響及決策審查／豁免；不會要求做完被放棄的實作，也不會製造 merge 日期。

## PR 與 review

dev-cycle 先固定 BASE／HEAD 交給獨立 reviewer；建立或更新 PR 時引用報告並核對交付版本。單獨審查別人的提交可用 `/review <SHA>`，也可指定 BASE..HEAD 或既有 PR。`/review 5` 仍可審查最近五個 commit，但若未覆蓋完整 PR，只算局部審查。

流程契約 2.9 起，退回時每項 MUST FIX 都要說明觸發條件、後果與違反的判準。例如異常被判為正常而讓驗收通過，必須修正。若只是多列待查，既有流程會在驗收通過前逐筆複核且符合需求，列 SHOULD FIX。詳見 [審查強度與流程判定](agents/review-evidence.md#審查強度與流程判定)。

修正之後的審查（退回、建議、外部 reviewer 的要求都一樣）在條件成立時做增量覆審：報告仍記完整範圍，reviewer 讀上一份報告，查核變動與它影響到的未改動程式和既有結論，其餘寫明沿用；rebase 或 merge-base 改變時完整審查。條件見 review-evidence.md「增量覆審」，流程契約 2.6 起適用。2.8 起，上一份報告是 PASS、修正只為處理它的建議時，reviewer 確認修正並查核受影響之處，新建議只限修正引入的問題。

PR 的 Proof of Test 採逐驗收編號表格，連到固定版本規格與命令／輸出證據。多個條件可共用證據；被測內容、環境與時效一致時沿用，發生相關變動才重跑。未執行項與豁免照實揭露。

獨立 reviewer 按實際風險檢查失敗面，不湊固定案例數。報告保存到平台，或 issue 目錄中的本機 artifact。審查之後的提交通過 review 技能內附檢查器時原審查有效：流程契約 2.4 起可以同時保存報告、記錄使用者決策與回填核准 commit，只要只動該 issue README 的記帳區段；2.5 起記帳區段另含 `## 現況`，保存報告的同一個提交把 `**現行 review**` 指向這份報告；2.3 以下只接受只新增本次報告的提交。其他變更重新審查；PASS 之後才發現凍結內容寫錯時，可以把更正記在待確認事項（審查仍有效），或修正後重新審查。patch-id 只是輔助識別，不能單憑它相等放行新 HEAD。

## 技能快速參考

| 技能 | 使用方式與結果 |
|---|---|
| new-issue | 建立／修訂需求與驗收；先使用現有資訊，只問必要缺項 |
| decompose | 細化 Large 的原計畫；舊 issue 沿用已指定的獨立 Decomposition |
| execute-task | 指定或依順序選一個可執行 Task，驗證、精煉一次並回寫狀態 |
| code-simplify | 可單獨精煉指定變更；已由 execute-task 處理者不再重複 |
| create-commit | 依 staged diff 與專案格式產生訊息；明確要求提交時直接執行 |
| create-pr | 撰寫 Proof 表；已要求建立／更新 PR 時直接操作平台 |
| review | 對固定範圍獨立審查並保存 artifact；需使用者決策的發現標 `需決策`；無能力時如實回報 |
| dev-cycle | 查詢唯讀；推進自動派送已授權工作，遇等待或阻塞結束本次調用 |
| dev-advisor | 確認模型與推理強度後，用目前平台的 subagent 照 dev-cycle 推進一個或多個 issue；主 session 只派工、裁決與覆核 |
| git-squash | 使用與 create-commit 相同的專案格式，提供符合專案策略的合併命令 |
| project-worktrees | 依專案慣例建立或移除 worktree；審查用以 detached 檢出並回報 BASE／HEAD |
| writing-rules | 修改 agent 規範前使用；檢查觸發、位置、完成判準與實跑效果 |

各階段預設使用本地流程；使用者明確要求時才改用 Superpowers 對應 skill，已有共識與證據沿用。[外部工具設定](setup/tools.md) 不屬必要前置。

## 格式與驗證

issue 格式參考 [README 範本](agents/readme-templates.md) 與 [建檔清單](agents/issue-checklist.md)。使用者可明確要求豁免個別 gate，agent 記錄來源及殘餘風險，其他 gate 繼續適用；誠實回報始終保留。

本 kit 的自動測試覆蓋安裝、Git 證據及契約檢查。宿主中的技能觸發、詢問與狀態推進另依 [流程回歸](workflow-regression.md) 實跑，不能以 Python 測試成功代替。
