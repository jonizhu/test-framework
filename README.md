# 基于pytest的Web自动化测试框架

## 项目简介

本项目是一个 Web 自动化测试框架，针对 https://practicesoftwaretesting.com/ 覆盖登录、注册等核心流程，采用 Page Object 模式组织页面对象，通过 fixture 统一管理浏览器生命周期，并集成 Allure 生成可视化报告。

## 项目特点

- **Page Object分层：** `BasePage` 提供通用操作，`LoginPage/RegisterPage` 提供业务语义
- **生命周期管理：** `conftest.py` 的 driver fixture 用 `yield` 统一创建与关闭浏览器
- **数据驱动：** `pytest.mark.parametrize` 覆盖多组登录数据
- **等待机制统一：** `BasePage` 封装显式等待——`find/click/type` 操作前等待元素可见，`wait_until` 提供通用
- **测试数据分离：** `data/test_data.py` 集中管理接口造数模板、UI 表单与错误凭据，参数化 ID 与数据同处维护
- **用例自给自足：** 依赖登录态的用例由 fixture 现场造数，不依赖环境存量账号
- **配置分离：** 环境地址、输出目录、Allure 路径集中在 `config/settings.py`，支持环境变量覆盖
- **报告集成：** Allure 报告，用例执行后自动生成
- **失败自动截图与日志体系：** 用例失败自动截图并附加至 Allure 报告；操作日志落盘、按用例分隔、敏感字段脱敏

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
│   └── api/
│       └── test_login_api.py
├── config/
│   └── settings.py          # 环境地址、输出目录、工具路径
├── data/
│   └── test_data.py         # 测试数据：接口造数模板、UI 表单、错误凭据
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
| 接口 | 1 | 技术验证示例 |

## 待办

- [ ] 报告增强：Allure 标签、步骤与优先级
- [ ] 接口自动化：替换示例接口为真实业务接口
- [ ] CI 定时执行