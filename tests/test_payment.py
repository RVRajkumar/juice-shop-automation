from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


def test_add_payment_card(driver):

    wait = WebDriverWait(driver, 10)

    # 1 Open Account menu
    account = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "navbarAccount")
        )
    )
    account.click()

    # 2 Open Orders and Payment
    orders_payment = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "button[aria-label='Show Orders and Payment Menu']"
            )
        )
    )
    orders_payment.click()

    # 3 Open My Payment Options
    payment_options = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "button[routerlink='/saved-payment-methods']"
            )
        )
    )
    payment_options.click()

    # 4 Open Add new card
    add_card = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//mat-expansion-panel-header"
                "[.//*[normalize-space()='Add new card']]"
            )
        )
    )
    add_card.click()

    # 5 Enter name
    name = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mat-input-3"]')
        )
    )
    name.click()
    name.send_keys("TestRaj Automation")

    # 6 Enter card number
    card_number = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mat-input-4"]')
        )
    )
    card_number.click()
    card_number.send_keys("1234567887654322")

    # 7 Select expiry month
    expiry_month = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mat-input-5"]')
        )
    )

    Select(expiry_month).select_by_value("8")

    # 8 Select expiry year
    expiry_year = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="mat-input-6"]')
        )
    )

    Select(expiry_year).select_by_value("2080")

    # 9 Submit card
    submit_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "submitButton")
        )
    )
    submit_button.click()

    # 10 Verify the newly added card
    added_card = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//*[normalize-space()='TestRaj Automation']"
            )
        )
    )

    assert added_card.is_displayed()