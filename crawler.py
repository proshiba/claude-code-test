import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl(start_url, max_pages=5):
    visited = set()
    queue = [start_url]
    results = []

    headers = {"User-Agent": "Mozilla/5.0 (compatible; SimpleCrawler/1.0)"}

    while queue and len(visited) < max_pages:
        url = queue.pop(0)
        if url in visited:
            continue

        print(f"アクセス中: {url}")
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
        except Exception as e:
            print(f"  エラー: {e}")
            continue

        visited.add(url)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title else "(タイトルなし)"
        print(f"  タイトル: {title}")
        results.append({"url": url, "title": title})

        base_domain = urlparse(start_url).netloc
        for a_tag in soup.find_all("a", href=True):
            link = urljoin(url, a_tag["href"])
            if urlparse(link).netloc == base_domain and link not in visited:
                queue.append(link)

    print(f"\n--- 結果: {len(results)}ページ取得 ---")
    for r in results:
        print(f"  {r['title']}\n    {r['url']}")

if __name__ == "__main__":
    crawl("https://example.com", max_pages=5)
