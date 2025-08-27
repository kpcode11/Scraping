import requests
from bs4 import BeautifulSoup

website = "https://subslikescript.com/movie/De_Dana_Dan-1255951"
response = requests.get(website)
# print(response)
# print(response.text)
content = response.text

soup = BeautifulSoup(content, "lxml")
# print(soup.prettify())

# with open('index.html', 'w') as file:
#     file.write(soup.prettify())

box = soup.find("article", class_="main-article")
title = box.find("h1").get_text()
transcript = box.find("div", class_="full-script").get_text(strip=True, separator=" ")

with open(f'{title}.txt', 'w') as file:
    file.write(f'{transcript}')
