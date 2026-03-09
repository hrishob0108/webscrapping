import requests
from bs4 import BeautifulSoup
import pandas as pd  # Needed for Excel

url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
r = requests.get(url, headers=headers)

if r.status_code == 200:
    soup = BeautifulSoup(r.text, "lxml")

names = soup.find_all("a",class_="title")
#print(names)

product_name=[]
for i in names:
    name = i.text.strip()
    product_name.append(name)
print(product_name)    

prices = soup.find_all("span",itemprop="price")
prices_list = []
for i in prices:
    price = i.text
    prices_list.append(price)
print(prices_list)

desc = soup.find_all("p",class_="description card-text")
desc_list = []
for i in desc:
    des=i.text.strip()
    desc_list.append(des)
print(desc_list)    

df = pd.DataFrame({"Product Name":product_name,"Prices":prices_list,"Description":desc_list})
print(df)

