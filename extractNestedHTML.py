import requests
from bs4 import BeautifulSoup

url="https://webscraper.io/test-sites/e-commerce/allinone/computers"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
r = requests.get(url, headers=headers)

if r.status_code == 200:
    soup = BeautifulSoup(r.text,"lxml")

#boxes = soup.find_all("div",class_="col-md-4 col-xl-4 col-lg-4")
#print(len(boxes))
#box = soup.find_all("div",class_="col-md-4 col-xl-4 col-lg-4")[3]
#print(box)

#name = box.find("a").text
#print(name)

#desc = box.find("p",itemprop="description").text
#print(desc)

#navbar=soup.find_all("ul",class_="nav flex-column",id="side-menu")[0]

#text = navbar.find_all("li",class_="active")[0]
#print(text.text)


name=(soup.find("li",class_="active"))
print(name.text)