import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.contact_page import ContactPage

CONTACT_URL = (Path(__file__).parent / "stand" / "contact.html").resolve().as_uri()


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    if os.environ.get("HEADLESS"):  # в CI браузер запускается без окна
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield drv
    drv.quit()


@pytest.fixture
def contact_page(driver):
    """Открытая страница формы в виде объекта ContactPage."""
    return ContactPage(driver, CONTACT_URL).open_page()
