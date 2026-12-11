# AGENTS.md

本檔是維護本 kit 的指引，各 agent 直接讀取，Claude Code 經 `CLAUDE.md` 的 `@AGENTS.md` 匯入。`rules/AGENTS.md` 與 `docs/AGENTS.md` 是提供給下游專案的產品，不是本 repo 的維護指引。

## Repository Nature

本 repo 的產品是 Markdown 規則、技能與下游文件規範，另有 Python／Bash 維護腳本，無 package manager。

修改後執行：

```bash
python3 scripts/check-kit.py
python3 scripts/check-links.py
bash -n scripts/install.sh
python3 scripts/test-install.py
python3 scripts/test-evidence.py
```

流程語意另依 [workflow-regression](docs/workflow-regression.md) 在目標宿主的新 session 驗證。靜態檢查或 Git fixture 成功不能宣稱 agent 行為通過；未實跑與環境限制寫入驗證狀態。

## 檔案責任

| 位置 | 維護責任 |
|---|---|
| `rules/` | 通用行為原則、issue 流程觸發入口；本 kit 自身也遵守 |
| `skills/` | 各階段輸入、操作、完成判準與輸出；各平台直接安裝 |
| `docs/AGENTS.md` | 下游文件入口、分級與風險、核心欄位、流程契約版本 |
| `docs/agents/` | 按階段載入的核准、驗證、review 規範及範本 |
| `docs/agents/project.md` | 下游專案客製；上游更新保留此檔 |
| `scripts/` | kit 檢查、安裝與回歸工具 |
| `INSTALL.md` | 給 AI agent 執行的安裝、初始化與更新步驟 |

`docs/AGENTS.md` 是下游產品，不要求本 kit 每次維護都建立 issue。完整行為定義放權威參考檔，技能保留可執行步驟與指向該定義的 gate。

## 範圍

本 kit 是 AI coding agent 與專案之間的流程契約：agent 換一個專案，仍用同一套可驗證的方式把 issue 從需求帶到合併。只對單一專案有意義的內容，放該專案的 `docs/agents/project.md`。

新增規則、gate、技能或檢查腳本前確認兩件事：至少一個下游專案已經發生對應的問題，或 kit 的規則互相矛盾；而且 project.md 的登記解決不了。覆審時構造出來的寫法不算實際案例。

改變 agent 行為的版本，先在至少一個下游專案的實際 issue 用過再推送發布：做法見 [workflow-regression「下游試用」](docs/workflow-regression.md#下游試用)，結果記在該 kit issue 的 evidence 檔。只改文字的修訂直接發布。

**檢查工具防護的對象**是疏忽與誤用：

- 照撰寫規範寫，卻改到審查過的內容，或渲染後讓審查過的內容看不到、變形：屬缺陷，修正。
- 被審查版本先違反撰寫規範，之後的提交才能利用：登記為已知限制，由撰寫規範與獨立審查把關。歸入這一類由使用者決定。
- 檢查器辨認不出的形狀判需重審。

**刻意不管**：

| 不管什麼 | 去處 | 重新評估的條件 |
|---|---|---|
| 專案的寫作習慣、收尾慣例、哪些算文件債 | project.md | 三個以上專案登記同一條慣例 |
| 語言、框架、CI、部署方式與一般開發原則 | project.md 或專案自己的規範 | 無 |
| 對抗刻意造假 | 撰寫規範、獨立審查、已知限制 | 下游實際出現一次造成錯誤結論的案例 |
| plugin／marketplace 散布 | `install.sh` 與 INSTALL.md | 標準收斂且主要平台原生支援，或出現維護者以外的採用者 |
| 文件的 HTML 閱讀版 | 不做 | 逐題確認改在沒有選項預覽的宿主進行 |
| 審查報告合併後移出主幹 | 報告留在主幹，理由見 [issue #20](docs/issues/issue-0020/README.md) | 下游實際出現一次舊報告留在工作樹而造成錯誤結論或搜尋干擾的案例 |
| 審查通過後的文字修正延後或不修、issue 目錄外文件的去處 | 使用者逐案決定；目錄外文件的固定做法登記在 project.md，理由見 [issue #21](docs/issues/issue-0021/README.md) | 下游實際出現一次延後的修正沒做而造成錯誤結論或缺陷，或三個以上專案登記同一種審查後目錄外文件的做法 |
| 平台操作、跨專案彙總 | 專案或個人的技能、懸置掃描 | 無 |

## 維護規範

- 修改規則、技能、本檔或 docs/agents/ 前使用 [writing-rules](skills/writing-rules/SKILL.md)。新增內容先檢查能否擴充既有檔；歷史原因主要放維護紀錄。
- Markdown、commit 與 PR 使用繁體中文；英版 rules 例外。日期區分本次系統日期、歷史事件與未來窗口，不能全部改為今天。Commit 不加入 `Co-Authored-By: Claude`。
- `SKILL.md` 必須有 YAML frontmatter 的 `name:` 與 `description:`；name 與目錄同名，description 同時說用途與觸發時機。
- 引用下游核心規範的技能宣告最低流程契約，不與文件編輯版本同步跳號。相容版本也須檢查引用章節與語意。改 `docs/AGENTS.md` 或 `docs/agents/` 時，純文字修訂只升文件版本；新增相容能力升流程契約 minor，不相容的語意或結構改變升 major（定義在 docs/AGENTS.md「核心層齊備性檢查」）。
- 雙語 rules 一起改，`##` 章節數與順序對應；check-kit 只查結構，語意同步另覆核。
- issue 的任務與證據各有唯一來源；狀態與 Git 證據修正時同步檢查 dev-cycle、執行、review 與 PR 分支。使用者可明確豁免流程，但不能豁免誠實回報。
- 各階段預設走本地流程；Superpowers 只在使用者明確要求時使用，產物位置與 gate 仍依本 kit。對應關係：brainstorming 對應需要探索的新需求；writing-plans 對應 decompose；test-driven-development 對應 execute-task；requesting-code-review 對應 review；verification-before-completion 對應 create-pr。已有核准或等價證據不因引擎切換失效。
- 安裝路徑維護在 rules/README.md、skills/README.md 與 install.sh targets_for()，check-kit 驗證一致性；外部工具設定在 docs/setup/tools.md。README 與 usage 僅引用路徑說明。
- 改流程時檢查 README.md、docs/usage.md、範本與檢查清單；check-kit 不驗證敘述語意。新增規則在 [rule-verification-status](docs/rule-verification-status.md) 記可指認的驗證來源，未實跑保留「僅靜態撰寫」。
- 改部署行為時，以暫存專案驗證升級、客製保留、衝突時不部分寫入、dry-run 與 symlink；本機真實平台及下游專案不作測試目標。安裝、初始化或更新的指令與行為變動時，同步 INSTALL.md。
