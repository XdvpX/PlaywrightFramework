# Browser Automation Test Framework

Page Object Model based test automation framework using Playwright and Python.

## Project Structure

```
.
├── Pages/                      # Page Object Model classes
│   ├── base_page.py           # Base page with common methods
│   ├── login_page.py          # Login page objects
│   └── home_page.py           # Home page objects
│
├── Test/                       # Test cases
│   └── login_test.py          # Login test scenarios
│
├── Support/                    # Support files and utilities
│   ├── test_data.py           # Test data constants
│   └── helpers.py             # Helper functions
│
├── Screenshots/                # Test screenshots
├── Reports/                    # HTML test reports
│
├── .github/workflows/          # GitHub Actions pipelines
│   └── playwright-tests.yml   # CI/CD workflow
│
├── scrapers/                   # Web scraping scripts
│
├── conftest.py                # Pytest fixtures and configuration
├── pytest.ini                 # Pytest settings
├── azure-pipelines.yml        # Azure DevOps pipeline
├── .gitlab-ci.yml             # GitLab CI pipeline
├── Pipfile                    # Pipenv dependencies
└── requirements.txt           # Pip dependencies
```

## Setup

Install dependencies:
```cmd
pip install -r requirements.txt
playwright install
```

## Running Tests

Run all tests:
```cmd
pytest
```

Run specific test file:
```cmd
pytest Test/login_test.py
```

Run tests with specific marker:
```cmd
pytest -m case_id
```

Run with verbose output:
```cmd
pytest -v
```

## CI/CD Pipelines

Three pipeline configurations available:

### GitHub Actions
Automatically runs on push/PR to main, master, develop branches.
View results in Actions tab.

### Azure DevOps
Configure pipeline using `azure-pipelines.yml`.
Publishes test results and artifacts.

### GitLab CI
Automatically runs on push/MR.
View results in CI/CD > Pipelines.

See [PIPELINE.md](PIPELINE.md) for detailed configuration.

## HTML Reports

HTML reports are automatically generated after each test run in the `Reports/` folder.

View the latest report:
```cmd
start Reports/report.html
```

The report includes:
- Test execution summary
- Pass/Fail status for each test
- Execution time
- Test metadata
- Environment details

## Test Cases

All test cases are tagged with `@pytest.mark.case_id()` for tracking.

### Login Tests
- TC001: Positive login test
- TC002: Negative username test
- TC003: Negative password test
- TC004: Empty credentials test

## Page Object Model

Each page has a dedicated class with classmethods for interactions:
- `LoginPage`: Login page interactions
- `HomePage`: Home page interactions
- `BasePage`: Common page methods

## Configuration

Browser and context configuration is managed in `conftest.py`:
- Browser: Chromium (configurable)
- Viewport: 1920x1080
- Headless: False (visible browser)

## Test Data

Test credentials and constants are defined in `Support/test_data.py`.
