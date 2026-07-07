# test_cases/test_ui/test_appointment.py

import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

@allure.feature("预约挂号")
@allure.story("完整预约流程")
@allure.title("测试登录后预约挂号成功")
@allure.severity(allure.severity_level.BLOCKER)
def test_book_appointment_success(driver):
    """
    UI测试：登录 → 选择科室 → 预约挂号 → 验证成功
    """
    
    # ========== 1. 访问首页，点击"预约挂号" ==========
    print("1. 访问首页...")
    driver.driver.get("http://106.54.228.168/")
    
    print("2. 点击预约挂号...")
    appointment_btn = driver.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/appointment']"))
    )
    appointment_btn.click()
    
    # ========== 2. 选择科室（直接点击第一个"预约"按钮，无需选科室） ==========
    print("3. 点击第一个医生的预约按钮...")
    # 在医生列表中找到第一个"预约"按钮并点击
    book_btn = driver.wait.until(
        EC.element_to_be_clickable((By.XPATH, "(//button[contains(@class, 'el-button--primary') and contains(., '预约')])[1]"))
    )
    book_btn.click()
    
    # ========== 3. 等待跳转到登录页 ==========
    print("4. 等待跳转到登录页...")
    driver.wait.until(
        lambda d: "login" in d.current_url
    )
    
    # ========== 4. 登录（复用 LoginPage 的方法） ==========
    print("5. 登录...")
    # 直接在当前页面输入账号密码（因为已经在登录页了）
    login_page = LoginPage(driver, already_on_page=True)
    home_page = login_page.login("lrj", "123456")
    
    
    # ========== 5. 等待跳转到预约确认页 ==========
    print("6. 等待跳转到预约确认页...")
    driver.wait.until(
        lambda d: "appointmentConfirm" in d.current_url
    )
    print(f"当前URL: {driver.driver.current_url}")
    
    # ========== 6. 选择第一个时段（08:00） ==========
    print("7. 选择时段...")
    time_slot = driver.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'time-slot-item') and contains(., '08:00')]"))
    )
    time_slot.click()
    time.sleep(0.5)  # 等待选中状态
    
    # ========== 7. 点击"确认预约"按钮 ==========
    print("8. 点击确认预约...")
    confirm_btn = driver.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., '确认预约')]"))
    )
    confirm_btn.click()
    
    # ========== 8. 处理弹窗（点击"确定"） ==========
    print("9. 处理弹窗...")
    # 等待弹窗出现，点击确认按钮
    # Element UI 的 MessageBox 弹窗的确认按钮是 el-button--primary
    popup_confirm = driver.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'el-dialog__wrapper')]//span[text()='确认预约']/.."))
    )
    popup_confirm.click()
    
    # ========== 9. 验证预约成功 ==========
    print("10. 验证预约成功...")
    # 检查页面是否显示"预约成功"或跳转到"我的预约"
    success_msg = driver.wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '预约成功')]"))
    )
    assert "预约成功" in success_msg.text, f"预约失败，页面显示: {success_msg.text}"
    
    print("11. ✅ 预约成功！")