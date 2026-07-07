import pytest
import time
from common.api_client import APIClient
from common.web_driver import WebDriver
from config.settings import DEFAULT_USER, DEFAULT_PASSWORD


@pytest.fixture(scope="session")
def api_client():
    client = APIClient()
    client.login(DEFAULT_USER, DEFAULT_PASSWORD)
    return client


@pytest.fixture
def driver():
    browser = WebDriver()
    yield browser
    browser.quit()


@pytest.fixture
def login_data():
    return {"username": DEFAULT_USER, "password": DEFAULT_PASSWORD}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            filename = f"reports/screenshot_{item.name}_{int(time.time())}.png"
            driver.screenshot(filename)
            print(f"📸 截图已保存: {filename}")