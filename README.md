# OWASP Juice Shop - UI & API Automation Framework

A Pytest-based automation framework for testing the OWASP Juice Shop application using Selenium, Requests, and Docker.

This project demonstrates both **UI automation testing** and **REST API automation testing**, with the application under test running through Docker.

---

## 🚀 Project Overview

This project was developed to automate key functionalities of the OWASP Juice Shop application.

The framework covers:

- UI automation using Selenium WebDriver
- API automation using Python Requests
- API authentication using Bearer Token
- Dynamic test data generation
- JSON-based test data management
- Pytest fixtures
- Docker-based application execution
- Automated screenshot capture
- Test execution using Pytest
- Git and GitHub version control

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| Pytest | Test framework |
| Selenium WebDriver | UI automation |
| Requests | REST API automation |
| Docker | Application execution |
| JSON | Test data management |
| Git | Version control |
| GitHub | Source code repository |

---

# 📂 Project Structure

```text
juice-shop-automation/
│
├── screenshots/
│   ├── all-tests.png
│   ├── api-test.png
│   ├── docker-running.png
│   └── ui-test.png
│
├── test_data/
│   ├── card-data.json
│   └── new-user.json
│
├── tests/
│   ├── test_cards_api.py
│   ├── test_login.py
│   └── test_payment.py
│
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md