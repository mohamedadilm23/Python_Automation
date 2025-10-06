import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_positive_login(driver):
    # Open login page
    driver.get("https://practicetestautomation.com/practice-test-login/")

    # Enter valid username and password
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    username_field.send_keys("student")
    password_field.send_keys("Password123")

    # Click Submit button
    submit_button = driver.find_element(By.ID, "submit")
    submit_button.click()

    # Wait for the success page to load
    WebDriverWait(driver, 10).until(
        EC.url_contains("practicetestautomation.com/logged-in-successfully/")
    )

    # Verify URL contains expected path
    assert "practicetestautomation.com/logged-in-successfully/" in driver.current_url

    # Verify page contains expected text
    page_text = driver.find_element(By.TAG_NAME, "body").text
    assert "Congratulations" in page_text or "successfully logged in" in page_text

    # Verify Log out button is displayed
    logout_button = driver.find_element(By.XPATH, "//a[text()='Log out']")
    assert logout_button.is_displayed()

    # Find the <strong> element and print its text
    strong_element = driver.find_element(
        By.XPATH,
        "//strong[normalize-space(text())='Congratulations student. You successfully logged in!']"
    )
    print("Strong element text:", strong_element.text)
    driver.quit()