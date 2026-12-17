from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class RegisterPage(BasePage):
    sele_first_name = (By.CSS_SELECTOR, '#first_name')
    sele_last_name = (By.CSS_SELECTOR, '#last_name')
    sele_date_birth = (By.CSS_SELECTOR, '#dob')
    sele_country = (By.CSS_SELECTOR, '#country')
    sele_postal_code = (By.CSS_SELECTOR, '#postal_code')
    sele_house_num = (By.CSS_SELECTOR, '#house_number')
    sele_street = (By.CSS_SELECTOR, '#street')
    sele_city = (By.CSS_SELECTOR, '#city')
    sele_state = (By.CSS_SELECTOR, '#state')
    sele_phone = (By.CSS_SELECTOR, '#phone')
    sele_email = (By.CSS_SELECTOR, '#email')
    sele_password = (By.CSS_SELECTOR, '#password')
    sele_register = (By.CSS_SELECTOR, '[data-test="register-submit"]')

    def input_firstname(self,firstname):
        self.type(self.sele_first_name,firstname)

    def input_lastname(self,lastname):
        self.type(self.sele_last_name,lastname)

    def input_date_birth(self,date_birth):
        self.type(self.sele_date_birth,date_birth)

    def input_country(self,country):
        self.type(self.sele_country,country)

    def input_postal_code(self,postal_code):
        self.type(self.sele_postal_code,postal_code)

    def input_house_num(self,house_num):
        self.type(self.sele_house_num,house_num)

    def input_street(self,street):
        self.type(self.sele_street,street)

    def input_city(self,city):
        self.type(self.sele_city,city)

    def input_state(self,state):
        self.type(self.sele_state,state)

    def input_phone(self,phone):
        self.type(self.sele_phone,phone)

    def input_email(self,email):
        self.type(self.sele_email,email)

    def input_password(self,password):
        self.type(self.sele_password,password, sensitive=True)

    def click_register(self):
        self.click(self.sele_register)

    def wait_register_success(self):
        self.wait_until(EC.url_contains('auth/login'))

    def wait_register_fail(self):
        self.wait_until(EC.url_contains('auth/register'))