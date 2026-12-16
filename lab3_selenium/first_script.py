from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# адрес локальной страницы логина
URL = (Path(__file__).parent / "stand" / "login.html").resolve().as_uri()

# 1. запускаем Chrome; webdriver-manager сам скачивает подходящий chromedriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
try:
    # 2. открываем страницу и выводим её заголовок
    driver.get(URL)
    print("Открыта страница:", driver.title)
finally:
    # 3. закрываем браузер, даже если произошла ошибка
    driver.quit()
