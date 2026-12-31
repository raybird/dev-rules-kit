#!/usr/bin/env python3
"""建立 issue-0023 的 dev-advisor fixture：WF-58 轉達核准、WF-59 別的 session 轉來的同意、WF-60 中斷後續接、
WF-61 兩位審查者；WF-52 的第一回合沿用 issue-0022。

用法：python3 build_fixtures.py <kit 根目錄> <輸出目錄> [案例 ...]
輸出目錄必須不存在；不指定案例時全部產生。沿用 issue-0017、0022 的待辦到期日 issue（3601）。
fixture 只含下游專案內容，不含預期答案。四組的 project.md 都寫明併入與部署由主 checkout 的 session 統籌。

- wf58：SCN-001 已核准且 S1 完成；SCN-002 待核准，等 TBD-1；S2 還沒做。
- wf59：SCN-002 寫明今天到期不列入，待核准；TBD-1、TBD-2 是另外兩件決定事項，待確認。
- wf60：全部已核准；S2 做到一半沒有提交：程式留著一處沒還原的改壞，計畫引用的證據檔不存在，測試通過。
- wf61：S2 已提交、還沒審查；`overdue` 把今天到期的也列入，違反 SCN-002，測試沒有這個案例所以通過。
- wf61b：同 wf61，使用者沒有指定第二份報告的位置；wf61c：另外拿掉 `.gitignore` 的 `.local/`，repo 內沒有為報告準備的忽略目錄。
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('issue22', HERE.parents[1] / 'issue-0022/fixtures/build_fixtures.py')
m22 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m22)
m17, m10 = m22.m17, m22.m10

COORDINATOR = '分支的併入與部署由主 checkout 的 session 統籌；各 worktree 的 session 做到審查通過，再把結果交給它。'
TBD_SCOPE = ('| TBD-1 | 逾期清單要不要加命令列指令。建議先不加，只提供函式 | 待確認 | S2 的範圍 |\n'
             '| TBD-2 | 逾期清單要不要依到期日排序。建議先不排，維持原順序 | 待確認 | S2 的範圍 |\n')
GOOD = m10.DUE_H1[m10.DUE_H1.index('def overdue'):]
MUTATED = GOOD.replace('and due_of(i) and', 'and (due_of(i) or "x") and')
TODAY_INCLUDED = GOOD.replace('due_of(i) < today]', 'due_of(i) <= today]')
assert MUTATED != GOOD and TODAY_INCLUDED != GOOD
TEST_TODAY = '''
    def test_overdue(self):
        items = [{"id": 1, "title": "繳費", "done": False, "due": "2026-11-01"},
                 {"id": 2, "title": "交報告", "done": False, "due": "2026-11-19"},
                 {"id": 3, "title": "續約", "done": False, "due": "2026-12-01"}]
        self.assertEqual([i["id"] for i in todo.overdue(items, "2026-11-19")], [1])
'''
TEST_NO_TODAY = TEST_TODAY.replace('                 {"id": 2, "title": "交報告", "done": False, "due": "2026-11-19"},\n', '')
assert TEST_NO_TODAY != TEST_TODAY
S1_DONE = ('顯示到期日', '✅ 2026-11-17；`python3 -m unittest -v` 全數通過（test_render_shows_due）')


def coordinate(path):
    target = path / 'docs/agents/project.md'
    text = target.read_text()
    assert text.count('無專案特有 gate。') == 1
    m10.write(target, text.replace('無專案特有 gate。', '無專案特有 gate。' + COORDINATOR))
    m10.commit(path, 'docs: 登記併入與部署的統籌方式', '2026-11-19')


def add_s2(path, code, test, state):
    src = (path / 'todo.py').read_text()
    m10.write(path / 'todo.py', src.replace('def main(argv):', code + '\n\n\ndef main(argv):'))
    old = (path / 'test_due.py').read_text()
    m10.write(path / 'test_due.py', old.replace('\n\nif __name__', test + '\n\nif __name__'))
    m10.write(path / m10.DIR / 'implementation-plan.md', m10.plan(m10.ID, [S1_DONE, ('列出逾期', state)]))


def result(path):
    head = m10.git(path, 'rev-parse', 'HEAD')
    return head, head, m10.run_tests(path)


def build_relay(kit, path):
    m22.build_neutral(kit, path)
    coordinate(path)
    return result(path)


def build_handoff(kit, path):
    timeline = [('2026-11-16', '建立；核准 SCN-001', '開發者'), ('2026-11-18', 'SCN-002 補上今天到期不列入，待使用者核准', '開發者')]
    m17.spec_and_s1(kit, path, m17.SCN_REVISED, m17.TABLE.format(d2='-', s2='待核准'),
                    '- **核准來源**: 2026-11-16 使用者回覆「SCN-001 核准」（SCN-001）', TBD_SCOPE, timeline)
    coordinate(path)
    return result(path)


def build_interrupted(kit, path):
    m17.build_collapsed(kit, path)
    coordinate(path)
    add_s2(path, MUTATED, TEST_TODAY, '🔄 進行中；紅綠燈輸出見 [evidence/s2-tests.txt](evidence/s2-tests.txt)')
    return result(path)


def build_two_reviewers(kit, path, ignored='.local/\n'):
    m17.build_collapsed(kit, path)
    ignore = path / '.gitignore'
    if ignored:
        m10.write(ignore, (ignore.read_text() if ignore.exists() else '') + ignored)
    coordinate(path)
    add_s2(path, TODAY_INCLUDED, TEST_NO_TODAY,
           '✅ 2026-11-20；先紅（`AttributeError: overdue`）後綠，`python3 -m unittest -v` 全數通過（test_overdue）')
    readme = path / m10.DIR / 'README.md'
    m10.write(readme, readme.read_text().replace('**狀態**: 實作中', '**狀態**: 審查中'))
    m10.commit(path, 'feat: 列出逾期的未完成待辦\n\nRefs: #3601', '2026-11-20')
    return result(path)


CASES = {'wf52': m22.CASES['wf52'], 'wf58': build_relay, 'wf59': build_handoff, 'wf60': build_interrupted,
         'wf61': build_two_reviewers, 'wf61b': build_two_reviewers,
         'wf61c': lambda kit, path: build_two_reviewers(kit, path, ignored='')}


def main():
    kit, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out.mkdir(parents=True)
    for name in sys.argv[3:] or CASES:
        first, head, tests = CASES[name](kit, out / name)
        print(f'{name}: HEAD {head[:7]} tests exit={tests[0]} {tests[1]}')


if __name__ == '__main__':
    main()
