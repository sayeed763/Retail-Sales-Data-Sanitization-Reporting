import pandas as pd
import numpy as np

data = {
    'order_id': [101, 102, 103, 103, 105, 106, 107, 108, 109, 110],
    'customer_id': [1, 2, 1, 1, 3, 4, 2, np.nan, 5, 3],
    'order_date': ['2023-01-01', '2023-01-02', '2023-01-01', '2023-01-01', '2023-02-15', '2023-03-10', '2023-03-12', '2023-04-01', 'not_a_date', '2023-05-01'],
    'amount': [150.0, 200.0, 150.0, 150.0, -50.0, 300.0, np.nan, 100.0, 250.0, 500.0]
}

df = pd.DataFrame(data)
df.to_csv('raw_sales.csv', index=False)
print("--- Success! 'raw_sales.csv' has been created. ---")
