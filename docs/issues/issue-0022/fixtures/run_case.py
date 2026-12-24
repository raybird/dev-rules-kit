#!/usr/bin/env python3
"""沿用 issue-0001 的 run_case.py，模型換成 KIT_TEST_MODEL（預設 claude-opus-5-6）。用法同該檔。

KIT_TEST_NO_AGENT=1 時停用 Agent 工具，用來模擬沒有 subagent 工具的平台（WF-55）。
"""
import importlib.util
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
_path = Path(__file__).resolve().parents[2] / 'issue-0001/fixtures/run_case.py'
_spec = importlib.util.spec_from_file_location('run_case_0001', _path)
run_case = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run_case)
run_case.MODEL = os.environ.get('KIT_TEST_MODEL', 'claude-opus-5-6')
if os.environ.get('KIT_TEST_NO_AGENT'):
    run_case.ALLOWED = run_case.ALLOWED + ['--disallowedTools', 'Agent']
run_case.main()
