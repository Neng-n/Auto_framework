# test_cases/test_ui/test_ui_login.py

from pages.login_page import LoginPage


def test_ui_login_success(driver):
    """UI 测试：登录成功"""
    login_page = LoginPage(driver)
    home_page = login_page.login("lrj", "123456")

    # 验证：登录后 URL 不再包含 "login"
    current_url = home_page.get_current_url()
    assert "login" not in current_url, f"登录后仍在登录页，当前 URL: {current_url}"