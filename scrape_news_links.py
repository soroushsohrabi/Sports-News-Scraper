import requests
from bs4 import BeautifulSoup


web = requests.get("https://fararu.com/")
soup = BeautifulSoup(web.content)

dvs = soup.find_all("div", {"class": "same_header"})
print(len(dvs))
links = dvs[6].find_all('a')

with open("news_links.txt","wt") as f:
    for link in links:
        f.write(f"https://fararu.com{link['href']}")
        f.write("\n")


