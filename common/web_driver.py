# common/web_driver.py

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from config.settings import IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT


class WebDriver:
    """封装 Selenium WebDriver"""

    def __init__(self):
        # 直接指定你已经有的 chromedriver.exe 路径
        service = Service(r"D:\Desktop\hospital_test\chromedriver.exe")
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.implicitly_wait(IMPLICIT_WAIT)#全局生效
        self.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        self.wait = WebDriverWait(self.driver, IMPLICIT_WAIT)#精准控制

    def get(self, url):
        self.driver.get(url)

    def find(self, by, value):
        return self.wait.until(lambda d: d.find_element(by, value))

    def click(self, by, value):
        self.find(by, value).click()

    def input_text(self, by, value, text):
        element = self.find(by, value)
        element.clear()
        element.send_keys(text)

    def get_text(self, by, value):
        return self.find(by, value).text

    def screenshot(self, filename="screenshot.png"):
        self.driver.save_screenshot(filename)

    def quit(self):
        self.driver.quit()