import json
from urllib.parse import urlparse

import httpx
import pandas as pd

def is_ava(socks5_url: str) -> bool:
    try:
        r = httpx.get('https://httpbin.org/ip', proxy=socks5_url)
        r.raise_for_status()
    except Exception as e:
        print(f'{socks5_url}; {type(e)}; {e}')
        return False
    else:
        print(f'{socks5_url}; {r.json()}')
        return True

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
    print(len(socks5_url))

    # 从获取的 URL 中获取可用的代理服务器 URL
    available_urls = list()
    for socks5_url in socks5_url:
        if is_ava(socks5_url):
            available_urls.append(socks5_url)

    # 数据持久化
    available_urls = ['hello', 'world']
    with open('available_urls.json', 'w', encoding='utf-8') as f:
        json.dump(available_urls, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()
