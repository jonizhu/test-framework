import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger('web')

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)
        logger.info(f'打开页面：{url}')

    def find(self, locator):
        logger.info(f'在找元素：{locator}')
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def click(self, locator):
        self.find(locator).click()
        logger.info(f'点击元素{locator}')

    def type(self, locator, text, sensitive=False):
        self.find(locator).send_keys(text)
        shown = f'***（{len(str(text))} 位）' if sensitive else text
        logger.info(f'在往元素{locator}输入{shown}')

    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)
