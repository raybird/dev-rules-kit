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
- OpenCode：指定與主代理不同的模型、以及以 `#high` 指定強度的兩次，subagent 的 session 紀錄都是指定值；續派成功的那次與主代理用同一個模型。可用的 variant 因模型而異，可以用它的模型查詢工具列出。

## 使用者沒有明確指定時的限制

四個平台的工具說明都限制主代理自行更改：

- Claude Code：`effort` 只在使用者或技能等指示明確要求時設定；比主代理更貴的模型也要明確要求。
- Codex：使用者沒有明確要求不同模型時不設 `model`。
- Antigravity CLI：預設沿用主代理的模型，除非使用者明確要求。
- OpenCode：使用者沒有明確要求時不設 `model`。

## subagent 再派 subagent

| 平台 | 結果 | 依據 |
|---|---|---|
| Claude Code | 可以 | 既有 session 紀錄有 subagent 派工；官方文件寫預設最多三層 |
| Codex | 工具有開放，但實測時第二層拒絕派工 | subagent 回報：上層轉述的要求不算使用者的明確指示，所以沒有派。只測一次 |
| Antigravity CLI | 可以 | 以 `define_subagent` 定義 `EnableSubagentTools` 為 true 的類型後，第二層派出第三層並收到回覆 |
| OpenCode | 可以 | 內建的 `general` 派出下一層，三層 session 的 parent 相連；官方文件寫 `general` 不能再派，與實測不同 |

Codex 的實作者因此可能派不出 reviewer，由顧問直接派。

## 其他限制

- 模型清單列出的模型不代表能用：OpenCode 測試時，清單中有 provider 回報額度不足、認證失效或逾時。正式派工前需要試派。
- Antigravity CLI 的 `agy models` 列出的部分模型，不在 `invoke_subagent` 的選項裡。
- Cursor 沒有查證。

## 來源

- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Codex subagents](https://developers.openai.com/codex/subagents)
- [OpenCode agents](https://opencode.ai/docs/agents/)
- [Antigravity subagents](https://antigravity.google/docs/subagents/)
