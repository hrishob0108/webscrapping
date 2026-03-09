import requests
from bs4 import BeautifulSoup
import re

url = "https://www.wscubetech.com/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
r = requests.get(url, headers=headers)

# Check status
print("Status code:", r.status_code)

if r.status_code == 200:
    soup = BeautifulSoup(r.text, "lxml")

    # Find all text nodes containing "Upskill"
    matches = soup.find_all(string=re.compile("Don’t"))  # re.I = ignore case

# Print results clearly
for match in matches:
    print(match.strip())
