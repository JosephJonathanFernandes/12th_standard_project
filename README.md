
# 12th Project – Professional Open Source Template
---
- This project was submitted as a Computer Science project for completion of course and CBSE board evaluation.

## Problem Statement
This repository provides a modular, production-ready template for 12th standard computer projects. It is designed for clarity, maintainability, and security, suitable for recruiters, reviewers, and open-source contributors.

## Architecture Overview
The project is organized for scalability and separation of concerns:
- `src/` – Core logic and main application modules
- `config/` – Configuration and environment setup
- `tests/` – Unit and integration tests
- `docs/` – Architecture and design documentation
- `scripts/` – Automation and utility scripts

## Tech Stack
- Python 3.x
- Pytest (recommended for testing)
- Pre-commit, Black, Flake8 (recommended for linting/formatting)

## Setup & Usage
1. Clone the repository
2. Copy `.env.example` to `.env` and fill in required values
3. Install dependencies (see CONTRIBUTING.md)
4. Run the application from `src/`
5. Run tests with `pytest`

## Value Proposition
- Modular, readable, and scalable codebase
- Secure by default (no hardcoded secrets)
- Easy to extend and maintain
- Reviewer- and recruiter-friendly structure

## Ownership & Contribution
See [CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

## License
MIT License (see LICENSE file)

## Security
See [SECURITY.md](SECURITY.md) for responsible disclosure and security practices.

## Changelog
See [CHANGELOG.md](docs/CHANGELOG.md) for release history.

## Maintainer
Joseph Jonathan Fernandes


---

## Real-World Operation & Outputs

### Main Menu
```
1.LOGIN
2.EXIT

On successful login:
 1. Registering Patient details
 2. Registering Doctor details
 3. Registering Worker details
 4. Total patient details
 5. Total doctor details
 6. Total worker details
 7. Patient detail
 8. Doctor detail
 9. Worker detail
10. Exit
```

### Example Output
```
Enter Patient Name: john
Enter Age: 11
Enter the Problem/Disease: cancer
Enter Phone number: 1234567890
SUCCESSFULLY REGISTERED

Enter Doctor Name: jay
Enter Age: 28
Enter the Department: cardiac
Enter Phone number: 9876543210
SUCCESSFULLY REGISTERED

Enter Worker Name: jack
Enter Age: 19
Enter type of work: construction
Enter Phone number: 9876543210
SUCCESSFULLY REGISTERED
```

### Auxiliary Emergency Code Output
```
Enter age: 18
Enter names: Jack
Enter gender: Male
Enter city: Margao
Enter apt: 11.00am
File contains ['age', 'Name', 'gender', 'city', 'apt']
['18', 'Jack', 'Male', 'Margao', '11.00am']

enter d:1 → go to room 14 and meet the emergency doctor immediately
enter d:0 → go to room 12 and see resident doctor
enter d:2 → go to room 18 and fill details on those devices with help of the nurses there
```

---

This project is designed for real hospital management scenarios, with modular code and clear outputs for reviewer and recruiter evaluation.

