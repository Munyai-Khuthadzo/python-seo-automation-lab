import requests
from bs4 import BeautifulSoup


print("\nRobots.txt analysis")
response = requests.get("https://munyai-khuthadzo.github.io/robots.txt")
print("Page response:",response.status_code)
print("File text:",response.text)

#SITEMAP

print("Sitemap Analysis")
sitemap_response = requests.get("https://munyai-khuthadzo.github.io/sitemap.xml")
print("\nSitemap response code", sitemap_response.status_code)
sitemap_soup = BeautifulSoup(sitemap_response.text, "xml")

loc_tags = sitemap_soup.find_all("loc")
print("URLs in sitemap:", len(loc_tags))

for loc in loc_tags:
    map_url = loc.get_text(strip=True)
   
    map_url_response = requests.get(map_url)
    print(f"Url:{map_url}| Status code: {map_url_response.status_code}")
    page_soup = BeautifulSoup(map_url_response.text, "html.parser")
    canonical = page_soup.find("link", attrs={"rel": "canonical"})
#Canonical Tag on sitemap urls
    if canonical:
        print("Canonical url:",canonical["href"])
    else:
        print("Canonical url:","No Canonical")    


    images = page_soup.find_all("img")
    missing_alt = [img for img in images if img.get("alt") is None]
    print("Images:", len(images), "| Missing alt:", len(missing_alt))

    #Robot directives
    robots = page_soup.find("meta", attrs={"name": "robots"})

    if robots:
        print("Robots meta:",robots["content"],'\n')
    else:
        print("Robots meta:","No robot directives found",'\n')


    