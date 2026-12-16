import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

LOGIN_URL = (Path(__file__).parent.parent / "stand" / "login.html").resolve().as_uri()


@pytest.fixture
def driver():
    """Запускает Chrome перед каждым тестом и закрывает после него."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,800")
    if os.environ.get("HEADLESS"):  # в CI браузер запускается без окна
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield drv
    drv.quit()


@pytest.fixture
def login_url():
    return LOGIN_URL
