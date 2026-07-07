# pages/login_page.py

import time
from selenium.webdriver.common.by import By


class LoginPage:
    """登录页面对象"""

    USERNAME_INPUT = (By.XPATH, "//input[@placeholder='请输入用户名']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BTN = (By.XPATH, "//span[text()='登录']/parent::button")

    def __init__(self, driver, already_on_page=False):
        self.driver = driver
        if not already_on_page:
            self.driver.get("http://106.54.228.168/login")

    def input_username(self, username):
        self.driver.input_text(*self.USERNAME_INPUT, username)
        return self

    def input_password(self, password):
        self.driver.input_text(*self.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.driver.click(*self.LOGIN_BTN)
        time.sleep(2)
        self.driver.wait.until(
            lambda d: "login" not in d.current_url
        )
        from pages.home_page import HomePage
        return HomePage(self.driver)

    def login(self, username, password):
        return (self.input_username(username)
                    .input_password(password)
                    .click_login())