'''
统一请求封装：提供 get/post/put/delete 或统一 request 方法，返回 response
'''
import requests
from config.settings import API_BASE_URL, TIMEOUT
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

#创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

#设置日志格式
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)

#把处理器加到handler
logger.addHandler(console_handler)

class ApiClient:
    """底层请求封装：统一 base_url、超时、会话，返回 response 对象; path不能以/开头"""
    def __init__(self):
        self.session = requests.Session()  #复用连接，后续加 token 也只改这一处
        self.session.trust_env = False  #防止代理打开时无法请求
        self.BASE_URL = API_BASE_URL

    def set_token(self,token):
        self.session.headers.update({'Authorization': f'Bearer {token}'})

    def get(self,path,params=None):
        response = self.session.get(f'{self.BASE_URL}{path}',params=params,timeout=TIMEOUT)
        logger.info(f'请求方法：GET; URL: {response.url}; 状态码: {response.status_code}')
        return response

    def post(self,path,json=None):
        response = self.session.post(f'{self.BASE_URL}{path}',json=json,timeout=TIMEOUT)
        logger.info(f'请求方法：POST; URL: {response.url}; 状态码: {response.status_code}')
        return response

    def put(self,path,json=None):
        response = self.session.put(f'{self.BASE_URL}{path}',json=json,timeout=TIMEOUT)
        logger.info(f'请求方法：PUT; URL: {response.url}; 状态码: {response.status_code}')
        return response

    def delete(self,path):
        response = self.session.delete(f'{self.BASE_URL}{path}',timeout=TIMEOUT)
        logger.info(f'请求方法：DELETE; URL: {response.url}; 状态码: {response.status_code}')
        return response

    def request(self,method,path,params=None,json=None,data=None,files=None):
        """
                通用请求方法：所有 HTTP 方式都走这里
                :param method: HTTP 方法名，如 "GET" / "POST" / "PUT" / "DELETE" / "QUERY"
                :param path: 接口路径，如 "products"
                :param params: query 查询参数，拼在 URL 后面
                :param json: JSON 请求体，dict
                :param data: 表单请求体（urlencoded），dict
                :param files: 文件上传，dict
                :return: response 对象
        """
        url = f'{self.BASE_URL}{path}'
        response = self.session.request(
            method=method,
            url=url,
            params=params,
            json=json,
            data=data,
            files=files,
            timeout=TIMEOUT
        )
        logger.info(f'请求方法：{method}; URL: {response.url}; 状态码: {response.status_code}')
        return response