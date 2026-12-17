from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    #元素定位器 类属性
    sele_email = (By.CSS_SELECTOR, '#email')
    sele_password = (By.CSS_SELECTOR, '#password')
    sele_login_btn = (By.CSS_SELECTOR, '[data-test="login-submit"]')
    sele_login_success = (By.CSS_SELECTOR, '#menu')
    sale_login_faild = (By.CSS_SELECTOR, '.help-block')
    sale_assert_emailnull = (By.CSS_SELECTOR, '#email-error')
    sale_assert_passnull = (By.CSS_SELECTOR, '#password-error')

    def send_email(self, email):
        self.type(self.sele_email, email)

    def send_pass(self, password):
        self.type(self.sele_password, password, sensitive=True)

    def login(self):
        self.click(self.sele_login_btn)

    def wait_login_success(self):
        return self.find(self.sele_login_success).text
    def wait_login_failed(self):
        return self.find(self.sale_login_faild).text
    def wait_email_error_text(self):
        return self.find(self.sale_assert_emailnull).text
    def wait_pass_error_text(self):
        return self.find(self.sale_assert_passnull).text