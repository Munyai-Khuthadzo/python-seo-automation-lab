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

    if canonical:
        print("Canonical url:",canonical["href"])
    else:
        print("Canonical url:","No Canonical")    