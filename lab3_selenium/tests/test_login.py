from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

VALID_USER = "student"
VALID_PASSWORD = "Password123"


def login(driver, url, user, password):
    """Открывает страницу логина, вводит данные и нажимает «Войти»."""
    driver.get(url)
    driver.find_element(By.ID, "username").send_keys(user)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-btn").click()


def wait_visible(driver, locator, timeout=5):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))


def test_page_title(driver, login_url):
    driver.get(login_url)
    assert driver.title == "Вход в систему"
    assert driver.find_element(By.ID, "login-btn").is_displayed()


def test_successful_login_shows_logout(driver, login_url):
    login(driver, login_url, VALID_USER, VALID_PASSWORD)
    logout = wait_visible(driver, (By.ID, "logout-btn"))
    assert logout.text == "Logout"
    assert VALID_USER in driver.find_element(By.ID, "welcome").text


def test_invalid_password_shows_error(driver, login_url):
    login(driver, login_url, VALID_USER, "wrong-password")
    error = wait_visible(driver, (By.ID, "error"))
    assert error.text == "Неверное имя пользователя или пароль"
    assert not driver.find_element(By.ID, "logout-btn").is_displayed()


def test_empty_fields_show_error(driver, login_url):
    login(driver, login_url, "", "")
    error = wait_visible(driver, (By.ID, "error"))
    assert error.text == "Введите имя пользователя и пароль"


def test_logout_returns_to_login_form(driver, login_url):
    login(driver, login_url, VALID_USER, VALID_PASSWORD)
    wait_visible(driver, (By.ID, "logout-btn")).click()
    wait_visible(driver, (By.ID, "login-btn"))
    assert driver.find_element(By.ID, "username").get_attribute("value") == ""
