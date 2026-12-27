
#https://www.arit.co.th/course/programming-coding

import requests
from bs4 import BeautifulSoup

def get_page(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    tag = soup.find_all('a')


    for i in tag:
        urls = i.get('href')
        print(urls)


get_page(input('what url would you like to scrape? '))



