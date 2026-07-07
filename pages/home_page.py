# pages/home_page.py

from selenium.webdriver.common.by import By


class HomePage:
    """首页对象"""

    def __init__(self, driver):
        self.driver = driver

    def get_current_url(self):
        """获取当前页面 URL"""
        return self.driver.driver.current_url