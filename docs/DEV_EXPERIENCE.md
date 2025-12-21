# Development Experience Recommendations

## Linting & Formatting
- **Black**: Code formatter for Python
- **Flake8**: Linting for style and errors
- **isort**: Import sorting

## Pre-commit Hooks
- Use [pre-commit](https://pre-commit.com/) to automate linting and formatting before commits.
- Example `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: stable
    hooks:
      - id: black
  - repo: https://github.com/PyCQA/flake8
    rev: stable
    hooks:
      - id: flake8
  - repo: https://github.com/pre-commit/mirrors-isort
    rev: v5.12.0
    hooks:
      - id: isort
```

## Continuous Integration (CI)
- Use GitHub Actions for CI/CD.
- Example workflow: `.github/workflows/ci.yml`

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Lint
        run: |
          pip install black flake8 isort
          black --check src tests
          flake8 src tests
          isort --check-only src tests
      - name: Run tests
        run: |
          pip install pytest
          pytest tests
```

## Test Coverage
- Target: 90%+ coverage for core logic
- Use `pytest-cov` for coverage reporting

---
For more details, see [CONTRIBUTING.md](docs/CONTRIBUTING.md).


## Code Modules & Reviewer Experience
- All main logic is in `src/` modules: `main.py`, `menu.py`, `patient.py`, `doctor.py`, `worker.py`, `auxiliary.py`.
- Outputs and user experience should match README.md and ARCHITECTURE.md.
- Reviewer expectations: clear, modular, and testable code with real-world outputs.
