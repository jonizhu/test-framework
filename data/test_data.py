"""
本文件存的是被测系统的测试数据；接口与 UI 结构不同，故分两组维护
"""
import time
#登录失败用例使用的错误密码,字典的 key 即 pytest 用例 ID，新增错误密码只需在此添加，用例层无需改动
WRONG_PASSWORDS = {
    'wrong_pwd_1': 'WrongPass1!x',
    'wrong_pwd_2': 'WrongPass2!x',
}
# 格式合法但未注册的邮箱，用于只校验必填项的负向用例
FAKE_EMAIL = 'not-registered@example.com'

# 接口注册入参：address 是嵌套对象（接口契约要求）
API_REGISTER = {
    'first_name': 'Joni',
    'last_name': 'Zhu',
    'address': {
        'street': 'Street 1',
        'house_number': '12',
        'city': 'City',
        'state': 'State',
        'country': 'Country',
        'postal_code': '1234AA',
    },
    'phone': '0987654321',
    'dob': '1970-01-01',
    'password': 'Xq7$Lm2#Rt9',
}

# UI 注册表单数据：11 个平铺字段
# 注意：country / state 必须是下拉框里的真实选项，不能随意填
UI_REGISTER = {
    'first_name': 'Joni',
    'last_name': 'Zhu',
    'dob': '1994-04-15',
    'country': 'Armenia',
    'postal_code': '234',
    'house_number': '11',
    'street': 'Marshall Springs',
    'city': 'Prosaccobury',
    'state': 'Missouri',
    'phone': '18989098789',
    'password': 'v9T#mQ2!zR4',
}

#UI 注册数据：在基础数据上生成唯一邮箱，避免重复执行冲突
def build_register_user():
    email = f'jonizhu{int(time.time()*1000)}@gmail.com'
    return {**UI_REGISTER, 'email':email}