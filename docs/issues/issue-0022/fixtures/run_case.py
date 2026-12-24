#!/usr/bin/env python3
"""沿用 issue-0001 的 run_case.py，只把模型換成 KIT_TEST_MODEL（預設 claude-opus-5-6）。用法同該檔。"""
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
run_case.main()
