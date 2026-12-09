import pandas as pd

df = pd.read_csv("datasets/messy_keywords.csv")
print('\nData shape:',df.shape)

df["keyword_clean"] = df["keyword"].str.strip().str.lower().str.replace("-", " ",regex=False).str.replace(r"[^\w\s]", "",regex=True).str.replace(r"\s+", " ", regex=True).str.strip()

print(df[["keyword", "keyword_clean"]])
print('\nDuplicates:',df["keyword_clean"].duplicated().sum())

df_unique = df.drop_duplicates(subset="keyword_clean")
print('\n Unique data',df_unique.shape)

cleaned_path = "datasets/clean_keywords.csv"
df_unique[["keyword_clean","volume"]].to_csv(cleaned_path, index=False, encoding="utf-8")

print(f"Clean file saved successfully at: {cleaned_path}")