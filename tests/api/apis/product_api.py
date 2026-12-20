from common.api_client import ApiClient

class ProductApi:
    def __init__(self, client: ApiClient):
        self.client = client

    #查询商品列表
    def query_product(self, payload):
        response = self.client.request('QUERY', 'products', json=payload)
        return response

    #查看单个商品详情
    def get_product(self, product_id):
        response = self.client.get(f'products/{product_id}')
        return response

