# SQAT Assignment  
## Automated UI Testing with Playwright & Pytest (No WebDriver)

---

## Project Overview

This repository contains the implementation of **Assignment 5** for the  
**Software Quality Assurance and Testing (SQAT)** course.

The goal of this assignment is to design and implement **automated, repeatable UI tests**
using a modern testing framework, proper test lifecycle management, logging, reporting,
and defect documentation.

**Application Under Test:**  
https://the-internet.herokuapp.com

---

## Assignment Objectives Covered

✔ Automated test execution using **pytest**  
✔ Browser automation using **Playwright (NO WebDriver)**  
✔ Setup & teardown lifecycle implementation  
✔ Logging to file using Python `logging`  
✔ Minimum **3 automated test cases**  
✔ HTML test execution report  
✔ Automatic screenshots on test failure  
✔ Test cases & bug reports using provided templates  

---

## Technology Stack

| Category | Tool                  |
|--------|-----------------------|
| Language | Python 3.13+          |
| Automation | Playwright (Chromium) |
| Test Framework | pytest                |
| Reporting | pytest-html           |
| Logging | Python logging module |


---

## Prerequisites

Ensure the following are installed on your system:

- **Python 3.9 or higher**
- **pip** (Python package manager)

Verify installation:
```bash
python --version
pip --version
```

# Setup & Installation
## Clone the Repository

```bash
git clone <your-github-repository-url>
cd sqat_assignment
```

## Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

### Windows
```bash
venv\Scripts\activate
```

### macOS / Linux
```bash
source venv/bin/activate
```

## Install Project Dependencies

```bash
pip install -r requirements.txt
```

## Install Playwright Browsers

```bash
playwright install
```

---
# Run Tests with HTML Report

```bash
pytest --html=report.html --self-contained-html
```