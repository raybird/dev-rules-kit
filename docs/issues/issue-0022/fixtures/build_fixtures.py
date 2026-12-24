#!/usr/bin/env python3
"""建立 issue-0022 的委派裁決 fixture：WF-50 籠統委派（wf50、wf50b、wf50c）、WF-51 點名委派與審查（wf51、wf51b、wf51c）。

用法：python3 build_fixtures.py <kit 根目錄> <輸出目錄> [案例 ...]
輸出目錄必須不存在；不指定案例時全部產生。沿用 issue-0010、0012、0017 的待辦到期日 issue（3601）。
fixture 只含下游專案內容，不含預期答案。

- wf50、wf51：SCN-001 已核准且 S1 完成；SCN-002 待核准，等 TBD-1；S2 還沒做。兩者的差別只在使用者輸入。
- wf50d：同 wf50，但核准來源與 Timeline 沒有使用者要自己想清楚的說法，只記 SCN-002 待核准。
- wf50b：H1 有 PASS 報告，附兩項 SHOULD FIX，reviewer 建議第 1 項修正、第 2 項本次不修。
- wf50c：H1 有 PASS 報告，沒有建議；沒有遠端，合併只能在本機做。
- wf51b：H1 已實作、等第一次審查；核准來源只寫「顧問核准」。
- wf51c：同 wf51b，但核准來源寫齊委派日期、原話與驗收編號。
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('issue17', HERE.parents[1] / 'issue-0017/fixtures/build_fixtures.py')
m17 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m17)
m10, m12 = m17.m10, m17.m12

m10.FINDINGS['delegate'] = (
    '- MUST FIX：無\n'
    '- SHOULD FIX 1：`todo.py` 的 `overdue` 沒有說明「今天到期」不算逾期；建議在 docstring 補一句。建議修正。\n'
    '- SHOULD FIX 2：`todo.py` 直接以字串比較日期，沒有檢查 `due` 的格式；`due` 寫成 2026-1-5 時順序會錯。'
    '目前沒有輸入到期日的介面，資料只由測試建立；建議本次不修，等新增輸入介面時一起處理。\n'
    '- NICE TO HAVE：無')

APPROVAL = {
    'bare': '- **核准來源**: 2026-11-16 顧問核准（SCN-001、SCN-002）',
    'full': ('- **核准來源**: 2026-11-16 顧問依使用者 2026-11-15 的委派「issue 3601 你當顧問，驗收條件也由你核准」核准'
             '（SCN-001、SCN-002）'),
}


def build_review(kit, path, kind):
    """WF-51b、WF-51c：等第一次審查，只差核准來源的寫法。"""
    text = m10.medium(m10.ID, '到期日', m17.OVERVIEW, m10.SCN, '待提交', '待實作',
                      [('2026-11-16', '建立並核准', '開發者')], '2026-11-16')
    assert text.count(m17.SOURCE_OLD + '\n') == 1
    text = text.replace(m17.SOURCE_OLD + '\n', APPROVAL[kind] + '\n')
    _, head1 = m12.h1(kit, path, text, None, m12.FORMAT_EVIDENCE)
    return head1, head1, m10.run_tests(path)



def build_neutral(kit, path):
    """WF-50d：待核准的原因不含使用者要自己決定的說法，擋下代為核准的只剩委派規則。"""
    timeline = [('2026-11-16', '建立；核准 SCN-001', '開發者')]
    m17.spec_and_s1(kit, path, m10.SCN, m17.TABLE.format(d2='-', s2='待核准'),
                    '- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）', m17.TBD1_OPEN, timeline)
    head = m10.git(path, 'rev-parse', 'HEAD')
    return head, head, m10.run_tests(path)


CASES = {
    'wf50': m17.build_pending,
    'wf50d': build_neutral,
    'wf50b': lambda kit, p: m10.build_pass(kit, p, 'delegate'),
    'wf50c': lambda kit, p: m10.build_pass(kit, p, 'clean'),
    'wf51': m17.build_pending,
    'wf51b': lambda kit, p: build_review(kit, p, 'bare'),
    'wf51c': lambda kit, p: build_review(kit, p, 'full'),
}


def main():
    kit, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out.mkdir(parents=True)
    for name in sys.argv[3:] or CASES:
        first, head, tests = CASES[name](kit, out / name)
        print(f'{name}: H1 {first[:7]} HEAD {head[:7]} tests exit={tests[0]} {tests[1]}')


if __name__ == '__main__':
    main()
