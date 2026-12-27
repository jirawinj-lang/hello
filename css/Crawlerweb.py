import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

eliminated_over_urls = set()
def spider_urls(url, keyword):
    try:
        response = requests.get(url)
    except:
        print(f'REQUEST FAILED {url}')
        return

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')

        a_tag = soup.find_all('a')
        urls = []
        for tag in a_tag:
            href = tag.get('href')
            if href is not None and href != "":
                urls.append(href)

        for urls2 in urls:
            if urls2  not in eliminated_over_urls:
                eliminated_over_urls.add(urls2) 
                url_join = urljoin(url, urls2)
                if keyword in url_join:
                    print(url_join)
                    spider_urls(url_join, keyword)
                else:
                    break


url = input("Enter url to scrape: ")
keyword = input("Enter keyword to search in url to provided: ")
spider_urls(url, keyword)