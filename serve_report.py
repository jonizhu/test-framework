# ============================================================
# serve_report.py —— 常驻查看 allure 报告的小服务
# 用法：python serve_report.py
# 停止：在终端按 Ctrl+C，或直接关窗口
# 注意：和 main.py 互不影响；main.py 每次跑测试会重新生成 report 目录，
#       服务不用重启，刷新浏览器就能看到最新报告。
# ============================================================
import os
import functools
import http.server
import webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
Report_DIR = os.path.join(BASE_DIR, 'report')
PORT = 8888   # 和 main.py 用同一个端口，但两者不会同时跑

if not os.path.exists(Report_DIR):
    raise SystemExit(f'报告目录不存在：{Report_DIR}\n请先运行 python main.py 生成报告。')

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=Report_DIR)
httpd = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), handler)

webbrowser.open(f'http://localhost:{PORT}/index.html')
print(f'报告服务已启动：http://localhost:{PORT}/index.html')
print(f'根目录锁在：{Report_DIR}')
print('刷新浏览器即可查看最新报告；按 Ctrl+C 停止服务。')

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print('\n服务已停止，端口已释放。')
    httpd.shutdown()
