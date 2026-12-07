# test_login_api.py —— API 登录测试（示例）

import requests


def test_login_success():
    """测试登录接口：用正确的账号密码，应该返回成功"""

    # 第1步：准备请求数据（发给接口的入参）
    payload = {
        "username": "test_user",
        "password": "123456"
    }

    # 第2步：发送请求（调用接口）
    # 这里用一个免费的公开测试接口，专门给开发者练习用的
    response = requests.post(
        "https://httpbin.org/post",
        data=payload
    )

    # 第3步：断言（检查结果是否符合预期）
    assert response.status_code == 200          # 接口应该返回 200（成功）
    assert "test_user" in response.text         # 返回内容里应该包含我们发的用户名
