import json
from urllib.parse import urlparse

import httpx
import pandas as pd

def is_us(ip: str) -> bool:
    """
    判断 sock5_url 代理服务器所使用的代理服务器所在国家是美国
    :param ip: str, 代理服务器的 IP 地址
    :return: bool
    """
    url = f"http://ip-api.com/json/{ip}"
    try:
        r = httpx.get(url)
    except Exception as e:
        print(f'{ip}; {type(e)}; {e}')
        return False
    else:
        if r.json().get('countryCode') == 'US':
            return True
        else:
            return False

def is_ava(socks5_url: str) -> bool:
    """
    判断 socks5_url 是否 approachable
    进一步判断 sock5_url 代理服务器所使用的代理服务器所在国家是美国
    :param socks5_url: str, 支持 socks5 协议的代理服务器的 URL
    :return: bool
    """
    try:
        r = httpx.get('https://httpbin.org/ip', proxy=socks5_url)
        r.raise_for_status()
    except Exception as e:
        print(f'{socks5_url}; {type(e)}; {e}')
        return False
    else:
        return is_us(r.json().get('origin'))

def main():
    # 读取文件
    df = pd.read_csv('proxies.csv', header=None, names=['url', 'country', 'city'])
    urls = df['url']

    # 从 csv 文件中获取支持 socks5 协议的代理服务器 URL
    socks5_url = list()
    for url in urls:
        parsed = urlparse(url)
        if parsed.scheme == 'socks5':
            socks5_url.append(url)

    # 从获取的 URL 中获取可用的代理服务器 URL
    available_urls = list()
    for socks5_url in socks5_url:
        if is_ava(socks5_url):
            available_urls.append(socks5_url)

    # 数据持久化
    with open('available_urls.json', 'w', encoding='utf-8') as f:
        json.dump(available_urls, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()
