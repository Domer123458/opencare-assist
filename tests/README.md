# Browser smoke tests

Python and Playwright are needed only for development tests, not to use the application.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

If Chromium is already installed on your PATH, the test script uses it. The tests exercise the communication board, keyboard tabs, translations, routine, care notes, persistence, reset, export and mobile viewport.
