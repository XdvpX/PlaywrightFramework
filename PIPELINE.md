# CI/CD Pipeline Configuration

## Available Pipelines

### 1. GitHub Actions
**File**: `.github/workflows/playwright-tests.yml`

**Triggers**:
- Push to main, master, develop branches
- Pull requests to main, master, develop
- Manual workflow dispatch

**Steps**:
1. Checkout code
2. Setup Python 3.12
3. Install dependencies
4. Install Playwright browsers
5. Run tests
6. Upload HTML report (always)
7. Upload screenshots (on failure)

**Usage**:
```bash
# Automatically runs on push/PR
# Manual trigger: Go to Actions tab > Playwright Tests > Run workflow
```

**Artifacts**:
- HTML test report (30 days retention)
- Screenshots on failure (30 days retention)

### 2. Azure DevOps
**File**: `azure-pipelines.yml`

**Triggers**:
- Push to main, master, develop branches
- Pull requests to main, master, develop

**Pool**: Windows Latest

**Steps**:
1. Setup Python 3.12
2. Install dependencies
3. Install Playwright browsers
4. Run tests with JUnit XML output
5. Publish test results
6. Publish HTML report artifact
7. Publish screenshots on failure

**Usage**:
1. Create new pipeline in Azure DevOps
2. Select existing YAML file
3. Choose `azure-pipelines.yml`
4. Run pipeline

**Artifacts**:
- Test results (JUnit format)
- HTML report
- Screenshots on failure

### 3. GitLab CI
**File**: `.gitlab-ci.yml`

**Triggers**:
- Push to main, master, develop branches
- Merge requests

**Image**: `mcr.microsoft.com/playwright/python:v1.58.0-focal`

**Stages**:
1. Test stage with Playwright execution

**Steps**:
1. Install dependencies
2. Run tests with JUnit XML output
3. Publish artifacts

**Usage**:
```bash
# Automatically runs on push/MR
# View results in CI/CD > Pipelines
```

**Artifacts**:
- HTML reports (30 days)
- Screenshots (30 days)
- JUnit test results

## Pipeline Features

### Test Execution
- Runs all tests in `Test/` directory
- Verbose output enabled
- Generates HTML and JUnit XML reports

### Artifact Management
- HTML reports uploaded after every run
- Screenshots uploaded on test failures
- 30-day retention period

### Test Results
- JUnit XML format for CI integration
- HTML report for detailed analysis
- Test case IDs tracked (TC001, TC002, etc.)

### Browser Configuration
- Chromium browser installed
- Headless mode for CI
- Windows environment

## Local Testing Before Pipeline

Test pipeline configuration locally:

```cmd
# Install dependencies
pip install -r requirements.txt
playwright install chromium

# Run tests as pipeline would
pytest Test/ -v

# Check reports
start Reports/report.html
```

## Environment Variables

No environment variables required for basic setup.

For advanced configuration, add to pipeline:
- `BROWSER`: Browser type (chromium/firefox/webkit)
- `HEADLESS`: Run in headless mode (true/false)
- `BASE_URL`: Override base URL for tests

## Troubleshooting

### Pipeline Fails on Browser Install
**Solution**: Ensure `playwright install --with-deps` is used

### Tests Timeout
**Solution**: Increase timeout in pipeline YAML (default: 60 minutes)

### Artifacts Not Uploading
**Solution**: Check Reports/ and Screenshots/ folders exist

### Python Version Mismatch
**Solution**: Verify Python 3.12 is specified in pipeline

## Best Practices

1. Run tests locally before pushing
2. Review HTML reports for failures
3. Check screenshots for visual issues
4. Keep dependencies updated
5. Monitor pipeline execution time
6. Archive old reports regularly

## Pipeline Status Badges

### GitHub Actions
```markdown
![Playwright Tests](https://github.com/USERNAME/REPO/actions/workflows/playwright-tests.yml/badge.svg)
```

### Azure DevOps
```markdown
[![Build Status](https://dev.azure.com/ORG/PROJECT/_apis/build/status/PIPELINE)](https://dev.azure.com/ORG/PROJECT/_build/latest?definitionId=ID)
```

### GitLab CI
```markdown
[![pipeline status](https://gitlab.com/USERNAME/REPO/badges/main/pipeline.svg)](https://gitlab.com/USERNAME/REPO/-/commits/main)
```
