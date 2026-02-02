import pandas as pd

# 1. Read the messy CSV
df = pd.read_csv('raw_sales.csv')

print("--- Original Data ---")
print(df)

# 2. Remove exact duplicates (fixes Order 103)
df = df.drop_duplicates()

# 3. Handle missing values
# Drop rows where 'customer_id' or 'amount' is missing
df = df.dropna(subset=['customer_id', 'amount'])

# 4. Filter out bad data (fixes the negative amount in Order 105)
df = df[df['amount'] > 0]

# 5. Fix Dates
# errors='coerce' will turn "not_a_date" into a Null value (NaT)
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
# Now drop that row because a sale without a date is useless for our analysis
df = df.dropna(subset=['order_date'])

# 6. Save the clean version
df.to_csv('cleaned_sales.csv', index=False)

print("\n--- Cleaned Data ---")
print(df)
print("\nSuccess! 'cleaned_sales.csv' is ready for SQL.")
