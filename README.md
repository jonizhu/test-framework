# 基于pytest的Web自动化测试框架

## 项目简介

本项目是一个基于 pytest 的 Web + 接口自动化测试框架，针对 https://practicesoftwaretesting.com/ 覆盖登录、注册等核心流程，采用 Page Object 模式组织页面对象，通过 fixture 统一管理浏览器生命周期，并集成 Allure 生成可视化报告。

## 项目特点

### Web UI 自动化

- **Page Object 分层：** `BasePage` 提供通用操作，`LoginPage/RegisterPage` 提供业务语义
- **生命周期管理：** `conftest.py` 的 driver fixture 用 `yield` 统一创建与关闭浏览器
- **等待机制统一：** `BasePage` 封装显式等待（操作前等元素可见 + `wait_until` 通用入口），业务结果等待封装在页面对象层，用例层无 `implicitly_wait`/`WebDriverWait`
- **失败自动截图：** 用例失败自动截图并附加至 Allure 报告

### 接口自动化

- **接口分层封装：** `common/api_client.py` 基于 `requests.Session` 统一 base_url、超时、token 注入与请求日志；`tests/api/apis/` 按业务资源封装 UserAPI / ProductApi / CartApi
- **接口鉴权复用：** `conftest.py` 的 session 级 `api_client`、`token` fixture，整个会话只登录一次
- **接口场景串联：** `test_productcar.py` 串联商品列表→详情→创建购物车→加购→改数量→删除→查询为空，跨接口数据通过 JsonPath 提取传递
- **响应提取封装：** `common/json_parser.py` 封装 jsonpath-ng，简单字段可直接字典下标

### 通用工程能力

- **数据驱动：** `pytest.mark.parametrize` 覆盖多组登录数据，参数化 ID 与数据同处维护
- **测试数据分离：** `data/` 按模块集中管理接口造数模板、UI 表单、错误凭据与接口查询数据
- **用例自给自足：** 依赖登录态的用例由 fixture 现场造数，不依赖环境存量账号
- **配置分离：** 环境地址、输出目录、Allure 路径集中在 `config/settings.py`，支持环境变量覆盖
- **报告与日志：** Allure 报告链路；操作日志落盘、按用例分隔、敏感字段脱敏

## 测试环境

- 操作系统：Windows 11
- 被测试环境：https://practicesoftwaretesting.com/

## 技术栈

| 库 | 版本 |
|---|---|
| Python | 3.14.10 |
| pytest | 9.2.0 |
| selenium | 4.54.0 |
| allure-pytest | 2.16.2 |
| webdriver-manager | 4.1.2 |
| requests | 2.34.2 |
| jsonpath-ng | 26.3.1 |

## 目录结构

```text
test_framework/
├── tests/
│   ├── conftest.py          # 全局 fixture 与 pytest 钩子
│   ├── web/
│   │   ├── pages/           # Page Object
│   │   │   ├── base_page.py
│   │   │   ├── login_page.py
│   │   │   └── register_page.py
│   │   ├── test_login.py
│   │   └── test_register.py
│       ├── apis/            # 接口对象层
│       │   ├── __init__.py  # 标记 apis 为 Python 包
│       │   ├── user_api.py  # 注册、登录
│       │   ├── product_api.py   # 商品列表、详情
│       │   └── cart_api.py      # 创建购物车、加购、改数量、删除
│       ├── test_login_api.py    # 登录接口用例
│       └── test_productcar.py   # 商品-购物车场景串联
├── common/
│   ├── __init__.py          # 标记 common 为 Python 包
│   ├── api_client.py        # 请求底座：Session、超时、token、日志
│   └── json_parser.py       # JsonPath 响应提取封装
├── config/
│   └── settings.py          # 环境地址、输出目录、工具路径
├── data/
│   ├── test_data.py         # 测试数据：接口造数模板、UI 表单、错误凭据
│   └── product_data.py      # 商品接口查询数据
├── allure_results/          # Allure 原始结果（生成物）
├── logs/                    # 运行日志（生成物）
├── report/                  # Allure HTML 报告（生成物）
├── screenshots/             # 失败截图（生成物）
├── main.py                  # 一键执行：跑用例 + 生成报告 + 打开报告
├── serve_report.py          # 本地 HTTP 服务查看报告
├── pytest.ini               # pytest 与日志配置
├── requirements.txt
├── README.md
└── .gitignore
```

## 环境准备

```powershell
pip install -r requirements.txt
```

## 运行方式

一键执行（跑用例 + 生成报告 + 浏览器自动打开报告）：

```powershell
python main.py
```

全量执行：

```powershell
python -m pytest tests -v
```

只跑某个文件：

```powershell
python -m pytest tests/web/test_login.py -v
```

## 查看报告

报告生成在 `report/` 目录。Allure 是单页应用，不能直接双击 `index.html`，需要通过 HTTP 服务访问：

```powershell
python serve_report.py
```

## 查看日志

- 日志位置：`logs/pytest.log`
- 每次运行覆盖上一次
- 日志按用例分隔，便于定位
- 密码等敏感字段以 `***` 形式输出
- 日志路径由 `pytest.ini` 的 `log_file` 控制，需与 `config/settings.py` 的 `LOG_FILE` 保持一致

## 已覆盖场景

| 模块 | 用例数 | 说明 |
|---|---|---|
| Web 登录 | 6 | 正向：登录成功跳转并校验用户名显示<br/>逆向：错误凭证、邮箱必填、密码必填 |
| Web 注册 | 2 | 注册成功跳转、必填校验 |
| 接口登录 | 3 | 正向登录返回 access_token；参数化错误密码 401 |
| 接口购物车串联 | 1 | 商品列表→详情→创建购物车→加购→改数量→删除→查询为空 |

## 待办

- [ ] 接口日志落盘优化（api_client 统一走 pytest 日志体系，payload/token 脱敏）
- [ ] 拆分未鉴权 client，支持 401 未授权场景
- [ ] 报告增强：Allure 标签、步骤与优先级
- [ ] CI 定时执行