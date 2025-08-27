from bs4 import BeautifulSoup
import requests
import time
import re

base_url = "https://subslikescript.com/movies_letter-A"
res = requests.get(base_url)
content = res.text

soup = BeautifulSoup(content, "lxml")

# Pagination
pagination = soup.find("ul", class_="pagination")
pages = pagination.find_all("li", class_="page-item")
last_page = int(pages[-2].text)

links = set()  # Use a set to avoid duplicate links

# Loop through all pages
for page in range(1, last_page + 1)[:2]:
    response = requests.get(f"{base_url}?page={page}")
    content = response.text
    soup = BeautifulSoup(content, "lxml")

    box = soup.find("article", class_="main-article")
    if box:
        for link in box.find_all("a", href=True):
            links.add(link["href"])  # Add links to the set

print(f"Total links found: {len(links)}")

root = "https://subslikescript.com"
for link in links:
    time.sleep(1)
    movie_url = f"{root}{link}"  # Correct URL construction
    try:
        res = requests.get(movie_url)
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
                with open(f"{title}.txt", "w", encoding="utf-8") as file:
                    file.write(f"{transcript}")
            else:
                print("Title or transcript not found for:", movie_url)
        else:
            print("Main article not found for:", movie_url)
    except requests.exceptions.RequestException as e:
        print(f"Request failed for {movie_url}: {e}")
