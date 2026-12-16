from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ContactPage(BasePage):
    """Page Object формы обратной связи."""

    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    MESSAGE = (By.ID, "message")
    CONSENT = (By.ID, "consent")
    SUBMIT = (By.ID, "submit-btn")
    SUCCESS = (By.ID, "success")
    ERRORS = {
        "name": (By.ID, "name-error"),
        "email": (By.ID, "email-error"),
        "phone": (By.ID, "phone-error"),
        "message": (By.ID, "message-error"),
        "consent": (By.ID, "consent-error"),
    }

    def __init__(self, driver, url):
        super().__init__(driver)
        self.url = url

    def open_page(self):
        self.open(self.url)
        return self

    def fill_form(self, name="", email="", phone="", message="", consent=False):
        self.type_text(self.NAME, name)
        self.type_text(self.EMAIL, email)
        self.type_text(self.PHONE, phone)
        self.type_text(self.MESSAGE, message)
        self.set_checkbox(self.CONSENT, consent)
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    def is_success_visible(self):
        return self.is_displayed(self.SUCCESS)

    def get_success_text(self):
        return self.get_text(self.SUCCESS)

    def visible_errors(self):
        """Возвращает словарь {поле: текст ошибки} для видимых сообщений об ошибках."""
        result = {}
        for field, locator in self.ERRORS.items():
            if self.is_displayed(locator):
                result[field] = self.driver.find_element(*locator).text
        return result
