import pytest
from pages.login_page import LoginPage


def test_sele(driver):
    driver.get('https://practicesoftwaretesting.com/')
    assert 'Toolshop' not in driver.title   #这个断言是错的，用例是失败的

#登录成功封装版
def test_loginsuccess(account, driver):
    loginpage = LoginPage(driver)
    loginpage.open("https://practicesoftwaretesting.com/account")
    driver.implicitly_wait(10)  #隐式等待，最多等10s  之后所有 find_element 操作，如果元素没立刻找到，最多等 10 秒，找到了就马上继续。
    loginpage.send_email(account['email'])
    loginpage.send_pass(account['password'])
    loginpage.login()
    #使用显式等待
    loginpage.wait_for_loginsuccess()
    assert loginpage.get_username_text() == 'Joni Zhu'

#登录失败封装版
@pytest.mark.parametrize("email,password", [
    ("jonizhu66@gmail.com","v9T#mQ2!zR41"),
    ("jonizhu68@gmail.com","v9T#mQ2!zR4")
])
def test_loginfailed(email, password, driver):
    loginpage = LoginPage(driver)
    loginpage.open("https://practicesoftwaretesting.com/account")
    driver.implicitly_wait(10)
    loginpage.send_email(email)
    loginpage.send_pass(password)
    loginpage.login()
    loginpage.wait_for_loginfail()
    assert loginpage.geterrormsg() == 'Invalid email or password'

@pytest.mark.negative
def test_sele_assert_emailnull(driver):
    loginpage = LoginPage(driver)
    loginpage.open("https://practicesoftwaretesting.com/account")
    driver.implicitly_wait(10)
    loginpage.send_email("")
    loginpage.send_pass('v9T#mQ2!zR4')
    loginpage.login()
    loginpage.wait_for_loginemailnull()
    assert loginpage.get_email_error_text() == 'Email is required'

@pytest.mark.negative
def test_sele_assert_passnull(driver):
    loginpage = LoginPage(driver)
    loginpage.open("https://practicesoftwaretesting.com/account")
    driver.implicitly_wait(10)
    loginpage.send_email("jonizhu66@gmail.com")
    loginpage.send_pass('')
    loginpage.login()
    loginpage.wait_for_loginpassnull()
    assert loginpage.get_pass_error_text() == 'Password is required'