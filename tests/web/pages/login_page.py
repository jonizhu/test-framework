from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class LoginPage(BasePage):
    #元素定位器 类属性
    sele_email = (By.CSS_SELECTOR, '#email')
    sele_password = (By.CSS_SELECTOR, '#password')
    sele_login_btn = (By.CSS_SELECTOR, '[data-test="login-submit"]')
    sele_assert_text = (By.CSS_SELECTOR, '#menu')
    sale_loginfaild = (By.CSS_SELECTOR, '.help-block')
    sale_assert_emailnull = (By.CSS_SELECTOR, '#email-error')
    sale_assert_passnull = (By.CSS_SELECTOR, '#password-error')

    def send_email(self, email):
        self.type(self.sele_email, email)

    def send_pass(self, password):
        self.type(self.sele_password, password, sensitive=True)

    def login(self):
        self.click(self.sele_login_btn)

    def geterrormsg(self):
        return self.find(self.sale_loginfaild).text

    def get_username_text(self):
        return self.find(self.sele_assert_text).text
    def get_email_error_text(self):
        return self.find(self.sale_assert_emailnull).text
    def get_pass_error_text(self):
        return self.find(self.sale_assert_passnull).text

    #定义显式等待：登录成功后定位
    def wait_for_loginsuccess(self):
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.sele_assert_text), message='登录成功后未找到用户名元素')
        return element

    #定义显式等待：登录失败后定位错误提示
    def wait_for_loginfail(self):
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.sale_loginfaild), message='登录失败没找到错误提示元素')
        return element

    #定义显式等待：邮箱为空登录失败后定位错误提示

    def wait_for_loginemailnull(self):
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.sale_assert_emailnull),
                                                       message='邮箱为空登录失败没找到错误提示元素')
        return element

    #定义显式等待：登录失败后定位错误提示

    def wait_for_loginpassnull(self):
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.sale_assert_passnull),
                                                       message='密码为空登录失败没找到错误提示元素')
        return element