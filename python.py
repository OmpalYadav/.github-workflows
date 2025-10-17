import requests
from bs4 import BeautifulSoup

username = your-github-username
url = fhttpsgithub.comusers{username}contributions
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

active_days = 0
for rect in soup.find_all('rect')
    if int(rect.get('data-count', 0))  0
        active_days += 1

print(fTotal active days {active_days})
