import pandas as pd
df = pd.read_parquet("brick/data.parquet")
print(df.dtypes)
print(df.head(1))
