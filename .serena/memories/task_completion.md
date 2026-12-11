# Task Completion

- Run the checks (CI runs the same):
  ```bash
  python3 scripts/check-kit.py
  python3 scripts/check-links.py
  bash -n scripts/install.sh
  python3 scripts/test-install.py
  python3 scripts/test-evidence.py
  ```
- Ensure all checks pass.
- Commit all changes to the git repository.