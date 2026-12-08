from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from pages.register_page import RegisterPage
from selenium.webdriver.support import expected_conditions as EC

def test_register(driver):
    registerpage = RegisterPage(driver)
    registerpage.open('https://practicesoftwaretesting.com/auth/register')
    # 等第一个输入框出现，说明页面加载好了
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '#first_name'))
    )
    registerpage.input_firstname('Joni')
    registerpage.input_lastname('Zhu')
    registerpage.input_date_birth('1994-04-15')
    registerpage.input_country('Armenia')
    registerpage.input_postal_code('234')
    registerpage.input_house_num('11')
    registerpage.input_street('Marshall Springs')
    registerpage.input_city('Prosaccobury')
    registerpage.input_state('Missouri')
    registerpage.input_phone('18989098789')
    registerpage.input_email('jonizhu67@gmail.com')
    registerpage.input_password('v9T#mQ2!zR4')
    registerpage.click_register()
    WebDriverWait(driver,10).until(lambda driver: driver.current_url!='https://practicesoftwaretesting.com/auth/register')
    assert driver.current_url == 'https://practicesoftwaretesting.com/auth/login'

def test_registerfailed(driver):
    registerpage = RegisterPage(driver)
    registerpage.open('https://practicesoftwaretesting.com/auth/register')
    # 等第一个输入框出现，说明页面加载好了
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '#first_name'))
    )
    registerpage.input_firstname('Joni')
    registerpage.input_lastname('')
    registerpage.input_date_birth('1994-04-15')
    registerpage.input_country('Armenia')
    registerpage.input_postal_code('234')
    registerpage.input_house_num('11')
    registerpage.input_street('Marshall Springs')
    registerpage.input_city('Prosaccobury')
    registerpage.input_state('Missouri')
    registerpage.input_phone('18989098789')
    registerpage.input_email('jonizhu67@gmail.com')
    registerpage.input_password('v9T#mQ2!zR4')
    registerpage.click_register()
    WebDriverWait(driver,10).until(lambda driver: driver.current_url=='https://practicesoftwaretesting.com/auth/register')
    assert driver.current_url == 'https://practicesoftwaretesting.com/auth/register'
