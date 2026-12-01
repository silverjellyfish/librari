import pandas as pd
import json

cols = ["wiki_id", "freebase_id","title", "author", "pub_date", "genres", "summary"]
df = pd.read_csv("data/booksummaries.txt", sep="\t", names=cols, quoting=3)

df["genres"] = df["genres"].apply(lambda g: list(json.loads(g).values()) if isinstance(g, str) else []) # needs error checking?
df.drop(columns="freebase_id", axis=1)

print(len(df))
print(df.head())