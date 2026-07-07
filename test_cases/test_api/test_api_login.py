# test_cases/test_api/test_api_login.py

def test_api_login_success(api_client):
    """接口测试：登录成功"""
    res = api_client.login("lrj", "123456")
    assert res.status_code == 200
    data = res.json()
    assert data["code"] == 1
    assert "token" in data["data"]


def test_api_login_wrong_password(api_client):
    """接口测试：密码错误"""
    res = api_client.post("/api/user/user/login", json={
        "username": "lrj",
        "password": "wrong"
    })
    data = res.json()
    assert data["code"] != 1