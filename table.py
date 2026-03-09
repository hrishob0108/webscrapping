import requests
import pandas as pd
from bs4 import BeautifulSoup

url="https://ticker.finology.in/"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
r = requests.get(url, headers=headers)
#print(r)

if r.status_code == 200:
    soup = BeautifulSoup(r.text,"lxml")

    table = soup.find("table",class_="table table-sm table-hover screenertable")

    headers = table.find_all("th")
    #print(headers)
    titles = []
    for i in headers:
        title=i.text
        titles.append(title)
    #print(titles)

    rows = table.find_all("tr")
    
    all_rows_data = []
    for tr in rows[1:]:  # skip the first row (header)
        cells = tr.find_all('td')  # get all cells in this row
        data = [i.text.strip() for i in cells]  # clean and store cell text
        print(data)  # print the row
        all_rows_data.append(data)
        
    df = pd.DataFrame(all_rows_data, columns=titles)
    print(df)