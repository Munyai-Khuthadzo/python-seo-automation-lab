import pandas as pd 

df = pd.read_csv("datasets/sample_pages.csv")
print(df)
print('Data shape:',df.shape)
print('\n Titles:',df["title"])
print('\nMissing values:',df.isna().sum())
print('\nError codes:',df[df['status_code'] >= 400])
print('\n By word count:')
print(df.sort_values("word_count",  ascending=False))