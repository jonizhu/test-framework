import time
import logging
import allure
import requests
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os


#屏蔽日志WDM噪音
logging.getLogger('WDM').setLevel(logging.WARNING)

#为截图设置绝对路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots')

logger = logging.getLogger('case')

@pytest.fixture
def driver(request):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        shot_path = os.path.join(SCREENSHOT_DIR, f"{request.node.name}_{int(time.time()*1000)}.png")
        driver.save_screenshot(shot_path)
        allure.attach.file(shot_path, name="失败截图", attachment_type=allure.attachment_type.PNG)
    driver.quit()


@pytest.fixture(scope="session")
def account():
    timestr = int(time.time()*1000)
    email = f"john{timestr}@doe.example"
    password = 'Xq7$Lm2#Rt9'
    payload = {
        "first_name": "Joni",
        "last_name": "Zhu",
        "address": {
            "street": "Street 1",
            "house_number": "12",
            "city": "City",
            "state": "State",
            "country": "Country",
            "postal_code": "1234AA"
        },
        "phone": "0987654321",
        "dob": "1970-01-01",
        "password": password,
        "email": email
    }
    response = requests.post(
        url='https://api.practicesoftwaretesting.com/users/register',
        json=payload
    )
    assert response.status_code == 201, response.text
    creds = {'email':email, 'password':password}
    return creds


@pytest.hookimpl(hookwrapper=True)  # 包装模式，用来包装pytest_runtest_makereport函数
def pytest_runtest_makereport(item, call):
    outcome = yield #交出控制权，等pytest生成报告后把结果拿回来
    rep = outcome.get_result()  #取出报告对象，里面有outcome（pass/failed）、when等字段
    if rep.when == 'call':  # 如果pytest的报告对象的when字段为call，说明是测试用例执行阶段
        logger.info(f"{'='*20}结束{item.originalname}:{rep.outcome.upper()}{'='*20}")
    setattr(item, "rep_" + rep.when, rep)

def pytest_runtest_logstart(nodeid, location):
    case_id = nodeid.split("[")[0]
    logger.info(f"{'='*20}开始{case_id}{'='*20}")
