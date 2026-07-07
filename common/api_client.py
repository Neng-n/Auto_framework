# common/api_client.py

import requests
from config.settings import BASE_URL, DEFAULT_USER, DEFAULT_PASSWORD


class APIClient:
    """接口客户端 - 封装所有接口请求"""

    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.token = None
        self.session.headers.update({"Content-Type": "application/json"})

    def login(self, username=None, password=None):
        """登录并自动保存 token"""
        username = username or DEFAULT_USER   
        password = password or DEFAULT_PASSWORD

        response = self.post("/api/user/user/login", json={
            "username": username,
            "password": password
        })

        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 1:
                self.token = data["data"]["token"]
                self.session.headers.update({
                    "Authorization": f"Bearer {self.token}"
                })
        return response

    def post(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.post(url, **kwargs)

    def get(self, endpoint, **kwargs):
        url = self.base_url + endpoint
        return self.session.get(url, **kwargs)