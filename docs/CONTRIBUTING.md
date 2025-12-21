# CONTRIBUTING.md

---
**Project Context:**
- This project was completed as a learning exercise in 2022 for the 12th standard curriculum.
- All contribution guidelines are designed for educational and demonstration purposes.
- This project was submitted as a Computer Science project for completion of course and CBSE board evaluation.

## Professional Contribution Guidelines

Thank you for considering contributing!

- Follow Clean Code, SOLID, and security best practices
- Write clear, meaningful comments and docstrings
- Add unit and integration tests for all new features
- Never commit secrets, credentials, or sensitive data
- Use pre-commit hooks for linting and formatting
- Submit pull requests with detailed descriptions and reviewer notes

## Getting Started
1. Fork the repository
2. Clone your fork
3. Create a feature branch
4. Commit and push your changes
5. Open a pull request


- ## Code Structure & Ownership
- All core logic is in `src/` and split into focused modules: `main.py`, `menu.py`, `patient.py`, `doctor.py`, `worker.py`, `auxiliary.py`
- Database integration and error handling must follow the patterns in these files
- Outputs and user experience must match the examples in README.md and ARCHITECTURE.md
- Each module should have a clear owner and documented responsibility

## Reviewer Expectations
- Code must be modular, readable, and easy to test
- All new features must include example outputs and test cases
- Security, data privacy, and input validation are mandatory
- Documentation must be updated for every significant change

## Security & Compliance
- All contributions are subject to GitGuardian security review
- See SECURITY.md for responsible disclosure and secret management
