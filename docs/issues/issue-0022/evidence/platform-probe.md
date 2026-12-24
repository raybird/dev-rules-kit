# 平台派工能力查證

查證日期：2026-12-24，Linux。方法：讀官方文件，再於空目錄以非互動模式各跑一次小測試，要求主代理列出派工工具的參數、派一個只回一個字的 subagent，再對同一個 subagent 續派。實際使用的模型以各平台的本機 session 紀錄核對，不採信模型自述。Claude Code 沒有另跑測試，依工具定義與既有 session 紀錄判斷。

## 結果

| 平台 | 派工工具 | 模型 | 推理強度 | 續派 |
|---|---|---|---|---|
| Claude Code 2.1.357 | `Agent` | `model`，只收別名 | `effort` | `SendMessage` |
| Codex 0.180.0 | `spawn_agent` | `model` | `reasoning_effort` | `followup_task` |
| Antigravity CLI 1.6.3 | `invoke_subagent` | `Model`，名稱含強度 | 併在 `Model` 的名稱裡 | `send_message` |
| OpenCode 2.6.7 | `subagent` | `model`，格式為 provider/model | 接在 `model` 後面的 `#variant` | 再次呼叫並帶 `sessionID` |

Codex、Antigravity CLI、OpenCode 的測試都派出 subagent 並續派成功：

- Codex：指定與主代理不同的模型與強度，subagent 的 session 紀錄兩個回合都是指定值。
- Antigravity CLI：指定與主代理不同的模型與強度，subagent 的對話資料庫含指定的模型名稱。
- OpenCode：續派成功的那次與主代理用同一個模型；另一次指定不同模型，subagent 的 session 紀錄是指定的模型。沒有測 `#variant`。

## 使用者沒有明確指定時的限制

四個平台的工具說明都限制主代理自行更改：

- Claude Code：`effort` 只在使用者或技能等指示明確要求時設定；比主代理更貴的模型也要明確要求。
- Codex：使用者沒有明確要求不同模型時不設 `model`。
- Antigravity CLI：預設沿用主代理的模型，除非使用者明確要求。
- OpenCode：使用者沒有明確要求時不設 `model`。

## subagent 再派 subagent

| 平台 | 依據 | 狀態 |
|---|---|---|
| Claude Code | 官方文件寫預設最多三層；既有 session 紀錄有 subagent 派工 | 已有實例 |
| Codex | `spawn_agent` 的說明寫 subagent 可以再派 | 沒實跑 |
| Antigravity CLI | 官方文件寫最多 10 層；自訂 subagent 類型要開啟 `EnableSubagentTools` | 沒實跑 |
| OpenCode | 官方文件寫內建的 `general` 不能再派，但測試中 `general` 自述有 `subagent` 工具，兩者不一致 | 沒實跑 |

## 其他限制

- 模型清單列出的模型不代表能用：OpenCode 測試時，清單中有 provider 回報額度不足、認證失效或逾時。正式派工前需要試派。
- Antigravity CLI 的 `agy models` 列出的部分模型，不在 `invoke_subagent` 的選項裡。
- Cursor 沒有查證。

## 來源

- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Codex subagents](https://developers.openai.com/codex/subagents)
- [OpenCode agents](https://opencode.ai/docs/agents/)
- [Antigravity subagents](https://antigravity.google/docs/subagents/)
