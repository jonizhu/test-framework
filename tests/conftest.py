import time
import logging
import allure
import requests
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from common.driver_setup import get_chromedriver_path
import os
from config.settings import SCREENSHOT_DIR, API_BASE_URL, TIMEOUT
from data.test_data import API_REGISTER
from tests.api.apis.user_api import UserAPI
from common.api_client import ApiClient


#屏蔽日志WDM噪音
logging.getLogger('WDM').setLevel(logging.WARNING)
logger = logging.getLogger('case')

@pytest.fixture
def driver(request):
    driver_path = get_chromedriver_path()
    if driver_path:
        driver = webdriver.Chrome(service=Service(driver_path))
    else:
        driver = webdriver.Chrome()  # 兜底：Selenium Manager
    yield driver
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        shot_path = os.path.join(SCREENSHOT_DIR, f"{request.node.name}_{int(time.time()*1000)}.png")
        driver.save_screenshot(shot_path)
        allure.attach.file(shot_path, name="失败截图", attachment_type=allure.attachment_type.PNG)
    driver.quit()

#为用例执行提供有效账号:用 session 级是因为造数成本高；返回密码是为了让用例能完成登录
@pytest.fixture(scope="session")
def account():
    timestr = int(time.time()*1000)
    email = f"john{timestr}@doe.example"
    payload = {**API_REGISTER, 'email': email}
    response = requests.post(
        url=f'{API_BASE_URL}users/register',
        json=payload,
        timeout=TIMEOUT
    )
    assert response.status_code == 201, response.text
    creds = {'email':email, 'password':API_REGISTER['password']}    #密码必须与注册时同源，否则注册用 A 密码、登录用 B 密码必然失败
    return creds

@pytest.fixture(scope="session")
def api_client():
    return ApiClient()

#作用：pytest看到参数名account、api_client，会先自动执行这两个fixture，再把结果传
# 进来，然后调UserAPI.login登录一次，把access_token返回。用例函数参数写 token 就能拿到它，且整个会话只登录一次。
@pytest.fixture(scope="session")
def token(account, api_client):
    user_api = UserAPI(api_client)
    response = user_api.login(account['email'], account['password'])
    assert response.status_code == 200, response.text
    access_token = response.json()['access_token']
    api_client.set_token(access_token)
    return access_token


@pytest.hookimpl(hookwrapper=True)  # 包装模式，用来包装pytest_runtest_makereport函数
def pytest_runtest_makereport(item, call):
    outcome = yield #交出控制权，等pytest生成报告后把结果拿回来
    rep = outcome.get_result()  #取出报告对象，里面有outcome（pass/failed）、when等字段
    if rep.when == 'call':  # 如果pytest的报告对象的when字段为call，说明是测试用例执行阶段
        logger.info(f"{'='*20}结束{item.name}:{rep.outcome.upper()}{'='*20}")
    setattr(item, "rep_" + rep.when, rep)

#此处直接用完整 nodeid，前提是所有参数化都提供了 ids，否则原始参数值会进日志
def pytest_runtest_logstart(nodeid, location):
    logger.info(f"{'='*20}开始{nodeid}{'='*20}")

