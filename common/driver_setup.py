import io
import json
import shutil
import urllib.request
import winreg
import zipfile
from pathlib import Path

MIRROR_BASE = 'https://registry.npmmirror.com/-/binary/chrome-for-testing/'
CACHE_ROOT = Path.home() / '.cache' / 'selenium' / 'chromedriver' / 'win64'

# 不走系统代理，避免代理残留导致下载卡住
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def get_chrome_version():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Google\Chrome\BLBeacon') as key:
            version, _ = winreg.QueryValueEx(key, 'version')
            return version
    except OSError:
        return None


def _find_cached(major):
    candidates = list(CACHE_ROOT.glob(f'{major}.*/chromedriver.exe'))
    if not candidates:
        return None
    candidates.sort(
        key=lambda p: tuple(int(x) for x in p.parent.name.split('.') if x.isdigit()),
        reverse=True,
    )
    return str(candidates[0])


def _download_driver(version):
    url = f'{MIRROR_BASE}{version}/win64/chromedriver-win64.zip'
    with _opener.open(url, timeout=60) as resp:
        data = resp.read()
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        member = next(n for n in zf.namelist() if n.endswith('chromedriver.exe'))
        target_dir = CACHE_ROOT / version
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / 'chromedriver.exe'
        with zf.open(member) as src, open(target, 'wb') as dst:
            shutil.copyfileobj(src, dst)
        return str(target)


def _resolve_version(major, chrome_version):
    try:
        return _download_driver(chrome_version)
    except Exception:
        pass
    with _opener.open(MIRROR_BASE, timeout=60) as resp:
        items = json.loads(resp.read().decode('utf-8'))
    versions = [
        i['name'].rstrip('/') for i in items
        if i.get('type') == 'dir' and i['name'].startswith(f'{major}.')
    ]
    if not versions:
        return None
    versions.sort(key=lambda v: tuple(int(x) for x in v.split('.')))
    return _download_driver(versions[-1])


def get_chromedriver_path():
    """返回匹配本机 Chrome 的 chromedriver 路径；缓存没有则自动下载。失败返回 None"""
    chrome_version = get_chrome_version()
    if not chrome_version:
        return None
    major = chrome_version.split('.')[0]
    cached = _find_cached(major)
    if cached:
        return cached
    try:
        return _resolve_version(major, chrome_version)
    except Exception:
        return None