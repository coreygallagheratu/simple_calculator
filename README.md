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

## Technologies Used

- Python
- Tkinter (GUI)
- Git
- GitHub
- GitHub Projects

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

## Testing

Testing is performed to ensure:

- Operations return correct results.
- Invalid inputs are handled appropriately.
- User interface components function correctly.

---

## Repository Structure

```text
simple-calculator/
│
├── src/
│   ├── calculator.py
│   └── operations.py
│
├── tests/
│   └── test_operations.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---


## Author

Developed as part of a Continuous Assessment project.

---

## Licence

This project is intended for educational purposes.
