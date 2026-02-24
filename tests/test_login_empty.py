from utils.helpers import *

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


def test_login_empty_fields(driver):

    driver.get(URL)

    click(driver, "//button[@type='submit']")

    error = get_text(driver, "//span[text()='Required']")

    assert "Required" in error