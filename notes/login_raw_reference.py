from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
# 登录用例封装前的原始写法，仅供对照学习
# 对应现在的 tests/web/test_login.py::test_loginfailed
#
# 四处差异：
# 1. driver：原来在用例里创建和 quit，现在由 conftest 的 driver fixture 注入并负责关闭
# 2. 定位器：原来散在用例里的 By.CSS_SELECTOR 字面量，现在集中声明在 LoginPage 的类属性
# 3. 操作：原来直接 driver.find_element(...).send_keys/click，
#    现在经两层封装——BasePage 提供通用动作(find/click/type)，
#    LoginPage 提供业务语义(send_email/send_pass/login)
# 4. 等待：原来 time.sleep(8) 硬等，现在由 LoginPage 里的 WebDriverWait 等元素出现
def test_login_page_elements():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get('https://practicesoftwaretesting.com/account')
    time.sleep(5)
    #Xpath定位方法
    # driver.find_element(By.XPATH, '//*[@id="email"]').send_keys('jonizhu66@gmail.com')
    # driver.find_element(By.XPATH, '//*[@id="password"]').send_keys('Test1234@')
    # driver.find_element(By.XPATH, '//*[@data-test="login-submit"]').click()
    #CSS Selector
    driver.find_element(By.CSS_SELECTOR, '#email').send_keys('jonizhu66@gmail.com')
    driver.find_element(By.CSS_SELECTOR, '#password').send_keys('Test1234')
    driver.find_element(By.CSS_SELECTOR, '[data-test="login-submit"]').click()
    time.sleep(8)
    # assert driver.find_element(By.XPATH, '//*[@class="help-block"]').text == 'Invalid email or password'
    assert driver.find_element(By.CSS_SELECTOR, '.help-block').text == 'Invalid email or password'
    driver.quit()

# 登录用例封装前的原始写法，仅供对照学习
# 对应现在的 tests/web/test_login.py::test_loginsuccess
def test_login_success():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get('https://practicesoftwaretesting.com/account')
    time.sleep(5)
    #Xpath定位方法
    # driver.find_element(By.XPATH, '//*[@id="email"]').send_keys('jonizhu66@gmail.com')
    # driver.find_element(By.XPATH, '//*[@id="password"]').send_keys('Test1234@')
    # driver.find_element(By.XPATH, '//*[@data-test="login-submit"]').click()
    #CSS Selector
    driver.find_element(By.CSS_SELECTOR, '#email').send_keys('jonizhu66@gmail.com')
    driver.find_element(By.CSS_SELECTOR, '#password').send_keys('v9T#mQ2!zR4')
    driver.find_element(By.CSS_SELECTOR, '[data-test="login-submit"]').click()
    time.sleep(8)
    # assert driver.find_element(By.XPATH, '//*[@class="help-block"]').text == 'Invalid email or password'
    assert driver.find_element(By.CSS_SELECTOR, '#menu').text == 'Joni Zhu'
    driver.quit()

