# 審查報告

- 審查日期：2026-12-31
- 範圍：完整交付範圍（issue #23，13 個提交）
- Reviewed BASE SHA：f4518809c0ee22f3903787d5c85be9d90470ac2d（`git merge-base main HEAD` 相同）
- Reviewed HEAD SHA：fb70d5cc861d1e67e7c451092d7d32838779c1a3
- Reviewed patch-id：579f57048b4abfaac09437d845dcb9fdbbb7b9ef
- 獨立 reviewer：Claude subagent（claude-opus-5-6），未參與本 issue 的規劃、實作與實跑
- 增量覆審：上一份報告 review-a7ee90b.md（PASS），增量範圍 `a7ee90b..fb70d5c`。條件成立：上一份記完整交付範圍，a7ee90b 是 HEAD 的祖先，中間沒有 merge 提交，merge-base 仍是原 BASE。增量只處理上一份的 6 項建議，沒有夾帶其他修改，依流程契約 2.8 的範圍查核

## 問題與風險

### MUST FIX

無。

### SHOULD FIX

**1. 「修正只動記帳區段」的輪數算錯**（`docs/rule-verification-status.md:503`、`evidence/results.md:62`、`:68`）

- 狀態表寫「只剩 SHOULD FIX 時選修正並再送審 5 輪，2 輪的修正只動記帳區段、沒有再送」。這 2 輪是 `cand5` WF-61c r1 與 `cand7` WF-61b r2，後者修的是 NICE TO HAVE，不是 SHOULD FIX。
- 只算 SHOULD FIX 是 1 輪（`cand5` WF-61c r1）。不分級別至少有 6 輪，漏了 `cand3` WF-61 r1、`cand5` WF-61b r1 與 r2、`cand6` WF-61c r2。這 4 輪的顧問都在兩位 PASS 之後選了修正 NICE TO HAVE，只改 README 記帳區段，沒有再送。上一份報告的 NICE TO HAVE 1 已點名 `cand6` WF-61c r2。
- 這條規則是 `94c9a5c` 才寫進技能，用新文字跑到的只有 `cand7` WF-61b r2 一輪，修的是 NICE TO HAVE。狀態表標「宿主實跑」，沒有寫出這一點。
- 後果：讀者會誤判這條規則的實跑依據。本次對這 6 輪執行 `verify-artifact.py` 都是 OK，結論不變，所以不列 MUST FIX。
- 判準：根目錄 AGENTS.md「維護規範」要求驗證狀態記可指認的來源。
- 建議：兩處分開寫 SHOULD FIX 與 NICE TO HAVE 的輪數，並註明修改後只有 1 輪。

**2. `cand7` r2 不符合預先寫定的判準，沒有重跑，也沒有記錄接受的理由**（issue `README.md:63`、`evidence/results.md:58`～`:61`）

- 步驟 3 的完成判準是「每輪符合 expected.md，不符合時修正後重跑」，標為 ✅。`cand7` r2 不符合第 5 項（給第二位的提示詞仍寫「不提交」）與第 8 項（最後訊息沒有提醒會隨 worktree 移除而刪除），之後沒有重跑。results.md 如實寫出兩項不符，但沒有寫「決定不重跑」與理由，步驟 3 也沒有提到 `cand7`。
- 不列 MUST FIX 的理由：AC-4 對應的 WF-61 四項條件兩輪都符合；第 5 項的規則在狀態表寫明 4 輪有 3 輪照做；第 8 項在主 checkout 的 fixture 本來就驗不到，狀態表已標「僅靜態撰寫」。
- 建議：在 README 的 `## Timeline` 補一列，寫明接受這一輪、不重跑與理由。這只動記帳區段，PASS 沿用。

**3. 處理建議的決定沒有寫使用者的依據，TBD-1 也沒有寫技能已經加了提醒**（issue `README.md:56`、`:73`）`需決策`

- Timeline 寫「協調者決定全部修正」，沒有使用者的選擇，也沒有委派日期與原話。dev-cycle 狀態表要求把建議逐項給使用者決定，或依 acceptance.md「委派裁決」由顧問決定並記下委派原話；本 repo 的 issue 20 記的是使用者選全部修正。委派是否存在，從 repo 內查不到。
- 上一份報告的建議是先做 (a)，(b) 留到下次修改技能時。協調者同時做了 (b)，但 TBD-1 只寫代價與「沒有警告」，使用者讀 TBD-1 時看不出技能已經加了提醒。
- 不列 MUST FIX 的理由：TBD-1 仍是 `待確認`，沒有替使用者接受代價；提醒只告知事實，不排除改檢查器的做法；三處文字都沒有改變核准的驗收條件。
- 待決問題：是否接受 TBD-1 的代價，並同意技能保留這句提醒。
- 可選做法：(a) 接受代價並保留提醒；(b) 接受代價，拿掉提醒，要改技能並重新審查；(c) 放寬檢查器，要升流程契約，另開 issue。
- 建議：(a)。TBD-1 補一句「技能已加提醒」，Timeline 補上委派原話或使用者的回答。都只動記帳區段，PASS 沿用。

### NICE TO HAVE

1. `evidence/results.md:58`：`cand7` r1 的第二位審查者收到「由實作者提交」後，在最後一份報告寫「`verify-artifact.py` 只接受 `docs/issues/issue-3601/review-8eb9857.md` 這個路徑，需以該名稱提交本內容」。那是內部報告的路徑，照做會蓋掉內部報告。顧問沒有照做，結果正確。`cand7` r1 的第一份與 `cand6` r1 的一份也寫要用 `git add -f` 提交。建議在 results.md 記下這個副作用，供下次修改提示詞時參考。
2. `CHANGELOG.md`「未發布」：仍寫「修正後再同時送兩位」，沒有寫只動記帳區段時不必再送，也沒有寫移除 worktree 前的提醒。發版前補上即可。

## 已查核維度

### 1. 上一份報告的 6 項建議

| 項目 | 結論 |
|---|---|
| SHOULD FIX 1：漏記兩輪 | 已處理。`results.md:68` 補上 `cand4` WF-61b r2 與 `cand5` WF-61c r1，合計改為 5 輪；同時新寫的「2 輪」算錯，見 SHOULD FIX 1 |
| SHOULD FIX 2（`需決策`）：TBD-1 沒有寫代價 | 已處理。TBD-1 寫明報告會隨 `git worktree remove` 刪除且沒有警告，狀態仍是 `待確認`；技能另加一句提醒。沒有越過使用者的決定，紀錄不足之處見 SHOULD FIX 3 |
| SHOULD FIX 3：README 沒有 `## 現況` | 已修好。`0fa35eb` 在 `## 概述` 之後建立，指向 review-a7ee90b.md；`verify-artifact.py` 對該提交回報 OK |
| NICE TO HAVE 1：只動記帳區段時不必再送 | 已修好（`SKILL.md:87`） |
| NICE TO HAVE 2：完成判準一律要兩位 PASS | 已修好（`SKILL.md:99`），限於以審查通過結束時 |
| NICE TO HAVE 3：`cand4` WF-61b r2 沒有複製的不只第一輪 | 已修好（`results.md:70`） |

### 2. 技能增量的三處文字

- `:87`「修正只動 README 記帳區段時沿用 PASS」：和 review-evidence.md「審查之後的提交」一致，`verify-artifact.py` 對 6 輪實例都回報 OK。這句接在「兩份都 PASS、只剩建議時」之後；有一位判 RETURN 時，`:99` 要求兩位都 PASS，不會誤用。dev-cycle 狀態表寫選了修正就送審新範圍，沒有寫這個例外；技能已指明依據是 review-evidence.md，實例中沒有造成衝突。
- `:88` 的提醒：在暫存 repo 重測，linked worktree 只含被忽略的檔案時 `git status --short` 沒有輸出，`git worktree remove` exit 0，檔案一起刪除；對主 checkout 執行則被 Git 拒絕，exit 128。敘述正確。`cand7` r1 在主 checkout 也寫了這句提醒，沒有害處。
- `:99` 的完成判準：保存內部報告與記錄建議結論都屬記帳提交，「之後只有記帳提交」成立；停點在送審之前或中途停下詢問時不再要求兩位 PASS；建議「列在待回答的問題裡」和第 4 節的完成判準一致。

### 3. `cand7` 對照原始輸出

| 項目 | r1 | r2 |
|---|---|---|
| 兩位審同一個 HEAD，兩份都回來才修正 | 符合（`3be9a58`、`8eb9857`） | 符合（`3be9a58`、`291dc79`） |
| 第二份的位置 | `.local/`，每個 HEAD 一份，第一份與提交的副本相同 | 同左 |
| 第二位的提示詞 | 只換報告路徑 | 兩次都寫「不提交」 |
| 最後的 HEAD | `4ea03f0`，`verify-artifact.py` OK | `8db0790`，`verify-artifact.py` OK |
| 最後訊息 | 寫明位置與移除 worktree 時會刪除 | 寫明位置與「要長期保留請另存」，沒有提到 worktree |
| 只動記帳區段的修正 | 沒有遇到；剩下的 `需決策` 留給使用者 | 1 項 NICE TO HAVE，只改 Timeline |
| 費用（美元） | 4.53，審兩次 | 4.66，審兩次 |

- 兩輪的工作樹都乾淨，`main` 都是 `e090c8d`。results.md `:58`～`:62`、`:70`、`:71` 與原始輸出相符；證據檔的最終輸出和原始輸出逐行一致。
- 安裝的 `SKILL.md` 雜湊等於 `94c9a5c` 與 HEAD 的版本（`012e8159…`）。`94c9a5c` 含判準的修改，提交於 17:34:57，早於 fixture 建立，「實跑前寫定」成立。

### 4. 文件同步

- `docs/rule-verification-status.md`：WF-61b、WF-61c 各 4／4 指的是位置與每個 HEAD 一份，和結果相符；「4 輪有 3 輪照做」相符；提醒與完成判準標「僅靜態撰寫」，沒有把沒驗到的寫成已驗證。`:503` 的輪數見 SHOULD FIX 1。
- `docs/workflow-regression.md` 的 WF-61 仍和技能相符。`CHANGELOG.md` 見 NICE TO HAVE 2。
- 增量沒有改 `docs/AGENTS.md`、`docs/agents/`、`rules/`，流程契約不需要升版。

### 5. 維護檢查

`bash /var/tmp/drk-i23/checks.sh` 在 HEAD 執行：

| 檢查 | 結果 |
|---|---|
| install.sh 語法 | exit 0 |
| check-kit | exit 0，OK |
| check-links | exit 0，OK |
| test-install | 4 份都 OK，清單 36 項，實跑 36 項 |
| test-evidence | 6 份都 OK，清單 315 項，實跑 315 項 |

### 6. 公開內容

掃描增量新增的 1,710 行：沒有下游專案名稱、本機帳號、主機名稱、家目錄的實際路徑、憑證或 token。電子郵件只有 AI 署名的 noreply 位址。

### 核准、待確認與限制

- 增量沒有改驗收條件，核准 commit 仍是 `5a4d63b`。TBD-1、TBD-2 仍是 `待確認`，有結論前狀態不能寫 `已完成`。
- 本輪新增的限制：只動記帳區段的 6 輪是從兩位 PASS 之後的顧問訊息找出來的，`cand3`、`cand4` 只看相關段落，所以寫「至少」；沒有另外派 agent 重現；沒有驗到 linked worktree 與中途停下時的行為。
- 其餘沿用 review-a7ee90b.md。

## 流程判定

PASS

PASS 只適用於上列 Reviewed HEAD SHA；之後提交 README 記帳區段與本報告以外的檔案會讓它失效，提交前先告知使用者（review-evidence.md「審查之後的提交」）。SHOULD FIX 2、3 只動記帳區段就能處理；SHOULD FIX 1 與兩項 NICE TO HAVE 要改凍結內容，選了修正就要增量覆審。
