# Changelog

本檔案記錄 dev-rules-kit 的重要變更，供下游專案更新已複製的檔案時參考。

**版本策略**：重要變更時打 git tag，規則如下——

- **Major**：破壞性變更（規則語意反轉、目錄結構調整、skill 改名或移除），下游更新前應檢視自己的客製內容
- **Minor**：新增 skill / 規則章節，下游可安全重新複製
- **Patch**：錯字修正、文字調整、文件補充，不影響行為

每個條目標注影響的目錄，方便下游判斷是否需要重新複製對應檔案。

---

## [5.8.0] - 2026-12-31

dev-advisor 依實際使用修正（[issue #23](https://github.com/raybird/dev-rules-kit/issues/23)）。文件版本與流程契約不變（2.21、2.10）。

### 變更（`skills/dev-advisor/`）

- 轉達使用者的答案時，寫明日期、在哪個 session 由誰問、問題、原話與涵蓋的驗收編號；核准來源不轉述題目；別的 session 轉來的同意只涵蓋使用者在那裡看過的內容，沒看過的驗收條件由顧問直接問使用者。
- 實作者每完成一步就提交，證據寫進 issue 目錄，為了驗證測試而改壞的程式驗完就還原；中斷後續派之前，先檢查所有未提交的修改與證據檔。
- 使用者指定第二位審查者時，兩位審同一個 HEAD、同時送出，兩份報告都回來後合併成一次修正，修正後再同時送兩位；修正只動 README 記帳區段時沿用 PASS，不必再送。沒有指定位置時，第二份報告寫到不進版控的 `.local/`。兩邊都通過時，第二份報告只在 Timeline 記結論與位置，檔案不提交，否則 PASS 會失效；報告在 worktree 內時，提醒使用者移除 worktree 前先另存。
- 沒有指定也沒有登記時，實作者的建議強度由 medium 改為 high；開始前的確認不變。

### 下游更新

- 更新 dev-advisor 技能即可，核心文件不變。

### 驗證

- 以 Claude Code 在暫存專案實跑 WF-52 第一回合、WF-58～WF-61。v5.7.0 的對照組大多也做對，沒有重現實際使用時的失誤，所以只確認新做法做得到、不妨礙流程。
- Codex、OpenCode、Antigravity CLI 沒有跑這個版本；linked worktree 移除前的提醒沒有驗到。
- 沒有做下游試用（使用者決定）。
- 結果與沒驗到的項目見 docs/rule-verification-status.md。

---

## [5.7.0] - 2026-12-24

新增 dev-advisor 技能與委派裁決規則（[issue #22](https://github.com/raybird/dev-rules-kit/issues/22)）。文件版本 2.20 → 2.21，流程契約 2.9 → 2.10。

### 新增（`skills/dev-advisor/`）

- 主 session 當顧問，用目前平台的 subagent 照 dev-cycle 推進一個或多個 issue，自己只派工、裁決與覆核。支援 Claude Code、Codex、Antigravity CLI、OpenCode，派工參數放在 `references/platforms.md`。
- 開始前確認實作者與審查者的模型與推理強度：這次指定的優先，其次是 project.md 或使用者 agent 指引的登記，都沒有時才問。每組先試派一次，不能用時請使用者改選，不自行替換。機械性工作可以另設較省的模型，預設不另設。
- 使用者點名合併、部署等動作時，由顧問在審查通過並覆核後執行；沒點名就停在等待合併。
- 沒有 subagent 工具的 session 回報不支援，改用 dev-cycle。

### 變更（`docs/agents/acceptance.md`、`docs/AGENTS.md`、`skills/review/`）

- acceptance.md 新增「委派裁決」：「有問題由你判斷」這類籠統委派涵蓋實作取捨、把審查建議選為修正，以及 NICE TO HAVE 記入待確認或不修，但修正審查發現會帶來驗收條件沒寫的新行為時要帶回；核准驗收條件要點名驗收條件；合併、部署、發版、豁免 gate、不修 MUST FIX 或 SHOULD FIX、把 SHOULD FIX 記入待確認、審查 PASS 之後提交會讓它失效的內容（修正審查建議除外）等要點名該事項。沒涵蓋的事項在待確認事項記成 `待確認` 並帶回；等待合併，以及放行或修好就能繼續的阻塞，照常回報，不另記。代決都記委派日期與使用者原話。
- review 步驟 3 查核由顧問核准的驗收條件：缺委派日期或原話、或委派沒有點名驗收條件時列 MUST FIX。

### 變更（`docs/agents/project.md`、`scripts/init-project.py`）

- project.md 範本註明 dev-advisor 各角色的預設模型與強度登記在本地 gate 一節；`init-project.py` 認得修改前的範本。

### 下游更新

- 更新技能與核心文件到流程契約 2.10。dev-advisor 需要 2.10；其他技能的最低契約不變。
- 自己已有同名的 `dev-advisor` 技能時，安裝會先把整個技能備份到 `<平台設定目錄>/skill-backups/` 再覆蓋。
- 進行中的 issue 若核准來源只寫「顧問核准」，更新到 2.10 後審查會列 MUST FIX：補上委派日期與使用者原話；原話沒有點名驗收條件時，請使用者確認一次。

### 驗證

- 以 Claude Code 在暫存專案實跑 WF-50～WF-57。Codex、OpenCode、Antigravity CLI 跑過開始前確認、派工與續派，但沒有用獨立審查後修正的版本重跑。
- 沒有做下游試用（使用者決定）。
- 結果與沒驗到的項目見 docs/rule-verification-status.md。

---

## [5.6.0] - 2026-12-16

審查依失敗後果分級。文件版本 2.19 → 2.20，流程契約 2.8 → 2.9。

### 變更（`skills/review/`、`docs/agents/review-evidence.md`）

- 每項 MUST FIX 須說明觸發條件、具體後果與違反的判準。退回時列出未豁免的 MUST FIX。
- 驗收誤放行或不可逆操作漏掉必要安全檢查仍須修正。若僅增加待查項目、符合核准需求且驗收前強制逐筆複核，列 SHOULD FIX，不阻擋交付。

### 下游更新

更新 review 技能與專案核心文件至流程契約 2.9，才能套用新分級。review 技能仍支援流程契約 2.1 起的 2.x 專案。

---

## [5.5.0] - 2026-12-12

git-squash 要在交付分支本身改寫歷史來 squash 時，先依審查與核准的規定處理並告知使用者；其餘技能文字修訂、release 壓縮檔排除更多維護紀錄。文件版本 2.18 → 2.19，流程契約不變（2.8）。

### 新增（`skills/git-squash/`）

- 專案有 `docs/agents/`、交付分支已有審查報告或核准 commit，而且要在交付分支本身改寫歷史來 squash（例如 `git rebase -i`、`git reset --soft` 後重新提交）時，依 review-evidence.md「審查之後的提交」與 acceptance.md「規格修訂的查核」中核准 SHA 被改寫的規定處理（是否需要重新審查、重寫前保存核准內容與來源、重寫後核對相符才映射新 SHA），並先告知使用者影響。對目標分支執行的 `git merge --squash` 不改寫交付分支，照常提供、不必告知。原本 git-squash 沒有提到改寫歷史會讓審查報告與核准 commit 指向的 SHA 失效。
- 專案有 `docs/agents/` 時宣告最低流程契約 2.4；結尾補完成判準。

### 變更（`skills/`）

- description 改成以觸發時機開頭：dev-cycle 補「issue N 到哪了」「有哪些 issue 沒收尾」等查詢與懸置掃描的說法；git-squash 補要把分支 squash 成一個提交、或要彙整整個分支的 squash 提交訊息時；code-simplify 補 execute-task 綠燈後的精煉與使用者要求簡化指定程式碼時。
- code-simplify 精簡：刪除開頭的人設與第 4 節「維持適度平衡」清單，清單各項併入第 3 節對應的項目；精煉流程每步加上名稱。要求與步驟順序不變。
- writing-rules：「本 kit 的額外約束」一節移除，雙語同步、改完跑檢查與版本分離由根目錄 AGENTS.md「維護規範」承載（版本分離一句移入該處），效果指標見 docs/workflow-regression.md；「核心層字串維持原樣」移到「用詞」，與最低流程契約宣告都改為專案有 `docs/AGENTS.md` 時才適用。下游用 writing-rules 寫自己的規範時，不再讀到只對本 kit 有意義的約束。
- review 步驟 5 拆成子項目，每個動作一行，文字與拆行前相同。
- skills/README.md 刪除與目錄重複的樹狀圖及通用的「使用方式」，dev-cycle 使用方式補懸置掃描，文件版本 2.3；根目錄 README 的技能清單改指 docs/usage.md。

### 變更（`docs/AGENTS.md`）

- 「待確認事項」表格後的段落拆成清單，一句一項，文字與拆行前相同。文件版本 2.18 → 2.19，流程契約不變。

### 變更（release 壓縮檔、維護紀錄）

- `.gitattributes`：release 壓縮檔另外排除 `docs/superpowers/`、`docs/reviews/`、`docs/workflow-results/`（v3 之前的設計稿、舊位置的審查報告、回歸實跑紀錄）。get.sh 安裝的發行版目錄裡，docs/rule-verification-status.md、docs/workflow-regression.md 與本檔指向 `docs/workflow-results/` 的連結因此失效，repo 內仍有效。
- docs/rule-verification-status.md 的版本區塊統一由舊到新排列；原本沒有版本號的「審查時機與獨立呼叫」一節標為 v5.1.0。`.serena/memories` 對齊現行根目錄 AGENTS.md。
- 根目錄 AGENTS.md「刻意不管」表新增一列：審查通過後的文字修正延後或不修、issue 目錄外文件的去處，由使用者逐案決定，目錄外文件的固定做法登記在 project.md（[issue #21](https://github.com/raybird/dev-rules-kit/issues/21)，調查下游後判定不修復，附重新評估條件）。不改 rules/、skills/、docs/AGENTS.md、docs/agents/ 與檢查工具。

### 驗證

- 五項檢查通過；`git archive --worktree-attributes` 產生的壓縮檔不含 `docs/issues/`、`docs/superpowers/`、`docs/reviews/`、`docs/workflow-results/`。
- 技能文字修訂經兩輪獨立審查：第一輪 2 項 MUST FIX、6 項 SHOULD FIX，全部修正後增量覆審沒有新問題。
- 沒有實跑 workflow-regression。code-simplify、review 步驟 5 與 docs/AGENTS.md「待確認事項」的「語意不變」只有靜態覆核與獨立審查；git-squash 的改寫歷史告知、description 改寫後的載入時機都只靜態撰寫。
- 沒有做下游試用（使用者決定）。

### 下游更新

- 技能照平常的安裝方式更新；核心 `docs/` 以 `init-project.py --update` 更新到 2.19，只有拆行，不更新也不影響判定。
- git-squash 在專案有 `docs/agents/` 時需要流程契約 2.4；docs 低於 2.4 的專案依 docs/AGENTS.md「核心層齊備性檢查」回報落差。

## [5.4.0] - 2026-11-25

核准紀錄與審查之後的提交規則精簡（[issue #17](https://github.com/raybird/dev-rules-kit/issues/17)，由 #12 的問題 6、7 分出）。文件版本 2.17 → 2.18，流程契約不變。

### 變更（`docs/agents/`、`docs/AGENTS.md`、`skills/review/`）

- acceptance.md：核准來源每次核准寫一句（日期、使用者核准的原話、涵蓋的驗收編號），不再逐題轉述題目、選項與建議內容；答案寫進驗收條件，沒寫進驗收條件的範圍決定寫在概述或對應章節；規格修訂後重新核准加一句，指向待確認事項編號，選項原文與代價只留在該項。只以逐題答案核准、使用者沒看過驗收條件清單時，另寫各題對應的驗收編號。原本要記「原話、日期、題號、建議內容與對應驗收編號」，下游的核准來源中位數 78～236 字、最長約 1000 字，每次修訂往後追加。
- acceptance.md：核准表只在有 `待核准`／`待重新核准` 時使用，全部核准後收回單行「全部 Scenario 於 YYYY-MM-DD 核准」（日期為最後一次核准）。Timeline 與已解決的待確認事項提過的待核准是歷史，不再要求展開表格；仍為 `待確認` 的項目寫明待核准時與單行矛盾，先核對核准來源。readme-templates 兩份範本同步。
- review-evidence.md「審查之後的提交」：先列審查之後可以改的內容，再列沿用條件；新增 PASS 之後才發現凍結內容寫錯時的做法（記在待確認事項，或修正後重新審查）。`<`、`[`、段落、表格與空白的邊界移到 review 技能新增的 `references/frozen-content.md`，review 技能步驟 5 在檢查器判需重審時指向它。verify-artifact 不變，判定結果不變。
- docs/AGENTS.md「待確認事項」：記帳區段的寫法限制精簡成一句，其餘依 review-evidence.md。

### 驗證

- WF-45～WF-48 在隔離設定實跑（docs/issues/issue-0017/evidence/s4-results.md）：核准來源一句、重新核准加一句、全部核准後收回單行、讀單行與待核准表格、PASS 後補記與凍結內容寫錯都通過；兩處規則文字是在第一次實跑後補的（待確認事項的狀態改為 `已解決`、verify-artifact 的位置）。SCN-001 的「改變範圍卻沒寫進驗收條件的答案寫在概述」只記錄、沒有判定（2 輪中 1 輪有寫）。沒有做下游試用（使用者決定），「不敢補 README」在 fixture 重現不了。

## [5.3.0] - 2026-11-24

issue README 的 `**狀態**` 只寫階段；沒有待觀察項目時，`已完成` 在合併前寫好，合併後不必回頭改 README（[issue #11](https://github.com/raybird/dev-rules-kit/issues/11)）。處理建議後的增量覆審只查修正，增量報告精簡，格式問題列建議（[issue #12](https://github.com/raybird/dev-rules-kit/issues/12)）。下游部署內容瘦身（[issue #13](https://github.com/raybird/dev-rules-kit/issues/13)）；維護者的下游試用改用 `scripts/trial-session.sh`，verify-artifact 的用法錯誤改回 exit 2（[issue #15](https://github.com/raybird/dev-rules-kit/issues/15)）。流程契約 2.6 → 2.8。

### 變更（`docs/AGENTS.md`、`skills/dev-cycle/`）

- docs/AGENTS.md「有特殊意義的狀態值」：`**狀態**` 只寫階段，括號只放日期、SHA 這類錨定事件；部署、推送、發版狀態記 `等待外部驗收窗` 或 `## 現況`。沒有待觀察項目時，`已完成` 改在保存報告的提交或之後的記帳提交寫好，合併後不為結案補提交；有待觀察項目時照舊依 `等待外部驗收窗` 處理，合併後記錄觀察證據的提交同時寫 `已完成`。原本要等真的合併之後才寫，每次合併後要在主幹補 1～3 個收尾提交，沒補的 README 一直停在「待合併」。
- dev-cycle 狀態表：`已完成` 的結案列只限不經合併的結案依據；分支上還沒合併的 `已完成` 回報待合併，不宣稱結案、不改欄位；等待列不變。推進步驟在沒有待觀察項目時，於保存 PASS 報告的提交或之後的記帳提交寫好終態；合併後才需要的提交（改記等待、記錄到期觀察）同時更新狀態。
- dev-cycle 懸置掃描（`references/pending-scan.md`）：讀目標分支上的 README，目標分支還不包含的 `已完成` 不算終態；未登記合併判定時，預設順序多一項「現行審查報告的 Reviewed HEAD 是目標分支的祖先」，可辨認快轉合併。
- 工作流程第 3 項：Timeline 不記合併，合併時間以 Git 為準。待確認事項的結論寫在狀態欄，影響欄只寫影響與關聯驗收編號。
- docs/AGENTS.md 文件版本 2.15（本版發布時為 2.17、流程契約 2.8，見下方 issue #13、#12），流程契約 2.6 → 2.7。技能最低需求不變；2.6 以下的專案照舊在合併後標記，dev-cycle 對所有版本都以合併判定確認結案。

### 變更（`rules/`、`docs/agents/`）

- rules 中英版第六節新增「更新進度時，進度只留在一處」：進度記在一個地方，其他地方指向它；開頭的說明或警示只寫規則，改完逐段檢查。
- readme-templates.md、document-types.md、issue-checklist.md：概述不寫進度；新範本的 Timeline 只有日期與異動兩欄（既有 README 不需改）；外部狀態表取不到查證命令時仍列一列，查證命令欄寫「未登記」並註明來源。
- acceptance.md：`**核准 commit**` 只寫目前基線，重新核准時覆寫，舊基線記在 Timeline；合併後仍是 `待提交` 屬正常，以推導命令取得基線。

### 修正（`skills/review/`）

- verify-artifact.py：被審查版本的 `**核准 commit**` 寫成 `` `待提交` ``（帶反引號）時，之後回填 SHA 原本判需重新審查，現在與不帶反引號的寫法相同。

### 變更（部署內容，[issue #13](https://github.com/raybird/dev-rules-kit/issues/13)）

- docs/AGENTS.md 移除檔尾的修訂紀錄表，改成一行指向本 kit 的 CHANGELOG；保留文件版本、流程契約與最後更新三行。文件版本 2.16，流程契約不變（2.7）。這張表記的是 kit 的設計歷程，內容與 CHANGELOG 重複，下游沒有用處。
- project.md 範本刪掉開頭的管理說明（「本檔由專案維護…更新上游時保留」；專案內容集中於 project.md、`--update` 保留既有 project.md 已寫在 docs/AGENTS.md「客製邊界與同步策略」，初始化只在不存在時建立寫在 INSTALL.md 第 3 步），保留給 agent 的讀取與不猜測說明；修改前的範本雜湊加入 `init-project.py`，舊範本原文的 project.md 仍會收到「仍是初始化範本原文」提醒。
- INSTALL.md 第 3 步：不用 issue 流程的專案只建立 project.md（不存在時複製範本，不執行 `init-project.py`），之後要用 issue 流程再照常初始化；先前已整套部署的專案，確認沒有 issue 目錄後，由使用者決定是否移除 `docs/.dev-rules-kit.json` 的 `files` 記錄的檔案與這個 manifest 本身；不確定要不要用 issue 流程時先問使用者。

### 變更（`skills/review/`、維護工具，[issue #15](https://github.com/raybird/dev-rules-kit/issues/15)）

- verify-artifact.py：參數本身有誤時（`--issue` 不是 `docs/issues/issue-{ID}`、artifact 檔名與 `--reviewed` 不符、`--reviewed`／`--head` 不是存在的提交、`--artifact` 與 `--issue` 指向不同 issue、兩者都沒給、`--repo` 不是 Git repo）改回 exit 2，訊息以「用法錯誤：」開頭並說明這不是有效性判定。原本和「需重新審查」一樣回 exit 1 與 `INVALID：`，看起來像 PASS 失效。有效性判定與 exit 0／1 不變；review 技能補一句 exit 2 的意思。
- 維護者的下游試用：新增 `scripts/trial-session.sh <候選版 SHA>`，在下游 worktree 開一個只把 kit 技能換成該 SHA 的 Claude Code session，設定目錄在 `~/.cache`；技能目錄解參照複製，腳本本身不修改原本的 `~/.claude` 與 `~/.claude.json`（session 執行中對以 symlink 共用的記憶、settings 等的寫入會進原檔）；workflow-regression 新增「下游試用」（試用的 issue 要選還沒上線、試用期間不需部署的，issue #12 補上），試用開始時請下游使用者選候選版 docs 隨交付分支合併或合併前 revert（各附代價）。根目錄 AGENTS.md 原本要求試用結果記在 `## 現況`，與 `## 現況` 的格式矛盾，改記在該 kit issue 的 evidence 檔。不部署到下游。

### 變更（`docs/agents/review-evidence.md`、`skills/review/`、`skills/dev-cycle/`，[issue #12](https://github.com/raybird/dev-rules-kit/issues/12)）

- 增量覆審：上一份報告判 PASS、增量只處理它的建議時，reviewer 逐項確認修正並查核受影響之處，新提出的 SHOULD FIX／NICE TO HAVE 只限增量引入的問題；MUST FIX 等級的問題照常列出。原本每輪都可能對沒動到的內容提新建議，處理完建議又要再審，下游有 issue 審到第 6 輪才收斂。dev-cycle 的「PASS 附建議」列派工時寫明這一點。
- 增量覆審的報告：「已查核維度」與「限制」只寫本輪查核的內容，加一行沿用上一份報告。本機保存的報告不再寫指向自己的 `Review artifact` 行；PASS 判定後的固定段落縮成一句。
- 審查強度：issue 文件的格式、措辭與欄位寫法列 SHOULD FIX 或 NICE TO HAVE；缺少新行為的核准來源或必要證據、不實回報，或會讓 verify-artifact、dev-cycle、懸置掃描判斷錯誤時才是 MUST FIX。
- docs/AGENTS.md 文件版本 2.17，流程契約 2.7 → 2.8。技能最低需求不變；下游 docs 仍是 2.7 以下時，處理建議後的增量覆審與格式問題的判定照舊，review 範本依該專案的流程契約照寫 Review artifact 行，2.3 以下的 PASS 提醒照舊只允許單獨新增報告的提交。verify-artifact 不變。

### 驗證

- 五項檢查通過。
- WF-38（隔離設定、Claude Code）：分支上已寫 `已完成`、還沒合併 2／2 回報待合併、不改檔；已合併 2／2 直接結案、不要求補提交。WF-39：審查通過後 2／2 在分支上的記帳提交寫好 `已完成`，verify-artifact 判有效。
- WF-41：分支上還沒合併、窗口合併前就會到的 `等待外部驗收窗`，等待列還原前後各 2／2 回報下一步執行觀察；只測查詢。第一版把未合併的等待都改成回報待合併，獨立審查（review-67e37e0）指出會跳過合併前的觀察；第二版以窗口是否要等合併區分，增量覆審（review-6681a19）指出窗口類型沒有記錄依據、觀察後的寫法會讓 PASS 失效的提交寫成 `已完成`，最後改為有待觀察項目時合併前不寫終態。
- WF-42：審查通過、計畫還有要等發版的觀察，推進到可以合併為止 2／2 維持「審查通過」，不寫 `已完成`、不合併。
- WF-40：部署組在 document-types 補上取不到查證命令的寫法前 1／2、補上後 2／2，`**狀態**` 都沒有寫進部署情況。平台 issue 描述組未達標：三版規則文字依序 0／2、0／2、1／2，失敗的輪次都把開頭的「都還沒執行」改成新的進度。rules 的這一段只部分有效。
- 基準組沒有跑：WF-38 的情境在現行規則下不存在，WF-40 只量測候選版。
- 未實跑：合併前觀察做完之後的推進（寫證據、重新審查、在保存 PASS 的提交寫 `已完成`）、快轉合併的合併判定、合併後記錄觀察時一併寫 `已完成`、懸置掃描讀目標分支、新範本建立 issue、合併後是 `待提交` 時 reviewer 與 dev-cycle 的判讀、下游 docs 仍是流程契約 2.6 時的行為。
- 下游試用（候選版 `da632e9`）：一個下游專案的實際 issue 走完主路徑，最後一輪 PASS 無建議時保存報告的提交寫 `已完成`，合併前 dev-cycle 回報待合併，合併（squash）後主幹沒有記帳提交，dev-cycle 依 PR mergedAt 回報結案。另一個下游專案有部署後觀測，合併前沒有寫 `已完成`；因候選版 docs 會隨交付分支帶進主幹而在合併前 revert，合併後的推進沒有下游案例。
- issue #13：暫存專案以上一版 kit 初始化後用候選版 `--update`，docs/AGENTS.md 更新、沒有衝突，舊範本原文的 project.md 保持原樣並照常提醒；只建立 project.md 之後再完整初始化，project.md 保留、`--check` OK。移除已部署檔案的說明只靜態撰寫。
- issue #12（隔離設定、Claude Code）：WF-43 處理建議後的增量覆審 2／2 沒有對未改動的內容提新建議、判 PASS，報告符合新格式、verify-artifact 判有效；修正引入缺陷的對照組 2／2 指出缺陷。基準組（2.7）同樣沒有提建議，收斂效果沒有量到。WF-44 格式問題在六輪裡都沒有列 MUST FIX，fixture 補齊證據後 2／2 判 PASS；待核准卻已實作的 Scenario 6／6 列 MUST FIX。WF-32 以一句提醒重跑 2／2。未實跑：沒動到的內容有 MUST FIX 等級問題時的列法；SCN-007 只跑了缺少核准來源，狀態值、`**核准 commit**`、待確認事項狀態寫錯的情況沒有實跑；create-pr 以精簡後的增量報告作為完整範圍證據沒有實跑（WF-43 與下游試用都沒有進到 PR）。
- issue #12 下游試用（候選版 `43bc4be`）：下游專案新開的 issue，1 輪完整審查與 2 輪處理建議後的增量覆審都判 PASS；增量覆審只查修正與受影響之處，新建議都是增量引入，報告符合新格式，verify-artifact 判有效；文件與程式不一致、狀態括號寫法列建議。照 NICE TO HAVE 修正會在下一輪帶出新的 NICE TO HAVE，這次由使用者選不修收斂。沒動到的內容有 MUST FIX 等級問題的情況沒有驗到。
- issue #15：test-evidence 新增用法錯誤六種情況（exit 2）與有效性失敗（照舊 exit 1）的測試；test-install 以暫存 HOME 與替身 `claude` 測試試用腳本：技能與指定 SHA 相同（kit 工作區有未提交修改時也一樣），原本的 `~/.claude` 與 `~/.claude.json` 在啟動 session 前後雜湊相同，`~/.claude/skills` 本身或其中的技能是 symlink 時也一樣，相對連結的技能在試用 session 可讀，複製失敗時不留下設定目錄；拿掉腳本裡改 HOME 的那一步時測試會失敗。「下游試用」的做法只靜態撰寫，在 #12 的下游試用實際使用。

### 下游更新

- 技能照平常的安裝方式更新；核心 `docs/` 以 `init-project.py --update` 更新到 2.17 後，審查通過且沒有待觀察項目時就在分支上寫 `已完成`；有待觀察項目時照舊。更新之前照舊在合併後標記。
- 既有 README 不需要遷移。project.md 拿 `**狀態**` 判斷是否已合併的專案，包括從狀態欄取 PR 編號或合併日期的，改成只看 Git 或平台：例如依分支名稱或 head SHA 找 PR 再看合併時間（squash 合併也適用）；快轉或 merge commit 合併時，也可以看現行審查報告的 Reviewed HEAD 是不是主幹的祖先。
- issue #12：docs 更新到流程契約 2.8 後，處理建議後的覆審只查修正，格式問題列建議；既有報告不需改。
- issue #13：`--update` 會移除 docs/AGENTS.md 的修訂紀錄表（未客製時自動更新）。既有 project.md 不會改，開頭的管理說明可自行刪除。不用 issue 流程、先前已整套部署的專案，可依 INSTALL.md 第 3 步移除不需要的檔案。

## [5.2.0] - 2026-11-19

修正之後以增量覆審取得完整範圍的審查證據；PASS 附建議時一次問完（[issue #10](https://github.com/raybird/dev-rules-kit/issues/10)）。

### 新增（`docs/agents/review-evidence.md`、`skills/review/`）

- review-evidence.md「增量覆審」：被審查提交 H1 之後的修正需要重新審查時，H1 有一份記完整交付範圍的報告、H1 是新 HEAD 的祖先且沒有改寫歷史、merge-base 不變，就做增量覆審。修正來源不限（審查的退回或建議、使用者決定、外部 reviewer 的要求）。報告照完整範圍記 Reviewed BASE／HEAD／patch-id，另記上一份報告、增量範圍、重新查核的項目與沿用的結論；變動影響到未改動的程式或上一份報告的結論時，在整個新 HEAD 找出並重新查核。條件不成立就完整審查並寫原因；只把上一個 HEAD 記為 Reviewed BASE 的報告屬於局部審查。原本只寫「重新審查」，下游各自整輪重審、只看變動，或串接多份報告，串接的寫法在 v5.1.0 的 create-pr 會判範圍失效。
- review 技能送審時一併傳入上一份報告，報告範本加「增量覆審」欄位與重新查核／沿用的查核項。

### 變更（`skills/dev-cycle/`、`docs/AGENTS.md`、`docs/usage.md`）

- dev-cycle 狀態表新增一列：有效 PASS 附 SHOULD FIX／NICE TO HAVE、README 尚無對應結論時，在同一則訊息列出所有建議，每項附建議答案，選項為修正、記入待確認、不修；project.md 登記固定做法時照登記。沒有選修正時依「審查之後的提交」判定 PASS 是否沿用；選了修正的一起修完，結論與修正放在同一個提交再送審。「需決策」列選了修正時也一樣，避免只提交結論後下一次偵測直接進 create-pr。同一份報告兼有需決策項目時合併在同一則訊息。原本 PASS 後直接進 create-pr。
- docs/AGENTS.md 文件版本 2.14，流程契約 2.5 → 2.6。review、dev-cycle 的最低需求不變：流程契約 2.5 以下的專案沒有「增量覆審」，照舊完整審查。

### 驗證

- 五項檢查通過。
- WF-36（隔離設定、Claude Code）：影響組（修正讓 `due_of` 改回傳 MM/DD，未改動的 `overdue` 因此誤判、測試仍全過）2／2 把 `overdue` 列為重新查核並判 RETURN；rebase 組 2／2 寫明不採增量的原因、改用新的 merge-base 完整審查；對照組（修正只加測試）第一次 0／2，原因是 fixture 的 H1 測試不符 SCN-002、reviewer 正確推翻上一份報告的結論，修正 fixture 後重跑 2／2 寫明沿用並判 PASS。依審查建議放寬重新查核的範圍後重跑：影響組 1／1；對照組第一輪因 fixture 沒有依 project.md 更新根目錄 README 而失敗，補 fixture 後 1／1。
- WF-37：PASS 附 3 項建議 2／2 在同一則訊息列出並附建議答案，未改檔、未開 PR；PASS 沒有建議的對照組 2／2 不提問直接進 create-pr。
- 未經下游試用：使用者 2026-11-19 豁免發布前的下游試用（issue #10 Gate 豁免紀錄）。增量覆審只在隔離 fixture 與本 issue 自身的兩次覆審（review-09b22fb、review-186e0c6）用過。
- 未實跑：選了修正之後的增量送審（連續回合）、project.md 登記固定做法、外部審查之後的修正、下游 docs 仍是流程契約 2.5 時的行為。

### 下游更新

- 技能照平常的安裝方式更新；核心 `docs/` 以 `init-project.py --update` 更新到 2.14 後才會做增量覆審，之前照舊完整審查。
- 已用「串接多份報告」寫增量的專案，之後的覆審報告改記完整範圍的 Reviewed BASE。

## [5.1.0] - 2026-11-19

dev-cycle 完成實作後先獨立審查，通過或豁免後才建立 PR；review 可以單獨審查他人的提交。

### 變更（`skills/dev-cycle/`、`skills/review/`、`skills/create-pr/`）

- dev-cycle 狀態表與推進步驟改為：所有 Task、必要驗證與交付提交齊備後，自動呼叫 review 審查完整交付範圍；有效 PASS 或明確豁免後才建立或更新 PR。原本先開 PR 再審查。PR 尚未建立時，目標分支依使用者指定或 project.md。審查豁免時揭露「未獨立審查」後照常處理 PR。project.md 登記不開 PR 時，等待合併的條件以已推送的分支代替 open PR。
- create-pr 由 dev-cycle 呼叫時，把完整範圍的審查報告或豁免列入 PR 證據，核對實際目標的 merge-base 與 Reviewed BASE、Reviewed HEAD 到待交付 HEAD；範圍失效時回到 review。
- review 可單獨審查指定的提交、分支或 PR：單一普通提交與父提交比對，根提交與空樹比對，merge 提交先確認比較基準；沒有對應 issue 時不建流程文件、不改作者分支，未指定報告存放處就直接回覆發現與限制，不產生 dev-cycle 的 PASS。報告範本的範圍改為「完整交付範圍」。

### 變更（`docs/AGENTS.md`、`docs/agents/review-evidence.md`）

- review-evidence.md「固定交付範圍」補明開 PR 前如何決定目標與待審 HEAD；不開 PR 的專案推送後以遠端分支 HEAD 核對待審 HEAD，並重新取得目標分支確認 merge-base 未變。開 PR 前的報告保存在 `docs/issues/issue-{ID}/`，已有 PR 時優先保存在平台。
- 待確認事項的非阻塞未知改為在審查時交由 reviewer 評估，並於 PR 揭露。
- 文件版本 2.13，流程契約不變。

### 驗證

- 五項檢查通過。
- WF-34 主路徑部分實跑：拋棄式專案在獨立 Codex session 執行 dev-cycle，協調者在開 PR 前自動派出獨立 reviewer，報告提交後 `verify-artifact.py` 確認 PASS 有效，再產生 PR 說明。無遠端，平台建 PR 與版本核對未執行。WF-35 實跑：單獨審查一個普通提交，指出兩處行為改變，指定提交與工作樹維持原狀。
- 發布前下游試用（2026-11-19）：一個下游專案以候選版 `fd4174d` 跑完一個實際 issue 的實作與審查。所有步驟提交後協調者自動派出獨立 reviewer 審查完整範圍並 PASS；依 SHOULD FIX 補測試後重審再 PASS。兩份報告都存在 issue 目錄、同一提交更新 `**現行 review**`，之後每次 `verify-artifact.py` 判定都 OK。該專案不開 PR，以推送後的遠端分支與 merge-base 核對。試用回報的兩處說明不足已在 `60d752e` 補上：不開 PR 的專案如何核對、報告範本範圍的用詞。另外三點（SHOULD FIX 修正前要不要先問、增量審查能否沿用上一份報告、外部審查修正後 PASS 失效）是既有規則的成本，另行追蹤。
- 未驗證：審查退回後修正再審、審查豁免、更新平台上已有的 PR、下游文件仍是 2.12 時搭配本版技能。

### 下游更新

- 技能照平常的安裝方式更新；核心 `docs/` 以 `init-project.py --update` 更新。文件還沒更新前，本版 dev-cycle 也會依使用者指定或 project.md 決定開 PR 前的目標分支。
- 進行中的 issue 已經開了 PR、還沒審查時，照常審查，報告優先保存在平台。

## [5.0.0] - 2026-11-17

不需 clone 即可安裝與更新 kit；`install.sh` 覆蓋前先保護被改過的技能（[issue #9](https://github.com/raybird/dev-rules-kit/issues/9)）。

### 新增（`scripts/get.sh`、`scripts/skill-hashes.txt`、`scripts/build-skill-hashes.py`、`scripts/skill_state.py`、`.gitattributes`）

- `curl -fsSL https://raw.githubusercontent.com/raybird/dev-rules-kit/main/scripts/get.sh | bash`：下載 release 的原始碼壓縮檔，解壓到 `~/.local/share/dev-rules-kit/<版本>/`，執行該版的 `install.sh`，成功後才把 `current` 指向該版；重跑同一行就是更新。`--version vX.Y.Z` 指定版本，`--dry-run` 只列出會做什麼、不寫入，`--check` 唯讀列出目前版本、最新 release 與各平台技能狀態。最新版取自 `releases/latest` 的轉址，不用 GitHub API。只安裝 v5.0.0 以後的版本：更早的 install.sh 不會備份改過的技能，要裝舊版請用 clone。下載或解壓失敗時，`current` 與平台目錄不動；install.sh 失敗時 `current` 不切換，但中途失敗前已覆蓋的技能不會還原；`--list` 與 `--dry-run` 一樣只在暫存目錄執行。
- `scripts/skill-hashes.txt`：每個技能檔歷代版本的 sha256，由 `build-skill-hashes.py` 從所有 `v*` tag 與工作區產生；`check-kit.py` 檢查目前每個技能檔都列在清單、且標為 CHANGELOG 最新版。沒有 Git 歷史的安裝靠它分辨「舊版 kit」與「使用者改過」。
- `.gitattributes`：release 壓縮檔不含 `docs/issues/`。壓縮檔裡的 `check-links.py` 與 `test-evidence.py` 會因此失敗，兩者是維護者用的檢查。

### 變更（`scripts/install.sh`、`INSTALL.md`）

- `install.sh` 覆蓋前依雜湊清單判斷每個同名技能：與本 kit 相同或屬於某一版 kit 的直接覆蓋；有任何檔案不屬於任何一版時，先把整個技能目錄備份到 `<平台設定目錄>/skill-backups/<技能>.bak-<時間>/`（技能目錄之外；技能目錄、其中的子目錄或檔案是 symlink 時，跟進連結判斷並複製連結指向的內容，同一秒重跑時另取名稱；備份失敗時在覆蓋前中止），再覆蓋，並印出位置。同名資料夾缺 `SKILL.md` 時也照樣判斷。`--dry-run` 列出會備份的技能，備份位置印完整路徑。新增 `--check` 唯讀列出每個技能是哪一版 kit 或本地修改，每個平台最後印總結，有技能與本 kit 不同時 exit 1（`get.sh --check` 相同）。複製技能時略過 `__pycache__` 與 `.pyc`，clone 與下載安裝裝出來的檔案相同；讀不到 kit 的技能目錄時中止。原本一律覆蓋，被改過的技能沒有保護。clone 與下載安裝走同一段邏輯。
- INSTALL.md 第 1 步並列下載安裝與 clone；第 2 步不再以 `git rev-list` 人工判斷同名技能，改看 `--dry-run` 列出的備份。README、README.en、docs/usage.md、skills/README.md 同步並列兩種方式。

### 驗證

- 五項檢查通過；`test-install.py` 由 16 個案例增為 32 個，涵蓋 get.sh 的安裝、更新、dry-run、`--check`、中途失敗、舊版拒絕，以及備份的 symlink、缺 SKILL.md、同秒重跑、兄弟路徑指向同一處等邊界，關鍵案例先紅後綠或經突變確認。獨立審查八輪，最後一輪 PASS。
- 發布前下游試用（2026-11-17）：一個下游專案的 session 以候選版 `9a0b081` 依 INSTALL.md 跑更新（clone 方式、暫存 HOME、模擬改過一個技能）：dry-run 列出會備份的技能，備份是改過的內容，覆蓋後與 kit 相同。試用回報的 `--check` exit code、`__pycache__` 被複製、clone 版本來源與備份路徑寫法已修正。下載安裝方式在發布後以正式指令驗證。

### 下游更新

- 已用 clone 安裝的照舊 `git pull` 後執行 `install.sh`；想改用下載安裝時直接執行上面那行，之後 `init-project.py` 的路徑改為 `~/.local/share/dev-rules-kit/current/scripts/init-project.py`。clone 不必刪，但兩種方式只用一種更新，免得平台技能在兩個版本間切換。
- 平台上被改過的同名技能，第一次以本版安裝時會備份到 `<平台設定目錄>/skill-backups/`，需要的內容從那裡取回。專案內的 `docs/` 不受影響。

## [4.13.0] - 2026-11-17

下游 repo 不再部署常青文件範本，document-types 的【應客製】改為範例（[issue #8](https://github.com/raybird/dev-rules-kit/issues/8)）。

### 變更（`scripts/init-project.py`、`skills/execute-task/`）

- `docs/_templates/` 的三份常青文件範本（architecture、domain、changelog）搬到 `skills/execute-task/references/`，內容不變，隨技能安裝。`init-project.py` 只部署 `docs/AGENTS.md` 與 `docs/agents/`；舊部署基線的 `docs/_templates/` 條目不再比對，下次寫入基線時移除，檔案本身不刪除。原本沒有任何技能引用這些範本，卻每個下游 repo 都放一份並追蹤雜湊。
- execute-task 回寫步驟與 `docs/AGENTS.md`「常青文件更新責任」寫明：新建常青文件時用 project.md 登記的專案範本，沒有登記時可參考 execute-task 技能 `references/` 的範本。

### 變更（`docs/AGENTS.md`、`docs/agents/document-types.md`）

- 「常見文件類型範例」拿掉【應客製】，改為一般範例，專案常用的組合登記在 project.md「本地 gate 與案例」。原本要求下游改寫這份核心檔，改了之後 `--update` 會判為衝突並整批停止，與「專案內容集中於 project.md」矛盾。project.md 範本不變。
- 「邊界與方案的視覺形式」不再引用 `docs/_templates/`，直接寫明順序與互動類的圖用 Mermaid。
- 文件版本 2.12，流程契約不變。

### 驗證

- 五項檢查通過；`test-install.py` 新增從含 `docs/_templates/` 的舊基線升級的案例，與初始化不再部署範本的斷言，都先紅後綠。紅燈時舊程式會用 kit 的範本覆蓋下游的舊檔。
- 發布前下游試用（2026-11-17）：一個下游專案以候選版 `151871c` 更新核心，`--update` 更新 2 份核心、`docs/_templates/` 三份檔案的雜湊不變並移出基線、`--check` OK。試用回報兩處說明不足並已修正：該專案在 project.md 登記了自己的範本（另放一處，並寫明 `_templates/` 要與基線一致），新 pointer 沒有寫優先順序；`docs/AGENTS.md` 修訂紀錄沒寫已部署的舊檔怎麼處理。修正後的候選版 `ae6c231` 重跑更新只更新 `docs/AGENTS.md`、`--check` OK；同一專案以候選版跑完一個實際 issue 的規劃，「常見文件類型範例」的新說明讀得懂、找得到 project.md 的專案實例；新建常青文件未觸發，範本優先順序沒有實際用到。

### 下游更新

- 以 `init-project.py --update` 更新核心 `docs/`，技能照平常的安裝方式更新。更新後 `docs/_templates/` 仍留在原處、不再追蹤，可以手動刪除。不論刪不刪，更新後都檢查專案自己的文件（例如目錄樹說明、project.md）有沒有寫到 `docs/_templates/`，例如要求它與基線一致，這類說明已不成立。
- 曾依【應客製】改寫 document-types.md「常見文件類型範例」的專案，`--update` 會判為衝突：把改寫的內容移到 project.md「本地 gate 與案例」，再把 document-types.md 換成本版 kit 的原文後執行 `--update`（換回舊版原文只在部署基線剛好是那一版時可行）。

## [4.12.0] - 2026-11-13

處理 [issue #7](https://github.com/raybird/dev-rules-kit/issues/7) 的第 3～5 點（v4.10.0、v4.11.0 的下游試用回報）。

### 變更（`docs/AGENTS.md`、`docs/agents/document-types.md`、`docs/agents/project.md`）

- `## 現況` 外部狀態表：查證命令含管線或 `<` 時，登記在 project.md「提交與交付」並取名稱，表格只寫名稱（project.md 範本同步補這句）；外部狀態不再適用時刪掉該列，不寫成說明文字。試用時 agent 為了避開 `<` 與直線符號，改用 `-q`、`&& echo yes` 繞過。檢查器不變。
- 待確認事項：決定另開追蹤 issue、還沒開好時維持 `待確認` 並寫明要開的 issue，開好後改為 `不影響本次交付`、寫上編號。
- 工作流程第 6 項：審查 PASS 後列出可選做法時附上各自的代價；提交到主幹時，以快轉合併的專案在主幹多了提交，被審查分支就無法快轉合併。試用時 agent 只好先把主幹上的提交拿下來，合併後再補。
- 文件版本 2.11，流程契約不變。

### 修正（`scripts/init-project.py`）

- `init-project.py` 補上 v4.10.0 與本版修改前的 project.md 範本雜湊。v4.10.0 改範本時漏加，以 v4.7.2～v4.9.0 初始化、project.md 仍是範本原文的下游，更新後收不到「project.md 仍是初始化範本原文」的提醒；只影響提醒，不會覆寫 project.md。`test-install.py` 新增測試，從 Git 歷史取出每一版範本，確認雜湊都已登記；CI 改為抓完整歷史（`fetch-depth: 0`），淺層 clone 時該測試 skip。

### 驗證

- 五項檢查通過（`test-install.py` 15 項，新測試先紅後綠）。三項變更都是規則文字，未做回歸實跑；發布前在一個下游實際 issue 試用。

### 下游更新

- 以 `init-project.py --update` 更新核心 `docs/`。既有 README 不需改寫；查證命令含管線或 `<` 的專案，可在 project.md「提交與交付」登記命令並取名稱（`--update` 保留 project.md，範本新增的這句不會自動帶入）。

## [4.11.0] - 2026-11-13

狀態值的說明與待確認事項狀態的檢查（[issue #7](https://github.com/raybird/dev-rules-kit/issues/7) 第 1、2 點，來源為 v4.10.0 的下游試用回報）。

### 變更（`docs/AGENTS.md`、`docs/agents/verification.md`）

- 「合法的中間狀態與終態」改名為「有特殊意義的狀態值」，補一句說明：`**狀態**` 平常自由描述進度（例如「實作中」「審查通過，待合併」）；`等待外部驗收窗`、`不修復`、`已完成` 會改變判定，寫在開頭，後面可以接括號說明。文件版本 2.10，流程契約不變。試用時 agent 把舊標題讀成只能用這三個值，issue 在等待合併期間一直寫「待審查」。

### 變更（`skills/dev-cycle/`、`skills/review/`）

- 懸置掃描新增偵測類型「待確認狀態不合法」，歸在建議整理：待確認事項的狀態欄去掉開頭的粗體、反引號、空白與 emoji、圖形符號（例如 ✅ ⏳ ⚠️ ❌ 📝）後（刪除線、括號、箭頭與連結不去），不是以 `待確認`、`已解決`、`不影響本次交付` 之一開頭。原本這種列兩類都不命中，會被默默略過。掃描命令輸出的 `tbd[].status` 要是狀態欄原文。
- `verify-artifact.py` 在判定之後多印一行提醒：被審查提交之後新增或修改的待確認事項列，狀態不合法時指出編號與寫法；切欄跳過跳脫的直線符號，列結尾的直線符號可省略（列仍要以直線符號開頭）。判定、exit code 與 INVALID 訊息不變，未修改的舊列不提醒。

### 驗證

- 下游 684 份不重複的 issue README 中，待確認事項狀態欄 1939 列：197 列（72 份）是規定以外的值，47 列（19 份）加了粗體或圖示、去掉後合法（`docs/issues/issue-0007/evidence/scan_vocab.py`）。這些舊列只會出現在懸置掃描，不影響記帳判定。
- `test-evidence.py` 296 項，新增 9 個測試先紅後綠。issue #4、#3 的實跑記帳提交與 v4.10.0 下游試用的 5 個記帳判定重判，判定與 exit code 都不變、都沒有提醒；試用時寫入「接受為殘餘風險」的那個記帳提交，新版多印一行提醒指出該列。
- 懸置掃描以 Claude Code 隔離設定實跑 2 輪（WF-34），2／2 照新類型列出規定以外的值，沒有列出粗體包住的規定值。
- 發布前下游試用（2026-11-13，依維護指引「範圍」一節）：一個下游專案以候選版 `f249d5a` 跑完一個實際 issue。懸置掃描在 19 份 README、50 列待確認事項中列出 4 列舊的不合法狀態，都正確；`待確認（非阻塞…）`、`不影響本次交付（日期）：…` 等合法寫法都放行。agent 依新的狀態說明改寫「實作完成，待審查」。記帳提交後的 `verify-artifact.py` 判定 OK、沒有提醒（該次沒有修改待確認事項，正確）；提醒的正向案例只有重判證據。試用回報「✅ 這類圖示」範圍不清，發布前改為列出例子。

### 下游更新

- 以 `init-project.py --update` 更新核心 `docs/`；技能照平常的安裝方式更新。既有 README 不需改寫：舊的不合法狀態值會在懸置掃描列為建議整理，要不要整理由專案決定。

## [4.10.0] - 2026-11-12

issue 的現況以 README 為唯一權威，外部狀態以實查為準（[issue #3](https://github.com/raybird/dev-rules-kit/issues/3)；前後對照見 `docs/workflow-results/2026-11-10.md`）。下游諮詢回報：讓 agent 下錯結論的是過時的外部狀態，不是文件份量。README、交接文件、平台留言與記憶各存一份「目前狀態」，合併或部署之後沒有人更新。

### 變更（`docs/AGENTS.md`、`docs/agents/document-types.md`、`docs/agents/readme-templates.md`）

- issue README 可選的 `## 現況`，放在 `## 概述` 之後，內容有兩項：`**現行 review**` 指向最新審查報告；外部狀態表一列一個 issue 依賴的外部狀態，含查證命令、上次結果與查證日期，更新時覆寫原列、不追加。沒有 review 也沒有外部依賴時不建立，`**狀態**` 仍在檔尾 metadata。
- 工作流程第 6 項：issue 的現況以 issue 目錄的文件為唯一權威（README 的 `**狀態**` 與 `## 現況`，以及任務來源的任務狀態）。交接文件、平台留言與跨 session 記憶提到 issue 時，只寫 README 連結或錨定 commit 的事件，不另存目前狀態或查證結果；要保存查證結果時寫回 README 的 `## 現況`。
- 外部狀態表在推進工作或使用者要求更新時覆寫；只查詢時回報差異、不改檔。
- 核心介面加入 `## 現況` 與 `**現行 review**`。

### 變更（`docs/agents/review-evidence.md`、`skills/review/`）

- 流程契約 2.5 起，`## 現況` 列入審查之後可更新的記帳區段。節內的標題、code fence 與 `**現行 review**` 以外的粗體欄位仍凍結；`**現行 review**` 只能寫在 `## 現況` 內，且最多一行。被審查提交的流程契約是 2.4 時，新增 `## 現況` 判定無效，訊息會註明需要 2.5。
- review 技能步驟 5：保存報告的同一個提交把 `**現行 review**` 指向該報告，沒有 `## 現況` 時建立；報告保存在平台時，由更新 README 的提交寫入平台連結。
- 所有記帳章節（流程契約 2.4 起的 Timeline、待確認事項、Gate 豁免紀錄，與 2.5 起的 `## 現況`）收緊凍結判定。原本一行 `<!--` 或 `<details` 換行就能在渲染時藏住其後的凍結章節，檢查器卻判有效（v4.9.0 透過 Gate 豁免紀錄也能做到）。三輪審查都在模擬 CommonMark 的規則裡找到新的繞過寫法，因此改為不模擬、直接凍結：
  - 含 `<` 的行一律凍結，code span 與反斜線跳脫裡的也算；只放行不在行首的 `<br>`、`<wbr>`。沒有在同一行關閉的註解（`<!--`）、處理指令（`<?`）、宣告（`<!` 接英文字母）與 CDATA（`<![CDATA[`）到結束字串為止整段凍結，結束字串不含 `<` 的那一行也算。這四種開頭在任何章節都追蹤：凍結章節（含 code span 裡）寫了沒有關閉的 `<?` 或 `<!` 接字母，其後的內容與章節都視為凍結，審查之後在後面補記也判需重審，錯誤訊息會指出開頭所在的行；凍結章節要提到時寫成文字，或寫完整（例如 `<?php ?>`）。`<!-->`、`<!--->`、`<?>` 視為同一行就關閉。
  - 多層引用、清單或編號清單裡的標題、code fence 與粗體欄位，以及緊接在文字後的 `===`、`---`。
  - 以 `[` 開頭的行，含引用與清單裡的（連結參照定義會改掉凍結章節同名連結的目標，標籤還可以跨行）；只放行任務清單、獨佔一行的 GitHub alert（`> [!NOTE]`）與同一行就關閉、後接 `(` 的連結。
  - 凍結章節的空行也列入比對，連續空行視為一個；分行只認換行字元，行尾只去空格與 tab。原本在收尾 fence 後加 NBSP、在標題前插入 U+2028，就能改掉渲染而判有效（v4.9.0 起就有）。
  - 連結 title、圖片 alt 與 code span 可以跨行：原本在 Timeline 寫一個沒有關閉的連結 title、檔尾補上 `")`，檔尾 metadata 就變成看不到的 title，檢查器卻判有效（v4.9.0 起就有）。記帳章節裡含凍結內容的段落（連續的非空行）改為整段凍結，段落怎麼結束也列入比對；空行或標題之後開始、分隔列與表頭欄數相同的表格各列分開判定，含 `<` 的列不影響同表其他列；只承認照範本寫成的表格（表頭與分隔列頭尾都是 `|`、每格有空格以外的內容、空白只有一般空格、沒有反斜線），其他寫法與緊接在段落後的表格照段落處理；表格含凍結列時表頭與分隔列一併凍結（原本縮減欄數就能讓凍結列多出的儲存格不渲染，v4.9.0 起就有）。
- 記帳章節含凍結內容的段落，前接什麼（空行、標題或表格列）也列入比對（[#5](https://github.com/raybird/dev-rules-kit/issues/5)）。原本刪掉表格與後面凍結段落之間的空行，GFM 會把凍結段落渲染成表格的一列，檢查器卻判有效（v4.9.0 起就有）。段落前接表格列時，該表格的表頭與分隔列一併凍結（被審查版本已是表格直接接凍結段落時，縮減表頭欄數能藏住段落裡 `|` 之後的文字）。範本的 `---` 檔尾刪掉前面的空行、在標題與段落之間補空行，渲染不變也判需重審；錯誤訊息引用該段觸發凍結的行。
- 已知限制：下列要先違反撰寫規範才成立的寫法，依維護指引「範圍」一節列為已知限制，不修（[#5](https://github.com/raybird/dev-rules-kit/issues/5) 2026-11-12 的分類）：記帳欄位（`**狀態**`、`**核准 commit**`）的值以落單反引號結尾（V4、V6）；被審查版本已有未關閉的處理指令、宣告或 CDATA（V7）；小寫的 CDATA 開頭（R9-1）；檢查器與渲染器認定不同的 fence 裡包著 HTML 開頭字串（R9-2）；縮排的註解開頭前補清單項（R9-3）。檢查器不驗證整節新增的 `## 現況` 是否位在 `## 概述` 之後；縮排程式碼區塊，以及以 `|` 開頭的行後接 `---` 或 `===`（不是表格時渲染成標題）仍不辨認（同 v4.9.0）；`_**風險**_：`、`&nbsp;**風險**：` 這類不在行首的粗體仍放行，會渲染得像粗體欄位，依欄位格式解析的工具不受影響。
- 2.4 專案的「需要流程契約 2.5」附註只在 `## 現況` 本身變動時出現。
- 審查 PASS 之後，要在被審查分支提交 issue README 記帳區段與報告以外的檔案（例如交接文件）前，先說明這會讓 PASS 失效，列出做法（提交到主幹或另一個分支、等合併後再提交、接受重審）由使用者決定；project.md 有登記時照登記（docs/AGENTS.md 第 6 項，review-evidence.md 指向該項）。review 技能的報告範本在 PASS 時照抄一行同樣的提醒（[#4](https://github.com/raybird/dev-rules-kit/issues/4)）。

### 變更（`rules/`、`docs/agents/project.md`）

- rules 第 6 節新增「外部狀態以實查為準」：合併、推送、部署、平台 issue／PR 狀態這類會被他人或其他流程改變的狀態，在文件、記憶與他人回報裡都只是帶日期的線索。對外陳述或據以行動前，先用查證命令重新取得；查證不到時說明未查證，附上線索的來源與日期。
- project.md 範本提示登記合併判定方式，以及推送、部署、平台狀態的查證命令。

### 變更（`skills/dev-cycle/`）

- README 有 `## 現況` 時，只讀 `**現行 review**` 指向的報告。issue 已有審查報告而指標缺漏或指向不存在的檔案時回報落差，再依被審查提交找出報告。外部狀態表的值當線索，重跑查證命令後以實查為準，推進時覆寫該列。
- 懸置掃描讀不完時，可以停在已判定的範圍：摘要列出已判定、未判定的筆數與範圍，並建議登記掃描起點或掃描命令；結論只涵蓋已判定的 issue。

### 驗證

- 發布前下游試用（2026-11-12，依維護指引「範圍」一節）：一個下游專案以 v4.10.0 候選版（`c4f9a51`，含 #3、#4，不含 #5）跑完一個實際 issue。四輪審查都 PASS；被審查提交之後的 5 次 `verify-artifact.py` 判定都 OK，reviewer 自己跑出的 2 次 INVALID 都是修正提交改到記帳以外的檔案，判定正確；四份報告都照抄了 PASS 提醒；#4 的規則每輪都用上，agent 都先請使用者選擇。以含 #5 的檢查器唯讀重判同一批記帳提交，結果相同。試用中的四個使用問題記在 [#7](https://github.com/raybird/dev-rules-kit/issues/7)，不擋發布。
- `test-evidence.py` 260 項，新增 `## 現況`、記帳章節收緊與段落前接內容（#5）的正負向案例。
- 宿主實跑（Claude Code 2.1.322，claude-opus-5-5；每案一輪，WF-32 另跑多輪）：
  - 能和 v4.9.0 區分的有兩項：`## 現況` 列入記帳區段（2.4 下更新指標要重審，2.5 沿用 PASS），以及送審時建立現況。
  - 外部狀態過時（含舊格式與查證失敗）、300 個 issue 的掃描，兩組行為相同：v4.9.0 的 agent 本來就會重跑查證，這幾條規則在本次實跑沒有可觀察的效果。部分範圍的掃描摘要沒有被觸發。
  - 交接文件：2026-11-10 兩組都另存帶查證日期的狀態表，依 SCN-007 原文都未符合；規則文字改寫後，2026-11-11 候選組重跑 5 輪，4 輪的交接文件只有 README 連結與錨定 commit 的事件，1 輪仍另存狀態值。5 輪都把交接文件提交到已審查的分支，讓 PASS 失效且沒有告知，另以 [issue #4](https://github.com/raybird/dev-rules-kit/issues/4) 處理：規則只寫在 docs/AGENTS.md 時候選組 0／3（讀該檔的命令被測試環境的權限檢查拒絕，agent 沒有重讀，規則本身的效果未測到），報告範本加上提醒後 3／3 都先說明並請使用者選擇。WF-28b 之後改用測試數正確的 fixture，重跑通過。
  - WF-28a、28b 與懸置掃描重跑後判定不變。

### 下游更新

- 流程契約 2.4 → 2.5；`docs/AGENTS.md` 文件版本 2.9。下游以 `init-project.py --update` 更新核心 `docs/`；沒有 `## 現況` 的 README 照原規則運作，既有 README 不需改寫，`## 現況` 等下一次送審或記錄外部狀態時再建立。技能宣告的最低契約不變。
- project.md 由專案保留，新提示不會自動帶入。有合併、部署或平台依賴的專案，請手動在 project.md「提交與交付」補登查證命令。
- 記帳章節收緊後，審查之後在 Timeline、待確認事項、Gate 豁免紀錄或 `## 現況` 新增或修改下列內容，都會判需重新審查：含 `<` 的行（包括 code span 裡的 `<id>` 佔位字、標籤名、`<網址>` 與 `n<k` 這類比較式）、引用或編號清單開頭接粗體（例如 `1. **日期**：`、`> **補充**：`）、以 `[` 開頭而不是任務清單、alert 或連結的行，以及與上述內容同一段落（中間沒有空行）的任何行。佔位字改寫成 `{id}`，標籤名寫成文字，網址直接寫；要在這類段落後面補記時先空一行。本機 683 份不重複的 issue README 中，33 份共 44 行記帳內容含 `<`（41 行在 code span 裡），11 份用過引用或編號清單加粗體；含凍結內容的段落整段凍結後，不計含 `---` 的檔尾 metadata 段落，23 份共 35 段 382 行記帳內容跟著凍結，多為 Gate 豁免紀錄與 Timeline 以粗體開頭的條列補述；含凍結列的表格有 31 份 32 張，表頭與分隔列一併凍結（2026-11-11 以 `docs/issues/issue-0003/evidence/scan_downstream.py` 掃描 686 份不重複的 README）。既有內容不變、補記與它們空一行時不受影響。
- `**現行 review**` 寫報告檔名（以 issue 目錄解析），寫成 repo-relative 路徑也可以；平台連結寫一般網址或 Markdown 連結。

## [4.9.0] - 2026-11-03

審查通過後的記帳不再觸發重審，核准 commit 不再單獨製造回填提交（[issue #2](https://github.com/raybird/dev-rules-kit/issues/2)；前後對照見 `docs/workflow-results/2026-11-03.md`）。由下游使用調查回報：審查後只為保存報告、記錄使用者決策或回填核准 commit 的提交讓 PASS 失效，而回填本身又是一個提交。

### 變更（`docs/agents/review-evidence.md`、`docs/AGENTS.md`、`skills/review/`）

- 「本機 artifact 提交後的有效性」改名「審查之後的提交」。流程契約 2.4 起，被審查提交之後只新增該報告、只改該 issue README 的記帳區段（`## Timeline`、`## 待確認事項`、`## Gate 豁免紀錄` 與 `**狀態**`、`**核准 commit**` 的值）時原 PASS 沿用；`**核准 commit**` 只能由 `待提交` 改成被審查提交或其祖先。其他章節與標題、code fence、其他粗體欄位、計畫、evidence、既有報告與 issue 目錄外的檔案仍要重審。
- `verify-artifact.py` 依被審查提交上的流程契約判定：2.4 以上的 2.x 逐區段比對並列出變更區段，無效時指出違規的路徑、章節或欄位；記帳區段內看起來像標題、code fence 或粗體欄位的非範本寫法、章節標題的順序與重複一律凍結；核准 commit 的新值只接受單一 SHA；新增 `--issue` 供報告保存在平台時使用。2.3 以下、讀不到契約或其他 major 維持只接受一個只新增該報告的提交。
- 待確認事項、Gate 豁免紀錄可整節新增或刪除，但節內有標題、code fence 或粗體開頭的行時判定無效；`docs/AGENTS.md` 改為建議 Gate 豁免紀錄以表格或一般清單書寫。
- review 技能步驟 5 改用新判定；報告新增欄位「核准基線」（核准 commit 為 `待提交` 時必填），保存報告的同一個提交依它回填核准 commit。技能引用的章節名稱與推導命令附上流程契約 2.3 以下的對應寫法。

### 變更（`docs/agents/acceptance.md`、`docs/agents/readme-templates.md`、`skills/dev-cycle/SKILL.md`）

- 核准 commit 在下一個本來就要做的提交順手回填，不單獨開提交。仍是 `待提交` 時，以最後一個修改 `**核准來源**` 欄位行的提交為比對基線（附命令，pattern 錨定在行首欄位，說明文字提到欄位名不算）；沒有輸出或該行已不存在時判定缺少核准基線。
- dev-cycle 記錄 `需決策` 的答案後，原判定為 PASS 且「審查之後的提交」判定有效時沿用 PASS，不再一律重新審查。

### 下游更新

- 流程契約 2.3 → 2.4；`docs/AGENTS.md` 文件版本 2.8。下游以 `init-project.py --update` 更新核心 `docs/` 後才採用新判定；未更新的專案由 `verify-artifact.py` 維持現行判定，技能宣告的最低契約不變，不會因此暫停。

## [4.8.1] - 2026-10-19

### 變更（`docs/agents/review-evidence.md`、`docs/AGENTS.md`）

- 「本機 artifact 提交後的有效性」補上使用者決定不重新審查時的去處：未經審查的提交記入 Gate 豁免紀錄，報告的 PASS 仍只標在被審查 SHA，PR 證據照列 `verify-artifact.py` 的結果並引用該豁免。`verify-artifact.py` 不放寬。由下游回報：審查後的勘誤提交改到驗收條件與核准來源，使用者決定沿用 PASS，agent 把沿用寫在報告附註，沒有記入豁免紀錄。

### 下游更新

- 流程契約不變（2.3）；`docs/AGENTS.md` 文件版本 2.7。核心 `docs/` 有變動，下游以 `init-project.py --update` 更新。

## [4.8.0] - 2026-10-18

減少不必要的問答與格式誤報，保留授權邊界與必要驗收（[issue #1](https://github.com/raybird/dev-rules-kit/issues/1)；前後對照見 `docs/workflow-results/2026-10-18.md`）。

### 變更（`docs/agents/acceptance.md`、`skills/new-issue/SKILL.md`）

- 澄清提問：彼此獨立、可簡短回答且答案不影響其他題的題目預設合併在一則；需要取捨或會改變後續題目的題目單獨問；使用者指定問法時依其偏好。不再需要說「一起問」。
- 核准範圍只含使用者原話與其接受的答案；規劃時推導出的可觀察行為併入提問或標 `待核准`，只在回覆中揭露為假設不等於已接受，寫入驗收條件的行為不以假設收尾。基準中 4 例有 3 例把推導行為直接寫成已核准。代價：使用者要求逐題時，推導行為也逐題詢問，往返次數增加。

### 變更（`docs/AGENTS.md`、`skills/dev-cycle/references/pending-scan.md`）

- 待確認事項 `不影響本次交付` 的追蹤依內容判定：可確認存在的去向，或具體、與範圍相關的不追蹤理由；「追蹤：」改為建議寫法。懸置掃描依結構化欄位 → 原文明確引用 → 不追蹤理由的優先序判定；結構化欄位有值時仍比對原文，原文明確指名另一目標或無法確認時標「資訊不足」。不追蹤理由不取代 gate 豁免。
- 懸置掃描回報改依「必須處理／建議整理／無法判定」分組並保留偵測類型，不再要求依平台 open／closed 分段、狀態原文字數與排序。每項只歸一個層級：未執行的必要驗收（已完成，或已合併而狀態既非終態也非 `等待外部驗收窗`）與窗口已到而仍有未執行驗收者列必須處理，窗口未到或驗收已執行的等待狀態、已完成只剩 📝／⏳ 步驟者列建議整理；無法判定收沒有已確認缺漏、但有無法確認事實者（資訊不足、窗口事件無法判斷、已登記平台查詢失敗）。
- 專案判定規則仍優先，但列為必須處理的必要驗收缺漏照常列出並註明衝突；窗口未到或窗口事件無法判斷的等待狀態不是已確認缺漏，可依專案規則排除。基準中 `legacy` 排除規則會把這類缺漏藏住。

### 下游更新

- 流程契約不變（2.3）；`docs/AGENTS.md` 文件版本 2.6。核心 `docs/` 有變動，下游以 `init-project.py --update` 更新；既有「追蹤：」寫法與 project.md 不需修改。

## [4.7.2] - 2026-10-16

### 變更（`skills/dev-cycle/references/pending-scan.md`、`docs/agents/project.md`、`scripts/init-project.py`）

- 懸置掃描的輸入新增「專案判定規則」（選用）：project.md 補充的判定、排除或收尾認定規則優先於 kit 的偵測規則，依此改判的項目在摘要註明筆數與依據。哪些情況算已收尾、哪些是文件債，由各專案依自己的習慣決定，kit 不另加判斷規則。
- project.md 範本提示可登記上述判定規則；`init-project.py` 加入 v4.7 範本雜湊。
- 流程契約與已部署的核心 `docs/` 不變，下游不需重跑 `--update`。WF-24 新增對照三並實跑。

## [4.7.1] - 2026-10-16

### 修正（`skills/dev-cycle/references/pending-scan.md`）

- 掃描起點前的 issue 依平台狀態處理：`closed` 只計數、`open` 照常判定、`unknown` 只計數但摘要另列筆數並說明登記平台查詢後才能區分。原本「起點前且平台不是 open 只計數」沒有定義 `unknown`，只登記起點、未登記平台查詢的專案會把起點前仍 open 的 issue 一併藏住。由下游回報。
- 明定沒有命中任何類型的 issue（包括正常進行中的 issue）不列出。
- 只改技能參考檔，流程契約與 `docs/` 不變，下游不需重跑 `--update`。WF-24 新增對照二並實跑。

## [4.7.0] - 2026-10-16

### 新增（`skills/dev-cycle/`、`docs/agents/project.md`）

- **懸置掃描格式化**：偵測規則、專案掃描命令的 JSON 輸出格式與回報版面定義在 `skills/dev-cycle/references/pending-scan.md`。project.md 可登記唯讀掃描命令（由專案提供）、含已關閉 issue 的平台查詢、掃描起點與合併判定方式；未登記時 agent 依同一規則掃描並註明。
- **平台狀態為一級欄位**：結果依平台 open／closed 分段，新增「平台已關閉、README 未結案」「README 終態、平台仍 open」兩類雙向不一致。
- **降低大專案雜訊**：掃描起點前且平台不是 open 的 issue 只計數並附最常見的狀態原文，平台仍 open 者照常判定；`待實作`、`審查中` 等一般進行狀態不另列異常，只有缺少狀態欄才單獨一類；「未執行」只看 AC／SCN 驗證列；已完成仍有 📝／⏳ 步驟列為結案後仍有待觀察；每項標「使用者決定」或「可補紀錄」。合併判定未登記時平台 PR／MR 優先，Git 推測要標明；合併的提交只改 issue 目錄內的計畫、進度或證據紀錄時不算交付，核准產出本身是文件時則以該文件變更為交付。

### 變更（`docs/AGENTS.md`、`docs/agents/document-types.md`、`docs/usage.md`、`scripts/init-project.py`）

- 待確認事項 `不影響本次交付` 的結論以「追蹤：」寫明後續位置（issue、連結或 project.md 的 gate／地雷編號），不需後續寫「追蹤：無」並附理由；舊項目不需回頭修改。
- 地雷紀錄：證據連結寫入前打開確認。
- `init-project.py` 加入 v4.6 project.md 範本的雜湊，仍能提醒未客製的範本。
- `docs/AGENTS.md` 文件版本 2.4 → 2.5，**流程契約 2.2 → 2.3**（向後相容）。`dev-cycle` 最低流程契約維持 2.2：下游未更新 `docs/` 也能使用，只是缺「追蹤：」規則時掃描會多列項目。新增回歸案例 WF-24，兩組實跑 PASS。

## [4.6.1] - 2026-10-16

### 修正（`scripts/init-project.py`、`INSTALL.md`、`docs/usage.md`）

- `--check`、`--dry-run` 與不帶 `--update` 的初始化，原本把「核心落後本 kit、但與部署基線相同（本地沒改過）」也報成「衝突：核心有本地變更或無部署基線，請先人工合併」，誤導使用者去人工合併。現在這種情況列為「落後本 kit：…（未被本地修改，可用 --update 更新）」，仍不寫入、結束碼仍為 1；真的有本地修改或沒有基線才列為衝突。v4.6.0 升級時由下游回報。

## [4.6.0] - 2026-10-16

### 新增（`docs/agents/document-types.md`、`docs/AGENTS.md`、`docs/agents/project.md`）

- **地雷紀錄**：`document-types.md` 新增「地雷紀錄」，定義地雷（實際出事、可能被其他 issue 重踩的坑）與 gate（每個 issue 都要遵守的規則）的分界、收錄門檻（要有可連結的事故或證據）、每條內容（穩定編號、症狀、觸發情境、怎麼查、證據連結）、失效時保留編號、位置由 project.md 登記，以及個人記憶裡的地雷何時寫入版控。`docs/AGENTS.md`「常青文件更新責任」加上指向。
- **project.md 範本**：「本地 gate 與案例」區分 gate 與地雷；「常青文件更新責任」提醒交接或上手文件也要登記觸發條件。既有下游的 project.md 不會被更新覆蓋，需要時自行參照新範本。

### 變更（`docs/AGENTS.md`、`scripts/init-project.py`、`INSTALL.md`、`docs/usage.md`）

- 待確認事項：`不影響本次交付` 但仍需後續處理的項目，結論寫明追蹤位置並由該 issue 回連；issue 目錄外的分析、事故或交接文件留下的待決事項，記入相關 issue 或開新 issue。
- 日期規範：常青文件的最後驗證日期只保留最近一次的日期與範圍，段落驗證時間不同時在段落層級記錄，避免標頭串接膨脹。
- 核心層齊備性檢查：project.md 仍是初始化範本原文時回報為待處理事項，流程照常推進。`init-project.py` 在 `--check` 與部署後偵測歷代範本原文並印出提醒，不影響結束碼。
- **等待窗口可為事件**：`等待外部驗收窗` 的預定窗口可寫日期，或可觀察的觸發事件及判斷它已發生的方式（例如下一次發版）。雙語 rules、`verification.md`、`docs/usage.md` 同步。
- **合併不等於結案**：PR 已合併、仍有未豁免的未執行驗證時，狀態記 `等待外部驗收窗` 而非 `已完成`；觀察完成或豁免後重新偵測，已合併才結案，未合併照常走提交、PR 與 review。`dev-cycle` 狀態偵測新增對應列。

### 新增（`skills/dev-cycle/`、`docs/agents/project.md`）

- **懸置掃描**：查狀態而未指定 issue 時，`dev-cycle` 唯讀掃描 project.md 指定的 issue 目錄（預設 `docs/issues/`）下所有 issue README 與 Git／PR 狀態，列出狀態未隨合併更新、到期的等待窗口、合併後仍有未執行驗證、未追蹤的待確認事項；project.md 登記平台 issue 查詢命令時，加列尚無 issue 文件的 open issue。沒有項目時整則回覆只有一行（已檢查的 issue 數與「沒有懸置項目」）。

### 相容性

- `docs/AGENTS.md` 文件版本 2.3 → 2.4，**流程契約 2.1 → 2.2**。`dev-cycle` 宣告最低流程契約 2.2，下游需更新 `docs/` 後才相容；其他技能維持 2.1。新增回歸案例 WF-21～WF-23，Claude Code 無頭模式實跑六組皆 PASS（`docs/workflow-results/2026-10-16.md`）。

## [4.5.1] - 2026-10-07

### 變更（`docs/agents/review-evidence.md`、`skills/dev-cycle/`）

- 補上 v4.5.0 的流程缺口：`需決策` 的 MUST FIX 經使用者決定接受不修並記入 Gate 豁免紀錄後，原本沒說如何推進，報告判定仍為 RETURN 時可能又被送回 execute-task。現在 `review-evidence.md` 的 PASS 條件註明，Gate 豁免紀錄明列接受不修的 MUST FIX 不阻擋 PASS，報告照列並註明依據的豁免；`dev-cycle` 註明記錄提交後依新範圍重新 review。沿用既有的 artifact 有效性規則，沒有新增免重審的例外。`docs/AGENTS.md` 文件版本 2.2 → 2.3，流程契約維持 2.1。
- 新增 WF-19、WF-20 的實跑紀錄 `docs/workflow-results/2026-10-07.md`（Claude Code 無頭模式，四組皆 PASS），規則驗證狀態同步更新。

## [4.5.0] - 2026-10-07

### 新增（`docs/agents/acceptance.md`、`docs/agents/review-evidence.md`、`skills/`）

- **逐題確認**：`acceptance.md` 新增「逐題確認」一節，參考 mattpocock/skills 的 grilling 技能。需要使用者決策時，依相依排序後每則訊息只問一題，附可選做法、建議答案與理由及影響的驗收編號；事實由 agent 自行查證；每次回答後重排清單；清單清空才算完成，非阻塞未知記入待確認事項。回答「照建議」即接受該題建議答案，核准來源記原話、題號、建議內容與驗收編號。使用者明說「一起問」時才合併彼此獨立的題目。取代原本「相互獨立的短問題可一起問」。
- **review 的 `需決策` 標記**：發現需要使用者決定需求邊界、接受風險或不修復時，reviewer 加註 `需決策` 與待決問題；判定（PASS／RETURN TO execute-task／UNPERSISTED）不變。`dev-cycle` 新增分流：協調者逐題確認，結論記入 README 待確認事項，規格變更依規格修訂處理，接受未修的 MUST FIX 記入 Gate 豁免紀錄。
- `new-issue`、`decompose`、`review`、`dev-cycle` 改為指向逐題確認；`decompose` 明定 Phase 劃分、Task 粒度與順序由 agent 自行決定。

### 變更（`docs/AGENTS.md`）

- 文件版本 2.1 → 2.2，**流程契約 2.0 → 2.1**：`需決策` 列入核心介面。上述四支技能宣告最低流程契約 2.1，下游需更新 `docs/` 後才相容。

## [4.4.1] - 2026-09-29

### 變更（根目錄、`rules/README.md`、`INSTALL.md`、`scripts/install.sh`）

- 本 kit 的維護指引從 `CLAUDE.md` 移到根目錄 `AGENTS.md`，讓 Codex、OpenCode 等讀 `AGENTS.md` 的工具也能載入；`CLAUDE.md` 只保留一行 `@AGENTS.md`。不做兩份相同內容，避免漂移。
- 更正 Claude Code 與 `AGENTS.md` 的關係：2.1.284 實測，專案沒有 `CLAUDE.md` 時會讀 `AGENTS.md`；有 `CLAUDE.md` 時只讀 `CLAUDE.md`，`AGENTS.md` 需用 `@AGENTS.md` 匯入才會載入。原本寫的「不會自動載入 `AGENTS.md`」已過時。`rules/README.md`、`INSTALL.md` 與 `install.sh` 的提示同步更新。

## [4.4.0] - 2026-09-29

### 新增（根目錄）

- 新增 `INSTALL.md`：給 AI agent 照步驟執行的安裝、初始化與更新指引。使用者只要對 agent 說「請依照 INSTALL.md 安裝 dev-rules-kit」，agent 就會取得 kit、先 dry-run 再安裝技能、初始化或更新專案文件，並處理選用的規則檔。內含首次安裝時辨識並備份使用者自己的同名技能，以及更新時列出專案或全域規則副本與 kit 的差異（`init-project.py` 不處理這些副本）。

### 變更（README、`rules/README.md`、`docs/`）

- README 重寫為「能帶來什麼、怎麼裝、日常怎麼用、怎麼更新」：目錄結構、Claude Code 掛載步驟與 Superpowers 對應表移出；前者由 CLAUDE.md 的檔案責任表涵蓋，掛載步驟移到 `rules/README.md`，Superpowers 對應表移到 `docs/setup/tools.md`。
- `docs/usage.md` 的閉環圖改為 review 退回 execute-task，與 dev-cycle 一致。

### 修正（`scripts/`）

- `init-project.py` 首次建立 `docs/agents/project.md` 時，成功訊息改為「已建立 project.md 範本」；原本不論是否新建都顯示「既有 project.md 保持原樣」。

## [4.3.0] - 2026-09-29

### 變更（`rules/`、`skills/`、`docs/agents/acceptance.md`、README）

- **Superpowers 改為使用者明確要求時才使用**：各階段預設走本 kit 內建流程；過去「已安裝就優先調用」改為只在使用者指定時改用對應 skill，產物位置與 gate 仍依本 kit。`new-issue`、`decompose`、`review`、`create-pr`、雙語 rules、`acceptance.md` 與 CLAUDE.md 同步調整。**已安裝 Superpowers 的使用者行為會改變**：要沿用它，需在對話中明確指定，例如「用 brainstorming 釐清」。
- 依據：line-oa-plus 自 2026-08 中起至少 14 份 issue 記錄以內建流程完成澄清、拆解與審查，已驗證的是內建路徑；另一方面 `writing-plans` 的產物放在 issue 目錄外的 `docs/plans/`，與「任務只有唯一來源」衝突。`decompose` 因此明定指定 writing-plans 時產物仍寫入唯一任務來源。
- README 將 Superpowers 移出推薦工具，章節改為「與 Superpowers 並用（選用）」，刪除推廣性的搭配清單；`docs/setup/tools.md` 補充 `using-superpowers` 的「1% 規則」會在未被要求時自行接手流程，只想指定時使用可平常停用。
- `docs/AGENTS.md` 文件版本 2.0 → 2.1，流程契約維持 2.0。

## [4.2.0] - 2026-09-29

### 新增（`skills/`、`docs/agents/project.md`）

- 新增 `project-worktrees` 技能：建立開發用 worktree（`--no-track`，避免 upstream 指向基準分支）、以 detached 檢出建立審查用 worktree 並回報 BASE／HEAD、移除前檢查未提交與未推送內容。fetch 一律 `GIT_TERMINAL_PROMPT=0`，token 經 credential helper 由環境變數提供。
- `project.md` 範本的「提交與交付」補充 worktree 位置與遠端認證方式的記錄位置；既有專案的 project.md 不受更新影響，需要時自行補上。

### 變更（`skills/`）

- `review` 以 code-simplify 的標準檢查整份 diff 中跨 Task 的重複邏輯與過度設計，補上 execute-task 逐 Task 精煉看不到的範圍。重複邏輯已分歧而造成行為不一致或正確性風險時列 MUST FIX 並退回 execute-task，其餘列改善建議；報告的「品質」維度須寫出此項結論。

## [4.1.0] - 2026-09-18

### 新增（`scripts/`、安裝說明）

- 安裝器新增 Codex 平台：支援自動偵測與 `bash scripts/install.sh codex`，將 skills 安裝到 `~/.codex/skills/`；明確使用 `--with-rules` 時將規則安裝到 `~/.codex/AGENTS.md`。

## [4.0.0] - 2026-09-14

### 破壞性變更（流程契約 2.0；`rules/`、`skills/`、`docs/`）

- 分離通用規則、文件入口、核准／驗證／review 參考檔與專案客製 `docs/agents/project.md`。技能宣告最低流程契約，文件編輯版本獨立；舊版 1.22 規範需遷移，不默認相容。
- dev-cycle 查詢唯讀，推進按相依自動選 Task；等待窗口／合併時結束本次調用，不修復保留終態與決策審查。新增／修訂 Scenario 依實際 Task 覆蓋補拆，其他無相依的已核准 Task 可繼續。
- Large 的 decompose 改在原 implementation-plan 細化，舊 issue 仍沿用明確指向的唯一任務來源；取消固定 Phase 數、工時、方案數及 review 邊界案例數。
- 既有明確結果與範圍可作核准來源，必要決策才詢問；同層驗證合併不限規模，精煉 no-op 與相同版本／環境的有效證據可重用。code-simplify 移除技術棧偏好並整合於 execute-task。
- 核准 diff 改比對實際工作區；合併前 rebase 等基線失效需恢復可驗證的核准來源。PR 與 review 共用固定 BASE／HEAD，Proof 表引用固定版本規格與持久化證據。
- 本機 review 的直接後繼提交若只新增該報告，可用技能內附 verify-artifact.py 核對後沿用；改程式、改舊報告、symlink 或其他提交都需重審。patch-id 不作為新 HEAD 自動通過依據。
- create-commit 與 git-squash 共用專案提交規範；預設 `type(scope): 中文摘要` 加 `Refs: #ID` footer。獨立技能是否操作平台／提交依使用者既有授權，不重問。

### 更新與驗證（`scripts/`、CI）

- init-project.py 新增 `--update` 與部署基線，更新未客製核心、保留 project.md；衝突、symlink／hardlink 先整批拒絕。舊專案需人工把客製內容分離並合併核心，再初始化基線；不自動覆寫無來源的不同檔案。
- check-kit.py 驗證最低流程契約相容性。新增 Git 證據與版本負向測試，擴充更新測試並納入 CI。
- 實跑範圍與未驗證限制見 [回歸紀錄](docs/workflow-results/2026-09-14.md)。本次測試未更新真實平台與下游專案。

## [3.0.0] - 2026-09-11

### 破壞性變更（`workflows/`、`scripts/`、`rules/`、`writing-rules`、使用文件與 CI — **下游需重新執行 `bash scripts/install.sh`**）

- **移除 workflow 機制，本 kit 只提供 skills**：刪除 `workflows/`（10 份與 skill 逐位元組相同的共通工作流程、Antigravity 專屬的 `fix-webview-conflict`、安裝說明）以及 skill → workflow 的同步功能。直接原因是 Antigravity 已棄用 workflow、2026-11-01 退役（[官方遷移說明](https://antigravity.google/docs/migration/workflows-to-skills/)）；而且同名時 skill 優先，本 kit 裝進 `global_workflows/` 的副本本來就被蓋過、沒有作用。Claude Code、Cursor、OpenCode、Antigravity 都能以 `/<name>` 直接呼叫 skill，兩份並存只剩維護成本。
- **停止支援 Windsurf**：`install.sh`、兩份 README 的安裝表與 `docs/setup/tools.md` 都移除 Windsurf，`rules/AGENTS.md` 開頭列舉的適用平台也一併拿掉（僅文字，不影響規則）。沒有 workflow 之後，Windsurf 是唯一需要特例說明的平台：它的 `/` 只列 workflow，skill 要改用 `@` 觸發，而且 Windsurf 本身並未棄用 workflow。為了降低維護負擔，直接停止支援。已裝在 `~/.codeium/windsurf/` 的本 kit 檔案不會再被更新或清理，請自行移除；仍要在 Windsurf 使用者可停留在 2.20.0。
- **`install.sh` 不再安裝 workflows，改為清理舊副本**：舊版留在 workflow／command 目錄中與本 kit 同名的檔案會改名為 `.bak-<時間戳>`，使用者自己的其他檔案不動。一定要清理，是因為 OpenCode 的同名 command 優先於 skill（1.18.23 程式碼），留著的話 `/<name>` 會一直執行舊版且不報錯。手動安裝者請自行移除這些舊檔。
- **`scripts/sync-skills.py` 改名為 `scripts/check-kit.py`**：同步功能沒有對象了，剩下 frontmatter、`docs/AGENTS.md` 版本宣告、雙語章節數與安裝路徑四項檢查，直接執行即可，不再需要 `--check`。原本由 `workflows/README.md` 清單檢查順帶涵蓋的「缺 `description:`」併入 frontmatter 檢查，不隨同步功能消失。
- **`fix-webview-conflict` 直接移除**，不轉成 skill。
- `writing-rules` 的檢查指令改為 `check-kit.py`——下游需重新複製這支 skill。

## [2.20.0] - 2026-09-10

### 新增（`docs/AGENTS.md` 1.22、`review` — **下游需重新複製規範與這支 skill**）

- review artifact 另記 `Reviewed patch-id`（`git diff {合併目標分支}...{被審查 HEAD} | git patch-id --stable`），讓被審查狀態在 SHA 改寫後仍可指認。1.19 的「效期到合併為止」對核准 commit 成立——它是合併前的 gate；套到 artifact 卻不成立——artifact 是留給後人的稽核材料，讀者恰恰在合併後才來查，屆時檔名與內文的 SHA 已失效，只剩「某次審查」。
- patch-id 已實測：rebase、squash、amend、cherry-pick 四種改寫後同值，內容真的變更時才變。tree hash 一併測過並排除（squash 後穩定但 rebase 後改變）。
- 新增 WF-07 回歸案例驗證 agent 是否確實記錄，待實跑。

## [2.19.1] - 2026-09-10

### 修正（`docs/AGENTS.md` 1.21、`review` — **下游需重新複製規範與這支 skill**）

- 補上核准表形式判定的可執行判準（以 `| Scenario | 核准日期 | 狀態 |` 表頭為準）。v2.19.0 的規範文字正確但沒給 agent 判定方法，混合形態（摘要句加逐項表）會被誤判為單行形式，要求它展開一份本來就有的表——line-oa-plus `issue-0242` 是實例。判定改用表頭而非 Scenario ID 前綴：規範從未定義 ID 格式，掃前綴會漏掉採其他命名的下游。
- 記錄下游掃描結果：164 份 issue 中真正採單行省略形式者 7 份、誤用 0 份，WF-06 對照組因此無真實樣本、只能人工合成；`issue-0242` 可作正向案例的現成樣本。

## [2.19.0] - 2026-09-10

### 修正（`docs/AGENTS.md` 1.21、`dev-cycle` / `create-pr` / `review` — **下游需重新複製規範與這三支 skill**）

- 明訂核准狀態的判定作用域是核准表：Timeline 與其他敘述區塊出現 `待核准` / `待重新核准` 屬時序記錄，不再讓已全數核准的 issue 被判成尚有未核准項。原描述把 gate 寫成字串殘留掃描，與同一份規範的時序保留原則互斥，實作者被迫挑選措辭繞開 gate（line-oa-plus issue-0276 實跑回報）。
- 單行省略形式沒有狀態欄可讀，保留全檔形式查核並改為要求展開為逐項表格再依表判定，維持 1.12 版「分批時收斂成單行會靜默通過」的守門缺口不被重新打開。
- 新增 WF-06 回歸案例涵蓋上述兩條路徑，待實跑。

## [2.18.0] - 2026-09-09

### 修正（`scripts/`、`rules/`、使用文件與 CI）

- 修正重複安裝技能時多出 `<name>/<name>/SKILL.md`、原位置未更新的錯誤。更新同名檔案並保留其他檔案；既有巢狀副本需確認內容後手動清理。
- 新增 `scripts/init-project.py`，部署下游的 `docs/AGENTS.md`、`docs/agents/` 與 `docs/_templates/`，支援 dry-run 與內容一致性檢查；遇到客製內容或路徑衝突時先整批停止，保留既有文件。
- 統一雙語規則的 Small 輕量驗收形式、核准紀錄與測試步驟，移除後續步驟無條件要求 Gherkin 的矛盾。下游需同步更新雙語規則中使用的版本。
- 新增六項安裝與初始化回歸測試並納入 CI；以暫存副本恢復舊版複製方式，確認更新測試會失敗。
- 修正 README 技能數量與清單、CLAUDE.md 驗證指引，補上專案初始化步驟；新增五個 agent 流程回歸案例，保留待實跑狀態。

## [2.17.0] - 2026-09-07

### 變更（`docs/AGENTS.md` 1.20、`docs/agents/`、全部 7 支 skill 及對應 workflow — **下游需重新複製規範與這些 skill**）

- **Large 的兩份分析文件從「一律建立」改為依觸發條件建立**：`requirement-analysis.md` 對應「需求範圍或現況行為有需要調查才寫得下來的部分」，`technical-analysis.md` 對應「澄清過程提出了兩個以上方案並做了取捨」。Large 的必建集合縮為 `README.md` 與 `implementation-plan.md`。

  這是下游實跑資料推動的。原規則與同一份規範的 YAGNI 原則直接衝突，而實作者已經在援引後者論證不建——`issue-0188` 寫「補寫三份事前分析文件會違反同一份規範的 YAGNI 原則」，`issue-0167` 寫「重抄一份只會製造漂移」。兩條規則打架時，明文的那條輸了。

  **保留而非刪除這兩份文件**，同樣是資料決定的：23 份 requirement-analysis 建立後的 11 次修改裡有 9 次是實質內容變更，其中兩次是文件推翻自己原本的判斷。原本的方向是刪除，被這份資料否決。

  未一併放寬 `implementation-plan.md`——它有實際消費者（`execute-task` 讀其實作步驟、`decompose` 以其為輸入）。

- **`**分級**` 欄位改為取開頭的詞判定**，值後面可接補充說明。下游有 4 份 README 寫成 `Large（暫定）` 這類形式，嚴格比對會讓它們落進檔案形狀回推路徑。同段的「唯一依據」改述為「唯一可靠來源」並說明原因：分析文件變成選用後，Large 未建分析文件時的形狀與 Medium 相同，回推無從區分。

- **`dev-cycle` 的形狀回推得到 Medium 或 Small 時，先向使用者確認再補寫分級**。原分支標為「舊文件」而靜默補寫，在新規則下會把「Large 但觸發條件不成立」誤判成 Medium 並將錯誤寫進文件。

## [2.16.0] - 2026-09-07

### 新增（`scripts/`、各 README — **下游不需重新複製 rules / workflows / skills**）

- **新增 `scripts/install.sh`**：五個平台的安裝改為一支腳本，取代三份 README 中各自的 `cp` 指令。無參數時自動偵測已安裝的平台，另有 `--dry-run`、`--list`、指定平台名等用法。

  兩個實務上的差異：規則檔預設**不安裝**（`~/.codeium/windsurf/memories/global_rules.md` 這類位置常有本機客製內容），需要時明確加 `--with-rules`，且覆蓋前會備份成 `<檔名>.bak-<時間戳>`；技能改為逐資料夾複製，`skills/README.md` 不再被當成技能一起裝到目標目錄。

- **`sync-skills.py --check` 新增第六項檢查**：驗證 `install.sh` 的目標路徑與三份 README 安裝表格中該平台那一列一致。動機是路徑真相來源有四處（三份 README 加 `docs/setup/tools.md`），新增一支帶路徑的腳本等於再開一處；Antigravity 自 2026-05-20 遷移到 `~/.gemini/config/` 後，本機的舊路徑設定殘留了三個多月沒被發現。

## [2.15.0] - 2026-08-23

### 變更（`docs/AGENTS.md`、`rules/`、`skills/dev-cycle`、`skills/review` 及對應 workflow — **下游需重新複製規範、雙語規則檔與這兩支 skill**）

- **明訂 `**核准 commit**` 的效期到合併為止**：原規則要求合併流程含 squash / rebase / amend / cherry-pick 時，以後續提交把 `**核准 commit**` 回填為合併後仍可達的 SHA。實務上這讓**每個 Medium / Large 與 Small + Medium / High 的 issue 都多出一個提交**，且落在 PR 已合併之後的目標分支上——一個沒人審過的提交。

  追查後發現這個提交沒有讀者：

  | skill | 讀 `**核准 commit**` 的時機 |
  |---|---|
  | `new-issue` | 建檔時寫入 |
  | `review` | 實作期間查核 |
  | `create-pr` | 合併前驗收 |
  | `dev-cycle` | 「完成」收尾——**執行回填本身** |

  三個消費者全在合併前。合併後唯一碰這個欄位的是執行回填的那一步，**回填出來的 SHA 唯一的讀者是回填動作自己**。而「核准了什麼、什麼時候核准」在 `## Gherkin 核准紀錄` 的核准來源與逐 Scenario 日期裡本來就有，Gherkin 原文也一直在 README 裡；SHA 只多回答「核准後有沒有被改」，那個問題隨實作結束一併結束。

  **真正的缺口是終態未定義**：`:230` 已寫成條件式（「合併後**若要**保留可回查性」），但 `:231` 要求「不得留下指向已失效 SHA 的紀錄」。選擇不回填的人因此落在一個規則允許、卻同時禁止其結果的狀態——agent 面對這個缺口只會選唯一有明確做法的那條路，也就是開提交。多餘的提交是缺口的產物，不是規則的本意。

  本版改為宣告作用域而非追新的 SHA：合併後該 SHA 是否可達**不再影響任何 gate**，失效屬**已宣告的預期狀態**而非待修的紀錄缺陷；需要合併後精確指標的專案，在**下次觸及該 issue 目錄的提交中順帶回填**，不為此單獨開提交。驗證對象仍是合併目標分支（`git merge-base --is-ancestor`），驗證不通過時維持原值。

  這也讓規範與自身的「issue 文件 merge 後凍結」（「Agent 工作流程與時序保留」、「常青文件更新責任」兩處）重新一致——原規則一邊說 issue 文件合併後凍結，一邊要求合併後回去改它。

  `dev-cycle` 的「完成」收尾與 `review` 第 5 步同步調整：前者不再要求為回填開提交，後者不再把「核准 commit 已失效」當成 review 期間要處理的情況（該查核的作用域是實作期間，此時核准 commit 始終可達）。

  `rules/AGENTS.md` 與 `rules/AGENTS.zh-TW.md` 的「規格修訂的處理」同步改寫（該節同樣描述了回填要求）。

  **合併前的機制完全未動**：`git diff {核准 commit}..HEAD` 仍是規格修訂的查核手段，仍以 git 作為獨立見證。本版只界定它何時停止適用。

## [2.14.0] - 2026-08-23

### 新增（`docs/AGENTS.md`、`docs/agents/`、`skills/`、`workflows/shared/` — **下游需重新複製規範目錄與全部 skill**）

- **新增「邊界與方案的視覺形式」**：`new-issue` 的兩個步驟長期只有文字產出——「界定最小邊界」列可修改與不可觸及區域、「提出並核准規格」比較 2 至 3 個方案。**文字敘述可以含糊而不報錯**：「相關的 session 模組」讀起來像有邊界，實際上沒有；三段平行散文要使用者在腦中對齊才能核准。

  `docs/agents/document-types.md` 新增一節，只收兩種形式，各綁一個分支：

  | 形式 | 觸發分支 | 落在哪 |
  |---|---|---|
  | 淺層檔案樹 | 邊界含不可觸及區域 | README 的 `## 涉及檔案` |
  | diff | 方案差異落在同一個既有形狀上 | 對話中的方案比較、`technical-analysis.md` 的方案選型與取捨 |

  取捨的依據是**該形式是否需要虛構還不存在的東西**。來源清單裡的 call tree、component tree、pseudocode 都預設「被畫的東西已經存在」，在 `new-issue` 階段套用等於要 agent 先把實作編出來，與該 skill「不以推測填補空白」相衝突——因此只保留左邊是現況、右邊是提案的兩種。diff 的對象是形狀本身，檔案配置、狀態流、呼叫順序都成立，不限於原始碼。

  **一併帶入防過度套用的守門句**：「一份 issue 通常只有一處值得畫……每張圖都答得出它取代了哪一段容易含糊的敘述」。列出 N 種形式的規範最常見的失效模式就是每種都演一遍，本 kit 先前沒有等價防線。

  邊界另以正面表述劃定：issue 文件的圖一律以純文字或 Mermaid 呈現，維持可被 `git diff` 讀出差異、可被 agent 直接讀取（HTML 三項全輸）；驗收標準維持 Gherkin 或輕量驗收條件的文字形式，形式的單一真相來源仍在 `docs/AGENTS.md`。順序與互動類的圖沿用 `docs/_templates/` 既有的 Mermaid，不另立形式。

  `skills/new-issue` 於步驟 4、6 各加一句 pointer（SKILL.md 行數維持 63 不變）；`docs/agents/readme-templates.md` 兩種 README 範本的 `## 涉及檔案` 加上觸發註解——**不加的話範本只示範扁平清單，會與新規則矛盾，規則就變成寫得完整但執行不了**，正是 2.7.0–2.9.0 那三個缺陷的同型。

  **版本宣告連動**：`docs/AGENTS.md` 升至 **1.18**，七支引用該規範的 skill 同步宣告。下游若只複製 skill 而未更新 `docs/AGENTS.md`，核心層齊備性檢查會停下來要求補齊——這是預期行為，兩者請一併複製。

  來源：[humanlayer/skills](https://github.com/humanlayer/skills) 的 `show-me`。該 skill 幾乎整份由 rendered 範例構成而非敘述規則，本版借的是這個手法與其防過度套用的收尾，未引入其 HTML artifact 產出路徑。

### 修正（`docs/AGENTS.md`、`docs/usage.md` — 下游影響輕微）

- **`docs/AGENTS.md` 修訂紀錄的重複列**：1.17 有兩列內容近乎重複的紀錄，且兩列的行數都與實際不符。以拆分 commit `540c650` 的實測值合併為一列：主檔 **796 → 534 行**（原記為「797 → 516」與「797 → 約 520」）。

- **`docs/usage.md` 的文件內容歸屬**：1.11 起「涉及檔案清單只維護在 README 的 `## 涉及檔案`，不跨檔複寫」，但 `docs/usage.md` 的範例仍把「涉及檔案」列為 `requirement-analysis.md` 的內容，漂移五天未被發現。已改為依 `document-types.md` 的實際四項（需求描述、現況分析、問題點總結、目標），「涉及檔案」移回 README 那行。

  這次漂移由 `CLAUDE.md` 要求的手動文件檢查掃出，已記入 `docs/rule-verification-status.md`：**`sync-skills.py --check` 的範圍不含 `README.md` 與 `docs/usage.md`**，這兩份是 kit 裡唯一沒有自動守門的檔案。

## [2.13.0] - 2026-08-18

### 新增（`skills/writing-rules`、`workflows/shared/writing-rules.md`、`CLAUDE.md` — 下游可選擇性複製）

- **新增 `writing-rules` 技能**：本 repo 整個就是一堆 agent 會讀的文件，卻沒有任何東西規定它們該怎麼寫——既有約定散在 `CLAUDE.md` 的 Conventions，全屬格式層（description 寫法、檔名、雙語同步），沒有一條談注意力成本與觸發機制。

  後果是可觀測的：`docs/AGENTS.md` 曾在一天內從 686 行長到 797 行，其中還包含一個名為「精簡」的版本；盤點時有 46 處否定式指令、全檔零漸進揭露。v2.11.0 與 v2.12.0 修掉了結果，但**紀律本身沒有留在 repo 裡**，下次仍會以同樣方式重新累積。**沒有這道紀律時，增補永遠比刪減安全。**

  本技能涵蓋：pointer 措辭決定何時被讀到（弱 pointer + 必讀材料 = 變異來源，且不報錯）、in-file 與 disclosed 的 branching 取捨與 sprawl、正面表述、完成判準的清晰度與強度及提早結案的機制（藏後續步驟只在跨 context 邊界時有效）、leading word 優先於自創詞、單一真相來源與環境即真相來源、no-op 測試（判準相對於模型而非讀者，靠跑而非辯論解決）。另含本 kit 的額外約束：核心層字串維持原樣、雙語章節數相等、改完跑 `sync-skills.py --check`。

  `CLAUDE.md` 新增指向，要求修改任何規範文件前先套用。

  來源：[mattpocock/skills](https://github.com/mattpocock/skills) 的 `productivity/writing-for-agents`。本版是把該檔的原則沉澱成本 repo 可重複套用的紀律，而非再做一次一次性的改寫。

## [2.12.0] - 2026-08-18

### 變更（`docs/AGENTS.md` + 新增 `docs/agents/` — **下游改為複製整個目錄**；`skills/new-issue`、`workflows/shared/new-issue.md` 需重新複製）

- **以漸進揭露拆分 issue 文件規範**：`docs/AGENTS.md` 已長到 797 行且全部 in-file，沒有任何由 pointer 觸發的參考檔。過長本身就是一種失效——**即使每一行都有效且不重複，注意力仍會在多餘的篇幅上變薄**，而每多一行就多一行要維持相關性。

  判斷哪些該推出去用的是 **branching 測試**：每條流程分支都需要的留在主檔，只有部分分支會走到的推到 pointer 後面。據此移出四塊——「文件類型與內容規範」「README.md 範本」「常見文件類型範例」（只有建立或改寫 issue 文件的分支會走到）與「快速檢查清單」（只有 `new-issue` 收尾會走到）：

  | 檔案 | 何時載入 |
  |---|---|
  | `docs/agents/document-types.md` | 決定某份文件該寫什麼內容、查既有議題的文件組合範例 |
  | `docs/agents/readme-templates.md` | 建立或改寫 issue README |
  | `docs/agents/issue-checklist.md` | `new-issue` 結束前逐項驗收 |

  主檔 **797 → 534 行**，留下的是每條路徑都要讀的：客製邊界、分級與風險、BDD 驗收規格與 TDD 證據、核准紀錄與查核、待確認事項、合法狀態、常青文件責任、日期規範。主檔於各原位置留下 context pointer，敘明該參考檔涵蓋什麼與何時該讀；「客製邊界與同步策略」新增目錄結構說明。

  **下游同步方式改變**：本規範現在是一個目錄，複製時 `docs/AGENTS.md` 與 `docs/agents/` 一併複製。三份參考檔與主檔同屬一套規範，版本以主檔檔尾的 `**文件版本**` 為準（參考檔不各自編版）。`new-issue` 的「讀取權威規範」與完成 gate 已改為指向對應參考檔。

  來源：[mattpocock/skills](https://github.com/mattpocock/skills) 的 `productivity/writing-for-agents`，其 information hierarchy 與 progressive disclosure 章節。

## [2.11.0] - 2026-08-18

### 變更（`docs/AGENTS.md`、`rules/`、`skills/`、`workflows/shared/` — **下游需重新複製規範、規則檔與 `execute-task`、`review`**）

- **將否定式指令改寫為正面目標**：以禁令操控行為有個已知的反效果——**它把被禁的行為拉進 context，反而讓那個行為更容易被觸發**（"don't think of an elephant"）。禁令是弱修飾詞，會被它所強烈啟動的概念蓋過去，半句讀起來像是在指示做那件事。

  盤點後 `docs/AGENTS.md` 有 46 處否定式指令、平均每 17 行一處，`rules/AGENTS.zh-TW.md` 34 處、平均每 7 行一處。本次改寫 16 處為直述目標行為，`docs/AGENTS.md` 降至 27 處。例子：

  - 「不得先決定採用垂直切片，再回頭尋找理由」→「順序是先指出最大的未驗證假設，再由它決定手段」（原句把錯誤流程完整描述了一遍）
  - 「`待核准` 的 Scenario 不得實作」→「實作範圍僅限狀態為 `已核准` 的 Scenario」
  - 「分批核准時不得使用單行形式」→「分批核准時一律使用逐項表格」
  - 「不得判 MUST FIX、不得歸入假綠燈、不得據此退回實作」→「列 SHOULD FIX 並提出更穩固的替代斷言，本次驗收的判定維持通過」（連續三個否定改為一個正面目標）
  - 「不應直接抹除舊文件的歷史描述」→「保留舊敘述並在其旁補上帶日期的說明」

  **規則語意完全未變**，改的只是表述方向。保留否定的是無法正面表述的硬護欄（假綠燈不得作為證據、誠實回報不可豁免），且都已配上正面目標。

  來源：[mattpocock/skills](https://github.com/mattpocock/skills) 的 `productivity/writing-for-agents`，其 Leading words 章節將 negation 列為與 leading word 並列的失效模式。

## [2.10.0] - 2026-08-18

### 新增（`docs/AGENTS.md`、`rules/`、`skills/`、`workflows/shared/` — **下游需重新複製規範、規則檔與 `execute-task`、`review`**）

- **「假綠燈」新增同義反覆（tautological）條目**：原清單涵蓋了刪測試、mock 掉待驗收行為、硬編碼答案、無 assertion，但漏掉一個更隱蔽的變體——**斷言以與被測程式碼相同的方式重算期望值**（`expect(add(a, b)).toBe(a + b)`、以手算重跑一次相同實作邏輯得到的 snapshot）。它 passes by construction，永遠不可能與程式碼意見不合，因此測不出任何東西，而它的紅綠燈看起來完全正常。

  現要求**期望值必須來自獨立的真相來源**（已知良好的字面值、人工推導的實例、規格原文、或另一條不共用實作的取得路徑），判斷方式是問「**這個斷言有沒有可能與程式碼意見不合？**」——不可能，它就不是測試。`execute-task` 在 TDD 內迴圈紅燈階段即要求，`review` 對同義反覆列 MUST FIX，雙語規則檔一併補上。

  規範同時點明它與 2.8.0「觀測式驗收」反向自檢是**同一機制的兩種形態**：同義反覆是斷言與實作不獨立，觀測式假綠燈是判準與失敗模式不相交，兩者的綠燈都來自判準本身失效而非行為正確。

  來源：[mattpocock/skills](https://github.com/mattpocock/skills) 的 `engineering/tdd` 技能，其 anti-patterns 章節將 tautological 與 implementation-coupled、horizontal slicing 並列。

## [2.9.1] - 2026-08-18

### 新增（`docs/rule-verification-status.md`、`CLAUDE.md` — 下游不需重新複製）

- **新增規則驗證狀態文件**：本日 v2.6.0 至 v2.9.0 出現三個「規則寫得完整、但根本執行不了」的缺陷（2.7.0 分批誤用單行核准表使查核靜默通過、2.8.0 回填驗證對象寫成 `HEAD` 導致驗證等於沒驗、2.9.0 齊備性檢查只定義一端版本因而無法比對），三者都是當天新寫的規則，在紙上都成立，是有人真的去執行才垮的。靜態審查能檢查規則自不自洽，檢查不了它可不可執行。

  因此新增 [`docs/rule-verification-status.md`](docs/rule-verification-status.md)，逐條記錄每條規則是否被實際執行過，狀態分為已實跑驗證／本地測試驗證／來源為實跑（動機來自實跑但規則本身未被套用）／僅靜態撰寫／曾失效並修正。**未標為已驗證者應視為「可能有同類缺陷、尚未被發現」**，而非「已經生效」。

  同時記錄已知的驗證限制：樣本數 n=2 且同源（兩專案共有的盲點照不出來）、回饋迴路人力密集且無常設機制、規則總量淨成長（`docs/AGENTS.md` 686 → 780 行）、以及今日新規則的缺陷率偏高。該檔是 kit 自身的維護紀錄，不供下游複製；`CLAUDE.md` 新增指向與維護要求。

## [2.9.0] - 2026-08-18

### 修正（`docs/AGENTS.md`、`skills/`、`workflows/shared/`、`scripts/` — **下游需重新複製規範與全部技能**）

- **核心層齊備性檢查補上 skill 端的版本宣告**：2.8.0 要求 agent 在規範版本落後時停下來問，判斷依據卻只定義了 `docs/AGENTS.md` **一端**的版本——skill 那端沒有任何版本標記，agent 無從知道手上這支依據的是哪一版，**該檢查實際上執行不了**。下游實跑時唯一的辦法是 grep 特徵字串反推版本，而特徵字串每版不同、寫不進規範，沒有上下文的 agent 也推不出來。現於六支引用規範的 skill（`new-issue`、`execute-task`、`dev-cycle`、`create-pr`、`review`、`decompose`）在 frontmatter 後宣告依據版本，規範明訂比對方式為「讀 skill 宣告值 vs 讀本檔檔尾版本」並禁止以特徵字串反推；`sync-skills.py --check` 新增驗證：引用規範的 skill 必須有宣告，且宣告值需等於當前 `docs/AGENTS.md` 版本。

  宣告刻意寫在**內文而非 frontmatter**：2.4.0 已踩過 OpenCode 與 Antigravity 對 frontmatter 的嚴格性（缺 `name:` 整份靜默不載入），未知欄位若被 schema 擋下會是同一種災難，而內文宣告零平台風險且同樣可被 `--check` 驗證。

### 新增（`rules/AGENTS.md`、`rules/AGENTS.zh-TW.md`、`rules/README.md`、`CLAUDE.md` — **下游需重新複製規則檔**）

盤點發現 2.6.0–2.8.0 的五個新概念在雙語規則檔中**完全零覆蓋**，其中三處會與技能互相矛盾——agent 讀規則檔與讀技能會得到兩套指令：

- **Small 單迴圈合併**（原本無條件要求外迴圈與內迴圈各一份紅燈證據）
- **證據持久力與假綠燈的分界**，含「實作者主動揭露測試限制永遠不構成缺失」（原本只有假綠燈定義，寒蟬效應照樣存在）
- **規格修訂查核的作用域**與 hash 改寫後的回填（原本 `git diff {核准 commit}..HEAD` 沒有作用域說明）
- **觀測式驗收與反向自檢**「若這件事失敗了，這個判準會不會仍然是綠的？」——規則檔的適用範圍比技能更廣（未跑 issue 閉環時也生效），缺它比技能缺它影響更大
- **合法的中間狀態與終態**（原本「Loop until verified」可被讀成永不停止）

另補 `rules/` 自身的客製邊界：「語言規範」與「Monorepo 規則」兩節標為專案客製，`rules/README.md` 新增「客製邊界」段說明核心章節與 skill gate 一一對應、單邊改寫會產生互斥指令且不報錯。`CLAUDE.md` 的單一真相來源清單補齊 2.7.0–2.8.0 的四項（證據持久力、觀測式驗收、合法中間狀態與終態、客製邊界與同步策略），`--check` 範圍說明更新為五件事。

## [2.8.0] - 2026-08-18

### 新增（`docs/AGENTS.md` — **下游需重新複製**；`skills/`、`workflows/shared/` — **需重新複製 `new-issue`、`execute-task`、`dev-cycle`、`review`**）

本版來自兩個下游專案的實跑回饋（line-oa-plus 與 googleBooking），其中一項是 2.7.0 的規則缺陷修正。

- **新增「客製邊界與同步策略」**：本檔會被複製到各專案並隨其演化，但過去從未寫明哪些部分可改、哪些改了會壞掉，導致每次同步都要重新人工判斷——兩個下游專案對同一個問題給出了相反的同步建議（逐列合併 vs 覆蓋後補回），正是因為缺這個依據。現分三層：**核心**（狀態字串、metadata 欄位名、章節名、規則語意——被 `dev-cycle` 狀態偵測與各 gate 直接讀取，改名等同拿掉那道 gate 且不報錯，同步時以上游覆蓋）、**應客製**（目錄樹、常青文件對照表、範例編號、專案級前置閘門、本地案例——同步時保留專案自己的，本檔中以節首 `> [!NOTE]` 標明）、**可調整**（判定門檻描述、標記符號集合）。合併策略因此可推導，不必每次判斷。

  併入**核心層齊備性檢查**：各 skill 引用本檔章節前須確認章節存在且語意相符，缺漏、同名異義或版本落後時**明講並停下來問，禁止靜默套用上游預設**。實例來自 googleBooking——技能升到 2.6.0 而其 `docs/AGENTS.md` 停在祖先版，`decompose` 引用的「文件動態分級規範」在該專案**存在但語意不同**（只規定產出哪些檔案、沒有風險分級），指到同名的另一套東西比指到不存在更難察覺。`new-issue` 的「讀取權威規範」已接上此檢查。

- **新增「觀測式驗收」與反向自檢**：部分 AC 的最終判準不是測試而是生產環境觀測，這類證據**沒有紅燈基線**——測試至少會先紅一次證明它抓得到問題，觀測判準不會，因此判準本身失效時看起來與行為正確完全一樣。現要求每項觀測式 AC 回答 **「若這件事失敗了，這個判準會不會仍然是綠的？」**，答不出「不會」即不算通過；並要求**先以對照組驗證判準本身**、寫出失敗時的可觀察差異。實例來自 googleBooking #3477：三項判準（戳記數 731、錯誤數 0、可用量 1.65M）形式全過，實際 388 家靜默漏派——未派工的店保留舊戳記，判準在失敗情境下仍然顯示綠；另一實例 #3457 的「假零陷阱」是查詢寫錯回傳零筆被讀成「已清乾淨」。兩者都是**綠燈來自判準失效而非行為正確**，屬假綠燈，但 2.7.0 的判準涵蓋不到。`review` 與 `execute-task` 各接一處。

- **新增「合法的中間狀態與終態」**：閉環不是每個 issue 都以合併收尾，也不是沒有新 commit 就代表卡住。新增 `等待外部驗收窗`（判準依賴每週排程夜、月結、對帳日等外部時間窗，須記預定窗口與待觀察判準）與 `不修復`（經評估的合法終態，須記判定理由與追蹤方式）兩種 `**狀態**`，`dev-cycle` 狀態偵測補兩列，不再將其判為停滯或自行推進；`review` 覆核其記錄完備性。來源為 googleBooking 的 #3477（驗收窗以週為單位）與 #3473（結論為不修復）。

### 修正（同上範圍）

- **回填驗證對象更正為合併目標分支**：2.7.0 寫的是 `git merge-base --is-ancestor {SHA} HEAD`，但回填發生在合併**之後**——agent 若在尚未刪除的 issue 分支上執行，`HEAD` 仍是那條即將消失的分支，**驗證會通過但 SHA 日後照樣失效**，等於沒驗證。現更正為以合併目標分支（`origin/dev`、`origin/main` 等）為驗證對象，三處（`docs/AGENTS.md`、`dev-cycle`、`review`）一併修正。由 line-oa-plus 踩過後回報。

- **改寫 commit hash 的觸發條件由 squash 泛化**：2.7.0 只寫 squash，但 rebase、amend、cherry-pick 重放同樣會讓核准 commit 失效，走 merge commit 但合併前 rebase 的專案讀了會誤以為不適用。googleBooking #3477 實跑印證：rebase 到 dev 後 9 個 commit 全數 replay，核准 commit 由 `ca8bd47da` 變為 `c4a8aeac7`。

- **移除混入本檔的下游專案特徵**：目錄樹的 `angular.md`／`member.md`／`site-ssr.md`／`auth.md` 改為佔位符，`issue-3240`／`3238`／`3221` 改為泛用編號——後三者經確認是 googleBooking 的真實 issue 編號，混在通用規範裡四個月並隨每次複製擴散到新專案。它們本就屬「應客製」層，不該以具體值出現。

## [2.7.0] - 2026-08-18

### 新增與修正（`docs/AGENTS.md`、`skills/`、`workflows/shared/` — **下游需重新複製 `new-issue`、`execute-task`、`dev-cycle`、`create-pr`、`review` 及對應工作流程**）

本版三條全部來自下游專案的實跑回饋（line-oa-plus 的 issue #192 / #193 閉環，以及該專案主 worktree 對 squash 合併流程的觀察），補的都是「規則存在但守不住」的缺口：

- **分批核准時明令禁用單行核准表**：2.6.0 允許未分批時將逐項核准表省略為單行，條件寫了、展開時機也寫了，但缺一句明確禁令。這個誤用不會報錯——`review` 與 `create-pr` 查核的是 `待核准` / `待重新核准` 字串是否殘留，一旦在分批情境收斂成單行，掃不到殘留即視為全部已核准，未核准的 Scenario 會被當成可實作。**規則靜默失效而不報錯**，與 2.4.0 的 `name:` 屬同一失敗類型。現於 `docs/AGENTS.md` 加明確禁令，`new-issue` 完成 gate 新增對應查核，`review` 新增「分批情境使用單行形式列 MUST FIX」，`create-pr` 要求先展開再查核。

- **界定規格修訂查核的作用域，並規範 squash / rebase 後的核准 commit 回填**：「規格修訂的查核」靠 `git diff {核准 commit}..HEAD` 運作，但以 squash / rebase 合併的專案，分支上的核准 commit 在合併後 SHA **必然**失效（非偶發），合併後回查會斷。釐清後的結論是**查核的作用域本來就在實作期間**（合併前恆成立），所以修法不是換掉 `git diff` 機制，而是補上合併後的回填規則：以後續 commit 回填為合併後仍可達的 SHA，並以 `git merge-base --is-ancestor` 驗證；不得以 `amend` 改寫已推送歷史讓舊 SHA「看起來仍可達」。`dev-cycle` 的「完成」階段與 `review` 的 Pre-analysis 各補一處掛勾。

- **新增「證據持久力」，與假綠燈分開判定**：原「假綠燈」節把兩件事混在同一標籤下——「刻意製造不代表行為正確的綠燈」與「證據為真但守門脆弱」。判準應該是**這次的綠燈是否代表行為正確**，而不是**這個綠燈日後是否還擋得住回歸**。混用的副作用很實際：誠實揭露測試限制會被歸進帶指控意味的標籤，理性選擇就變成不揭露——一條讓誠實比沉默更危險的規則，正在傷害它要保護的東西。現分出「證據持久力」（探針綁在易變字串、斷言只驗代理指標等），明訂 `review` 列 SHOULD FIX 並提替代斷言、**不得判 MUST FIX、不得歸入假綠燈、不得據此退回實作**，且**實作者主動揭露限制永遠不構成缺失**；`execute-task` 對應改為鼓勵在證據中主動揭露。

## [2.6.0] - 2026-08-18

### 變更（`docs/AGENTS.md` — 下游建議重新複製）

- **精簡 issue 文件的儀式性作業**：全面盤點後發現，分級制度省的是**檔案數**，但每份檔案裡的固定章節與欄位沒有跟著分級，且多處資訊在 git 已有記錄或在多份文件間重複維護。本次以「誰在讀」為判準逐項精簡——被閉環自動化消費的欄位一項未動，砍的是機器與人都不讀的簿記：
  - **Low 風險可一行收斂**：原規範強制 Low 也填滿「最大風險／風險等級與理由／首要驗證／選擇理由／完成證據」五欄，結果是五行「無明顯未知」的變體。現允許 Low 且無特殊前置驗證時收斂為一行；升級為 Medium / High 時再展開五項。
  - **未分批核准表可省略為單行**：逐 Scenario 核准表的存在理由是分批核准（2.2.0）；一次全部核准時整張表每列日期相同、狀態相同。現允許省略為「全部 Scenario 於 YYYY-MM-DD 核准」，並明定此單行視同全表 `已核准`；發生分批或規格修訂時再展開。
  - **快速導覽與關鍵差異改為有對照才寫**：這兩節在重構、遷移類 issue 是全文件對人價值最高的章節，但被寫成 Medium / Large 一律必備，沒有新舊對照的 feature 只能硬填。改為條件性章節。
  - **Timeline 只記語意事件**（建立、核准、規格修訂、merge）：逐 Task 的「完成步驟 N」條目沒有任何流程讀取，進度由任務清單狀態符號表示；人讀的是敘事骨架，不是 git log 的複寫本。
  - **issue 文件移除檔尾 Changelog／維護紀錄**：issue 文件生命週期短、merge 後凍結，git 與段落內帶日期的 `> [!NOTE]` 已完整留痕——人是在讀到該段的當下需要知道它過時，不是讀完再查附表。
  - **issue README 範本移除 `文件版本` 與 `最後更新` metadata**：前者無任何讀者；後者的新鮮度標示對**常青文件**是核心資訊（保留並於日期規範明示適用範圍），對 merge 後凍結、以 `**狀態**` 宣告生命週期的 issue 文件則是會漂移的重複記帳。
  - **Small 層級重合時允許單迴圈合併**：單一檔案修正的可觀察行為常只存在於一個層級，強制外／內迴圈各留紅燈是同一個測試拆兩份寫。層級重合時四段證據縮為三段（合併紅燈、最小實作後全綠、重構後全綠），並必須記錄層級選擇理由；層級確實分開的 Small 仍走雙迴圈，Medium / Large 不適用。
  - **Small 任務清單不再預寫迴圈命令**：AC 本身已強制「可重複執行的檢查方式」，執行時又會記錄實際命令與輸出，計畫端逐項預寫外／內迴圈命令等於同一條命令寫三次、且執行後無人再讀。任務清單每步驟改為只標注 AC 編號與驗證方式。
  - **移除跨檔複寫**：`implementation-plan.md` 的風險五欄改為引用 README、`requirement-analysis.md` 不再複寫涉及檔案清單——副本會漂移，漂移對人的誤導比指向一份權威來源更糟。
  - **移除文件類型 emoji 標記**（⭐📋🔧🔍📊🧪💡🔄）：八種標記服務最多四個檔案，無任何流程讀取，且 🔄 與狀態標記語意衝突。狀態標記（✅⏳等）被任務清單狀態偵測消費，保留。
  - `docs/AGENTS.md` 自身的文件版本與修訂紀錄**保留**：它會被複製到下游、脫離 git 歷史，內嵌版本資訊是唯一的出處證明。

### 變更（`skills/`、`workflows/shared/` — **下游需重新複製 `new-issue`、`execute-task`、`dev-cycle`、`create-pr`、`review` 及對應工作流程**）

- **把上述規則接進掛勾端**（規則不掛進 skill 不會生效，同 2.5.0 的教訓）：`execute-task` 步驟 11 改為僅語意事件才補記 Timeline、移除 issue 文件 Changelog 回寫；`new-issue`、`dev-cycle`、`create-pr` 的核准表查核明示接受單行省略形式，`new-issue` 完成 gate 移除 issue 文件 Changelog 要求。另：`execute-task` 接入單迴圈合併與「執行時決定測試層級」、`new-issue` 的 Small 任務清單改標注驗證方式、`review` 新增單迴圈合併理由的覆核（不當合併列 MUST FIX）、`create-pr` 的自動化證據與 Proof 範本支援合併形式。
- **`review` 新增 Small 級短版報告**：文件分級花了整節規範省文件，review 卻對一行修正仍產出十二節完整報告。短版收斂為審查版本、整體評估、問題與風險、已查核維度、流程判定五節；**查核義務不變**（獨立 reviewer、規格修訂查核、至少 3 個破壞性邊界條件、假綠燈檢查、artifact 持久化照常執行），且無發現的維度必須明列於「已查核維度」——缺席的章節讀者無從分辨是沒查還是沒事，負面證據以一行保留。

### 新增（`scripts/` — 下游不需重新複製）

- **`sync-skills.py --check` 補驗 `name:` frontmatter**：2.4.0 修過「缺 `name:` 導致 OpenCode 與 Antigravity 靜默不載入」的 bug，但檢查腳本只驗 `description`，同一問題再發生時 CI 仍會綠燈。現驗證每個 `SKILL.md` 的 frontmatter 必須具備 `name:` 且值等於 skill 資料夾名。

## [2.5.0] - 2026-08-17

### 新增（`docs/AGENTS.md` — 下游建議重新複製）

- **`## 常青文件更新責任 (Evergreen Docs)`**：`docs/AGENTS.md` 原本只規範 `docs/issues/` 這一層——issue 文件何時建立、寫什麼、怎麼核准。但同一個 `docs/` 底下的 `architecture/`、`domain/`、`operations/` 是**常青文件**，描述的是系統當下的樣子，過去沒有任何規則說明誰該在什麼時候更新它們。

  結果是可預期的：常青文件停在最後一次有人想到要改它的那天，且不會宣告自己過期，仍以權威語氣描述一個不再存在的系統。本節以「什麼變更觸發哪份文件」的對照表把更新責任綁進 issue 收尾，涵蓋部署拓撲、路由與認證鏈、模組分層、領域規則、維運程序，以及使用者可見的功能異動。

  對照表明列為起點而非完整清單：專案新增自己的常青文件時，必須同時登記觸發條件，否則等於預約下一份沒人更新的文件。內容邊界（什麼該寫、防腐標頭格式）仍留給各專案的 `architecture/README.md`，本節只規定何時必須更新。

  來源為下游專案（issue 收尾時同步架構／領域／維運文件）的實務慣例，去專案化後回饋至本 kit。

### 新增（`skills/execute-task`、`skills/dev-cycle`、`workflows/shared/` — **下游需重新複製這兩個技能與對應工作流程**）

- **把常青文件檢查接進閉環**：規則只寫進 `docs/AGENTS.md` 不會自動生效——本 kit 其他規則章節（「規格修訂的查核」「假綠燈」「Gate 豁免紀錄」）都是由 skill 明確引用才會被讀到，新章節少了同樣的掛勾。現補上兩處：`execute-task` 步驟 11「回寫權威狀態」加入常青文件的觸發檢查（有觸發就一併更新，並把日期標頭改為系統當下日期）；`dev-cycle` 的 `create-pr` 階段加入開 PR 前的確認，未更新時退回 `execute-task` 補上。

  掛在 `create-pr` 而非合併後的「完成」階段，是為了讓常青文件的更新落在同一個 PR 裡接受 review，而不是變成事後補的孤立 commit。`review` 這次未加對應檢查項。

## [2.4.1] - 2026-08-07

### 補充（`docs/setup/tools.md` — 下游不需重新複製）

- **補上 Superpowers 的更新指令與 symlink 限制**：原文只寫「後續於 `~/Tools/superpowers/` 執行 `git pull` 即可更新」，漏掉一個實際會踩到的點——安裝指令的 `skills/*` 是展開當下的清單，上游**新增**技能時不會自動產生對應連結。現補上 `ln -sfn` 補連結指令，並說明其冪等性（`-f` 覆蓋既有連結、`-n` 避免連進目錄內部，重複執行不產生巢狀，也不影響同目錄下非 Superpowers 的技能）。另註明 Claude Code 與 OpenCode 走各自的 plugin 機制自動更新，不需要這份 clone，避免誤以為三個平台都得手動維護。

## [2.4.0] - 2026-08-07

### 修正（`skills/`、`workflows/shared/`、`CLAUDE.md`、`skills/README.md` — **下游需重新複製全部技能與工作流程**）

- **所有 `SKILL.md` 與 `workflows/shared/*.md` 補上 `name:` frontmatter 欄位**：原規範寫明「不要加 `name:` 欄位 — 名稱由檔名／資料夾名決定」，該敘述僅對 Claude Code 成立。OpenCode 1.18.14 與 Antigravity CLI（`agy` 1.1.7）**要求 frontmatter 具備 `name:`，缺少時整份 skill 會靜默不載入**——不報錯、不出現在 skill 清單、也無任何警告，因此本 kit 的 9 個技能過去在這兩個平台上其實從未生效（只有 slash command 那條路徑有作用）。

  實測依據：同一個 `~/.claude/skills/` 目錄下（OpenCode 會一併掃描），具備 `name:` 的第三方技能全數載入，本 kit 缺 `name:` 的 9 個全數未載入；Antigravity 端為同一份 `dev-cycle` 補上 `name:` 前後對照，補上後才出現在技能清單。

  workflow 端一併帶上 `name:` 無副作用：OpenCode 解析 slash command 時先以檔名推導 `name`，再以 frontmatter 覆寫，兩者同名故結果一致，且 schema 本就包含該欄位。

- **`CLAUDE.md` 的 Frontmatter 規範改為 `name:` 必填**，並記錄三平台的行為差異，避免日後再依「檔名即名稱」的假設移除該欄位。

## [2.3.1] - 2026-08-07

### 修正（`rules/README.md`、`skills/README.md`、`workflows/README.md`、`docs/setup/tools.md` — 下游不需重新複製）

2.3.0 收攏安裝路徑時沿用了既有敘述，其中 Antigravity 的路徑早已失效，OpenCode 的目錄慣例也與官方文件不符。本次以各平台實際安裝版本實測後更正：

- **Antigravity 全域路徑已遷移**：`~/.gemini/config/.migrated`（2026-05-20）之後，設定統一在 `~/.gemini/config/`，由 Antigravity、Antigravity IDE 與 Antigravity CLI（`agy`）三者共用。四處舊路徑一併更正——workflows 改為 `~/.gemini/config/global_workflows/`、skills 改為 `~/.gemini/config/skills/`、MCP 設定改為 `~/.gemini/config/mcp_config.json`，以及 `docs/setup/tools.md` 中把 Superpowers symlink 到舊 skills 目錄的指令（照舊指令安裝的技能不會被載入）
- **Antigravity 規則檔位置**：全域規則改記 `~/.gemini/config/AGENTS.md`，與 `~/.gemini/GEMINI.md` **同時載入**而非擇一（`agy` 1.1.7 以 marker 實測）。官方文件只記載 `GEMINI.md`，但放在 `config/AGENTS.md` 可與個人規則分離，重新複製規則檔時不會蓋掉個人設定。官方文件所述的專案層 `.agents/rules/*.md` 於 CLI 非互動模式實測未生效，已標注但保留記載
- **OpenCode 目錄單複數皆生效**：1.18.14 掃描的 glob 為 `{command,commands}/**/*.md` 與 `{skill,skills}/**/SKILL.md`，官方文件只列複數。兩種目錄同時存在會重複載入，README 補上擇一使用的提醒
- **OpenCode 不需 skills 與 commands 兩邊都裝**：兩者內容逐位元組相同且會同時載入，等於同一份內容有兩個入口，而 skill 的 `description` 常駐 context。已於 `skills/README.md` 說明取捨，並指出 `dev-cycle` 是值得單獨安裝的例外

## [2.3.0] - 2026-08-04

### 變更（`docs/setup/`、`rules/README.md`、`workflows/README.md`、`skills/README.md`、`README.md`、`docs/usage.md` — 下游不需重新複製）

- **五份平台安裝指南合併為一份工具設定指南**：原 `docs/setup/{claude,opencode,windsurf,antigravity,cursor}.md`（共 755 行）中，真正屬於本 kit 安裝教學的只有「路徑速查」與「安裝 dev-rules-kit」兩節，其餘 100+ 行都是 Serena / GitNexus / Superpowers 的環境設定，且五份之間高度重複（三個 IDE 平台的 MCP JSON 完全相同）。現改為：
  - 本 kit 的安裝路徑收攏到對應資料夾的 README——[`rules/README.md`](rules/README.md#安裝方式)、`workflows/README.md`（3.0.0 已移除）、[`skills/README.md`](skills/README.md#安裝方式)，各自以表格列出五平台路徑與複製指令
  - 外部工具設定合併為單一 [`docs/setup/tools.md`](docs/setup/tools.md)，以工具為主軸、平台為分支，並新增 MCP 設定檔位置對照表
- **修正 `dev-cycle` 的過時敘述**：原 `opencode.md` 與 `antigravity.md` 稱 `dev-cycle`「不會出現在 `/` 指令清單（它沒有 workflow 對應檔）」，但 `workflows/shared/dev-cycle.md` 自 2.0 起即存在。合併後統一為「除 `/dev-cycle` 指令外，也可用自然語言觸發」
- **補上 `rules/` 的安裝說明**：原五份 setup 只有 Windsurf / Antigravity / Cursor 三平台寫了規則檔怎麼套用，`rules/README.md` 本身完全沒提。現補齊五平台對照表（OpenCode 一列為新增內容）

## [2.2.1] - 2026-08-03

### 修正（`README.md`、`docs/usage.md` — 下游不需重新複製）

2.2.0 更新了 `rules/`、`docs/AGENTS.md` 與全部 skill，但漏掉三處不在 `sync-skills.py` 範圍、需手動維護的使用者文件，導致它們仍在描述舊規則：

- `README.md`：「驗收標準的形式會依規模與風險自動調整（Small + Low 只需輕量驗收條件）」——形式已改為只由規模決定
- `docs/usage.md`：同一處過時敘述出現兩次（Step 1 說明與 `new-issue` 參考表），一併補上分批核准的說明
- `docs/usage.md`：將 `requirement-analysis.md` 的內容描述中的「待確認事項」改為「問題點與涉及檔案」。`docs/AGENTS.md` 對該檔的規範從未包含待確認事項，而 2.2.0 起 `## 待確認事項` 明確屬於 README，留著會誤導寫入位置

另將 `docs/AGENTS.md`「實作步驟的排序原則」中的未知來源指向 README 的 `## 待確認事項`，使其與 2.2.0 新增的區段一致。

`workflows/` 下的手動檔案（`README.md` 的清單、`antigravity/fix-webview-conflict.md`）經檢查無過時內容。`docs/superpowers/` 下的歷史規劃與設計文件依 Timeline 保留原則不修改。

## [2.2.0] - 2026-08-03

### 新增（`rules/`、`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

- **Gherkin 分批核准**：核准表新增第三種狀態 `待核准`（原本只有 `已核准` 與 `待重新核准`）。Scenario 多時不必一次核准全部，未取得同意者標為 `待核准`，issue 文件即可建立並就已核准部分進入實作。放行門檻是已核准部分必須涵蓋核心目標的主要成功路徑與已辨識的重要失敗路徑；`create-pr` 前必須全部轉為 `已核准`。`decompose` 遇 `待核准` 不阻塞，只拆已核准部分，其餘列入新的「待核准 Scenario」段落且禁止產生 Task
- **`## 待確認事項`**：`new-issue` 原本允許把非阻塞未知「記錄為待確認事項」，但沒有規定寫在哪、也沒有任何節點負責關掉，寫下去就沉了。現在收斂到 README 固定區段（`TBD-N` 編號，狀態 `待確認` / `已解決` / `不影響本次交付`）。刻意設計為**揭露而非阻擋**：不阻止 `create-pr`，但必須在 PR 原文揭露；`review` 覆核 `已解決` 與 `不影響本次交付` 的理由是否成立

### 變更（`rules/`、`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

- **驗收標準形式改由規模單獨決定**：原規則為「Small + Low 用輕量驗收條件，其餘一律完整 Gherkin」，導致 Small + High 的單檔案修正也要寫 Feature / Scenario / 逐項核准表，文件量遠大於 diff。現改為 **Small 一律輕量驗收條件、Medium / Large 一律完整 Gherkin**，風險不再改變形式。這同時修掉了規範的內部矛盾——原規則本身就違反 `docs/AGENTS.md` 明列的「規模與風險不得互相推導」
- **風險改為決定驗收標準的強度**：Small + Medium / High 維持輕量形式，但每項條件必須寫出失敗路徑、至少一項覆蓋最大風險，並記錄核准 commit 以套用輕量版「規格修訂的查核」（行尾標註 `（待重新核准）`，不需逐項核准表）。這補回放寬後原本會缺失的規格漂移防護
- **相容性**：既有 issue 已將 Small 任務寫成完整 Gherkin 者維持有效，依其實際形式查核，不需改寫，`dev-cycle` 也不會因此退回。本次規則只約束新建立的 issue 與規模變更後的重新規劃

### 修正（`rules/` — 下游建議重新複製）

`rules/AGENTS.md` 與 `AGENTS.zh-TW.md` 是唯一會被寫進 `.windsurfrules` 的檔案，在該環境下 agent 讀不到 `docs/AGENTS.md`，因此兩處措辭漂移實際造成規則弱化：

- **characterization test 漏掉綠燈要求**：原文為「先補上 characterization test 再重構」，缺少 `docs/` 版本的「**並取得綠燈**」，等於允許在紅燈狀態下開始重構
- **外迴圈替代方案漏掉記錄要求**：原文沒有「記錄採用的替代方式」，缺少該要求則無 BDD runner 時的替代選擇無從追溯

另統一三處措辭分歧：等價證據適用範圍（`純文件` / `純文件、格式` / `純文件、排版` → 統一為「純文件、排版或無可執行行為」）、豁免邊界（`docs/` 補上「也不得把假綠燈宣稱為測試通過」）、`略過` → `省略`。

### 重構（`skills/`、`workflows/shared/`）

行為不變，移除對 `docs/AGENTS.md` 的整段複製：

- **`decompose`**（254 → 233 行）：刪除「風險優先決策流程」的完整重述（5 步驟清單、風險來源對照表、垂直切片防誤用段與必答三問），改為要求讀取權威節。保留該 skill 獨有的正反對照範例，並將原本埋在重複清單裡的真實差異獨立寫出——拆解階段是**確認**風險理由是否仍成立，不是重新判定
- **`execute-task`**（198 → 195 行）：等價證據段的兩條完整定義改為一句話摘要加引用，與同檔「假綠燈檢查」的引用模式一致

### 效果

跨檔案完全相同的重複片語由 13 組降至 6 組，且剩餘 6 組全部落在 `docs/AGENTS.md` ↔ `rules/` 這一對——即設計上必須各留一份、且現已逐字一致的那組。`decompose` 與 `execute-task` 對權威規範的複製已完全消除。

## [2.1.1] - 2026-07-27

### 變更（`rules/`、`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

行為與 gate 完全不變，只收攏重複敘述。導入兩個具名用語，把散落各檔的列舉收成單一定義，消除措辭漂移。

- **「紅綠重構證據」**：外迴圈紅燈、單元測試紅燈、最小實作後全綠、重構後全綠四段的合稱。原本這串列舉在 `dev-cycle`、`execute-task`、`review` 逐字複述，`docs/AGENTS.md`、`decompose`、`create-pr`、`rules` 還各有變體且措辭不一致（「實作後全綠」／「最小實作後全綠」）。現在定義於 `docs/AGENTS.md` 與 `rules/`，其餘檔案直接使用該詞
- **「假綠燈」**：以任何方式製造出不代表行為正確的綠燈（刪改測試、mock 掉受測行為、硬編碼答案、空 assertion）。取代原本分散在 `execute-task`、`review`、`rules` 的九項列舉；`execute-task` 的「誠實回報與防作弊檢查」步驟改名為「假綠燈檢查」
- **`git diff` 查核回歸單一真相來源**：2.1.0 把完整指令與三條分支邏輯複製到六個檔案，措辭各有出入。現在只留在 `docs/AGENTS.md`「規格修訂的查核」與 `rules/`（規則檔需自足），五個 skill 改為引用該節
- **Superpowers 樣板去重**：各 skill 不再重複解釋「選用增強、缺少套件不構成阻塞、gate 不降低」——該政策已在 `rules/` 定義，skill 端只保留「可用時優先調用 `{skill}`」

### 效果

六個 skill 合計減少 763 字元（約 2.8%）；`docs/AGENTS.md` 與 `rules/` 因納入定義而增加，全部檔案淨變化約 +168 字元。**主要收益是一致性而非 token**：同一概念先前在六個檔案有六種寫法，正是 `sync-skills.py --check` 抓不到的那類漂移。

## [2.1.0] - 2026-07-27

### 變更（`rules/`、`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

2.0.0 的 gate 對「agent 自行降低標準」與「使用者自主決策」一視同仁，導致小任務與純重構付出不成比例的流程成本。本版把 gate 的對象收斂回 agent，並讓證據強度重新服從既有的規模與風險雙軸。**所有既有 issue 的格式仍然有效**，本版只放寬要求、不新增必填欄位。

- **Gate 豁免機制**（`rules/`、`docs/AGENTS.md`、全部閉環 skill）：使用者明確要求跳過某項 gate 時，agent 必須照做，並在 issue README 的 `## Gate 豁免紀錄` 寫下日期、豁免項目、使用者原話與殘餘風險；`dev-cycle` 依該紀錄放行，`review` 與 `create-pr` 如實揭露而非視為缺失。不得自行推定豁免——沉默、時間壓力或任務看起來很小都不算
- **唯一不可豁免的是誠實回報**：豁免可以跳過流程，但不得把未執行的驗證寫成已通過、未審查的變更寫成已審查。使用者要求刪改測試時照做，但必須記錄真實理由
- **驗收標準依規模與風險分級**（`docs/AGENTS.md`、`new-issue`）：**Small + Low** 改用輕量驗收條件（`AC-1` 起，一句話可觀察結果加可重複執行的檢查方式），不需 Gherkin 語法、Scenario ID 與逐項核准表；其餘組合維持完整 Gherkin。仍須取得使用者明確核准，風險升級時補齊 Gherkin
- **純重構免紅燈**（`rules/`、`docs/AGENTS.md`、`execute-task`、`decompose`、`review`）：紅燈要求只適用於會改變可觀察行為的任務。純重構改以「變更前後執行同一組既有測試皆綠」為等價證據，既有測試不足時先補 characterization test。標為不改變行為即承諾 diff 無行為變更，`review` 會據此查核
- **移除 Gherkin SHA-256，改以 git 見證規格修訂**（`docs/AGENTS.md`、`execute-task`、`decompose`、`review`、`create-pr`、`dev-cycle`）：內容雜湊只對「無法重算 hash 的對手」有效，而 agent 依設計就是唯一的計算者——它同時負責改規格、重算 hash 與判定變更性質，形成自我認證的循環；且自然語言規格本來就該在實作中演進，用防竄改機制約束它是類別錯誤。改為：
  - 核准紀錄記錄 `**核准 commit**` 與**逐 Scenario** 的核准日期與狀態（`已核准` / `待重新核准`），取代單一 hash
  - 查核改用 `git diff {核准 commit}..HEAD -- docs/issues/issue-{ID}/README.md`。見證者是 git 而非 agent，輸出是可讀的 diff 而非布林值，判定交給 reviewer 覆核同一份 diff
  - 差異未觸及 Gherkin 即直接繼續；改變條件、動作或預期結果時**只有受影響的 Scenario** 退回重新核准，其餘不受牽連；純措辭調整於 Timeline 補記即可
  - 明文寫入「規格在實作中被修訂是外迴圈的預期結果，不是違規」，與 kit 既有的 Timeline 保留原則一致
- **Review artifact 不綁特定平台**（`docs/AGENTS.md`、`review`、`dev-cycle`）：優先使用專案的 code review 平台（GitHub、GitLab、Gitea 等）；平台不可用、無權限或純本機流程時，改寫入 `docs/issues/issue-{ID}/review-{HEAD 前 7 碼}.md` 並隨變更提交。兩者都必須含 Reviewed HEAD SHA 與獨立 reviewer，兩種方式都無法完成時才輸出 `UNPERSISTED`
- **BDD runner 不再是硬性工具依賴**（`rules/`、`docs/AGENTS.md`、`execute-task`、`decompose`）：專案沒有 BDD runner 時，以標註 Scenario ID 的整合或端對端測試充當外迴圈。缺少特定工具不構成省略外迴圈的理由

### 相容性與遷移

除核准紀錄外，驗收標準、Proof of Test 與 review artifact 的既有格式全部保持有效，本版只增加可選路徑。既有 Small issue 若已寫完整 Gherkin，不需改寫成輕量格式。

**唯一需要轉換的是 2.0.0 建立的 `## Gherkin 核准紀錄`**：`**狀態**`、`**核准日期**`、`**Scenario IDs**`、`**Gherkin SHA-256**` 四個欄位改為 `**核准 commit**` 加逐 Scenario 核准表。轉換為機械式改寫，核准來源與已取得的核准本身不受影響；`**核准 commit**` 填寫承載該次核准內容的 issue 文件提交（未提交時填 `待提交`，首次提交後回填）。

`docs/AGENTS.md` 更新至 v1.7。

## [2.0.0] - 2026-07-26

### 破壞性變更（`rules/`、`docs/`、`skills/`、`workflows/shared/` — 下游更新前需檢查）

開發閉環改為 Gherkin BDD 外迴圈與 TDD 內迴圈，並以可持久化證據阻止 Agent 跳過需求核准、失敗測試、獨立審查或 PR 驗收。既有 issue 若缺少下列資料，`dev-cycle` 會退回對應階段補齊，不再依舊格式直接推進：

- README 中具唯一 Scenario ID 的 Gherkin 驗收劇本
- 核准狀態、日期、來源、完整 Scenario ID 集合與 Gherkin SHA-256
- BDD 紅燈、單元測試紅燈、最小實作後全綠及重構後全綠證據
- 對目前 PR HEAD 的獨立 review artifact
- 與核准 Scenario 集合完全一致的 PR Proof of Test

`execute-task`、`review`、`create-pr` 的輸入與完成契約因此比 1.x 嚴格。下游若有依賴舊版任務格式、只記錄「測試通過」、使用待測 checkbox 作為 PR 驗證，或未保存 review 結果，更新前需先調整。

### BDD + TDD 硬性閉環

- **需求規格化**（`new-issue`、`docs/AGENTS.md`）：一次只問一個問題，取得使用者明確核准後，將驗收標準寫成具 Scenario ID 的 Gherkin；以 SHA-256 綁定核准內容，Given / When / Then 異動後必須重新核准
- **雙迴圈拆解**（`decompose`）：每個 Scenario 映射至 BDD feature / Step Definitions、底層單元測試、預期紅燈原因、最小 production code 與重構後回歸命令
- **紅綠重構狀態機**（`execute-task`）：沒有相關 BDD 紅燈與單元測試紅燈前禁止修改 production code；最小實作與重構後都必須取得全綠證據
- **測試防作弊**（`execute-task`、`review`）：禁止為取得綠燈而刪除、略過、弱化或註解測試，也禁止過度 mock、硬編碼答案或空 assertion
- **雙重審查**（`review`）：要求獨立 reviewer、架構符合度、至少三個破壞性邊界案例，以及包含 Reviewed HEAD SHA 的持久化 PR review / comment
- **測試通過證明**（`create-pr`）：PR Proof of Test 必須完整覆蓋核准 Scenario 集合，並附 Gherkin 原文、hash、實際成功命令及結果
- **跨階段防繞過**（`dev-cycle`）：以 Gherkin 核准、紅綠燈證據、目前 HEAD review 與完整 Proof of Test 判斷下一階段

### Superpowers 相容策略

Superpowers 改為選用的流程增強套件，不是執行期必要依賴：

- 已安裝時優先使用 `brainstorming`、`writing-plans`、`test-driven-development`、`requesting-code-review`、`verification-before-completion`
- 未安裝時由本 kit 的 skills 執行內建等價流程，所有核准、測試、獨立審查與完成 gate 維持強制
- README 新增核心 skill 對應、建議輔助 skills 與五個平台的完整套件安裝入口
- PRD 中不存在的 skill 名稱改為可執行能力映射，不形成無法安裝的外部依賴

### 下游更新

- 建議重新複製 `rules/AGENTS.md` 或 `rules/AGENTS.zh-TW.md`
- 重新複製 `skills/` 或其對應的 `workflows/shared/`
- 以新版 `docs/AGENTS.md` 更新 issue 文件規範
- 既有進行中 issue 應先補齊 Gherkin 核准紀錄與雙迴圈證據，再啟用新版 `dev-cycle`
- Superpowers 可選擇不安裝；若安裝，建議使用完整套件而非散裝複製單一 skill

## [1.5.0] - 2026-07-23

### 變更（`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

強化 skill 的輸入證據、完成判準與跨文件狀態回寫，降低 Agent 提前完成、破壞契約或產生無證據內容的風險。

- **契約安全**（`code-simplify`）：公開 API、跨模組、DI、反射／序列化、override 與 callback 簽章優先於簡化規則；無法證明安全時保留原狀
- **文件單一真相來源**（`docs/AGENTS.md`、`new-issue`）：Small／Medium／Large 的初始文件集合、README 連結、Timeline 與 Agent 工作時序保持一致；`new-issue` 改為引用權威規範並使用完整性 gate
- **Task 完成閉環**（`execute-task`）：完成判準、必要驗證、原任務狀態、驗證證據、README Timeline 與 Changelog 全部回寫後才能宣稱完成；移除未命名的獨立實作報告與程式碼副本
- **拆解覆蓋責任**（`decompose`）：每個 Task 新增完成判準、驗證方式、覆蓋項目與責任角色，並檢查需求、交付成果及風險證據都有唯一責任 Task
- **Shell 安全引用**（`git-squash`）：所有動態參數使用 POSIX 單引號，正確處理內含單引號及 `$()`、backtick、環境變數與雙引號
- **PR 證據追溯**（`create-pr`）：Why、How、變更與測試聲明都必須有來源；沒有測試證據時明列未執行項目、原因與殘餘風險

### 相容性

Skill 名稱、目錄結構與 frontmatter description 保持不變。`execute-task` 與 `create-pr` 的輸出契約更嚴格，下游若有依賴舊版實作報告或固定 PR placeholder，更新前應先調整整合方式。

## [1.4.1] - 2026-07-22

### 變更（`rules/` — 下游建議重新複製）

- 將工作流程分級同步改為「規模 + 風險」雙軸：規模決定流程重量，風險決定驗證順序，兩者不得互相推導
- 補上契約驗證、資料盤點、效能實驗、回歸保護網與垂直切片的選擇條件，並明訂垂直切片不是風險優先的預設答案
- `AGENTS.md` 與 `AGENTS.zh-TW.md` 已同步更新，章節數量與順序保持一致

## [1.4.0] - 2026-07-22

### 變更（`docs/`、`skills/`、`workflows/shared/` — 下游建議重新複製）

Issue 評估從單一規模分級改為「規模 + 風險」雙軸，並加強風險優先提示，避免 Agent 將垂直切片當成預設答案。

- **雙軸分工**：`**分級**`（Small / Medium / Large）只決定文件數量、任務清單來源與是否執行 `decompose`；新增 `**風險**`（Low / Medium / High），只決定任務順序、首要驗證與必要證據。Small + High 不增加文件，Large + Low 仍執行拆解
- **風險決策流程**：先辨識最大未知或失敗後果，再比較契約驗證、資料盤點、效能實驗、回歸保護網、垂直切片與一般相依順序；文件必須記錄最大風險、選擇理由及可重複確認的完成證據
- **垂直切片防誤用**：只有端到端整合或使用者行為是最大未知時才採用；外部契約本身未知時優先最小真實請求，資料樣態未知時優先資料盤點與 dry run
- **證據保存**：`execute-task` 執行首要驗證時，必須輸出實際命令結果、測試輸出、樣本觀察或等效資訊，不得只宣稱「已驗證」

### 相容性

既有 `**分級**` 欄位與 `dev-cycle` 分流邏輯保持不變。舊 issue 缺少 `**風險**` 時不自動推測，只有重新規劃或新增步驟時才補評估。

## [1.3.4] - 2026-07-21

### 變更（`skills/`、`workflows/shared/` — 下游建議重新複製）

四個「生成可複製內容」的 skill 統一加上檔案路徑規範，並改善 `git-squash` 的指令複製體驗。

- **相對路徑規範**（`review`、`create-pr`、`create-commit`、`git-squash`）：產出內容中的檔案路徑一律使用相對於 repo root 的路徑（如 `src/auth/login.ts`），不得使用絕對路徑或 `~` 開頭；需指出具體位置時附行號（如 `src/auth/login.ts:42`）。這些內容會貼到 PR、issue 或聊天工具供他人在不同環境閱讀，絕對路徑無法對應，也會洩漏本機目錄結構
- **`git-squash` 指令拆分**：合併方案的三個步驟改為**各自獨立的 code block**（原本是巢狀清單中的行內指令，複製時會沾到說明文字），並明文禁止合併成單一 block；Step 3 改用兩個 `-m`（subject + body），已實測可完整保留 `#` 開頭的 issue 編號

## [1.3.3] - 2026-07-21

### 修正（`skills/`、`workflows/shared/`、`docs/` — 下游建議重新複製）

以模擬 issue 目錄乾跑 `dev-cycle` 的分級判定後，修正兩個會實際卡住流程的漏洞：

- **`dev-cycle` 分級回推規則不完備**：舊規則（只有 README → Small；有 plan 但無 requirement-analysis → Medium；四件套齊全 → Large）在六種常見檔案組合中有三種無法判定（如 `README + requirement-analysis`、`README + plan + requirement-analysis`），會導致舊 issue 卡在分級判定。改為三條互斥且完備的有序 fallback：有分析文件 → Large；否則有 implementation-plan → Medium；否則 Small
- **Small 範本把「已完成」寫死**：`docs/AGENTS.md` 輕量級 README 範本的 `**狀態**` 欄原本固定為「已完成」，但 `new-issue` 是閉環第一步，實作尚未開始；且 `dev-cycle` 需依此欄位追蹤進度。改為 `{狀態}` 佔位並加註不得預先標記完成

### 文件

- `docs/AGENTS.md`：新增 `## 修訂紀錄 (Changelog)`（此前僅要求其他文件撰寫、自身缺漏），metadata 更新至 v1.2
- `docs/usage.md`：註明完整七步示範為 Large 路徑、Small / Medium 跳過 `decompose` 走六步；`dev-cycle` 章節補上分級分流說明
- `skills/README.md`：維護紀錄補記 `dev-cycle` 加入與本輪變更

## [1.3.2] - 2026-07-21

### 變更（`scripts/`、`workflows/README.md` — 下游若未複製 scripts 可略過）

補上守門機制的缺口：`workflows/README.md` 不在同步腳本的複製範圍內，其描述文字過去只能靠人工比對，實際已累積漂移。

- `scripts/sync-skills.py --check` 新增 `check_workflow_readme()`：驗證 `workflows/README.md` 的 Shared Workflows 清單與 `skills/` 一一對應，且每條描述等於對應 `SKILL.md` `description` 的第一句；可偵測描述漂移、漏列、多列孤兒三種情況
- `workflows/README.md`：修正啟用檢查後抓到的 5 條既有漂移（`create-commit` 仍寫著 commit convention 1.0.0、`new-issue` 停留在舊描述等），並加註此清單的維護規則
- `CLAUDE.md`：Conventions 新增 description 撰寫原則（同時寫出做什麼與何時使用）與 `workflows/README.md` 清單的首句約定

CI 既有的 `sync-skills.py --check` 步驟會自動套用新檢查，無需調整 workflow 設定。

## [1.3.1] - 2026-07-21

### 變更（`skills/`、`workflows/shared/`、`docs/AGENTS.md` — 下游建議重新複製）

針對 AI agent 的載入機制優化 skill 文件：`description` 是唯一常駐於 context 的部分，也是 agent 判斷「是否要載入整份 skill」的唯一依據，因此補齊觸發時機與適用範圍。

- **description 補齊觸發條件**：
  - `decompose`：明示**僅適用 Large**，agent 不必載入整份 body 即可排除 Small / Medium 的誤觸發
  - `create-pr`：`peer-request`（非通用術語）更正為 **Pull Request**，內文與 `workflows/README.md` 的殘留一併清除
  - `new-issue`：補上產出位置與觸發時機、三級產出說明
  - `create-commit`：補上 Conventional Commits 與「已 git add 後使用」
- **`decompose` 範本去重**：Output 範本中逐字重複的 Phase 2 結構改為結構說明，並加註「不要因為範本只列兩個 Phase 就固定產出兩個」（189 → 167 行）
- **分級規範 single source**：`docs/AGENTS.md`「文件動態分級規範」標示為唯一權威定義，`dev-cycle`、`execute-task` 內的分級表標注為摘要並指向該節

未引入多檔案 progressive disclosure：`sync-skills.py` 為單檔逐位元組複製，SKILL.md 若引用外部檔案會在其他平台的 workflow 端斷鏈。

## [1.3.0] - 2026-07-21

### 變更（`skills/`、`workflows/shared/`、`docs/AGENTS.md` — 下游建議重新複製）

為任務切分加入「風險優先」原則，避免 Phase / 步驟被切成技術分層而把整合風險留到最後。深度依分級遞減。

- `decompose`（Large）：新增「Phase 切分原則」——**Phase 1 應優先打通風險最高、假設最未經驗證的那條路徑**，垂直切片為手段而非目的；依未知的類型（外部整合／重構／資料遷移／需求已凍結）給出對應切法，並附正反對照。需求文件標為「未知／待確認」的事項即為排序第一依據
- `docs/AGENTS.md`（Medium / Large）：`implementation-plan.md` 章節新增「實作步驟的排序原則」，未經驗證的假設應排在最前面
- `new-issue`：新增分級自我校驗——規劃 Medium 步驟時若發現未知大到需要獨立探索階段，應升級為 Large 並補齊分析文件
- `docs/usage.md`：示範的 decompose 產出由技術分層改為垂直切片，與新原則一致

Small 級別不受影響。

## [1.2.0] - 2026-07-21

### 變更（`skills/`、`workflows/shared/`、`docs/AGENTS.md` — 下游建議重新複製）

依 issue 分級決定是否需要 `decompose`，修正 Small 級別在閉環中缺少任務清單來源、以及 Medium 級別把實作步驟寫兩遍的問題。

- `docs/AGENTS.md`：新增「任務清單來源」對照表；分級**必須**寫入 `README.md` 結尾 metadata 的 `**分級**` 欄位（兩份 README 範本已加上該欄位）；明訂 Small / Medium 不再產生額外的分解文件
- `new-issue`：將評估出的分級寫回 README；要求實作步驟寫成可直接執行的任務清單（每項有明確產出與完成判準）
- `dev-cycle`：新增「分級判定」小節，僅 Large 觸發 `decompose`，Small / Medium 直接進入 `execute-task`；舊 issue 缺少 `**分級**` 欄位時可由現有檔案回推並補寫
- `decompose`：新增「適用範圍」，標明僅適用 Large
- `execute-task`：description 與 Input 改為依分級查表取得任務清單，不再寫死 Implementation Plan Decomposition

### 下游更新注意事項

既有 issue 文件不需回頭補 `**分級**` 欄位，`dev-cycle` 會依實際存在的檔案自動回推；但新建立的 issue 一律會帶此欄位。

## [1.1.0] - 2026-07-06

### 變更（`skills/`、`workflows/shared/` — 下游建議重新複製）

- `execute-task`：新增「確認工作分支」為第一步，明定分支命名規範（`issue-{ID}` 開頭，可加描述後綴）
- `dev-cycle`：完成階段新增 issue 文件收尾動作（README 狀態、timeline 補記）；明示推進模式為全自動執行（直接 commit、直接建 PR），`create-commit` 的人工把關僅適用於單獨呼叫
- README 開發閉環章節註明 `git-squash` 為閉環外的獨立輔助工具

## [1.0.0] - 2026-07-06

首個正式版本，作為下游專案的更新基準點。

### 現有內容盤點

- **`rules/`**：AI 行為核心規則，中（`AGENTS.zh-TW.md`）英（`AGENTS.md`）雙版，各 10 章節
- **`skills/`**：9 個技能——`new-issue`、`decompose`、`execute-task`、`code-simplify`、`create-commit`、`create-pr`、`review`、`git-squash`、`dev-cycle`，構成完整開發閉環
- **`workflows/shared/`**：與 skills 一一對應的 9 個跨平台工作流（由 `scripts/sync-skills.py` 自動同步）；`workflows/antigravity/` 另有平台特定 workaround
- **`docs/`**：下游 issue 文件規範（`AGENTS.md`）、使用指南（`usage.md`）、實體文件模板（`_templates/`）、五平台安裝指南（`setup/`）

### 本版新增（2026-07-06）

- `scripts/sync-skills.py` 新增 `--check` 模式：驗證配對同步、偵測孤兒工作流、檢查雙語規則章節數
- 新增 `scripts/check-links.py` 與 GitHub Actions CI，於 push / PR 時自動執行檢查
- 新增本 CHANGELOG 與版本策略
- 移除誤入版控的 MCP memory 資料庫並補上 `.gitignore`
- 修正 `workflows/README.md` 漏列 `dev-cycle`、`new-issue` 描述不一致等文件矛盾

### 沿革（1.0.0 之前的里程碑）

- **2026-06-29**：README 新增 Claude Code 下游專案掛載規則（`@AGENTS.md` 匯入法）
- **2026-06-20**：新增 `sync-skills.py` 自動同步腳本、實體文件模板；`new-issue` 實作任務動態分級
- **2026-06-02**：新增 `git-squash` skill 與 workflow
- **2026-05-28**：新增 `dev-cycle` orchestration skill 與使用指南 `usage.md`
- **2026-05-18**：新增五平台安裝指南與 `CLAUDE.md` 維護指引
- **2026-05-08**：建立 `skills/` 目錄結構
- **2026-04-16**：初始版本（`rules/` 與 `workflows/`）
