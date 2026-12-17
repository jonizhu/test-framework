import pytest
from pages.login_page import LoginPage
from config.settings import WEB_BASE_URL
from data.test_data import WRONG_PASSWORDS
from data.test_data import FAKE_EMAIL

def test_sele(driver):
    loginpage = LoginPage(driver)
    loginpage.open(WEB_BASE_URL)
    assert 'Toolshop' in driver.title

#登录成功封装版
def test_loginsuccess(account, driver):
    loginpage = LoginPage(driver)
    loginpage.open(f"{WEB_BASE_URL}account")
    loginpage.send_email(account['email'])
    loginpage.send_pass(account['password'])
    loginpage.login()
    assert loginpage.wait_login_success() == 'Joni Zhu'

#账号由 fixture 现场注册，不依赖环境存量数据；用错密码验证失败分支
@pytest.mark.parametrize("wrong_password",WRONG_PASSWORDS.values(),ids=WRONG_PASSWORDS.keys())
def test_loginfailed(wrong_password, driver,account):
    loginpage = LoginPage(driver)
    loginpage.open(f"{WEB_BASE_URL}account")
    loginpage.send_email(account['email'])
    loginpage.send_pass(wrong_password)
    loginpage.login()
    assert loginpage.wait_login_failed() == 'Invalid email or password'

@pytest.mark.negative
def test_sele_assert_emailnull(driver):
    loginpage = LoginPage(driver)
    loginpage.open(f"{WEB_BASE_URL}account")
    loginpage.send_email("")
    loginpage.send_pass(list(WRONG_PASSWORDS.values())[0])
    loginpage.login()
    assert loginpage.wait_email_error_text() == 'Email is required'

@pytest.mark.negative
def test_sele_assert_passnull(driver):
    loginpage = LoginPage(driver)
    loginpage.open(f"{WEB_BASE_URL}account")
    loginpage.send_email(FAKE_EMAIL)
    loginpage.send_pass('')
    loginpage.login()
    assert loginpage.wait_pass_error_text() == 'Password is required'