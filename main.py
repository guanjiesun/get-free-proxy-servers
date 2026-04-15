from urllib.parse import urlparse

import pandas as pd

def is_ava(url: str):
    pass

def main():
    df = pd.read_csv('proxies.csv', header=None, names=['url', 'country', 'city'])
    urls = df['url']
    socks5_url = list()

    for url in urls:
        parsed = urlparse(url)
        if parsed.scheme == 'socks5':
            socks5_url.append(url)
    print(len(socks5_url))

if __name__ == "__main__":
    main()
