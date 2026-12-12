import pandas as pd 

crawl = pd.read_csv("datasets/sample_crawl.csv")
gsc = pd.read_csv("datasets/sample_gsc.csv")
ga4 = pd.read_csv("datasets/sample_ga4.csv")

print('CSV files shape:')
print('Crawl shape:',crawl.shape)
print('GSC shape:',gsc.shape)
print('GA4 shape:',ga4.shape)



def make_url_key(urls):
    return urls.str.rstrip("/").replace("", "/")

gsc["url_key"] = make_url_key(gsc["url"])
crawl["url_key"] = make_url_key(crawl["url"])
ga4["url_key"] = make_url_key(ga4["url"])

print('Comparision of GSC_url cols:',gsc[["url", "url_key"]],'\n')
print('Comparision of Crawl_url cols:',crawl[["url", "url_key"]],'\n')
print('Comparision of GA4_url cols:',ga4[["url", "url_key"]])

merged = pd.merge(crawl, gsc[["url_key", "clicks", "impressions"]], on="url_key", how="left")
print('\nMerged results:')
print(merged)

fully_merged = pd.merge(merged, ga4[["url_key","sessions", "conversions"]],on="url_key", how="left" )
print('\nMerged 3 files results:')
print(fully_merged)

print('\nReportings:')
print('Pages missing on GSC:',fully_merged["clicks"].isna().sum())
print('Pages missing on GA4:',fully_merged["sessions"].isna().sum())

merged_path = "datasets/merged_dataset.csv"
fully_merged.to_csv(merged_path, index=False, encoding="utf-8")

print(f"File successfully saved at {merged_path}")