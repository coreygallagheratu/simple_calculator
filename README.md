# Simple Calculator

## Project Overview

The Simple Calculator is an application designed to perform basic arithmetic operations including addition, subtraction, multiplication, and division. The project was developed using Agile project management practices and managed through GitHub Projects.

The application provides a clear and user-friendly interface allowing users to perform calculations efficiently while ensuring valid input handling and accurate results.

---

## Features

- Addition of two numbers
- Subtraction of two numbers
- Multiplication of two numbers
- Division of two numbers
- Input validation
- Error handling for invalid operations
- Automated testing
- Project documentation

---

## Technologies Used

- Python
- Pytest
- Flake8
- Git
- GitHub
- GitHub Actions
- GitHub Projects

---

## Continuous Integration

This project uses GitHub Actions to automatically validate changes whenever code is pushed or submitted through a pull request.

The workflow performs the following checks:

- Installs project dependencies
- Runs Flake8 code quality checks
- Executes Pytest unit tests
- Validates code before merging into the main branch

This helps ensure code quality, reliability, and consistency throughout development.

## Project Objectives

The objectives of this project are to:

- Develop a functional calculator application.
- Apply software development principles and best practices.
- Use GitHub for version control and project management.
- Implement Agile methodologies including:
  - Backlog management
  - Sprint planning
  - Issue tracking
  - Milestones
  - Definitions of Ready (DoR)
  - Definitions of Done (DoD)

---

## Project Management

This project is managed using GitHub Projects and follows an Agile workflow.

### Workflow

```text
Backlog → Ready → In Progress → Review → Testing → Done
```

### Milestones

1. Project Setup
2. Core Calculator Functions
3. User Interface Development
4. Testing & Validation
5. Final Release

### Sprint Structure

#### Sprint 1
- Repository setup
- Addition implementation
- Subtraction implementation
- Multiplication implementation
- Division implementation

#### Sprint 2
- User interface development
- Additional functionality
- Input validation
- Testing
- Documentation

---
## Branching Strategy

This project follows a feature branching strategy.

### Main Branch

The `main` branch contains working and tested code that is ready for release.

### Feature Branches

New features are developed in separate branches before being merged into `main` through a Pull Request.

The following naming convention is used:

```text
feature/issue-number-description
```

Examples:

```text
feature/2-addition-function
feature/3-subtraction-function
```

### Development Workflow

1. Create a new feature branch from `main`.
2. Implement the feature.
3. Commit changes using commit messages.
4. Push the branch to GitHub.
5. Create a Pull Request.
6. Review and merge the Pull Request into `main`.
7. Update the associated GitHub issue and project board.

### Example

```text
main
│
├── feature/2-addition-function
│        └── Merged
│
├── feature/3-subtraction-function
│        └── Merged
```

### Pull Request Process

Each feature branch is merged into `main` using a Pull Request. Pull Requests include:

- A summary of the implemented feature.
- A reference to the related GitHub issue.
- Testing information where applicable.

This approach ensures code changes are tracked, reviewed, and linked to project requirements throughout development.

## Commit Message Strategy

This project follows a structured commit message convention to ensure that changes are easy to understand and trace back to GitHub issues.

### Commit Format

```text
type: short description (#issue-number)
```

### Commit Types

| Type | Purpose |
|--------|---------|
| feat | New feature implementation |
| fix | Bug fix |
| test | Unit or functional testing |
| docs | Documentation updates |
| chore | General maintenance and project setup |
| refactor | Code improvements without changing functionality |

### Examples

```text
feat: implement addition function (#2)

test: add and refine addition unit tests (#9)

docs: complete README documentation (#10)

chore: create project structure (#1)
```

## Unit Testing and Traceability

The project uses unit testing to verify that calculator operations function correctly. Testing was implemented using the `pytest` framework.

### Sprint

Testing was completed during:

```text
Sprint 2 - Unit Testing and Validation
```

Sprint Goal:

> Generate and execute unit tests for calculator functionality.

### Issue, Code and Test 

| GitHub Issue | Source Code | Test File |
|-------------|-------------|-----------|
| #2 Addition Function | `src/operations.py` | `tests/test_operations.py` |

### Unit Test Coverage

The `add()` function was tested using multiple scenarios:

- Positive numbers
- Negative numbers
- Zero values
- Mixed positive and negative numbers
- Floating-point values

Example test:

```python
def test_add_positive_numbers():
    assert add(1, 2) == 3
```

### Test Execution

Tests were executed using:

```bash
pytest
```

Successful execution produced:

```text
===== 5 passed =====
```
<img width="3012" height="290" alt="unit_test" src="https://github.com/user-attachments/assets/514eb1a2-fe4f-4871-979b-828b797d8d60" />

### Version Control Integration

The testing process was managed using:

- GitHub Issues
- Feature Branches
- Commits
- Pull Requests

Example workflow:

```text
Issue #9
    ↓
feature/9-unit-tests
    ↓
test: add and refine addition unit tests (#9)
    ↓
Pull Request
    ↓
Merge to main
```

This workflow ensures all testing activities are traceable, documented, and linked directly to project requirements.

## Repository Structure

```text
simple-calculator/
│
├── .github/
│   └── workflows/
│      └── python-ci.yml
│ 
├── src/
│   ├── calculator.py
│   └── operations.py
│
├── tests/
│   └── test_operations.py
│.gitignore
├── .gitignore
├──  README.md
├── security.md
└── requirements.txt
```

---

## Security Measures

Several security controls have been implemented within the repository to protect the source code.

### Branch Protection

The `main` branch is protected using GitHub Branch Protection Rules.

The following protections are enabled:

- Pull Requests are required before changes can be merged.
- Status checks must pass before merging.
- Force pushes are blocked.
- Branch deletions are restricted.

These controls help ensure that all changes are reviewed and properly validated before being merged into the main branch.

### Secret Protection

Sensitive files and secrets are excluded from version control through the `.gitignore` file.

Examples include:

```text
.env
.env.local
secrets.json
*.pem
*.key
*venv/
venv/
```

This helps prevent API keys, credentials, and other sensitive information from being committed to the repository.

### GitHub Security Features

The repository makes use of several GitHub security features:

- Security Policy
- Private Vulnerability Reporting
- Dependabot Alerts
- Secret Scanning Alerts

These features help identify security issues and allow vulnerabilities to be reported privately.

## Licence

This project is intended for educational purposes.
