🐍 Python Calculator Library: Testing and Version Control Lab

🚀 Overview
This project is a collaborative lab designed to reinforce fundamental software development skills: version control with Git (branching, merging, conflict resolution) and Quality Assurance through unit and integration testing using pytest and flake8.
The core deliverable is a simple, robust Python calculator library that can perform basic arithmetic operations and is accompanied by a reliable test suite
🛠️ Setup and Installation

Follow these steps to set up the project environment.

Prerequisites

Python 3.x
Git
GitHub account

1. Repository Setup and Clone

Partner A: Create a new local Git repository and push it to a new remote repository on GitHub.

Both Partners: Clone the repository locally:

git clone [YOUR_REPOSITORY_URL]
cd python-calculator-lab


2. Environment Configuration

Create a virtual environment:

python3 -m venv venv

Project Structure
The final project structure should look like this:

.
├── src/
│   ├── calculator.py         # Logique d'exécution principale (interface utilisateur)
│   └── utils.py              # Fonctions arithmétiques de base
├── tests/
│   ├── test_calculator_integration.py # Tests d'intégration
│   └── test_utils.py                  # Tests unitaires pour utils.py
├── .gitignore
├── README.md
└── requirements.txt


## BASH 

pip install pytest pytest-cov flake8
pip freeze > requirements.txt

### 2. Testing Mandate

1.  The tests must be created in the `tests/` folder in the file `tests/test_utils.py`.
2.  Each partner writes **unit tests** for their implemented functions (`add`/`subtract` and `multiply`/`divide`).
3.  Include tests for **normal cases** and essential **edge cases** (e.g., handling division by zero).

### 3. Execution and Quality

Run the quality checks:

| Task | Command | Goal |
| :--- | :--- | :--- |
| **Linting** (Code style) | `flake8 src/` | The code must pass with **zero linter errors**. |
| **Unit Tests & Coverage** | `pytest --cov=src` | All tests must **pass** and code coverage must be **$\ge 90\%$**. |

**Deliverable B:** Screenshot or text output showing all tests passing, coverage $\ge 90\%$, and no linter errors.

---

## 🧩 Section 3 – Integration and Advanced Git Collaboration

### Part A: Application and Integration Tests

1.  **Core Application (`src/calculator.py`)** : Implement the calculator application that:
    * Prints a menu of operations (1–4).
    * Accepts two numbers as input.
    * Calls the correct function from `src/utils.py`.
    * Handles invalid input (non-numeric, wrong choice, divide by zero – *Hint: Use `try/except`*).
    * Asks the user if they want another calculation.

2.  **Integration Test**: Create `tests/test_calculator_integration.py` and simulate the full user interaction flow (end-to-end testing).

**Deliverable C:** Passing integration tests proving the calculator runs end-to-end.

### Part B: Conflict Resolution

This part intentionally simulates a conflict to practice resolution.

1.  **Branching**: Both partners create new branches from `main`:
    * Partner A: `feature/improve-add`
    * Partner B: `feature/improve-subtract`
2.  **Intentional Conflict**: Each partner edits the **same line** in `utils.py` (e.g., adds print statements).
3.  **Merge & Resolve**: Merge both branches sequentially into `main` to **intentionally trigger a conflict**. Work together to resolve the conflict correctly.
4.  **Final QA**: Re-run all tests (`pytest` and `flake8`) to confirm that the conflict resolution did not break any functionality.


Le fichier `README.md` est maintenant entièrement en anglais, conforme à la structure et aux exigences du laboratoire.
