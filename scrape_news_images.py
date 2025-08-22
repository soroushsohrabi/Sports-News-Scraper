import requests
from bs4 import BeautifulSoup
links=[]
with open("news_links.txt", "rt") as f:
    for line in f:
        links.append(line.strip())

img_links=[]
for link in links:
    web = requests.get(link)
    soup = BeautifulSoup(web.content)
    dvs = soup.find_all("div", {"class": "primary_files"})
    imgs = dvs[0].find_all('img')
    for img in imgs:
        img_links.append(img['src'])
with open("news_images.txt", "wt") as f:
    for img in img_links:
        f.write(img)
        f.write("\n")