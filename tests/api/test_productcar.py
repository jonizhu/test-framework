'''
购物车场景串联：获取商品列表-》查看商品详情-》加入商品到购物车-》更新购物车该商品的数量-》移除购物车商品
'''
from common.json_parser import extract
from tests.api.apis.product_api import ProductApi
from data.product_data import PRODUCTS_QUERY
from tests.api.apis.cart_api import CartApi

def test_productcart_flow(api_client,token):
    product_api = ProductApi(api_client)
    cart_api = CartApi(api_client)
    # 1.获取商品列表(method:QUERY; content-type:application/json; payload:{"page":"1","between":"price,1,100","is_rental":"false"})
    resp_products = product_api.query_product(PRODUCTS_QUERY)
    assert resp_products.status_code == 200
    product_id = extract(resp_products.json(), '$.data[1].id')
    product_name = extract(resp_products.json(), '$.data[1].name')  #此处取的第二个，是因为该测试环境第一个商品有问题
    assert product_id is not None and product_name is not None

    #2.查看商品详情
    resp_product_detail = product_api.get_product(product_id)
    assert resp_product_detail.status_code == 200
    assert extract(resp_product_detail.json(), '$.name')==product_name

    #3.创建购物车
    resp_create_car = cart_api.create_cart()
    assert resp_create_car.status_code == 201
    cart_id = extract(resp_create_car.json(), '$.id')

    #4.加入商品到购物车
    resp_add_product_to_cart = cart_api.add_product_to_cart(cart_id, product_id,2)
    assert resp_add_product_to_cart.status_code == 200
    assert 'item added or updated' in resp_add_product_to_cart.text

    #5.更新购物车该商品的数量
    resp_update_quantity_in_cart = cart_api.update_quantity_in_cart(cart_id,product_id,3)
    assert resp_update_quantity_in_cart.status_code == 200
    assert 'item added or updated' in resp_add_product_to_cart.text

    #查询购物车内商品数量更新成功
    resp_get_product_in_cart1 = cart_api.get_product_in_cart(cart_id)
    assert resp_get_product_in_cart1.status_code == 200
    assert extract(resp_get_product_in_cart1.json(), '$.cart_items[0].quantity') == 3

    #6.移除购物车商品
    resp_delete_product_in_cart = cart_api.delete_product_in_cart(cart_id,product_id)
    assert resp_delete_product_in_cart.status_code == 204

    #7.查询购物车内商品为空
    resp_get_product_in_cart2 = cart_api.get_product_in_cart(cart_id)
    assert resp_get_product_in_cart2.status_code == 200
    assert extract(resp_get_product_in_cart2.json(), '$.cart_items') == []
