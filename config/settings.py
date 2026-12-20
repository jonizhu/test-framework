import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#被测环境
WEB_BASE_URL = "https://practicesoftwaretesting.com/"
API_BASE_URL = "https://api.practicesoftwaretesting.com/"

#接口统一Timeout
TIMEOUT = 10

#输出目录
ALLURE_RESULTS_DIR = os.path.join(BASE_DIR, "allure-results")
ALLURE_REPORT_DIR = os.path.join(BASE_DIR, "report")
SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots')
#日志目录：Python侧读取日志文件时使用：
#真正的日志写入路径由pytest.ini的log_file控制，两者需保持一致
LOG_DIR = os.path.join(BASE_DIR, 'logs')
LOG_FILE = os.path.join(LOG_DIR,'pytest.log')

#Allure命令行：优先读环境变量，没有则用本机路径
ALLURE_BIN = os.getenv('ALLURE_BIN', r'D:\allure-2.46.2\allure-2.46.2\bin\allure.bat')
