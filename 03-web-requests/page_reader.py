import requests
from bs4 import BeautifulSoup

response = requests.get("https://munyai-khuthadzo.github.io")
soup = BeautifulSoup(response.text, "html.parser")

#READING THR TITLE

title = soup.title.string

print('\nTitle count:',len(title))

if len(title) > 60:
    print("Title too long")
else:
    print("Title length OK")

#READING THE META DESCRIPTION

description = soup.find("meta", attrs={"name": "description"})
print("\nMeta Description")

description_text = description["content"]
print("Description Count:",len(description_text))

if len(description_text) > 160:
    print("Description too long.")
else:
    print("Description OK")    

#HEDINGS
print("\nHeading")
h1_tags = soup.find_all("h1")
print("H1 count:", len(h1_tags))

for tag in h1_tags:
    heading_text = tag.get_text(separator=" ", strip=True)
    print("Heading:",heading_text)

#Canonical Tag
print("\nCanonical Analysis")
canonical = soup.find("link", attrs={"rel": "canonical"})
print("Canonical:", canonical)
print("Canonical url:",canonical["href"])