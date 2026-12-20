
class UserAPI:
    """鉴权接口：注册、登录、刷新、登出"""
    def __init__(self, client):
        self.client = client

    def register(self,payload):
        response = self.client.post(
            'users/register',
            json=payload
        )
        return response

    def login(self,email,password):
        payload = {'email': email, 'password': password}
        response = self.client.post(
            'users/login',
            json=payload
        )
        return response
