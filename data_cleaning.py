import pandas as pd

df = pd.read_csv("../data/task1/netflix_titles.csv")


print(df.info())

print("\nShape of dataset:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate values:")
print(df.duplicated().sum())
df["director"]=df["director"].fillna("Unknown")
df["cast"]=df["cast"].fillna("Unknown")
df["country"]=df["country"].fillna("Unknown")
df=df.dropna(subset=["date_added","rating","duration"])
print("Null values")
print(df.isnull().sum())
print(df.shape)
print(df["type"].unique())
print(df["rating"].unique())
print(df["country"].unique())
#df["date_added"]=pd.to_datetime(df["date_added"])
#print(df["date_added"].dtype)
print(df["date_added"].head(20))
df["date_added"]=pd.to_datetime(df["date_added"],errors="coerce")
print(df["date_added"].isnull().sum())
print(df[df["date_added"].isnull()])
bad_rows=df[df["date_added"].isnull()]
print(bad_rows.index)
df["date_added"]=pd.to_datetime(df["date_added"],format="%B %d %Y",errors="coerce")
print(df["date_added"].dtype)
print(df.columns)
print(df.dtypes)
df.to_csv("netflix_titles_cleaned.csv",index=False)