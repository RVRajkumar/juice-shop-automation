import json
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(autouse=True)   # I use this (autouse=True) instead of beforeEach hook to login every time a test runs as I'm using selenium with Python instead of playwright
def login(driver):
    # Read credentials from JSON
    file_path = Path(__file__).parent / "test_data" / "new-user.json"

    with open(file_path, "r") as file:
        user_data = json.load(file)

    email = user_data["email"]
    password = user_data["password"]

    # Open login page
    driver.get("http://localhost:3000/#/login")

    wait = WebDriverWait(driver, 10)

    # Dismiss the welcome popup if it appears
    try:
        dismiss_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Dismiss')]")
            )
        )
        dismiss_button.click()
    except:
        pass

    # Enter email
    wait.until(
        EC.visibility_of_element_located((By.ID, "email"))
    ).send_keys(email)

    # Enter password
    driver.find_element(By.ID, "password").send_keys(password)

    # Click Login
    wait.until(
        EC.element_to_be_clickable((By.ID, "loginButton"))
    ).click()