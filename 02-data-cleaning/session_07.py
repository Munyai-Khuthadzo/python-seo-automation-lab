import pandas as pd 

crawl = pd.DataFrame([
    {"url":"/", "status_code":200},
    {"url":"/about", "status_code":200},
    {"url":"/blog", "status_code":200},
    {"url":"/old-page", "status_code":404}
])

print(crawl)

gsc = pd.DataFrame([
    {"url":"/", "clicks":120},
    {"url":"/about", "clicks":45},
    {"url":"/blog", "clicks":300},
    {"url":"/contact", "clicks":20}
])

print('\n', gsc)


merged = pd.merge(crawl, gsc, on="url")
print('\n',merged)

merged_left = pd.merge(crawl, gsc, on="url", how="left")
print('\n',merged_left)
print('Missing clicks:',merged_left[merged_left["clicks"].isna()])
print('\nGrouped results:')
print(merged_left.groupby("status_code")["clicks"].sum())