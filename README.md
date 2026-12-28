# Thant Thurein Lynn (Paleon) 6805140024

# Automated Software Testing: Lab Portfolio

Course 192-211 Automated Software Testing, International College, Siam University.

This portfolio contains eight Python labs using pytest. Labs 1–7 cover testing fundamentals through code coverage. Lab 8 applies parameterized tests to Roman numeral conversion. Each lab lives in its own package, and the shared configuration lets the full suite run from the repository root.

## Repository structure

```text
st211-quizzes-6805140024/
├── lab01_fundamentals/             # Basic assertions and exceptions
├── lab02_effective_tests/         # Banking, grades and validation
├── lab03_assertions_organization/ # Assertions, markers and test classes
├── lab04_fixtures/                # Fixtures, scopes and teardown
├── lab05_parameterized/           # Parameterization and data-driven tests
│   └── data/                     # CSV and JSON test inputs
├── lab06_mocking/                 # Mocks, patches and retries
├── lab07_coverage/                # Statement and branch coverage exercises
├── lab08_roman_numerals/           # Roman numeral conversion and tests
├── .github/workflows/tests.yml    # GitHub Actions test workflow
├── .coveragerc                    # Coverage settings and 80% threshold
├── .gitignore                     # Files excluded from Git tracking
├── pytest.ini                     # Pytest discovery and marker settings
├── requirements.txt               # Python testing dependencies
├── conftest.py                    # Shared pytest configuration
├── quiz-01/                       # Earlier quiz exercise
├── bank.py                        # Earlier banking exercise
├── test_bank.py                   # Earlier banking tests
├── test_dependent.py               # Earlier dependent-test example
├── test_independent.py             # Earlier independent-test example
└── README.md                      # Project overview and instructions
```

Each lab directory contains its Python modules and tests. The `__init__.py` files mark the lab directories as Python packages. Lab 4 also has a local `conftest.py` for its fixtures.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Runs the lab programs and test code. |
| pytest | Discovers and runs automated tests. |
| pytest-cov | Measures statement and branch coverage during test runs. |
| Git | Tracks file changes and commit history. |
| GitHub | Hosts the repository and its history. |
| GitHub Actions | Runs the tests and checks the coverage threshold automatically. |
| Visual Studio Code | Provides an editor and integrated terminal for working on the project. |
| PowerShell | Runs the Windows setup, testing and Git commands shown in this guide. |

## Getting started

Use Python 3.10 or 3.12 to match the GitHub Actions workflow. Run these commands from the repository root in PowerShell.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m pytest --cov --cov-report=term-missing
```

To run one lab or select tests by marker, use the same Python executable.

```powershell
.\.venv\Scripts\python.exe -m pytest lab04_fixtures -v
.\.venv\Scripts\python.exe -m pytest -m smoke
.\.venv\Scripts\python.exe -m pytest -m "not slow"
.\.venv\Scripts\python.exe -m pytest --cov --cov-report=html
```

The HTML report is written to `htmlcov/`. On macOS or Linux, create the environment with `python3 -m venv .venv` and use `.venv/bin/python` in the commands above.

## Lab guide and quality choices

### Lab 1 — Testing fundamentals

`lab01_fundamentals/` introduces test discovery, plain assertions and the Arrange–Act–Assert pattern. `calculator.py` supplies arithmetic functions, while `test_calculator.py`, `test_first.py` and `test_exceptions.py` exercise ordinary inputs and division by zero.

The exception tests check the error type and message. The arithmetic tests include zero and signed values so that a successful positive example is not the only evidence of correctness.

### Lab 2 — Effective test cases

`lab02_effective_tests/` contains a bank account, letter grades and email and age validators. The tests cover valid inputs, invalid values and boundary cases, including grade cutoffs and account operations.

Each test creates its own account or input data. Boundary tests help catch mistakes such as accepting an out-of-range score or mishandling a withdrawal.

### Lab 3 — Assertions and test organization

`lab03_assertions_organization/` uses a shopping cart to practice grouping related tests in a class. Other tests demonstrate collection comparisons, approximate floating-point comparisons and pytest markers.

`test_skips.py` and `test_xfail.py` demonstrate how to report unavailable features and known failures. The suite intentionally includes skips, expected failures and a non-strict expected pass. These appear in the test summary.

### Lab 4 — Fixtures and test data

`lab04_fixtures/` demonstrates shared fixtures, factory fixtures, fixture scopes and teardown with `yield`. Its `conftest.py` supplies account and user data to tests in that folder.

Function-scoped fixtures keep mutable data independent. Scope tests use pytester to inspect setup frequency, and teardown tests check cleanup of temporary resources.

### Lab 5 — Parameterization and data-driven tests

`lab05_parameterized/` checks numeric helpers, discounts and login inputs with `pytest.mark.parametrize`. It also demonstrates stacked parameters, readable case IDs and parameterized fixtures.

The `data/` folder holds JSON and CSV cases. `data_loaders.py` resolves paths relative to its own file and checks the CSV boolean flag. This helps the tests work when launched from a different directory.

### Lab 6 — Mocking and test doubles

`lab06_mocking/` exercises weather readings, payments, notifications, retries and date-dependent report names. Tests use `Mock`, `patch`, `patch.object` and `side_effect` to control dependencies.

Tests verify call arguments and retry behavior as well as return values. The real payment and email paths are blocked in the examples, and tests patch the object where the code uses it.

### Lab 7 — Code coverage

`lab07_coverage/` contains shipping and access decisions plus a small utility. Shipping tests check the express multiplier, heavy-weight surcharge and free-shipping threshold. Access tests cover combinations of role and activity status.

Branch coverage helps reveal untested decisions. Assertions still matter because executing a line alone does not establish that its result is correct.

### Lab 8 — Roman numerals

`lab08_roman_numerals/` converts between integers and canonical uppercase Roman numerals in the range 1–3999. `roman.py` checks a parsed numeral by converting the result back to canonical form.

`test_roman.py` covers ordinary numerals, subtractive forms such as `IV`, the upper boundary, invalid forms such as `IIII`, and numbers outside the supported range.

## Project files and configuration

| File or folder | Purpose |
|---|---|
| `.coveragerc` | Enables branch coverage, lists all eight lab packages, excludes test files from measurement and sets the 80% minimum. |
| `pytest.ini` | Sets test discovery, strict configuration and markers, and strict expected-failure behavior by default. |
| `requirements.txt` | Pins pytest and pytest-cov for installation. |
| `conftest.py` | Enables the shared pytester plugin used by fixture-scope demonstrations. Lab 4 has its own `conftest.py` for fixtures. |
| `.gitignore` | Keeps virtual environments, caches and generated coverage reports out of version control. |
| `__init__.py` | Marks each lab directory as a Python package. |
| `README.md` | Provides this portfolio overview and instructions. |
| `lab05_parameterized/data/` | Stores CSV and JSON test cases. |
| `.github/workflows/tests.yml` | Runs tests and coverage on GitHub Actions for pushes to `main` and pull requests, using Python 3.10 and 3.12. Uploads the coverage XML report. |

## Reading the results

The coverage threshold is 80%. Run the coverage command above to see the current result and any missing lines. Coverage measures execution of the configured source and branches. It does not measure the percentage of correct behavior or guarantee that every possible case has been tested.

GitHub Actions runs the same suite with coverage enabled. Open the repository’s **Actions** tab to view the latest run.

## Commit style

Use a short message in the form `type(scope): summary`, for example `test(lab02): cover grade boundaries`. Common types are `feat`, `test`, `docs`, `chore` and `ci`.
