from selenium.webdriver.common.by import By
import time


def test_login_valid(driver):
    time.sleep(2)
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(3)

    assert "dashboard" in driver.current_url.lower()


def test_login_invalid(driver):
    time.sleep(2)
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("wrongpass")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(2)

    # Intentional failure to show screenshot
    assert "dashboard" in driver.current_url.lower()