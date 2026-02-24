from utils.helpers import *

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


def test_login_invalid_password(driver):

    driver.get(URL)

    type_text(driver, "//input[@name='username']", "Admin")
    type_text(driver, "//input[@name='password']", "wrong123")

    click(driver, "//button[@type='submit']")

    error = get_text(driver, "//p[contains(@class,'alert-content-text')]")

    assert "Invalid credentials" in error