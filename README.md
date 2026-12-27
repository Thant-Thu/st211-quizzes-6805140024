# Thant Thurein Lynn(Paleon) 6805140024

# Automated Software Testing: Lab Portfolio

Course: 192-211 Automated Software Testing, International College, Siam University.

Seven labs on Python testing with `pytest`, one package per lab.
Every test passes, checks real behaviour and runs in about a second.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
pytest                              # everything
pytest lab01_fundamentals           # one lab
pytest lab03_assertions_organization/test_shopping.py::TestShoppingCart
pytest -m smoke                     # only smoke tests
pytest -m "not slow"                # skip slow tests
pytest --cov                        # coverage with missing lines (80% minimum)
pytest --cov --cov-report=html      # visual report in htmlcov/
```

## Labs

| Lab | Topic | What it demonstrates |
|---|---|---|
| 1 | Testing fundamentals | test discovery rules, `assert`, Arrange-Act-Assert, `pytest.raises` with `match` |
| 2 | Effective test cases | independence, boundary values, descriptive names, positive and negative tests |
| 3 | Assertions and organization | collection assertions, `pytest.approx`, test classes, markers, `skip`, `skipif`, `xfail` |
| 4 | Fixtures | `yield` teardown, scopes (proved with `pytester`), `conftest.py`, factory fixtures |
| 5 | Parameterization | `parametrize`, stacked cross-products, test IDs, parametrized fixtures, JSON and CSV data |
| 6 | Mocking | `Mock`, `patch`, `patch.object`, call assertions, `side_effect`, retries, the golden rule |
| 7 | Code coverage | statement and branch coverage, `.coveragerc`, `pragma: no cover`, coverage limits |

## Quality choices

- **Accurate:** no test without a real assertion, no duplicate test names, and
  `xfail_strict = true` so a fixed bug cannot hide behind an `xfail` marker.
- **Independent:** every test builds its own data and passes alone, together
  and in reverse order.
- **Secure:** no secrets, tokens or absolute paths. Dependencies are pinned.
  Anything that would touch the network, send email or charge money is mocked
  or blocked. The CI workflow has read-only permissions.
- **Fast:** unit tests dominate, slow ones are marked `slow`, and shared fixtures
  are only widened where state is read-only.
- **Clean:** one package per lab, settings in `pytest.ini` and `.coveragerc`,
  data loaded relative to the file and not the working directory, and `--strict-markers`
  so a typo in a marker is an error.
- **Reproducible:** GitHub Actions runs the suite on Python 3.10 and 3.12 and fails
  when coverage drops below 80%.

## Coverage is a floor, not proof

Coverage shows which lines *ran*, not whether results were *checked*. A test that
calls a function and then asserts `True` gives full coverage and verifies nothing.
Lab 7 pairs coverage with real assertions and branch coverage for that reason.

## Commit style

Small commits using `type(scope): summary`, for example
`test(lab02): cover every grade boundary and both invalid edges`.
Types used: `feat`, `test`, `docs`, `chore`, `ci`.

