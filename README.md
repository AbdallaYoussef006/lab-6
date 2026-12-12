# Lab 6 – Continuous Integration with GitHub Actions

A small Python calculator with one function, `add(a, b)`, tested automatically by GitHub Actions on every push.

## Project structure

```
calculator.py                     # the add() function
tests/
└── test_calculator.py            # 5 unit tests for add()
.github/
└── workflows/
    └── calculator-ci.yml         # the CI workflow
```

## Test cases

| Test | Input | Expected |
|------|-------|----------|
| `test_addition_positive_numbers` | `add(5, 3)` | `8` |
| `test_addition_negative_numbers` | `add(-5, -3)` | `-8` |
| `test_addition_positive_and_negative` | `add(10, -4)` | `6` |
| `test_addition_with_zero` | `add(5, 0)` | `5` |
| `test_addition_decimal_numbers` | `add(1.5, 2.5)` | `4.0` (uses `assertAlmostEqual`) |

## The workflow

The **Calculator CI** workflow runs when you push or open a pull request on `main`/`master`, or when you click **Run workflow** in the Actions tab (`workflow_dispatch`). Its single job, `test`, runs on `ubuntu-latest`:

1. **Checkout code**: `actions/checkout` copies the repo onto the runner.
2. **Set up Python**: `actions/setup-python` installs Python 3.
3. **Run test cases**: `python -m unittest discover -s tests -v` finds and runs every test in the `tests` folder.

## Run the tests locally

```
python -m unittest discover -s tests -v
```
