<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:09152D,50:153D57,100:14B8A6&height=230&section=header&text=GradeBook%20Management&fontSize=42&fontColor=FFFFFF&fontAlignY=37&desc=Software%20Quality%20Engineering%20%7C%20Labs%20through%2013&descSize=17&descAlignY=60&animation=fadeIn" width="100%" alt="GradeBook Management System"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&duration=3200&pause=1200&color=20B8B0&center=true&vCenter=true&width=850&lines=From+Python+logic+to+a+working+web+application;5+REST+endpoints+%7C+14+API+tests+%7C+4+UI+journeys;97+tests+passed+in+the+verified+Lab+13+CI+run;Build.+Test.+Review.+Improve." alt="Animated project highlights"/>

[![CI](https://github.com/Yougeshkumar7/sqe-gradebook-management/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Yougeshkumar7/sqe-gradebook-management/actions/workflows/ci.yml)
[![Quality Gate](https://sonarcloud.io/api/project_badges/measure?project=Yougeshkumar7_sqe-gradebook-management&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=Yougeshkumar7_sqe-gradebook-management)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST_API-172554?logo=flask)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-Regression-0A9EDC?logo=pytest&logoColor=white)
[![MIT](https://img.shields.io/badge/License-MIT-facc15)](LICENSE)

**A browser-based GradeBook and a practical journey through Software Quality Engineering.**

[Features](#features) · [Architecture](#architecture) · [Quick start](#quick-start) · [REST API](#rest-api) · [Testing](#testing) · [Lab portfolio](#lab-portfolio) · [Roadmap](#roadmap)

</div>

---

## Overview

GradeBook Management evolved from a Python module into a Flask REST API and a working browser interface. The project demonstrates requirements traceability, test design, code review, static analysis, test coverage, API contracts, Selenium automation and continuous integration.

<table><tr><td align="center"><h2>5</h2>REST endpoints</td><td align="center"><h2>14</h2>API tests</td><td align="center"><h2>4</h2>UI journeys</td><td align="center"><h2>97</h2>Passing CI tests*</td></tr></table>

*Verified Lab 13 CI snapshot, November 28, 2026 UTC. Live status is shown by the badges above.*

## Features

| Application | Quality engineering |
| :--- | :--- |
| Create students by name and numeric roll number | Unit, API and real-browser regression testing |
| Enter scores between 0 and 100 | Equivalence partitioning and boundary analysis |
| Automatically update displayed averages | JSON schema and response validation |
| Reject duplicate IDs and a seventh API score | Page Object Model and explicit waits |
| Core letter grades, lookup and percentile ranking | GitHub Actions and SonarCloud |
| Visible validation messages | Hash-pinned dependency installation |

> [!NOTE]
> This is a local educational web application, not a deployed production service. Records are held in memory and reset on restart. Grading, search and percentile functions exist in the Python core; they are not yet dedicated dashboard features. Persistence, authentication and full CRUD remain planned.

## Application workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as Browser interface
    participant API as Flask API
    participant Core as GradeBook
    User->>UI: Add Ali, roll 101
    UI->>API: POST /students
    API->>Core: Validate and create student
    API-->>UI: 201 Created
    User->>UI: Add scores 80 and 90
    UI->>API: POST /students/101/scores
    API->>Core: Validate and append scores
    API-->>UI: 200 OK
    UI->>API: GET /students
    API-->>UI: Updated student records
    UI-->>User: Display average 85.00
```

The table updates through JavaScript fetch() without a full page reload. The UI rejects empty names before sending a POST request and blocks the seventh score in the current page session. The server enforces the six-score limit independently, including after refresh.

## Architecture

```mermaid
flowchart LR
    UI[HTML / CSS / JavaScript] -->|fetch + JSON| API[Flask REST API]
    API --> CORE[Student and GradeBook]
    CORE --> DATA[(In-memory records)]
    U[pytest unit tests] --> CORE
    A[Flask test client] --> API
    S[Selenium Page Object] --> UI
    CI[GitHub Actions] --> U
    CI --> A
    CI --> S
```

| Layer | Implementation |
| :--- | :--- |
| Frontend | [HTML, CSS and JavaScript](src/webapp/templates/index.html) |
| Backend | [Flask REST API](src/api/app.py) |
| Business logic | [Student and GradeBook](src/gradebook.py) |
| UI automation | [StudentPage](pages/student_page.py) |
| Regression tests | [tests/](tests/) |
| CI | [GitHub Actions workflow](.github/workflows/ci.yml) |

## Quick start

**Requirements:** Python 3.11, Git and Chrome for Selenium testing. Internet access is needed for initial dependency and driver downloads.

```bash
git clone https://github.com/Yougeshkumar7/sqe-gradebook-management.git
cd sqe-gradebook-management
python -m venv .venv
```

Activate your environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux / macOS
source .venv/bin/activate
```

Install the pinned dependencies used in CI and start the application:

```bash
python -m pip install --only-binary=:all: --require-hashes -r requirements.lock
python -m src.api.app
```

Open **http://127.0.0.1:5000/**. Stop the local server using Ctrl+C. The Flask development server is for local use.

Try adding a student with roll number 101, then scores of 80 and 90. The displayed average should become **85.00**.

## REST API

| Method | Endpoint | Description | Success |
| :--- | :--- | :--- | :---: |
| POST | `/students` | Create a student | 201 |
| GET | `/students/<id>` | Read student details | 200 |
| POST | `/students/<id>/scores` | Add a score | 200 |
| GET | `/students/<id>/average` | Calculate average | 200 |
| GET | `/students` | List all students | 200 |

<details>
<summary><b>Example requests and responses</b></summary>

Create a student with `POST /students`, using Content-Type: application/json:

```json
{"name": "Ali", "roll_no": 101}
```

Add scores using `POST /students/101/scores` twice:

```json
{"score": 80}
```

```json
{"score": 90}
```

Read `GET /students/101/average`:

```json
{"roll_no": 101, "average": 85.0}
```

Invalid requests return 400; unknown numeric student IDs return 404. The list contract exposes exactly name, roll_no and average.

</details>

[Manual API exploration](docs/api-exploration.md) · [Automated API tests](tests/test_api_gradebook.py)

### Core grading scale

| Score | Letter |
| :--- | :---: |
| 80–100 | A |
| 70 to less than 80 | B |
| 60 to less than 70 | C |
| 50 to less than 60 | D |
| 0 to less than 50 | F |

Earlier lab folders may use their own grading exercises. Percentile ranking covers ties, singleton rosters, empty rosters and missing students. See the [review checklist](docs/code-review-checklist.md).

## Testing

<div align="center">
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&pause=1600&color=22C55E&center=true&vCenter=true&width=760&lines=35+core+tests+%E2%86%92+14+API+tests+%E2%86%92+4+UI+tests;53+main+tests+passed;15+Lab+5+tests+%2B+29+Lab+6+tests;97+passing+tests+in+the+verified+CI+snapshot" alt="Animated test results"/>
</div>

| Latest verified Lab 13 CI snapshot | Passed |
| :--- | ---: |
| Core and percentile tests | 35 |
| API tests | 14 |
| Selenium UI journeys | 4 |
| **Main suite** | **53** |
| Separate Lab 5 suite | 15 |
| Separate Lab 6 suite | 29 |
| **Total** | **97** |

[Verified CI run](https://github.com/Yougeshkumar7/sqe-gradebook-management/actions/runs/46197047303). The four UI journeys also passed locally in both visible and headless Chrome modes.

### Run tests

```bash
python -m pytest tests/test_gradebook.py tests/test_coverage_gaps.py tests/test_percentile.py -v
python -m pytest tests/test_api_gradebook.py -v
python -m pytest tests/test_ui_journeys.py -v
```

Selenium creates a fresh temporary Flask server per journey. ChromeDriver is managed by Selenium Manager by default. On Windows the fixture also recognizes a compatible, approved driver at `C:\WebDriver\chromedriver-win64\chromedriver.exe`.

Headless mode on Windows:

```powershell
$env:GRADEBOOK_HEADLESS = "1"
python -m pytest tests -v
```

Headless mode on Linux/macOS:

```bash
GRADEBOOK_HEADLESS=1 python -m pytest tests -v
```

| UI journey | Verification |
| :--- | :--- |
| Add student | Student appears in table |
| Add scores | Displayed average becomes 85.00 |
| Empty student name | Visible error; no create API request |
| Seventh score | Visible error; only six score POST requests |

### Explicit waits — Lab 13

A one-second artificial API delay demonstrates the difference between fixed sleeps and waiting for actual UI state.

| Trial | Fixed sleep (0.2s) | Explicit wait (up to 10s) |
| :---: | :---: | :---: |
| 1 | FAIL | PASS |
| 2 | FAIL | PASS |
| 3 | FAIL | PASS |
| 4 | FAIL | PASS |
| 5 | FAIL | PASS |
| **Result** | **0/5** | **5/5** |

[Recorded experiment](docs/selenium-notes.md) · [Experiment script](scripts/selenium_waits.py). The script uses the local Windows driver location; run `python -m scripts.selenium_waits` on that compatible setup. The artificial delay is disabled in ordinary requests.

### Coverage evidence — Lab 11

| Historical core-module metric | Before | After |
| :--- | ---: | ---: |
| Statement coverage | 93% | 100% |
| Branch coverage | 82% | 100% |
| Combined coverage | 88% | 100% |

<table><tr><th>Baseline</th><th>After additional tests</th></tr><tr><td><img src="screenshots/coverage_before.png" alt="Historical coverage before improvement" width="440"/></td><td><img src="screenshots/coverage_after.png" alt="Historical coverage after improvement" width="440"/></td></tr></table>

The historical report is scoped to the then-current core module, not the entire expanded web application. [Coverage notes](docs/coverage-notes.md).

To measure current Python coverage locally:

```bash
python -m pip install pytest-cov
python -m pytest tests/test_gradebook.py tests/test_coverage_gaps.py tests/test_percentile.py tests/test_api_gradebook.py --cov=src --cov-branch --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html`. The current CI does not enforce or publish this coverage result.

## Continuous integration and code quality

```mermaid
flowchart LR
    P[Push or pull request] --> D[Install hash-locked dependencies]
    D --> M[53 main tests / headless browser]
    M --> L5[Lab 5 tests]
    L5 --> L6[Lab 6 tests]
    L6 --> R{CI result}
    P --> S[SonarCloud analysis]
    S --> Q{Quality Gate}
```

The CI workflow uses Python 3.11, binary-only packages and hash verification. SonarCloud reports a separate Quality Gate. See [historical Lab 10 security findings](docs/sonar-findings.md) and the [live SonarCloud dashboard](https://sonarcloud.io/summary/new_code?id=Yougeshkumar7_sqe-gradebook-management).

## Lab portfolio

| Stage | Evidence |
| :--- | :--- |
| Git collaboration, merges and rebase | [Workflow notes](docs/workflow-notes.md) · [Rebase](docs/rebase-notes.md) |
| Test planning and traceability | [Plan](docs/test-plan.md) · [Cases](docs/test-cases.md) · [RTM](docs/rtm.md) · [Triage](docs/triage-log.md) |
| Lab 5 — Equivalence partitioning | [Analysis](lab5/docs/ep-analysis.md) · [Tests](lab5/tests) |
| Lab 6 — Boundary values | [Analysis](lab6/docs/bva-analysis.md) · [Tests](lab6/tests) |
| Lab 7 — Unit testing and fixtures | [Notes](lab7/docs/unit-testing-notes.md) · [Tests](lab7/tests) |
| Lab 9 — Code review and percentile | [Review](docs/code-review-checklist.md) · [Tests](tests/test_percentile.py) |
| Lab 10 — Static analysis | [Findings](docs/sonar-findings.md) |
| Lab 11 — Coverage | [Coverage notes](docs/coverage-notes.md) |
| Lab 12 — API testing | [Exploration](docs/api-exploration.md) · [API suite](tests/test_api_gradebook.py) |
| Lab 13 — Selenium UI testing | [Experiment](docs/selenium-notes.md) · [Page Object](pages/student_page.py) · [UI suite](tests/test_ui_journeys.py) |

Earlier lab documents reflect the application's state at the time they were written.

## Project structure

```text
sqe-gradebook-management/
├── .github/workflows/ci.yml
├── src/
│   ├── gradebook.py
│   ├── api/app.py
│   └── webapp/templates/index.html
├── pages/student_page.py
├── scripts/selenium_waits.py
├── tests/
│   ├── test_gradebook.py
│   ├── test_coverage_gaps.py
│   ├── test_percentile.py
│   ├── test_api_gradebook.py
│   └── test_ui_journeys.py
├── lab5/ · lab6/ · lab7/
├── docs/
├── screenshots/
├── requirements.txt
├── requirements.lock
├── sonar-project.properties
└── LICENSE
```

## Roadmap

- [x] Core student and grade calculations
- [x] Test design, unit tests and coverage
- [x] REST API and contract tests
- [x] Web UI, Page Object Model and headless Selenium
- [ ] Lab 14 pipeline enhancements and coverage publication
- [ ] SQLite persistence and full student CRUD
- [ ] Subjects, assessments and performance analytics
- [ ] Teacher authentication and secure deployment
- [ ] Result cards and CSV export

## Contribution workflow

Create a feature branch, make focused commits, run relevant tests, open a pull request, and verify CI and SonarCloud before merging. Run earlier lab suites separately to avoid test module import conflicts.

```bash
PYTHONPATH=. python -m pytest -q lab5/tests
cd lab6 && python -m pytest -q
```

On PowerShell set `$env:PYTHONPATH = "."` before running the Lab 5 tests; run Lab 6 tests from its folder.

---

<div align="center">

**Built with Python · Verified through tests · Improved through feedback**

[MIT License](LICENSE) · [Issues](https://github.com/Yougeshkumar7/sqe-gradebook-management/issues) · [Actions](https://github.com/Yougeshkumar7/sqe-gradebook-management/actions)

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=17&duration=3500&pause=1200&color=14B8A6&center=true&vCenter=true&width=650&lines=Test.+Improve.+Commit.+Repeat.;Thanks+for+visiting+GradeBook!" alt="Animated closing message"/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:09152D,100:14B8A6&height=110&section=footer" width="100%" alt="Decorative footer"/>

</div>
