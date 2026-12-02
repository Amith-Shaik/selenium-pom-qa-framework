# Selenium 4 + Pytest QA Automation Framework (POM)

A cross-browser web automation framework built with **Python**, **Selenium 4**, and **Pytest** using the **Page Object Model (POM)** design pattern. The framework features a reusable `BasePage` with explicit `WebDriverWait` synchronization (no hard `time.sleep` calls), Chrome/Edge browser selection via CLI flags, self-contained HTML reporting, and automatic screenshot capture on test failure.

## Test Execution Results

<img src="terminal_results.png" alt="Selenium Pytest Terminal Results" width="800">

<img src="html_report.png" alt="Selenium Pytest HTML Report" width="800">

## Framework Architecture

```text
selenium-pom-qa-framework/
├── pages/
│   ├── base_page.py            # Shared WebDriverWait explicit-wait & click/type helpers
│   ├── login_page.py           # SauceDemo login locators & authentication actions
│   └── inventory_page.py       # Product sorting, price parsing & cart badge helpers
├── tests/
│   └── test_selenium_suite.py  # Positive, negative & functional E2E test suite
├── conftest.py                 # Cross-browser fixture (--target-browser) & failure screenshot hook
├── pytest.ini                  # Test discovery & self-contained HTML report config
└── requirements.txt            # Python dependencies
```

## Automated Test Coverage (5/5 Passing)

| Test Case | Type | Verification |
| :--- | :--- | :--- |
| `test_valid_login` | Positive | Verifies standard user login redirect and inventory page load |
| `test_invalid_login_shows_error` | Negative | Confirms invalid password triggers the expected error banner |
| `test_locked_out_user_shows_error` | Negative | Confirms locked-out account displays the lockout message |
| `test_sort_products_price_low_to_high` | Functional | Parses product prices and asserts ascending sort order |
| `test_add_items_updates_cart_badge` | Functional | Adds 2 items to cart and verifies live badge count (`2`) |

## Quick Start

```bash
pip install -r requirements.txt
pytest
```

Optional flags:

```bash
pytest --target-browser edge
pytest --headless
```

*(Note: On Windows environments with strict Application Control policies blocking `selenium-manager.exe`, place a matching `chromedriver.exe` or `msedgedriver.exe` in the project root.)*

## Author

**Amith Shaik** — IT Support Professional, QA Automation & Aspiring Network Engineer (B.Tech CSE; PG Diplomas in Information Security Management & Software and Systems Testing).
