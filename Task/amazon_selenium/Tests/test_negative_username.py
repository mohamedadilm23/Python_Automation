import pytest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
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

def google_chrome(driver):
    # Go to Google
    driver.get("https://www.google.com")

    # Find search box and type the URL
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("https://practicetestautomation.com/practice-test-login/")
    search_box.send_keys(Keys.RETURN)

def test_negative_username(driver):
    # Optionally search the URL on Google first
    google_chrome(driver)

    # Then open the actual login page
    driver.get("https://practicetestautomation.com/practice-test-login/")

    # Type invalid username and valid password
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    username_field.send_keys("Adil")  # Invalid username
    password_field.send_keys("Password123")  # Valid password

    # Push Submit button
    submit_button = driver.find_element(By.ID, "submit")
    submit_button.click()

    # Wait for error message to appear
    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "error"))
    )

    # Print the error/toast message
    print("Error message displayed:", error_message.text)

    # Verify error message is displayed
    assert error_message.is_displayed()

    # Verify error message text
    assert error_message.text == "Your username is invalid!"
