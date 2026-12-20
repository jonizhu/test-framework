from common.api_client import ApiClient

class CartApi:
    def __init__(self, client: ApiClient):
        self.client = client

    #创建购物车，获取购物车id
    def create_cart(self):
        payload = {}
        return self.client.post('carts', json=payload)

    #添加一个商品到购物车
    def add_product_to_cart(self, cartId,productId, quantity):
        payload = {'product_id': productId, 'quantity': quantity}
        return self.client.post(f'carts/{cartId}', json=payload)

    #查询购物车内商品
    def get_product_in_cart(self, cartId):
        return self.client.get(f'carts/{cartId}')

    #更新购物车内商品数量
    def update_quantity_in_cart(self, cartId,productId, quantity):
        payload = {'product_id': productId, 'quantity': quantity}
        return self.client.put(f'carts/{cartId}/product/quantity', json=payload)

    #移除购物车内该商品
    def delete_product_in_cart(self, cartId, productId):
        return self.client.delete(f'carts/{cartId}/product/{productId}')
