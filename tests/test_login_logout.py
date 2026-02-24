from utils.helpers import *

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


def test_login_logout(driver):

    driver.get(URL)

    # Login
    type_text(driver, "//input[@name='username']", "Admin")
    type_text(driver, "//input[@name='password']", "admin123")

    click(driver, "//button[@type='submit']")

    # Wait till dashboard loads
    wait_for_element(driver, "//p[@class='oxd-userdropdown-name']")

    # Open dropdown
    click(driver, "//p[@class='oxd-userdropdown-name']")

    # Click logout
    click(driver, "//a[text()='Logout']")

    # Verify login button appears
    wait_for_element(driver, "//button[@type='submit']")

    # Check username field is present
    assert driver.find_element("xpath", "//input[@name='username']").is_displayed()