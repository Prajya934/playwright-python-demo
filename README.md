# Playwright Python Automation Demo

Clean **Playwright + Python (`pytest`)** UI test automation suite using the **Page Object Model (POM)** against the public [SauceDemo](https://www.saucedemo.com) practice app, with **HTML reporting**, **automatic screenshots on failure**, and **GitHub Actions CI**.

## Structure

```text
playwright-python-demo/
├── .github/workflows/ci.yml   # GitHub Actions headless Chromium CI
├── pages/
│   ├── base_page.py           # Shared navigation helpers
│   ├── login_page.py          # Authentication page locators & actions
│   └── inventory_page.py      # Sorting & cart helpers
├── tests/
│   └── test_saucedemo.py      # 6 smoke + regression test cases
├── pytest.ini                 # Browser, screenshot & HTML report config
└── requirements.txt
```

## Test Coverage (6 Cases)
- **Smoke:** Valid login opens inventory page; locked-out user sees error banner
- **Regression:** Invalid credentials rejected; price sort (low-to-high) verified numerically; add/remove updates cart badge; cart page displays selected item

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest
```

Run only smoke tests:

```bash
pytest -m smoke
```

## Outputs
- HTML Report: `reports/report.html`
- Failure Screenshots: `test-results/`
- CI Artifacts: uploaded automatically on every GitHub Actions run

## Author
**Prajwal Gunjal** — Quality Engineer  
[Portfolio](https://prajya934.github.io/prajwal-gunjal-portfolio/) · [LinkedIn](https://www.linkedin.com/in/prajwal-gunjal-59a05838a/) · [GitHub](https://github.com/Prajya934)
