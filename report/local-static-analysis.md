# Фактическая часть отчёта

## Black

`python -m black --check --diff src/ru/__init__.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/Account.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/IAccountDataSource.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/IAuthorizationSource.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/OperationException.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/OperationResponse.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/__init__.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/client/AccountManager.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/client/ApiClient.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/client/Client.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff src/ru/hse/client/__init__.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff tests/ru/hse/client/TestServerClientSystem.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff tests/ru/hse/client/TestServerlessAccountManagerAuth.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff tests/ru/hse/client/TestServerlessAccountModuleData.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff tests/ru/hse/client/TestServerlessClientIntegrationAuth.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff tests/ru/hse/client/TestServerlessClientIntegrationData.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff scripts/static_analysis.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

`python -m black --check --diff vulture_whitelist.py`

Код возврата: `0`.

    All done! ✨ 🍰 ✨
    1 file would be left unchanged.

Код возврата этапа: `0`.


## Flake8

`python -m flake8 --extend-ignore=CCR001 src`

Код возврата: `0`.

    (консольного вывода нет)


## Когнитивная сложность (CCR001)

`python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src`

Код возврата: `0`.

    (консольного вывода нет)


## Pyrefly

`python -m pyrefly check --config pyrefly.toml`

Код возврата: `0`.

     INFO Checking project configured at `/workspace/scratch/b786200d89e9/task6/pyrefly.toml`
     INFO 0 errors


## Vulture

`python -m vulture src vulture_whitelist.py`

Код возврата: `0`.

    (консольного вывода нет)


## Bandit

`python -m bandit -r src`

Код возврата: `0`.

    [main]	INFO	profile include tests: None
    [main]	INFO	profile exclude tests: None
    [main]	INFO	cli include tests: None
    [main]	INFO	cli exclude tests: None
    [main]	INFO	running on Python 3.12.16
    Run started:2026-12-13 15:51:29.287967+00:00

    Test results:
    	No issues identified.

    Code scanned:
    	Total lines of code: 548
    	Total lines skipped (#nosec): 0
    	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

    Run metrics:
    	Total issues (by severity):
    		Undefined: 0
    		Low: 0
    		Medium: 0
    		High: 0
    	Total issues (by confidence):
    		Undefined: 0
    		Low: 0
    		Medium: 0
    		High: 0
    Files skipped (0):


## Pytest

`python -m pytest -q`

Код возврата: `0`.

    .......................................................................  [100%]
    71 passed in 7.00s

