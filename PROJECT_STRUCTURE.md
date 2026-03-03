# Project Structure

## Page Object Model Test Framework

```
KIRO_Projects/
│
├── Pages/                          # Page Object Model classes
│   ├── base_page.py               # Base page with common methods
│   ├── login_page.py              # Login page objects and methods
│   └── home_page.py               # Home page objects and methods
│
├── Test/                           # Test cases
│   └── login_test.py              # Direct test methods with @pytest.mark.case_id
│
├── Support/                        # Support files and utilities
│   ├── test_data.py               # Test data constants
│   └── helpers.py                 # Helper functions
│
├── Screenshots/                    # Test execution screenshots
│
├── scrapers/                       # Web scraping scripts (legacy)
│
├── conftest.py                    # Pytest fixtures (browser, context, page)
├── pytest.ini                     # Pytest configuration
├── Pipfile                        # Pipenv dependencies
├── requirements.txt               # Pip dependencies
└── README.md                      # Project documentation
```

## Key Components

### Pages/
Contains Page Object Model classes with @classmethod decorators:
- Each page has its own class (LoginPage, HomePage)
- Methods are classmethods for easy access
- Locators defined as class variables
- No __init__.py needed

### Test/
Contains test files following *_test.py naming:
- Direct test methods without class wrappers
- Each test has @pytest.mark.case_id() decorator
- Tests use page objects from Pages/
- Triple-quoted docstrings for test descriptions
- No __init__.py needed

### Support/
Contains helper utilities and test data:
- test_data.py: Constants and test data
- helpers.py: Utility functions
- No __init__.py needed

### conftest.py
Central configuration for:
- Browser setup and teardown
- Context configuration
- Page fixtures
- Test data fixtures

## Running Tests

```cmd
pytest                              # Run all tests
pytest Test/login_test.py          # Run specific file
pytest -v                          # Verbose output
pytest -m case_id                  # Run tests with marker
```

## Test Results

All 4 test cases passing:
- TC001: Positive login test
- TC002: Negative username test
- TC003: Negative password test
- TC004: Empty credentials test
