import requests
from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
r = requests.get(url, headers=headers)

if r.status_code == 200:
    soup = BeautifulSoup(r.text,"lxml")


prices = soup.find_all("span",itemprop="price")
#print(len(prices))

#for i in prices:
 #   print(i.text)

print(prices[3])

des = soup.find_all("p",class_="description card-text")
print(des[3])