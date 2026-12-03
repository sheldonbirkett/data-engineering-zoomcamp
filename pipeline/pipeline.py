import sys

import pandas as pd

print('arguments:', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({'day':[1,2], 'num_passengers':[10,20]})

df['month'] = month
print(df.head())

df.to_parquet(f'passengers_{month}.parquet', index=False)

print(f'Hello pipeline, month = {month}')