import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

SCREENSHOT_DIR = "reports/screenshots"


def create_folder():
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)


def take_screenshot(driver, name):
    create_folder()
    driver.save_screenshot(f"{SCREENSHOT_DIR}/{name}.png")


def click(driver, xpath):
    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        ).click()
    except Exception:
        take_screenshot(driver, "click_error")
        raise


def type_text(driver, xpath, text):
    try:
        el = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        )
        el.clear()
        el.send_keys(text)
    except Exception:
        take_screenshot(driver, "type_error")
        raise


def get_text(driver, xpath):
    try:
        return WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        ).text
    except Exception:
        take_screenshot(driver, "gettext_error")
        raise


def wait_for_element(driver, xpath, timeout=10):
    try:
        WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        )
    except TimeoutException:
        take_screenshot(driver, "wait_timeout")
        raise