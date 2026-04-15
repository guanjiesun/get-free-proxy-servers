import json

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
        print(f'{socks5_url}; {r.json().get("origin")}')
        return is_us(r.json().get('origin'))

def main():
    # 读取文件
    df: pd.DataFrame = pd.read_csv('proxies.csv', header=None, names=['url', 'country', 'city'])
    urls: list[httpx.URL] = [httpx.URL(url) for url in df['url']]

    # 从 csv 文件中获取支持 socks5 协议的代理服务器 URL
    socks5_urls: list[str] = list()
    for url in urls:
        if url.scheme == 'socks5':
            if is_ava(str(url)):
                socks5_urls.append(str(url))

    # 数据持久化
    with open('available_urls.json', 'w', encoding='utf-8') as f:
        json.dump(socks5_urls, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    main()
