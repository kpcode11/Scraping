from bs4 import BeautifulSoup
import requests
import time
import re

website = "https://subslikescript.com/movies"
res = requests.get(website)
content = res.text

soup = BeautifulSoup(content, "lxml")

box = soup.find("article", class_="main-article")

links = []
for link in box.find_all("a", href=True):
    links.append(link["href"])

print(links)

root = "https://subslikescript.com"
for link in links:
    time.sleep(1)
    website = f"{root}{link}"  # Correct URL construction
    try:
        res = requests.get(website)
        res.raise_for_status()
        content = res.text
        soup = BeautifulSoup(content, "lxml")
        
        box = soup.find("article", class_="main-article")
        if box:
            title = box.find("h1")
            transcript = box.find("div", class_="full-script")
            if title and transcript:
                title = re.sub(r'[\\/*?:"<>|]', "", title.get_text())
                transcript = transcript.get_text(strip=True, separator=" ")
                with open(f'{title}.txt', 'w', encoding='utf-8') as file:
                    file.write(f'{transcript}')
            else:
                print("Title or transcript not found for:", website)
        else:
            print("Main article not found for:", website)
    except requests.exceptions.RequestException as e:
        print(f"Request failed for {website}: {e}")
