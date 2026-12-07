# ============================================================
# main.py —— 项目的一键执行入口
# 位置：项目根目录，和 pytest.ini 同一层
# 用法：在项目根目录执行  python main.py
# 流程：跑用例 → 产出原始结果 → 生成 HTML 报告 → 把结果码交给系统
# ============================================================
import os
import socket
import subprocess   #标准库：启动外部程序，这里用来调 allure 命令
import sys      #标准库：设置退出码，让上层（CI）知道这次成没成功
import time
import threading
import functools
import http.server
import webbrowser
import pytest   #第三方库：提供 pytest.main()，在代码里跑用例

# 用绝对路径，避免在不同目录运行时找不到文件
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
Result_DIR = os.path.join(BASE_DIR, 'allure-results')  # 原始结果：pytest 写进去，allure 从这里读
Report_DIR = os.path.join(BASE_DIR, 'report')
PORT = 8888   # 固定端口，和 PyCharm Live Server(63342) 隔离

def _find_free_port(start=PORT):
    """从 start 开始往上找空闲端口；最多试到 start+20，找不到就抛错。
    避免 serve_report.py 占着 8888 时 main.py 起服务崩溃。"""
    for p in range(start, start + 21):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('127.0.0.1', p))
                return p
            except OSError:
                continue
    raise OSError(f'从 {start} 到 {start+20} 的端口都被占用，起不了服务')

def run_test():
    """跑测试，返回 pytest 的退出码（0=全通过 1=有失败 2=中断 5=没收集到用例）"""
    code = pytest.main([
        'tests/web/test_login.py',
        '-v',   #每条用例都打印名字和结果
        # '-m', 'negative',
        f'--alluredir={Result_DIR}',    #把原始结果写成json，存进allure-results
        '--clean-alluredir',    #跑之前先清空，防止上次的旧数据混进这次报告
    ])

    return code

def make_repor():
    """生成静态报告，起服务打开浏览器，页面加载完后自动关闭服务"""
    allure_cmd = r'D:\allure-2.46.2\allure-2.46.2\bin\allure.bat'

    # 第一步：生成静态报告（阻塞，等生成完）
    subprocess.run([
        allure_cmd, 'generate',
        Result_DIR,
        '-o',
        Report_DIR,
        '--clean'
    ], check=True)

    # 第二步：起 HTTP 服务（后台线程，根目录锁死在 report）
    #         8888 被占（比如 serve_report.py 还开着）就自动顺延到空闲端口
    port = _find_free_port()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=Report_DIR)
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()

    # 第三步：打开浏览器
    webbrowser.open(f'http://localhost:{port}/index.html')

    # 第四步：等 5 秒让页面加载完，然后自动关服务、释放端口
    time.sleep(5)
    httpd.shutdown()
    used = f'{PORT}（已被占用，顺延到 {port}）' if port != PORT else str(PORT)
    print(f'报告已打开，服务已自动关闭（端口 {used} 已释放）')

if __name__ == '__main__':
    # 只有直接运行本文件才执行；被其他文件 import 时不会触发
    code = run_test()   #第一步：跑用例
    make_repor() #第二步：生成报告
    sys.exit(code)  #第三步：把退出码交出去，失败才不会显示成成功
