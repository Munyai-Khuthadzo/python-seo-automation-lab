import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag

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

#H2 tags
print("\nH2 Analysis")
H2_tags = soup.find_all("h2")
print("Count:",len(H2_tags),)

for tag in H2_tags:
    h2_text = tag.get_text(separator=" ", strip=True)
    print("h2 head:",h2_text)

#Images Analysis
print("\nImage analysis")
images = soup.find_all("img")
print("Image count:", len(images))

for img in images:
    print(img.get("src"), "| alt:", img.get("alt"))

# Internal links Analysis
print("\nInternal links Analysis")

links = soup.find_all("a", href=True)
print("Link count:", len(links))

internal = set()

for link in links:
    full_url = urldefrag(urljoin(response.url, link["href"])).url
    if urlparse(full_url).netloc == "munyai-khuthadzo.github.io":
        internal.add(full_url)

print("Unique internal URLs:", len(internal))
for url in sorted(internal):
    print("URL:",url)

#Schema Analysis
print("\nSchema markup Analysis")
schemas = soup.find_all("script", attrs={"type": "application/ld+json"})
print("Structured data blocks:", len(schemas))

for schema in schemas:
    print("Schemas:",schema.string)