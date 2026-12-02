<div align="center">

# 🧪 Selenium Test Automation Framework

### Page Object Model · Pytest · Selenium Grid · Docker · CI

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-8-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Grid-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-F7B731?style=for-the-badge)

**A UI automation framework built the way a real team would build one:**
**readable, parallel-safe, cross-browser, and easy to extend.**

</div>

---

## 📌 Overview

This project automates the end-to-end shopping flow of [Sauce Demo](https://www.saucedemo.com), a public practice e-commerce site: login, product browsing and sorting, cart, and checkout.

The application under test is simple on purpose. The focus here is the **framework around the tests**: how drivers are created, how waits are handled, how failures are reported, and how the suite scales from a laptop to a Selenium Grid and a CI pipeline.

## ✨ Highlights

| | Feature | What it means |
|---|---|---|
| 🧱 | **Page Object Model** | Locators and page behaviour live in `pages/`. Tests read like plain steps. |
| 🌐 | **Cross-browser** | Chrome, Firefox and Edge from one `--browser` flag. |
| 🖥️ | **Local or Grid** | Same tests run on a local browser or a remote Selenium Grid. |
| ⚡ | **Parallel execution** | Every test owns its browser, so `pytest -n 4` works with no shared state. |
| ⏱️ | **Explicit waits only** | No `sleep()` and no implicit waits. Stale elements and intercepted clicks are handled in the base page. |
| 📸 | **Failure evidence** | A screenshot is saved and embedded in the HTML report for every failed test. |
| 🔁 | **Flaky-test control** | Reruns are opt-in through `pytest-rerunfailures`, so real failures are not hidden by default. |
| 📊 | **Data-driven tests** | Credentials and negative cases come from `testdata/*.json`. |
| 🏷️ | **Test tiers** | `smoke`, `regression` and `negative` markers let you run only what you need. |
| 🐳 | **Docker ready** | `docker compose up` starts a Grid with Chrome and Firefox nodes and runs the suite. |
| 🤖 | **CI pipeline** | GitHub Actions runs the suite on Chrome and Firefox and uploads the report. |

## 🏗️ Architecture

```mermaid
flowchart LR
    T[🧪 tests/] --> P[📄 pages/]
    P --> B[🧱 core/base_page]
    B --> D[🚗 core/driver_factory]
    D --> L[💻 Local browser]
    D --> G[🌐 Selenium Grid]
    C[⚙️ config.yaml + env + CLI] --> D
    T --> F[📦 testdata/]
    T --> R[📊 HTML report + screenshots]

    style T fill:#e8f5e9,stroke:#43B02A,color:#000
    style P fill:#e3f2fd,stroke:#2196F3,color:#000
    style B fill:#fff3e0,stroke:#FB8C00,color:#000
    style D fill:#f3e5f5,stroke:#8E24AA,color:#000
    style G fill:#e1f5fe,stroke:#0288D1,color:#000
    style L fill:#e1f5fe,stroke:#0288D1,color:#000
    style C fill:#fffde7,stroke:#FBC02D,color:#000
    style F fill:#fce4ec,stroke:#D81B60,color:#000
    style R fill:#e0f2f1,stroke:#00897B,color:#000
```

### 📂 Project structure

```text
selenium-automation-framework/
├── .github/workflows/ci.yml    # Cross-browser CI pipeline
├── config/config.yaml          # Default settings
├── core/
│   ├── base_page.py            # Waits, safe click, typing, visibility checks
│   ├── config.py               # CLI > environment > YAML resolution
│   ├── driver_factory.py       # Chrome / Firefox / Edge, local or remote
│   └── logger.py
├── pages/                      # Page objects
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py             # Fixtures, CLI options, failure screenshots
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_checkout.py
├── testdata/users.json         # External test data
├── utils/                      # Data loader, screenshot helper
├── Dockerfile
├── docker-compose.yml          # Hub + Chrome + Firefox + test runner
├── pytest.ini
└── requirements.txt
```

## 🚀 Getting started

### Prerequisites

- Python 3.10 or newer
- Chrome, Firefox or Edge installed (Selenium Manager downloads the matching driver automatically)

### Setup

```bash
git clone <repository-url>
cd selenium-automation-framework

python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
```

### ▶️ Run the tests

```bash
# everything, Chrome with a visible window
pytest

# headless Firefox
pytest --browser firefox --headless

# only the fast gate
pytest -m smoke

# parallel, with one retry for flaky infrastructure
pytest -n 4 --reruns 1 --headless

# negative scenarios only
pytest -m negative
```

### ⚙️ Configuration

Settings are resolved in this order, highest priority first:

1. **CLI flags**: `--browser`, `--headless`, `--base-url`, `--remote-url`
2. **Environment variables**: `BROWSER`, `HEADLESS`, `BASE_URL`, `REMOTE_URL`, `TIMEOUT`
3. **`config/config.yaml`**

## 🐳 Selenium Grid with Docker

```bash
docker compose up --build --abort-on-container-exit
```

This starts a Selenium Hub with Chrome and Firefox nodes, then runs the suite in four parallel workers against the Grid. The report is written to `reports/` on your machine.

To run against Firefox:

```bash
BROWSER=firefox docker compose up --build --abort-on-container-exit
```

## 📊 Reporting

After each run, open `reports/report.html`.

- ✅ Pass / fail summary with durations
- 📸 Embedded screenshot and page URL for every failure
- 📝 Full log in `reports/test.log`

## 🧠 Design decisions

**One browser per test.** Slower than sharing a session, but tests can never leak state into each other, and parallel runs need no extra locking.

**Page objects expose behaviour, not elements.** Tests call `inventory_page.add_to_cart("Sauce Labs Backpack")` and never touch a locator. A UI change means editing one file.

**Waiting is centralised.** `BasePage` wraps every interaction with an explicit wait, ignores stale element errors, and falls back to a JavaScript click when a click is intercepted. Page objects stay free of timing code.

**Assertions live in tests only.** Page objects return data such as names, prices and messages. The test decides what is correct.

**Retries are a choice.** Reruns are off by default so a genuinely failing test is not masked. CI turns them on for infrastructure noise.

## 🗺️ Test coverage

| Area | Scenarios |
|---|---|
| 🔐 **Login** | Valid login, wrong password, unknown user, empty username, empty password, locked-out user, logout |
| 🛍️ **Inventory** | Product count, sort by price (both directions), sort by name, cart badge on add and remove |
| 🛒 **Cart and checkout** | Cart contents, full purchase, order total equals subtotal plus tax, required-field validation |

## 🔧 Adding a new test

1. Create a page object in `pages/` that extends `BasePage`.
2. Add a fixture for it in `tests/conftest.py`.
3. Write the test in `tests/`, tag it with `smoke`, `regression` or `negative`.
4. Put any new input data in `testdata/`.

## 👩‍💻 Author

**Dilmi Senevirathna**

---

<div align="center">

📄 Released under the MIT License

</div>
