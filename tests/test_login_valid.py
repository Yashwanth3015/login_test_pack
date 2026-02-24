from utils.helpers import *

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


def test_login_valid(driver):

    driver.get(URL)

    type_text(driver, "//input[@name='username']", "Admin")
    type_text(driver, "//input[@name='password']", "admin123")

    click(driver, "//button[@type='submit']")

    wait_for_element(driver, "//h6[text()='Dashboard']")

    assert "Dashboard" in get_text(driver, "//h6[text()='Dashboard']")