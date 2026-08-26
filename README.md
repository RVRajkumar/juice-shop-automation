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
|---|---|
| Python | Programming language |
| Pytest | Test framework |
| Selenium WebDriver | UI automation |
| Requests | REST API automation |
| Docker | Application execution |
| JSON | Test data management |
| Git | Version control |
| GitHub | Source code repository |

---

## 📂 Project Structure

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
```

---

## 📥 Project Setup

### 1. Clone the Repository

Clone the repository using Git:

```bash
git clone https://github.com/RVRajkumar/juice-shop-automation.git
```

Navigate to the project directory:

```bash
cd juice-shop-automation
```

### 2. Create a Virtual Environment

It is recommended to use a Python virtual environment.

Create the virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Python Dependencies

The required Python dependencies are maintained in:

```text
requirements.txt
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

The framework uses the required packages for:

- Pytest
- Selenium
- Requests
- WebDriver automation

---

## 🐳 Running OWASP Juice Shop Using Docker

The application under test is executed using Docker.

Make sure **Docker Desktop is running** before starting the application.

### 1. Pull the Juice Shop Docker Image

If the image is not already available locally:

```bash
docker pull bkimminich/juice-shop
```

### 2. Start the Application

Run the OWASP Juice Shop container:

```bash
docker run -d -p 3000:3000 bkimminich/juice-shop
```

The application will be available at:

```text
http://localhost:3000
```

### 3. Verify the Docker Container

Check the running containers:

```bash
docker ps
```

The output should show the Juice Shop container with port mapping similar to:

```text
0.0.0.0:3000->3000/tcp
```

Example:

```text
CONTAINER ID   IMAGE                   STATUS         PORTS
xxxxxxxxxxxx   bkimminich/juice-shop  Up ...         0.0.0.0:3000->3000/tcp
```

Open the application in a browser:

```text
http://localhost:3000
```

### 4. Stop the Container

To stop the running Juice Shop container:

```bash
docker stop <container_id>
```

For example:

```bash
docker stop xxxxxxxxxxxx
```

You can find the container ID using:

```bash
docker ps
```

### 5. Start an Existing Container

If the container already exists and is stopped:

```bash
docker start <container_id>
```

---

## 🧪 Test Framework

The framework uses **Pytest** as the primary test execution framework.

The tests are organized into separate modules based on functionality.

```text
tests/
├── test_cards_api.py
├── test_login.py
└── test_payment.py
```

### Test Modules

#### `test_login.py`

Contains UI automation tests related to the Juice Shop login functionality.

The test interacts with the application through Selenium WebDriver.

#### `test_payment.py`

Contains UI automation tests related to payment functionality.

The test validates the payment flow through the Juice Shop user interface.

#### `test_cards_api.py`

Contains REST API automation tests related to card/payment functionality.

The tests use the Python Requests library to communicate directly with the application APIs.

---

## 🔐 API Authentication

The API automation framework supports authentication using a **Bearer Token**.

The general authentication flow is:

```text
Login API
    ↓
Receive Authentication Token
    ↓
Store Token
    ↓
Send Token in Authorization Header
    ↓
Execute Authenticated API Request
```

Authenticated API requests use the following HTTP header:

```http
Authorization: Bearer <token>
```

This allows the API tests to execute endpoints that require an authenticated user.

---

## 📊 Test Data Management

Test data is maintained separately from the test implementation using JSON files.

The project contains:

```text
test_data/
├── card-data.json
└── new-user.json
```

### `card-data.json`

Contains test data required for card/payment-related API testing.

### `new-user.json`

Contains data required for creating or testing a new user.

Keeping test data separately from test logic makes the framework easier to maintain and update.

---

## 🔧 Pytest Fixtures

Common setup and reusable test configuration are maintained in:

```text
conftest.py
```

Pytest fixtures can be used to provide reusable functionality such as:

- WebDriver setup
- WebDriver teardown
- Application URL
- API configuration
- Common test setup
- Screenshot handling

This helps avoid duplicating common setup and teardown logic across individual test files.

---

## 📸 Screenshots

Screenshots generated during test execution are maintained in:

```text
screenshots/
```

Current project screenshots include:

```text
screenshots/
├── all-tests.png
├── api-test.png
├── docker-running.png
└── ui-test.png
```

These screenshots provide evidence of:

- Docker application execution
- UI test execution
- API test execution
- Complete test execution

---

## ▶️ Running the Tests

Before executing the tests, make sure:

- Docker Desktop is running.
- The Juice Shop container is running.
- The application is accessible at:

```text
http://localhost:3000
```

### Run All Tests

To execute all tests:

```bash
pytest
```

### Run Tests with Verbose Output

For more detailed test output:

```bash
pytest -v
```

### Run UI Tests

To execute the login UI test:

```bash
pytest tests/test_login.py -v
```

To execute the payment UI test:

```bash
pytest tests/test_payment.py -v
```

### Run API Tests

To execute the API automation tests:

```bash
pytest tests/test_cards_api.py -v
```

### Run a Specific Test

A specific test can be executed using the test file and test function name:

```bash
pytest tests/test_login.py::test_login -v
```

Replace the test function name with the required test name if different.

---

## 🧩 Framework Architecture

The overall execution flow of the framework can be represented as:

```text
                         OWASP JUICE SHOP
                                │
                                │
                         Docker Container
                                │
                         localhost:3000
                                │
                  ┌─────────────┴─────────────┐
                  │                           │
                  ▼                           ▼
            UI Automation               API Automation
                  │                           │
                  ▼                           ▼
            Selenium WebDriver           Requests
                  │                           │
                  ▼                           ▼
            Pytest Test Cases           Pytest Test Cases
                  │                           │
                  └─────────────┬─────────────┘
                                │
                                ▼
                         Test Execution
                                │
                                ▼
                            Screenshots
```

---

## 🔄 Test Execution Flow

The typical execution flow is:

```text
1. Start Docker Desktop
        ↓
2. Start OWASP Juice Shop container
        ↓
3. Verify application at localhost:3000
        ↓
4. Activate Python virtual environment
        ↓
5. Install dependencies
        ↓
6. Execute Pytest test cases
        ↓
7. UI tests execute through Selenium
        ↓
8. API tests execute through Requests
        ↓
9. Test results are generated
        ↓
10. Screenshots provide execution evidence
```

---

## 🌐 Application Under Test

The application used for this automation framework is:

**OWASP Juice Shop**

OWASP Juice Shop is an intentionally insecure web application designed for security training, awareness demonstrations, and testing.

The application is executed locally using Docker.

Application URL:

```text
http://localhost:3000
```

---

## 🔍 Testing Scope

The automation framework currently demonstrates testing in the following areas.

### UI Testing

- Login functionality
- Payment-related functionality
- Browser-based interaction using Selenium

### API Testing

- REST API requests
- Authentication
- Bearer Token handling
- Card/payment-related API functionality
- JSON request and response handling

### Infrastructure

- Docker-based application execution
- Local application environment
- Git version control
- GitHub source code management

---

## 📌 Why Selenium + Requests?

The framework uses both Selenium and Requests because they serve different testing purposes.

### Selenium

Selenium is used for testing the application's UI.

It simulates real user interactions such as:

```text
Open Browser
     ↓
Navigate to Application
     ↓
Enter Credentials
     ↓
Click UI Elements
     ↓
Validate Application Behaviour
```

### Requests

Python Requests is used for direct API communication.

Instead of interacting with the UI, API tests communicate directly with backend endpoints:

```text
Test Case
   ↓
HTTP Request
   ↓
API Endpoint
   ↓
HTTP Response
   ↓
Response Validation
```

Using both approaches provides broader automation coverage.

---

## 🧪 Test Data Driven Approach

The framework keeps test data in JSON files instead of hardcoding all data directly inside test cases.

Example structure:

```text
test_data/
│
├── card-data.json
└── new-user.json
```

This approach provides:

- Better maintainability
- Easier test data updates
- Separation of test data and test logic
- Reusability
- Cleaner test cases

---

## 🧹 `.gitignore`

The project includes a `.gitignore` file to prevent unnecessary files from being committed to the Git repository.

Typical files that should not be committed include:

```text
__pycache__/
*.pyc
.venv/
venv/
.idea/
.pytest_cache/
```

Sensitive credentials or environment-specific files should also be excluded from version control.

---

## 🔧 Troubleshooting

### Docker Container Is Not Running

Check the running containers:

```bash
docker ps
```

If the Juice Shop container is not running, start it again:

```bash
docker run -d -p 3000:3000 bkimminich/juice-shop
```

### Port 3000 Is Already in Use

Check whether another container is using port 3000:

```bash
docker ps
```

If necessary, stop the existing container:

```bash
docker stop <container_id>
```

Then start Juice Shop again:

```bash
docker run -d -p 3000:3000 bkimminich/juice-shop
```

### Application Is Not Accessible

Open:

```text
http://localhost:3000
```

If it does not load, verify that Docker Desktop is running and check:

```bash
docker ps
```

### Pytest Command Is Not Recognized

Make sure the virtual environment is activated:

```powershell
venv\Scripts\activate
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

Verify Pytest:

```bash
pytest --version
```

### Selenium Browser Issues

Make sure Google Chrome is installed and that the Selenium version used by the project supports the installed browser.

If the browser does not start correctly, verify the Selenium installation:

```bash
pip install selenium
```

---

## 📈 Future Enhancements

The framework can be extended with additional automation capabilities such as:

- HTML test reports
- Allure reporting
- Logging framework
- Page Object Model
- API request/response logging
- Environment configuration
- CI/CD integration
- GitHub Actions
- Dockerized test execution
- Parallel test execution
- Additional UI test coverage
- Additional API endpoint coverage
- Database validation
- Security test automation

---

## 📚 Key Learning Areas Demonstrated

This project demonstrates practical knowledge of:

- Python automation
- Pytest
- Selenium WebDriver
- REST API testing
- HTTP methods
- API authentication
- Bearer Token authentication
- JSON
- Test data management
- Pytest fixtures
- Docker
- Git
- GitHub
- UI automation
- API automation
- End-to-end test execution

---

## 🔗 Repository

GitHub repository:

https://github.com/RVRajkumar/juice-shop-automation

---

## 👨‍💻 Author

**Rajkumar Veerakumar**

GitHub:

https://github.com/RVRajkumar
