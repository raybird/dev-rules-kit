# 各平台的派工方式

2026-12-24 查證。參數以本 session 實際的工具定義為準，與下表不同時依工具定義。

| 平台 | 派工 | 模型 | 強度 | 續派給同一個 subagent |
|---|---|---|---|---|
| Claude Code | `Agent` | `model`，填別名 | `effort` | `SendMessage`，填 agent 的 ID 或名稱 |
| Codex | `spawn_agent`，`fork_turns` 用 `none` | `model` | `reasoning_effort` | `followup_task` |
| Antigravity CLI | `invoke_subagent` | `Model`，從選項中挑，名稱含強度 | 併在 `Model` 的名稱裡 | `send_message` |
| OpenCode | `subagent` | `model`，填 `provider/model` | `model` 後面接 `#variant` | 再次呼叫 `subagent`，帶原本的 `sessionID` |

- **可選的模型**：Claude Code 與 Antigravity CLI 看派工工具的選項；Codex、OpenCode 用列出模型的工具查，OpenCode 的 variant 因模型而異。模型清單列得出來不代表額度與認證可用，以試派結果為準。
- **填入模型與強度**：這些工具都要求使用者明確指定才更改預設。第 1 節的確認就是這個指定，派工時照填。
- **Antigravity CLI 的寫入權限**：實作者與審查者要改檔、執行命令，先用 `define_subagent` 定義開啟 `EnableWriteTools` 的類型再派；要讓實作者派機械性工作時另開 `EnableSubagentTools`。
- **Antigravity CLI 的非互動模式**：以 `-p` 執行時，沒有放行的命令會直接被拒絕。先在 `permissions.allow` 放行專案的測試與 Git 命令，一次執行一個命令；串接或命令替換可能比對不到放行規則。
- **Codex 的下一層派工**：subagent 可能以沒有使用者明確指示為由拒絕再派，機械性工作改由顧問派出。
- **表中沒有的平台**：本 session 的工具能派 subagent、指定模型並續派時，照工具定義進行；缺少派工工具時依第 1 節回報不支援。
