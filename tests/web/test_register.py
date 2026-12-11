from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from pages.register_page import RegisterPage
from selenium.webdriver.support import expected_conditions as EC
from config.settings import WEB_BASE_URL
from data.test_data import build_register_user

def test_register(driver):
    registerpage = RegisterPage(driver)
    registerpage.open(f'{WEB_BASE_URL}auth/register')
    # 等第一个输入框出现，说明页面加载好了
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '#first_name'))
    )
    #每次调用生成新的唯一邮箱，保证用例可重复执行
    user = build_register_user()
    registerpage.input_firstname(user['first_name'])
    registerpage.input_lastname(user['last_name'])
    registerpage.input_date_birth(user['dob'])
    registerpage.input_country(user['country'])
    registerpage.input_postal_code(user['postal_code'])
    registerpage.input_house_num(user['house_number'])
    registerpage.input_street(user['street'])
    registerpage.input_city(user['city'])
    registerpage.input_state(user['state'])
    registerpage.input_phone(user['phone'])
    registerpage.input_email(user['email'])
    registerpage.input_password(user['password'])
    registerpage.click_register()
    WebDriverWait(driver,10).until(lambda driver: driver.current_url!=f'{WEB_BASE_URL}auth/register')
    assert driver.current_url == f'{WEB_BASE_URL}auth/login'

def test_registerfailed(driver):
    registerpage = RegisterPage(driver)
    registerpage.open(f'{WEB_BASE_URL}auth/register')
    # 等第一个输入框出现，说明页面加载好了
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '#first_name'))
    )
    user = build_register_user()
    registerpage.input_firstname(user['first_name'])
    registerpage.input_lastname('')
    registerpage.input_date_birth(user['dob'])
    registerpage.input_country(user['country'])
    registerpage.input_postal_code(user['postal_code'])
    registerpage.input_house_num(user['house_number'])
    registerpage.input_street(user['street'])
    registerpage.input_city(user['city'])
    registerpage.input_state(user['state'])
    registerpage.input_phone(user['phone'])
    registerpage.input_email(user['email'])
    registerpage.input_password(user['password'])
    registerpage.click_register()
    WebDriverWait(driver,10).until(lambda driver: driver.current_url==f'{WEB_BASE_URL}auth/register')
    assert driver.current_url == f'{WEB_BASE_URL}auth/register'
