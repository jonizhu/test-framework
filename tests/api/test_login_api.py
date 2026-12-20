import pytest
from tests.api.apis.user_api import UserAPI
from data.test_data import WRONG_PASSWORDS

def test_login_success(api_client,account):
    """测试登录接口：用正确的账号密码，应该返回成功"""
    user_api = UserAPI(api_client)
    resp = user_api.login(account['email'],account['password'])
    assert resp.status_code == 200          # 接口应该返回 200（成功）
    assert 'access_token' in resp.json()

@pytest.mark.parametrize("wrong_password",WRONG_PASSWORDS.values(),ids=WRONG_PASSWORDS.keys())
def test_login_failed(api_client,account,wrong_password):
    user_api = UserAPI(api_client)
    resp = user_api.login(account['email'],wrong_password)
    print(resp.status_code, resp.text)
    assert resp.status_code == 401
    assert 'Unauthorized' in resp.text
